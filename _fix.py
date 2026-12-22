import os,json,re
print('FILES')
for r,d,fs in os.walk('.'):
  d[:]=[x for x in d if x not in ('.git','android','app')]
  for f in sorted(fs): print(os.path.join(r,f))
print('CATALOG')
for p in ['data/catalog.json','data/catalog.js']:
  if os.path.exists(p):
    s=open(p).read(); print(p,len(s),s[:3000])
print('SEARCH')
pats=['localStorage','naicsDescriptions','541611','undefined','escHtml','function esc','replace(/&','split','title','turnaround','delivery','gtag','intake','sticky','position:fixed','position: sticky','loading=','description','canonical','Full legal','clean-loop','clean loop','PCI','SAQ','Stripe','23','37']
for r,d,fs in os.walk('.'):
  d[:]=[x for x in d if x not in ('.git','android','app')]
  for f in fs:
    p=os.path.join(r,f)
    if f=='_fix.py': continue
    if not p.endswith(('.html','.js','.json','.yml','.md','.css')): continue
    lines=open(p,errors='ignore').read().splitlines()
    for i,l in enumerate(lines,1):
      low=l.lower()
      hits=[x for x in pats if x.lower() in low]
      if hits and (p.startswith('./js') or p.startswith('./data') or 'localStorage' in l or 'naics' in low or '541611' in l or 'clean' in low or 'PCI' in l or 'SAQ' in l or 'Full legal' in l):
        print(hits,p,i,l.strip()[:300])
print('WORKFLOWS')
for f in sorted(os.listdir('.github/workflows')):
  print('---',f); print(open('.github/workflows/'+f).read()[:4000])
