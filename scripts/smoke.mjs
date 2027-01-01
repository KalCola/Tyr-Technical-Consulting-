// Headless smoke: homepage featured/problem/see-all + intake with stubbed Firestore.
// No real submission is stored: firestore.googleapis.com requests are intercepted and answered locally.
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
let puppeteer;
try { puppeteer = (await import('puppeteer-core')).default; }
catch (e) { console.error('FAIL puppeteer-core not installed (CI installs it with --no-save)'); process.exit(1); }
const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.ico': 'image/x-icon', '.webmanifest': 'application/manifest+json' };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://localhost').pathname);
  if (p === '/') p = '/index.html';
  const file = path.join(process.cwd(), p);
  if (!file.startsWith(process.cwd()) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end('not found'); return; }
  res.writeHead(200, { 'content-type': types[path.extname(file)] || 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = 'http://127.0.0.1:' + server.address().port;
const failures = [];
const check = (cond, msg) => { if (!cond) { failures.push(msg); console.error('FAIL ' + msg); } else console.log('ok ' + msg); };
const browser = await puppeteer.launch({ executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome', args: ['--no-sandbox', '--disable-dev-shm-usage'] });
try {
  const page = await browser.newPage();
  const dialogs = [], pageErrors = [], submissions = [];
  let mode = 'success';
  page.on('dialog', async (d) => { dialogs.push(d.message()); await d.accept(); });
  page.on('pageerror', (e) => pageErrors.push(String(e)));
  await page.setRequestInterception(true);
  page.on('request', (req) => {
    const url = req.url();
    let host = '';
    try { host = new URL(url).hostname; } catch (e) { /* non-URL request */ }
    if (host === 'firestore.googleapis.com') {
      if (req.method() === 'POST') submissions.push({ url, body: req.postData() || '' });
      req.respond({ status: mode === 'success' ? 200 : 500, contentType: 'application/json', headers: { 'access-control-allow-origin': '*', 'access-control-allow-methods': 'POST, OPTIONS', 'access-control-allow-headers': 'content-type, accept' }, body: JSON.stringify({ name: 'projects/x/databases/(default)/documents/intake/test' }) });
    } else if (url.startsWith(base) || url.startsWith('data:') || url.startsWith('blob:')) req.continue();
    else req.abort();
  });
  await page.goto(base + '/', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForFunction(() => document.querySelectorAll('#deck-grid > .storefront-card').length === 5, { timeout: 30000 });
  const featured = await page.evaluate(() => ({ count: document.querySelectorAll('#deck-grid > .storefront-card').length, text: document.body.innerText }));
  check(featured.count === 5, 'featured renders exactly five cards (got ' + featured.count + ')');
  check(!featured.text.includes('undefined'), 'homepage shows no undefined text');
  const problem = await page.evaluate(() => {
    const btn = document.querySelector('.problem-btn[data-problem]:not([data-problem="all"])');
    if (!btn) return null;
    const key = btn.getAttribute('data-problem');
    btn.click();
    return key;
  });
  check(!!problem, 'problem filter button exists');
  await new Promise((r) => setTimeout(r, 500));
  const problemCount = await page.evaluate(() => document.querySelectorAll('#deck-grid > .storefront-card').length);
  check(problemCount > 0 && problemCount < 37, 'problem filter ' + problem + ' shows exact subset (got ' + problemCount + ')');
  await page.evaluate(() => { const b = document.querySelector('#catalog-expand'); if (b) b.click(); });
  await page.waitForFunction(() => document.querySelectorAll('#deck-grid > .storefront-card').length === 37, { timeout: 15000 }).catch(() => {});
  const allCount = await page.evaluate(() => document.querySelectorAll('#deck-grid > .storefront-card').length);
  check(allCount === 37, 'See all shows 37 cards (got ' + allCount + ')');
  await page.evaluate(() => {
    window.__events = [];
    const orig = window.trackIntakeEvent;
    window.trackIntakeEvent = (name, params) => { window.__events.push(name); if (orig) orig(name, params); };
    if (typeof window.openClientIntakeModal === 'function') window.openClientIntakeModal();
    const set = (id, value) => { const el = document.getElementById(id); if (!el) return; if (el.tagName === 'SELECT' && el.options.length > 1) el.selectedIndex = 1; else el.value = value; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); };
    set('modal-intake-name', 'Test User'); set('modal-intake-email', 'test@example.com'); set('modal-intake-service', 'website');
    set('modal-intake-phone', '555-0100'); set('modal-intake-company', 'Test Co'); set('modal-intake-message', 'Smoke test');
    set('modal-intake-budget', 'x'); set('modal-intake-timeline', 'x'); set('modal-intake-goals', 'Smoke test'); set('modal-intake-notes', 'Smoke test');
  });
  await page.evaluate(async () => { await window.handleModalIntakeSubmit({ preventDefault() {} }); });
  await new Promise((r) => setTimeout(r, 800));
  check(submissions.length === 1, 'intake success: Firestore fetch called once (got ' + submissions.length + ')');
  if (submissions.length) { const body = JSON.parse(submissions[0].body); check(body.fields && body.fields.email && body.fields.email.stringValue === 'test@example.com', 'intake success: Firestore email field is customer email'); }
  const afterOk = await page.evaluate(() => ({ events: window.__events || [], disabled: [...document.querySelectorAll('button')].filter((b) => b.disabled).map((b) => b.id || b.textContent.trim()) }));
  check(afterOk.events.includes('generate_lead'), 'intake success: generate_lead tracked (' + afterOk.events.join(',') + ')');
  mode = 'failure';
  await page.evaluate(async () => { await window.handleModalIntakeSubmit({ preventDefault() {} }); });
  await new Promise((r) => setTimeout(r, 800));
  check(submissions.length === 2, 'intake failure: Firestore fetch called again (got ' + submissions.length + ')');
  const afterBad = await page.evaluate(() => ({ saved: localStorage.getItem('tyr_work_orders') || '', disabled: [...document.querySelectorAll('#intake-form button, form button')].filter((b) => b.disabled).length }));
  check(afterBad.saved.includes('test@example.com'), 'intake failure: order preserved in tyr_work_orders');
  check(afterBad.disabled === 0, 'intake failure: submit button re-enabled');
  check(pageErrors.length === 0, 'no page errors (' + pageErrors.join(' | ') + ')');
  console.log('dialogs: ' + JSON.stringify(dialogs));
} finally {
  await browser.close();
  server.close();
}
if (failures.length) { console.error(failures.length + ' smoke failure(s)'); process.exit(1); }
console.log('smoke checks passed');
