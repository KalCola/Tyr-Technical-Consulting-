// Prevention checks (CI): undefined bare functions, syntax, cache versions, intake stub.
// Fail-safe rule: analytics/status/localStorage helpers must never block intake/checkout fetch.
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { spawnSync } from 'node:child_process';
const failures = [];
const fail = (m) => { failures.push(m); console.error('FAIL ' + m); };
const roots = ['.', 'android/app/src/main/assets', 'app/src/main/assets'];
function walk(dir, out = []) {
  if (!fs.existsSync(dir)) return out;
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name === '.git' || e.name === 'node_modules') continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p, out); else out.push(p);
  }
  return out;
}
// 3) Syntax: node --check every JS file, root + mirrors + components + scripts.
const allFiles = walk('.');
const jsFiles = allFiles.filter((f) => f.endsWith('.js') || f.endsWith('.mjs'));
for (const f of jsFiles) {
  const r = spawnSync(process.execPath, ['--check', f], { encoding: 'utf8' });
  if (r.status !== 0) fail('syntax ' + f + ': ' + (r.stderr || '').split(String.fromCharCode(10))[0]);
}
console.log('syntax checked ' + jsFiles.length + ' JS files');
// 4) Cache version consistency: every js/css ?v= equals the sw.js release.
const sw = fs.readFileSync('sw.js', 'utf8');
const relMatch = sw.match(/CACHE_NAME = '[^']*-v([A-Za-z0-9.]+)'/);
if (!relMatch) fail('sw.js has no CACHE_NAME -v<release>');
const release = relMatch ? relMatch[1] : '';
for (const root of roots) {
  const htmlPath = path.join(root, 'index.html');
  if (!fs.existsSync(htmlPath)) continue;
  const html = fs.readFileSync(htmlPath, 'utf8');
  let seen = 0;
  for (const m of html.matchAll(/[.](?:js|css)[?]v=([A-Za-z0-9.]+)/g)) {
    seen++;
    if (m[1] !== release) fail(htmlPath + ' asset ?v=' + m[1] + ' != release ' + release + ' near ' + html.slice(Math.max(0, m.index - 40), m.index + 20).replaceAll(String.fromCharCode(10), ' '));
  }
  if (!seen) fail(htmlPath + ' has no versioned js/css assets');
  const swPath = path.join(root, 'sw.js');
  if (root !== '.' && fs.existsSync(swPath) && !fs.readFileSync(swPath, 'utf8').includes('-v' + release)) fail(swPath + ' cache version != ' + release);
}
console.log('cache release ' + release);
// 1) Static bare-function check.
const ALLOW = new Set(('fetch setTimeout clearTimeout setInterval clearInterval encodeURIComponent decodeURIComponent encodeURI decodeURI parseInt parseFloat isNaN isFinite Number String Boolean Array Object JSON Math Date RegExp Error TypeError Promise Symbol Map Set WeakMap WeakSet URL URLSearchParams FormData Blob File FileReader Image Audio alert confirm prompt requestAnimationFrame cancelAnimationFrame getComputedStyle matchMedia scrollTo scrollBy open close print btoa atob queueMicrotask Event CustomEvent HTMLElement Node MutationObserver IntersectionObserver ResizeObserver AbortController TextEncoder TextDecoder Uint8Array ArrayBuffer DataView Reflect Proxy BigInt Intl console Int8Array Uint16Array Uint32Array Float32Array Float64Array Uint8ClampedArray Text rotateX rotateY rgba rgb hsl hsla translate translateX translateY scale calc').split(' '));
const KEYWORDS = new Set('if for while switch catch return typeof new delete void in of instanceof function var let const class extends else do case throw yield await async static get set'.split(' '));
function strip(src) {
  let out = '', i = 0, state = ''; const stack = []; const BT = String.fromCharCode(96);
  while (i < src.length) {
    const c = src[i], n = src[i + 1] || '';
    if (state === 'line') { out += c === String.fromCharCode(10) ? c : ' '; if (c === String.fromCharCode(10)) state = ''; i++; continue; }
    if (state === 'block') { out += c === String.fromCharCode(10) ? c : ' '; if (c === '*' && n === '/') { out += ' '; i += 2; state = ''; continue; } i++; continue; }
    if (state) { if (state === BT && c === '$' && n === '{') { out += '  '; i += 2; stack.push(1); state = ''; continue; } out += c === String.fromCharCode(10) ? c : ' '; if (c === String.fromCharCode(92)) { out += ' '; i += 2; continue; } if (c === state) state = ''; i++; continue; }
    if (stack.length) { if (c === '{') stack[stack.length - 1]++; else if (c === '}') { stack[stack.length - 1]--; if (stack[stack.length - 1] === 0) { stack.pop(); state = BT; out += ' '; i++; continue; } } } if (c === '/' && n === '/') { state = 'line'; out += '  '; i += 2; continue; }
    if (c === '/' && n === '*') { state = 'block'; out += '  '; i += 2; continue; } if (c === '/') { const prev = out.trimEnd().slice(-1); if (!prev || '(=,:[!&|?{};+-*%<>^~'.includes(prev)) { let j = i + 1, inClass = false, closed = false; while (j < src.length) { const d = src[j]; if (d === String.fromCharCode(92)) { j += 2; continue; } if (d === '[') inClass = true; else if (d === ']') inClass = false; else if (d === '/' && !inClass) { closed = true; break; } else if (d === String.fromCharCode(10)) break; j++; } if (closed) { out += ' '.repeat(j - i + 1); i = j + 1; continue; } } }
    if (c === String.fromCharCode(39) || c === String.fromCharCode(34) || c === String.fromCharCode(96)) { state = c; out += ' '; i++; continue; }
    out += c; i++;
  }
  return out;
}
const ID = '[A-Za-z_$][A-Za-z0-9_$]*';
function definedFrom(src, set) {
  const s = strip(src) + String.fromCharCode(10) + src;
  const add = (re) => { for (const m of s.matchAll(re)) if (m[1]) set.add(m[1]); };
  add(new RegExp('function[ ]+(' + ID + ')', 'g'));
  add(new RegExp('class[ ]+(' + ID + ')', 'g'));
  add(new RegExp('(?:var|let|const)[ ]+(' + ID + ')', 'g'));
  add(new RegExp('(?:var|let|const)[ ]+[{]([^}]*)[}]', 'g'));
  add(new RegExp('window[.](' + ID + ')[ ]*=', 'g'));
  for (const m of s.matchAll(new RegExp('(^|[^A-Za-z0-9_$.])(' + ID + ')[ ]*=', 'gm'))) set.add(m[2]);
  for (const m of s.matchAll(new RegExp('(?:var|let|const)[ ]+[{]([^}]*)[}]', 'g'))) for (const part of m[1].split(',')) { const name = part.split(':').pop().split('=')[0].trim(); if (/^[A-Za-z_$][A-Za-z0-9_$]*$/.test(name)) set.add(name); }
  for (const m of s.matchAll(/[(]([^()]*)[)][ ]*(?:=>|[{])/g)) for (const part of m[1].split(',')) { const name = part.trim().split('=')[0].trim().replace(/^[.][.][.]/, ''); if (/^[A-Za-z_$][A-Za-z0-9_$]*$/.test(name)) set.add(name); }
  for (const m of s.matchAll(new RegExp('catch[ ]*[(](' + ID + ')[)]', 'g'))) set.add(m[1]);
  for (const m of s.matchAll(new RegExp('^[ ]*(?:async[ ]+)?(' + ID + ')[ ]*[(][^()]*[)][ ]*[{]', 'gm'))) set.add(m[1]);
  for (const m of s.matchAll(new RegExp('(' + ID + ')[ ]*:[ ]*(?:async[ ]*)?(?:function|[(])', 'g'))) set.add(m[1]);
  return set;
}
function checkSource(label, src, globalDefined, lineOffset = 0) {
  const local = definedFrom(src, new Set(globalDefined));
  const s = strip(src);
  const lines = s.split(String.fromCharCode(10));
  let found = [];
  const origLines = src.split(String.fromCharCode(10)); lines.forEach((line, idx) => { const prev = idx ? lines[idx - 1].trimEnd() : '';
    for (const m of line.matchAll(new RegExp('(^|[^A-Za-z0-9_$.?#])(' + ID + ')[ ]*[(]', 'g'))) {
      const name = m[2];
      if (KEYWORDS.has(name) || ALLOW.has(name) || local.has(name)) continue; if (prev.endsWith('.') && m.index < 4) continue; if ((origLines[idx] || '').includes(name + ' (${')) continue;
      if (line.slice(0, m.index).trimEnd().endsWith('function')) continue;
      if (src.includes('typeof ' + name) || src.includes(name + ' &&')) continue;
      found.push(label + ':' + (idx + 1 + lineOffset) + ' undefined bare function ' + name + '()');
    }
  });
  return found;
}
function inlineScripts(html) {
  const out = [];
  let pos = 0;
  while (true) {
    const start = html.indexOf('<script', pos);
    if (start < 0) break;
    const tagEnd = html.indexOf('>', start);
    const end = html.indexOf('</' + 'script>', tagEnd);
    if (tagEnd < 0 || end < 0) break;
    const tag = html.slice(start, tagEnd);
    if (!tag.includes('src=')) out.push({ code: html.slice(tagEnd + 1, end), line: html.slice(0, tagEnd).split(String.fromCharCode(10)).length - 1 });
    pos = end + 9;
  }
  return out;
}
const globalDefined = new Set();
const rootJs = fs.readdirSync('js').filter((f) => f.endsWith('.js')).map((f) => 'js/' + f);
for (const f of rootJs) definedFrom(fs.readFileSync(f, 'utf8'), globalDefined);
const rootHtml = fs.readFileSync('index.html', 'utf8');
for (const inl of inlineScripts(rootHtml)) definedFrom(inl.code, globalDefined);
let checked = 0;
for (const root of roots) {
  const jsDir = path.join(root, 'js');
  if (fs.existsSync(jsDir)) for (const f of fs.readdirSync(jsDir).filter((x) => x.endsWith('.js'))) {
    const p = path.join(jsDir, f); checked++;
    for (const e of checkSource(p, fs.readFileSync(p, 'utf8'), globalDefined)) fail(e);
  }
  const htmlPath = path.join(root, 'index.html');
  if (fs.existsSync(htmlPath)) for (const inl of inlineScripts(fs.readFileSync(htmlPath, 'utf8'))) {
    checked++;
    for (const e of checkSource(htmlPath + ' (inline)', inl.code, globalDefined, inl.line)) fail(e);
  }
}
console.log('static bare-function checked ' + checked + ' sources');
// Self-test: the checker must catch the original defect shape.
const scratch = checkSource('scratch.js', 'updateStatus(order.id);', globalDefined);
if (!scratch.length) fail('self-test: checker missed scratch undefined updateStatus()');
else console.log('self-test caught: ' + scratch[0]);
if (fs.readFileSync('js/intake-notify.js', 'utf8').includes('updateStatus')) fail('intake-notify.js still references updateStatus');
// 2a) Intake submit stub (no real email): success, failure, throwing analytics.
async function runIntake(mode) {
  const els = new Map(), events = [], alerts = [], fetches = [];
  const store = new Map();
  const makeEl = (id) => {
    if (!els.has(id)) els.set(id, { id, value: id.includes('email') ? 'test@example.com' : id.includes('name') ? 'Test User' : id.includes('service') ? 'website' : 'x', disabled: false, textContent: '', innerHTML: '', style: {}, dataset: {}, classList: { add() {}, remove() {}, contains: () => false, toggle() {} }, addEventListener() {}, setAttribute() {}, getAttribute: () => null, closest: () => null, querySelector: () => makeEl(id + '-child'), focus() {}, click() {} });
    return els.get(id);
  };
  const sandbox = { console, setTimeout, clearTimeout, AbortController, URL, encodeURIComponent, alert: (m) => alerts.push(String(m)), navigator: { userAgent: 'prevention-test' }, location: { href: 'https://tyrprotocol.pro/', origin: 'https://tyrprotocol.pro' }, localStorage: { getItem: (k) => store.has(k) ? store.get(k) : null, setItem: (k, v) => store.set(k, String(v)), removeItem: (k) => store.delete(k) }, document: { getElementById: makeEl, querySelector: (s) => makeEl(s), querySelectorAll: () => [], addEventListener() {}, createElement: (t) => makeEl(t), body: makeEl('body') }, fetch: async (url, opts) => { fetches.push({ url, opts }); if (mode === 'failure') return { ok: false, status: 500, json: async () => ({}) }; return { ok: true, status: 200, json: async () => ({ success: 'true' }) }; } };
  sandbox.window = sandbox; sandbox.globalThis = sandbox;
  sandbox.trackIntakeEvent = (name, params) => { if (mode === 'throwing-analytics') throw new Error('analytics down'); events.push({ name, params }); };
  sandbox.closeClientIntakeModal = () => {};
  sandbox.navigateToPage = () => {};
  vm.createContext(sandbox);
  vm.runInContext(fs.readFileSync('js/intake-notify.js', 'utf8'), sandbox);
  if (typeof sandbox.handleIntakeFormSubmit !== 'function') { fail('intake handler not exposed'); return null; }
  await sandbox.handleIntakeFormSubmit({ preventDefault() {} }, 'intake');
  await new Promise((r) => setTimeout(r, 30));
  return { els, events, alerts, fetches, store };
}
const okRun = await runIntake('success');
if (okRun) {
  if (okRun.fetches.length !== 1) fail('intake success: fetch called ' + okRun.fetches.length + ' times, expected 1');
  else { const body = JSON.parse(okRun.fetches[0].opts.body); if (!body.fields || !body.fields.email || body.fields.email.stringValue !== 'test@example.com') fail('intake success: Firestore email field missing/wrong: ' + JSON.stringify(body).slice(0, 200)); }
  if (!okRun.events.some((e) => e.name === 'generate_lead')) fail('intake success: generate_lead not tracked: ' + JSON.stringify(okRun.events));
  if ([...okRun.els.values()].some((e) => e.disabled)) fail('intake success: a button stayed disabled');
}
const badRun = await runIntake('failure');
if (badRun) {
  if (badRun.fetches.length !== 1) fail('intake failure: fetch called ' + badRun.fetches.length + ' times');
  const saved = badRun.store.get('tyr_work_orders') || '';
  if (!saved.includes('test@example.com')) fail('intake failure: order not preserved in tyr_work_orders');
  if ([...badRun.els.values()].some((e) => e.disabled)) fail('intake failure: a button stayed disabled');
}
const throwRun = await runIntake('throwing-analytics');
if (throwRun && throwRun.fetches.length !== 1) fail('intake throwing-analytics: fetch blocked by analytics helper');
console.log('intake stub: success/failure/throwing-analytics done');
if (failures.length) { console.error(failures.length + ' prevention failure(s)'); process.exit(1); }
console.log('prevention checks passed');
