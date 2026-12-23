# v4
import re,pathlib
P=pathlib.Path; roots=['','app/src/main/assets/','android/app/src/main/assets/']
def go(f,fn):
   s=P(f).read_text(); P(f).write_text(fn(s)); print(f,'ok')
def deck(s):
   s=s.replace('Start with this service','Select &amp; Start Intake'); s=s.replace("+ '<p class=\"card-sku\">'","+ '<p class=\"rune-pill\">Realm ' + esc(s.realm) + '</p><p class=\"card-sku\">'"); s=s.replace("+ '<details","+ listHtml((s.deliverables||s.bullets||[]).slice(0,4)) + '<details"); return s
def css(s):
   return s if 'Dec22 cta' in s else s.rstrip()+chr(10)+'/* Dec22 cta */ .storefront-card .card-cta{background:linear-gradient(135deg,var(--card-pri),var(--card-sec))!important;color:#111!important;font-weight:800;border:0}.rune-pill{display:inline-block;border:1px solid var(--card-pri);color:var(--card-sec);border-radius:999px;padding:.2rem .6rem}.storefront-card ul{margin:.5rem 0;padding-left:1.2rem}.storefront-card li::marker{color:var(--card-pri)}'+chr(10)
def idx(s):
   s=re.sub(r' By using this site.*?do not use, submit, or engage\.','',s); s=re.sub(r'20261222[a-z]','20261222f',s); return s
for r in roots: go(r+'js/deck.js',deck) if P(r+'js/deck.js').exists() else None
  for r in roots: go(r+'css/deck.css',css) if P(r+'css/deck.css').exists() else None
    for r in roots: go(r+'index.html',idx) if P(r+'index.html').exists() else None
      for r in roots: go(r+'sw.js',idx) if P(r+'sw.js').exists() else None
