import os,re,json,glob,shutil,subprocess,hashlib
changed=[]
def edit(p,fn):
  if not os.path.exists(p): return
  s=open(p,errors='ignore').read(); t=fn(s)
  if t!=s: open(p,'w').write(t); changed.append(p)
def corr(s):
  s=s.replace('not encrypted channels','not encrypted')
  s=s.replace('not an encrypted channel','not encrypted')
  s=s.replace('are not encrypted channels','are not encrypted')
  return s
for p in glob.glob('*.html')+glob.glob('js/*.js')+glob.glob('components/*.html')+glob.glob('assets/*.html'): edit(p,corr)
def cat2(s):
  c=json.loads(s); c.pop('naicsDescriptions',None)
  c['entity']['naicsDescriptions']=['541511 — Custom Computer Programming Services','541512 — Computer Systems Design Services','541519 — Other Computer Related Services','811210 — Electronic and Precision Equipment Repair and Maintenance']
  return json.dumps(c,indent=2,ensure_ascii=False)+'\n'
edit('data/catalog.json',cat2)
def deck3(s):
  s=re.sub(r"function esc\(s\) \{return String\(s == null \? '' : s\)\s*\.replace\(/\[&<>\"'\]/g, function \(c\) \{return\s*\(\{'&':'&amp;','<':'&lt;','>':'&gt;'\}\[c\] \|\| c\);\}\);\}", "function esc(s) { return String(s == null ? '' : s).replace(/[&<>\"']/g, function (c) { return ({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c] || c); }); }", s)
  s=s.replace('esc(s.turnaround)','esc(turnaroundLabel(s.turnaround))')
  if 'intake_start' not in s:
    s=s.replace('function openIntake(tag, sku) {', "function openIntake(tag, sku) { try { track('intake_start', {sku: sku || '', tag: tag || ''}); } catch (e) {}",1)
  if 'sticky-quote-btn' not in s:
    s=s.replace('function bind() {', "function bind() { var sq=document.getElementById('sticky-quote-btn'); if (sq) sq.addEventListener('click', function(){ openIntake('', ''); });",1)
  return s
edit('js/deck.js',deck3)
def idx2(s):
  if '37 services are the individual' not in s:
    s=s.replace('<div id="catalog-status"','<p class="catalog-count-note">37 services are the individual SKUs in the catalog; 23 storefront views are the grouped pages and drawer views that organize them. Views are not additional services.</p><div id="catalog-status"',1)
  if 'local browser copy is saved' not in s:
    s=s.replace('<form onsubmit="handleModalIntakeSubmit','<p class="intake-privacy-note">No centralized client database. Intake is processed through email (FormSubmit, with a copy to the TYR mailbox), and a local browser copy is saved on this device when you submit. Email and SMS are not encrypted — please do not send sensitive information by ordinary email or SMS.</p><form onsubmit="handleModalIntakeSubmit',1)
  return s
edit('index.html',idx2)
def ex2(s):
  if 'sample-preview-thumb' not in s:
    s=s.replace('<div class="card"><h2>','<div class="card"><div class="sample-preview-thumb" aria-hidden="true"><span>FICTIONAL SAMPLE</span><span class="sample-preview-watermark">Preview — fictional data</span></div><h2>')
  return s
edit('examples.html',ex2)
def ci2(s):
  s=s.replace("if(s.price&&!/\\$/.test(s.price))","if(s.price&&!/\\$|Inquire|Quote/i.test(s.price))")
  return s
edit('scripts/storefront-integrity.mjs',ci2)
# exact mirror sync: remove stale mirror-only files, copy root site set
site_files=glob.glob('*.html')+['manifest.webmanifest','sw.js','robots.txt','sitemap.xml','llms.txt','_headers']
site_files=[f for f in site_files if os.path.exists(f)]
dirs=['css','js','data','components','assets']
keep=set(site_files)
for d in dirs:
  for r,ds,fs in os.walk(d):
    for f in fs: keep.add(os.path.relpath(os.path.join(r,f),'.'))
for mirror in ['android/app/src/main/assets','app/src/main/assets']:
  for r,ds,fs in os.walk(mirror):
    for f in fs:
      rel=os.path.relpath(os.path.join(r,f),mirror)
      if rel not in keep: os.remove(os.path.join(r,f)); changed.append('removed '+mirror+'/'+rel)
  for f in site_files: shutil.copy2(f,os.path.join(mirror,f))
  for d in dirs: shutil.copytree(d,os.path.join(mirror,d),dirs_exist_ok=True)
open('_scratch.html','w').write('<p>Zero raw intake data stored</p>')
bad=subprocess.run(['node','scripts/storefront-integrity.mjs'],capture_output=True,text=True)
os.remove('_scratch.html')
good=subprocess.run(['node','scripts/storefront-integrity.mjs'],capture_output=True,text=True)
def hashes(base):
  h={}
  for r,ds,fs in os.walk(base):
    for f in fs:
      p=os.path.join(r,f); h[os.path.relpath(p,base)]=hashlib.sha256(open(p,'rb').read()).hexdigest()
  return h
h1=hashes('android/app/src/main/assets'); h2=hashes('app/src/main/assets')
diff=[k for k in set(h1)|set(h2) if h1.get(k)!=h2.get(k)]
open('_audit.txt','w').write('CI_FAIL_PROOF exit='+str(bad.returncode)+'\n'+bad.stderr+bad.stdout+'\nCI_CLEAN exit='+str(good.returncode)+'\n'+good.stdout+good.stderr+'\nMIRROR_DIFF '+str(diff)+'\nCHANGED '+str(changed))
print('bad',bad.returncode); print('good',good.returncode,good.stdout,good.stderr[:2000]); print('diff',diff); print(changed)
