import os,json,re,traceback
out=[]
def P(*a): out.append(' '.join(str(x) for x in a))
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
try:
  P('FILES')
  for r,d,fs in os.walk('.'):
    d[:]=[x for x in d if x not in ('.git','android','app','assets','images')]
    for f in sorted(fs): P(os.path.join(r,f))
  P('CATALOG')
  c=json.load(open('data/catalog.json')); P(type(c))
  if isinstance(c,dict):
    for k,v in c.items(): P(k,type(v),len(v) if hasattr(v,'__len__') else v,str(v)[:800])
  items=[]
  if isinstance(c,list): items=c
  elif isinstance(c,dict):
    for v in c.values():
      if isinstance(v,list) and v and isinstance(v[0],dict): items=v; break
  P('items',len(items))
  if items:
    P('sample',json.dumps(items[0])[:2000])
    for x in items: P('ITEM',x)
  grep('localStorage',2); grep('naicsDescriptions|541611',1); grep('function esc|escHtml|escapeHtml',2)
  grep('Full legal',0); grep('PCI|SAQ',0); grep('clean.?loop|DOC-002',1)
  grep('canonical|name=.description',0); grep('gtag|intake_start',0); grep('sticky|mobile-cta|tab-bar',0); grep('<img',0)
  P('WORKFLOWS',os.listdir('.github/workflows'))
  for f in sorted(os.listdir('.github/workflows')):
    P('---',f); P(open('.github/workflows/'+f).read())
  P('MIRRORS')
  for base in ['android/app/src/main/assets','app/src/main/assets']:
    P(base,os.path.exists(base))
    if os.path.exists(base):
      for r,d,fs in os.walk(base):
        for f in sorted(fs): P(os.path.join(r,f))
except Exception:
  P(traceback.format_exc())
open('_audit.txt','w').write('\n'.join(out))
print('lines',len(out))
