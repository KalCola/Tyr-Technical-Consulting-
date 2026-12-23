# v3
import re,pathlib
P=pathlib.Path; roots=['','app/src/main/assets/','android/app/src/main/assets/']
def rd(f): return P(f).read_text()
def wr(f,s): P(f).write_text(s)
def idx(f):
       s=rd(f); s=s if 'footer-privacy-link' in s else s.replace('<button type="button" id="footer-opsec-btn"','<a id="footer-privacy-link" class="footer-quiet-link" href="privacy.html">Privacy Policy</a><a class="footer-quiet-link" href="terms.html">Terms of Service</a><button type="button" id="footer-opsec-btn"',1); wr(f,s); print(f,'privacy',s.count('footer-privacy-link'))
def deck(f):
       s=rd(f); s=s.replace('return \'<article class="storefront-card" data-sku="\'','const rn=(String(s.realm||\'1\').match(/^\\d+/)||[\'1\'])[0].replace(/^0/,\'\'); return \'<article class="storefront-card card" data-realm="\'+rn+\'" data-sku="\''); s=s.replace('storefront-cta','storefront-cta card-cta'); s=s.replace('>Start Intake</button>','>Select &amp; Start Intake</button>'); s=s.replace('storefront-bullets','storefront-bullets card-bullets'); s=s.replace('storefront-realm','storefront-realm rune-pill'); wr(f,s); print(f,'realm',s.count('data-realm'))
def sw(f):
       s=rd(f); s=re.sub(r'20261222[a-z]','20261222e',s); wr(f,s); print(f,'sw')
for r in roots: idx(r+'index.html') if P(r+'index.html').exists() else None
for r in roots: deck(r+'js/deck.js') if P(r+'js/deck.js').exists() else None
for r in roots: sw(r+'sw.js') if P(r+'sw.js').exists() else None
print('v3 done')
