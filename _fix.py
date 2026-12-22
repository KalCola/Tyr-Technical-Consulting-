import os,re,glob,shutil,subprocess,hashlib
# esc line surgery
p='js/deck.js'; ls=open(p).read().splitlines()
for i,l in enumerate(ls):
  if 'function esc(s)' in l:
    print('esc at',i+1,ls[i:i+4])
    ls[i:i+3]=["  function esc(s) { return String(s == null ? '' : s).replace(/[&<>\"']/g, function (c) { return ({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c] || c); }); }"]
    break
open(p,'w').write('\n'.join(ls)+'\n')
# count note before footer
s=open('index.html').read()
if '37 services are the individual' not in s:
  s=s.replace('<footer','<p class="catalog-count-note">37 services are the individual SKUs in the catalog; 23 storefront views are the grouped pages and drawer views that organize them. Views are not additional services.</p><footer',1)
  open('index.html','w').write(s)
checks={}
for f in ['index.html','js/deck.js','examples.html','privacy-policy.html','proof-of-work.html']:
  t=open(f).read() if os.path.exists(f) else ''
  checks[f]={k:(k in t) for k in ['intake_start','sticky-quote-btn','sample-preview-thumb','No centralized client database','Clean-loop baseline','37 services are the individual','local browser copy is saved','turnaroundLabel']}
print(checks)
# exact mirror sync
site=[f for f in glob.glob('*.html')+['manifest.webmanifest','sw.js','robots.txt','sitemap.xml','llms.txt','_headers'] if os.path.exists(f)]
dirs=['css','js','data','components','assets']; keep=set(site)
for d in dirs:
  for r,ds,fs in os.walk(d):
    for f in fs: keep.add(os.path.relpath(os.path.join(r,f),'.'))
for m in ['android/app/src/main/assets','app/src/main/assets']:
  for r,ds,fs in os.walk(m):
    for f in fs:
      rel=os.path.relpath(os.path.join(r,f),m)
      if rel not in keep: os.remove(os.path.join(r,f))
  for f in site: shutil.copy2(f,os.path.join(m,f))
  for d in dirs: shutil.copytree(d,os.path.join(m,d),dirs_exist_ok=True)
open('_scratch.html','w').write('<p>Zero raw intake data stored</p>')
bad=subprocess.run(['node','scripts/storefront-integrity.mjs'],capture_output=True,text=True); os.remove('_scratch.html')
good=subprocess.run(['node','scripts/storefront-integrity.mjs'],capture_output=True,text=True)
def H(b):
  h={}
  for r,ds,fs in os.walk(b):
    for f in fs:
      q=os.path.join(r,f); h[os.path.relpath(q,b)]=hashlib.sha256(open(q,'rb').read()).hexdigest()
  return h
h1=H('android/app/src/main/assets'); h2=H('app/src/main/assets'); diff=[k for k in set(h1)|set(h2) if h1.get(k)!=h2.get(k)]
open('_audit.txt','w').write('CHECKS '+str(checks)+'\nCI_FAIL_PROOF exit='+str(bad.returncode)+'\n'+bad.stderr+'\nCI_CLEAN exit='+str(good.returncode)+'\n'+good.stdout+good.stderr+'\nMIRROR_DIFF '+str(diff))
print('good',good.returncode,good.stdout,good.stderr); print('diff',diff)
