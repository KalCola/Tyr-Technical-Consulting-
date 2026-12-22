import os,json,re,traceback
out=[]
def P(*a): out.append(' '.join(str(x) for x in a))
def seg(p,a,b):
  P('SEG',p,a,b)
  ls=open(p,errors='ignore').read().splitlines()
  for i in range(a-1,min(b,len(ls))): P(i+1,ls[i][:500])
def grep(pat,ctx=1):
  P('GREP',pat)
  for r,d,fs in os.walk('.'):
    d[:]=[x for x in d if x not in ('.git','android','app')]
    for f in fs:
      p=os.path.join(r,f)
      if f in ('_fix.py','_audit.txt'): continue
      if not p.endswith(('.html','.js','.json','.yml','.md','.css')): continue
      ls=open(p,errors='ignore').read().splitlines()
      for i,l in enumerate(ls):
        if re.search(pat,l,re.I):
          for j in range(max(0,i-ctx),min(len(ls),i+ctx+1)): P(p,j+1,ls[j].strip()[:500])
try:
  c=json.load(open('data/catalog.json'))
  P('KEYS',list(c.keys()))
  for k,v in c.items(): P('KEY',k,type(v).__name__,len(v) if hasattr(v,'__len__') else v)
  P('ENTITY',json.dumps(c.get('entity')))
  P('PAGES',json.dumps(c.get('pages'))[:3000])
  sv=c.get('services') or []
  P('SERVICES',len(sv))
  if sv: P('SAMPLE',json.dumps(sv[0]))
  for x in sv: P('SVC',x.get('sku'),x.get('title') or x.get('name'),x.get('category') or x.get('realm'),x.get('price'),x.get('turnaround'),x.get('delivery'),x.get('featured'))
  seg('data/catalog.json',1,40)
  grep('PLAIN_TITLES|featured|Showing|storefront|37|23',1)
  grep('saveWorkOrder|saveLocal|removeItem|clear\\(',2)
  seg('index.html',230,530)
  seg('js/deck.js',540,620); seg('js/deck.js',760,800); seg('js/deck.js',2140,2210); seg('js/deck.js',2750,2960)
  seg('js/intake-notify.js',1,200); seg('js/analytics.js',80,190)
  seg('scripts/sync.js',1,200); seg('scripts/build-html.js',1,120)
  seg('examples.html',1,220); seg('proof.html',1,220); seg('privacy.html',1,220)
  grep('24-hour|24 hour|24-48|48-72|24-72|turnaround',0)
except Exception: P(traceback.format_exc())
open('_audit.txt','w').write('\n'.join(out))
print(len(out))
