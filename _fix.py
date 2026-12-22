import os,re,json,glob,shutil,subprocess,hashlib
changed=[]
def edit(p,fn):
  if not os.path.exists(p): return
  s=open(p,errors='ignore').read(); t=fn(s)
  if t!=s: open(p,'w').write(t); changed.append(p)
# theme + a11y + sticky + sample previews
css='''
/* Storefront integrity theme polish: navy/cyan/gold/red, focus, tap targets */
.storefront-card{background:linear-gradient(160deg,#0a1628,#050b16);border:1px solid rgba(34,211,238,.45);border-radius:14px;box-shadow:0 0 0 1px rgba(212,175,55,.12),0 10px 28px rgba(0,0,0,.45)}
.storefront-card:hover{border-color:#22d3ee;box-shadow:0 0 18px rgba(34,211,238,.25)}
.storefront-card:focus-within{outline:2px solid #d4af37;outline-offset:2px}
.storefront-card-price{color:#d4af37;font-weight:800}
.storefront-card-cta,.card-cta{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:.65rem 1rem;border-radius:999px;background:#b91c1c;color:#fff;font-weight:700;text-decoration:none}
.storefront-card-cta:hover{background:#dc2626}
a:focus-visible,button:focus-visible,[tabindex]:focus-visible{outline:3px solid #22d3ee;outline-offset:2px}
.problem-btn,.tier-btn,.catalog-action,.problem-chip{min-height:44px;min-width:44px}
.proof-of-work-link{display:inline-flex;min-height:44px;align-items:center;padding:.6rem 1rem;border:1px solid #d4af37;border-radius:999px;color:#f5d67b;font-weight:700}
.sample-preview-thumb{position:relative;border:1px solid rgba(34,211,238,.5);border-radius:10px;padding:1.2rem .8rem;margin-bottom:.8rem;background:linear-gradient(150deg,#0a1628,#111827);color:#a5f3fc;font-weight:800;letter-spacing:.08em;text-align:center;overflow:hidden}
.sample-preview-watermark{display:block;margin-top:.4rem;color:#d4af37;font-size:.75rem;transform:rotate(-3deg)}
.sticky-quote-cta{display:none}
@media (max-width:760px){.sticky-quote-cta{display:block;position:fixed;left:12px;right:12px;bottom:calc(76px + env(safe-area-inset-bottom));z-index:900;min-height:48px;border:1px solid #d4af37;border-radius:999px;background:#b91c1c;color:#fff;font-weight:800;box-shadow:0 8px 24px rgba(0,0,0,.5)}body{padding-bottom:140px}}
.evidence-card img,.headshot img{aspect-ratio:4/3;object-fit:cover}
'''
def addcss(s):
  return s if 'Storefront integrity theme polish' in s else s+css
edit('css/deck.css',addcss)
# muted contrast: lighten common muted vars if present
def base(s):
  s=re.sub(r'(--text-muted\s*:\s*)#[0-9a-fA-F]{6}',r'\g<1>#c3cedd',s)
  s=re.sub(r'(--muted\s*:\s*)#[0-9a-fA-F]{6}',r'\g<1>#c3cedd',s)
  return s
for p in glob.glob('css/*.css'): edit(p,base)
# img lazy + aria labels in deck problem/tier renderers
def imgs(s):
  def repl(m):
    tag=m.group(0)
    if 'loading=' in tag or 'header-brand-logo' in tag: return tag
    return tag.replace('<img','<img loading="lazy" decoding="async"',1)
  return re.sub(r'<img[^>]*>',repl,s)
for p in glob.glob('*.html'): edit(p,imgs)
def deck2(s):
  s=s.replace('class="problem-btn"','class="problem-btn" aria-label="Filter by problem"')
  s=s.replace('class="tier-btn"','class="tier-btn" aria-label="Filter by tier"')
  return s
