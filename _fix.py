import os,json,re
out=[]
def P(*a): out.append(' '.join(str(x) for x in a))
P('FILES root/js/data/components/css')
for r,d,fs in os.walk('.'):
  d[:]=[x for x in d if x not in ('.git','android','app','assets','images','docs')]
  for f in sorted(fs): P(os.path.join(r,f))
P('CATALOG')
c=json.load(open('data/catalog.json')); P(type(c), list(c.keys()) if isinstance(c,dict) else len(c))
items=c.get('services') or c.get('items') or c.get('catalog') or []
if isinstance(c,dict):
  for k,v in c.items(): P(k,type(v),len(v) if hasattr(v,'__len__') else v, str(v)[:500] if not isinstance(v,list) else '')
P('items',len(items))
if items: P('sample',json.dumps(items[0])[:1500]); P('keys',sorted(set().union(*[set(x) for x in items])))
for x in items: P('ITEM',x.get('sku') or x.get('id'),x.get('title') or x.get('name'),x.get('category'),x.get('price'),x.get('turnaround') or x.get('delivery'))
def grep(pat,ctx=0):
  P('GREP',pat)
  for r,d,fs in os.walk('.'):
    d[:]=[x for x in d if x not in ('.git','android','app')]
    for f in fs:
      p=os.path.join(r,f)
      if f in ('_fix.py','_audit.txt','_audit.py'): continue
      if not p.endswith(('.html','.js','.json','.yml','.md','.css')): continue
      lines=open(p,errors='ignore').read().splitlines()
      for i,l in enumerate(lines):
        if re.search(pat,l,re.I):
          for j in range(max(0,i-ctx),min(len(lines),i+ctx+1)): P(p,j+1,lines[j].strip()[:400])
grep('localStorage',2)
grep('naicsDescriptions|541611',1)
grep('function esc|escHtml|escapeHtml|&amp;|replace.*&',1)
grep('Full legal|Privacy Policy.*Terms of Service',0)
grep('PCI|SAQ|Stripe',0)
grep('clean.?loop|DOC-002',1)
grep('rel=.canonical|name=.description',0)
grep('gtag\\(|dataLayer|intake_start|proof.*click|sample.*click',0)
grep('sticky|mobile-cta|bottom.*tab|tab-bar',0)
grep('<img',0)
P('PAGESVERIFY'); P(open('.github/workflows/pages-verify.yml').read())
P('DEPLOY'); P(open('.github/workflows/deploy-pages.yml').read()[:6000])
P('MIRRORS')
for base in ['android/app/src/main/assets','app/src/main/assets']:
  P(base,os.path.exists(base))
  if os.path.exists(base):
    for r,d,fs in os.walk(base):
      for f in sorted(fs): P(os.path.join(r,f))
open('_audit.txt','w').write('\n'.join(out))
print(len(out))
