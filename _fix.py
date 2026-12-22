import os,re,glob
def read(f):
 return open(f,errors='ignore').read() if os.path.exists(f) else ''
files=sorted(glob.glob('*.html')+glob.glob('js/*.js')+glob.glob('components/*.html')+glob.glob('data/*')+['llms.txt','README.md','sitemap.xml','sw.js','.github/workflows/pages-verify.yml','.github/workflows/jekyll-gh-pages.yml'])
terms=['Northwest Alabama','100% remote','on-site','onsite','service area','24h','24-hour','24 hour','on-call','openingHours','acknowledg','Privacy Policy','Terms','sole proprietor','walk-in','storefront','Google Business','hours']
for f in files:
 s=read(f); print('\n==',f,len(s))
 for t in terms:
  ms=list(re.finditer(re.escape(t),s,re.I))
  if ms:
   print(t,len(ms))
   for m in ms[:3]:
    print(' ',re.sub(r'\s+',' ',s[max(0,m.start()-90):m.start()+170]))
print('\nMIRRORS')
for d in ['android/app/src/main/assets','app/src/main/assets']:
 print(d,sorted(os.listdir(d)) if os.path.isdir(d) else 'missing')
 for f in sorted(glob.glob(d+'/*.html')):
  b=os.path.basename(f); a=read(b); c=read(f)
  print(b,'same' if a==c else f'diff root{len(a)} mirror{len(c)}')
print('\nFOOTERS')
for f in sorted(glob.glob('*.html')):
 s=read(f); m=re.search(r'<footer.*?</footer>',s,re.S|re.I)
 print(f, re.sub(r'\s+',' ',m.group(0))[:600] if m else 'NO FOOTER')