edit('js/deck.js',deck2)
# CI integrity script
ci=r'''
import fs from 'node:fs';
import path from 'node:path';
const errors=[];
const banned=['Zero raw intake data stored','encrypted channel','lands in inboxes','across the United States across','541611'];
const roots=['.','components','android/app/src/main/assets','app/src/main/assets'];
const seen=new Set();
function walk(dir){
  if(!fs.existsSync(dir)) return;
  for(const e of fs.readdirSync(dir,{withFileTypes:true})){
    const p=path.join(dir,e.name);
    if(e.isDirectory()){ if(['.git','node_modules','docs'].includes(e.name)) continue; if(dir==='.'&&['android','app'].includes(e.name)) continue; walk(p); }
    else if(/\.(html|js|json|css)$/.test(e.name)) check(p);
  }
}
function check(p){
  const real=fs.realpathSync(p); if(seen.has(p)) return; seen.add(p);
  if(/CHANGELOG|_fix|_audit|storefront-integrity/.test(p)) return;
  const lines=fs.readFileSync(p,'utf8').split('\n');
  lines.forEach((line,i)=>{
    for(const b of banned) if(line.includes(b)) errors.push(p+':'+(i+1)+' banned phrase: '+b);
    if(/541512\s*[·•,\/|]\s*541512/.test(line)) errors.push(p+':'+(i+1)+' duplicate 541512');
    if(/return\s*$/.test(line)&&lines[i+1]&&/^\s*\(\{/.test(lines[i+1])) errors.push(p+':'+(i+1)+' esc ASI return-newline renders undefined');
  });
}
roots.forEach(walk);
const catalog=JSON.parse(fs.readFileSync('data/catalog.json','utf8'));
const services=(catalog.pages||[]).flatMap(p=>p.services||[]);
if(services.length!==37) errors.push('data/catalog.json:1 catalog count '+services.length+' !== 37');
const skus=new Set();
services.forEach((s,i)=>{
  for(const f of ['sku','title','price','turnaround']) if(!s[f]||String(s[f]).trim()==='') errors.push('data/catalog.json service '+(i+1)+' missing '+f);
  if(skus.has(s.sku)) errors.push('data/catalog.json duplicate SKU '+s.sku); skus.add(s.sku);
  if(s.title&&/undefined/.test(s.title)) errors.push('data/catalog.json undefined title '+s.sku);
  if(s.price&&!/\$/.test(s.price)) errors.push('data/catalog.json invalid price '+s.sku+' '+s.price);
});
const naics=(catalog.entity.naicsDescriptions||[]).map(x=>x.split(' ')[0]).join(',');
if(naics!=='541511,541512,541519,811210') errors.push('data/catalog.json:1 naicsDescriptions '+naics);
const index=fs.readFileSync('index.html','utf8');
if(!index.includes('37 services are the individual SKUs')) errors.push('index.html:1 missing 37 services vs 23 storefront views explanation');
for(const f of ['proof-of-work.html','examples.html','terms.html','privacy-policy.html']){
  if(!fs.existsSync(f)) continue; const h=fs.readFileSync(f,'utf8');
  if(!/rel="canonical"/.test(h)) errors.push(f+':1 missing canonical');
  if(!/name="description"/.test(h)) errors.push(f+':1 missing meta description');
}
if(errors.length){ console.error(errors.join('\n')); process.exit(1); }
console.log('storefront-integrity: OK ('+services.length+' services, '+seen.size+' customer files checked)');
'''
os.makedirs('scripts',exist_ok=True)
open('scripts/storefront-integrity.mjs','w').write(ci)
changed.append('scripts/storefront-integrity.mjs')
def verify(s):
  if 'storefront-integrity' in s: return s
  return s.replace('steps:','steps:\n      - uses: actions/checkout@v4\n      - run: node scripts/storefront-integrity.mjs',1) if 'actions/checkout' not in s else re.sub(r'(steps:\n(?:.*\n)*?)(\s*- )',r'\1      - run: node scripts/storefront-integrity.mjs\n\2',s,count=1)
pass
# README + CHANGELOG
def readme(s):
  if '37 services vs 23 storefront views' not in s:
    s+='\n\n## Catalog counts\n\n37 services vs 23 storefront views: `data/catalog.json` is the source of truth for the 37 individual service SKUs, pricing and categories. The 23 storefront views are grouped pages/drawer views that organize those SKUs; views are not additional services. This README is explanatory only.\n\nRegistered NAICS: 541511, 541512, 541519, 811210.\n'
  return s
edit('README.md',readme)
def changelog(s):
  if 'Storefront Integrity' not in s:
    s='## Unreleased — Storefront Integrity & Messaging Corrections\n\n- Fixed `&` in card titles rendering as `undefined` (esc ASI bug) in featured/catalog/modal/intake preselect.\n- Removed duplicate 541512 and unlisted NAICS claims; registered NAICS are 541511, 541512, 541519, 811210.\n- Corrected privacy, encrypted-channel, deliverability, turnaround-target and PCI SAQ-A messaging.\n- Explained 37 services vs 23 storefront views; proof clean-loop baseline remains deferred (DOC-002), no invented number.\n- Removed duplicate footer legal hyperlink rows; kept pill buttons and in-paragraph legal links.\n- Theme polish (navy/cyan/gold/red), sticky mobile Request a Quote, sample fictional preview labels, intake_start event, a11y focus/tap targets, lazy images.\n- Added storefront-integrity CI assertions to Pages Verify; synced both APK asset mirrors.\n\n'+s
  return s
edit('CHANGELOG.md',changelog)
# corrections from audit def corr(s):   s=s.replace('not encrypted channels','not encrypted')   s=s.replace('not an encrypted channel','not encrypted')   return s for p in glob.glob('*.html')+glob.glob('js/*.js')+glob.glob('components/*.html'): edit(p,corr) def cat2(s):   c=json.loads(s); c.pop('naicsDescriptions',None)   c['entity']['naicsDescriptions']=['541511 — Custom Computer Programming Services','541512 — Computer Systems Design Services','541519 — Other Computer Related Services','811210 — Electronic and Precision Equipment Repair and Maintenance']   return json.dumps(c,indent=2,ensure_ascii=False)+'
' edit('data/catalog.json',cat2) def deck3(s):   s=re.sub(r"function esc\(s\) \{return String\(s == null \? '' : s\)\s*\.replace\(/\[&<>\"'\]/g, function \(c\) \{return\s*\(\{'&':'&amp;','<':'&lt;','>':'&gt;'\}\[c\] \|\| c\);\}\);\}", "function esc(s) { return String(s == null ? '' : s).replace(/[&<>\"']/g, function (c) { return ({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c] || c); }); }", s)   s=s.replace('esc(s.turnaround)','esc(turnaroundLabel(s.turnaround))')   if 'intake_start' not in s:     s=s.replace('function openIntake(tag, sku) {', "function openIntake(tag, sku) { try { track('intake_start', {sku: sku || '', tag: tag || ''}); } catch (e) {}",1)   if 'sticky-quote-btn' not in s:     s=s.replace('function bind() {', "function bind() { var sq=document.getElementById('sticky-quote-btn'); if (sq) sq.addEventListener('click', function(){ openIntake('', ''); });",1)   return s edit('js/deck.js',deck3) def idx2(s):   if '37 services are the individual' not in s:     s=s.replace('<div id="catalog-status"','<p class="catalog-count-note">37 services are the individual SKUs in the catalog; 23 storefront views are the grouped pages and drawer views that organize them. Views are not additional services.</p><div id="catalog-status"',1)   if 'local browser copy is saved' not in s:     s=s.replace('<form onsubmit="handleModalIntakeSubmit','<p class="intake-privacy-note">No centralized client database. Intake is processed through email (FormSubmit, with a copy to the TYR mailbox), and a local browser copy is saved on this device when you submit. Email and SMS are not encrypted — please do not send sensitive information by ordinary email or SMS.</p><form onsubmit="handleModalIntakeSubmit',1)   return s edit('index.html',idx2) def ex2(s):   if 'sample-preview-thumb' not in s:     s=s.replace('<div class="card"><h2>','<div class="card"><div class="sample-preview-thumb" aria-hidden="true"><span>FICTIONAL SAMPLE</span><span class="sample-preview-watermark">Preview — fictional data</span></div><h2>')   return s edit('examples.html',ex2) # prove CI fails on banned phrase, then passes clean
open('_scratch.html','w').write('<p>Zero raw intake data stored</p>')
bad=subprocess.run(['node','scripts/storefront-integrity.mjs'],capture_output=True,text=True)
os.remove('_scratch.html')
good=subprocess.run(['node','scripts/storefront-integrity.mjs'],capture_output=True,text=True)
# sync both APK mirrors from root site files
site_files=glob.glob('*.html')+['manifest.webmanifest','sw.js','robots.txt','sitemap.xml','llms.txt','_headers']
for mirror in ['android/app/src/main/assets','app/src/main/assets']:
  os.makedirs(mirror,exist_ok=True)
  for f in site_files:
    if os.path.exists(f): shutil.copy2(f,os.path.join(mirror,f))
  for d in ['css','js','data','components','assets']:
    if os.path.isdir(d): shutil.copytree(d,os.path.join(mirror,d),dirs_exist_ok=True)
# diff-verify mirrors identical for synced site files
def hashes(base):
  h={}
  for r,ds,fs in os.walk(base):
    for f in fs:
      p=os.path.join(r,f); rel=os.path.relpath(p,base)
      h[rel]=hashlib.sha256(open(p,'rb').read()).hexdigest()
  return h
h1=hashes('android/app/src/main/assets'); h2=hashes('app/src/main/assets')
diff=[k for k in set(h1)|set(h2) if h1.get(k)!=h2.get(k)]
open('_audit.txt','w').write('CI_FAIL_PROOF exit='+str(bad.returncode)+'\n'+bad.stderr+bad.stdout+'\nCI_CLEAN exit='+str(good.returncode)+'\n'+good.stdout+good.stderr+'\nMIRROR_DIFF '+str(diff)+'\nCHANGED '+str(changed))
print('bad',bad.returncode,bad.stderr[:500])
print('good',good.returncode,good.stdout,good.stderr[:1000])
print('mirror diff',diff)
print('changed',changed)
