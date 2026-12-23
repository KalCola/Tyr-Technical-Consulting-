import re,pathlib
P=pathlib.Path
def rd(f): return P(f).read_text()
def wr(f,s): P(f).write_text(s)
def rep(f,a,b): s=rd(f); print(f,s.count(a),a[:60]); wr(f,s.replace(a,b))
def sub(f,p,r,fl=0): s=rd(f); s2,n=re.subn(p,r,s,flags=fl); print(f,n,p[:60]); wr(f,s2)
sub('index.html',r'Domain protection, domain protection','Domain protection',re.I)
sub('index.html',r'across the United States the US','across the United States')
sub('index.html',r'across the United States across','across the United States')
sub('index.html',r'<div class="legal-links">.*?</div>','',re.S)
sub('index.html',r'<p class="legal-alignment">.*?</p>','',re.S)
rep('index.html','<button type="button" class="footer-quiet-link" onclick="toggleLegalModal(\'opsec\')">','<a class="footer-quiet-link" href="privacy.html">Privacy Policy</a> <button type="button" class="footer-quiet-link" onclick="toggleLegalModal(\'opsec\')">')
sub('index.html',r'<button[^>]*id="stickyQuoteBtn"[^>]*>.*?</button>','',re.S)
css=[
'/* Dec22 realm restoration */',
'.sticky-quote-btn{display:none!important}',
'.storefront-card[data-realm="1"]{--card-pri:#f59e0b;--card-sec:#fbbf24}',
'.storefront-card[data-realm="2"]{--card-pri:#38bdf8;--card-sec:#60a5fa}',
'.storefront-card[data-realm="3"]{--card-pri:#ef4444;--card-sec:#f97316}',
'.storefront-card[data-realm="4"]{--card-pri:#22c55e;--card-sec:#34d399}',
'.storefront-card[data-realm="5"]{--card-pri:#a78bfa;--card-sec:#818cf8}',
'.storefront-card[data-realm="6"]{--card-pri:#e879f9;--card-sec:#f472b6}',
'.storefront-card{border:2px solid var(--card-pri,#d4af37)!important;background:linear-gradient(160deg,color-mix(in srgb,var(--card-pri,#d4af37) 24%,#0a1120),#070d18 55%,color-mix(in srgb,var(--card-sec,#f59e0b) 20%,#0a1120))!important;box-shadow:0 18px 44px rgba(0,0,0,.45),0 0 28px color-mix(in srgb,var(--card-pri,#d4af37) 22%,transparent)}',
'.storefront-card .rune-pill{display:inline-flex;gap:.4rem;align-items:center;border:1px solid var(--card-pri);color:var(--card-sec);border-radius:999px;padding:.3rem .65rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:.72rem}',
'.storefront-card .storefront-price{border:1px solid var(--card-pri);color:var(--card-sec);background:color-mix(in srgb,var(--card-pri) 16%,#0a1120);border-radius:999px;padding:.35rem .75rem;font-weight:800}',
'.storefront-card .storefront-cta{background:linear-gradient(135deg,var(--card-pri),var(--card-sec))!important;color:#08111f!important;border:0;font-weight:800}',
'.storefront-card ul.card-bullets{margin:.8rem 0;padding-left:1.2rem;display:grid;gap:.35rem}',
'.storefront-card ul.card-bullets li::marker{color:var(--card-pri)}',
'.proof-of-work-link{border:1px solid rgba(212,175,55,.65);background:linear-gradient(145deg,rgba(212,175,55,.16),rgba(10,17,32,.92));border-radius:16px;padding:1rem 1.1rem;box-shadow:0 16px 38px rgba(0,0,0,.4)}',

]
s=rd('css/deck.css'); wr('css/deck.css',s if 'Dec22 realm' in s else s.rstrip()+chr(10)+chr(10).join(css)+chr(10))
newcard=[
'function card(s) {',
"  const d = Array.isArray(s.deliverables) ? s.deliverables : [];",
"  const realm = String(s.realm || '').trim();",
"  const rn = (realm.match(/^\\d+/) || [''])[0].replace(/^0/, '');",
"  const bullets = d.slice(0, 4).map(x => `<li>${esc(x)}</li>`).join('');",
"  const more = d.length > 4 ? `<details class=\"storefront-more\"><summary>Full scope</summary><ul>${d.slice(4).map(x => `<li>${esc(x)}</li>`).join('')}</ul></details>` : '';",
"  return `<article class=\"storefront-card card\" data-realm=\"${esc(rn)}\" data-sku=\"${esc(s.sku)}\">",
"    <div class=\"storefront-card-top\"><span class=\"rune-pill\">${esc(s.rune || '')} Realm ${esc(realm)}</span><span class=\"storefront-price\">${esc(priceText(s))}</span></div>",
"    <h3>${esc(s.name)}</h3>",
"    <p class=\"storefront-outcome\">${esc(s.outcome || '')}</p>",
"    <ul class=\"card-bullets\">${bullets}</ul>",
"    ${more}",
"    <p class=\"storefront-meta\">${esc(s.sku)} - ${esc(s.timeline || '')}</p>",
"    <button type=\"button\" class=\"storefront-cta\" data-intake-sku=\"${esc(s.sku)}\">Select &amp; Start Intake</button>",
"  </article>`;",
'}',
]
s=rd('js/deck.js'); s2,n=re.subn(r'function card\(s\) \{.*?\n\}\n(?=function currentList)',lambda m: chr(10).join(newcard)+chr(10),s,flags=re.S); print('card',n); wr('js/deck.js',s2)
sub('index.html',r'assetv=[^"&]+','assetv=dec22e')
rep('README.md','v4.24','v4.25')
cl=[
'## 2026-12-22 - v4.25 (PRs #16-#23, corrected)',
'',
'Correction note: an earlier draft of this section omitted PRs #16-#23, left the storefront-spec notes at the bottom out of date order, and described regressions below as theme polish. That was wrong. This section replaces it, newest first.',
'',
'### What merged',
'- #16 feat: frozen TYR storefront spec - featured six, problem filter, catalog rendering.',
'- #17 fix: duplicate dollar sign on catalog cards.',
'- #18 Storefront Integrity & Messaging Corrections - wording integrity checks.',
'- #19 fix: turnaround target, modal wording, footer duplicate.',
'- #20 fix(intake): delete undefined updateStatus, add _replyto + prevention CI - kept.',
'- #21 Fix Dec 22 mobile cache, proof card, legal duplicates, header Proof, card theme - partial; see regressions.',
'- #22 Fix menu Proof link placement on mobile (follow-up to #21) - drawer Proof kept; no desktop header Proof, matching the Dec 21 baseline.',
'- #23 Bump homepage asset version so menu Proof placement loads fresh.',
'',
'### Regressions introduced Dec 22, corrected in v4.25',
'- Storefront cards lost the original realm theme: flat navy/red, no realm number, deliverables hidden behind a toggle, generic CTA. Restored per-realm border/gradient/price pill/CTA, realm pill, visible bullet deliverables, and Select & Start Intake.',
'- Footer Privacy Policy pill was lost and duplicate legal hyperlink rows remained. Privacy and OPSEC pills restored; duplicate hyperlink rows removed.',
'- Sticky mobile Request a Quote covered cards, proof, footer, and modal content. Removed; the bottom tier bar remains.',
'- Hero copy garbling (repeated Domain protection; across the United States the US) corrected.',
'- Proof box returned to the original gold/navy theme. Sample/fictional labels remain only on the fictional examples page, where they are accurate.',
'',
]
s=rd('CHANGELOG.md')
s=re.sub(r'\n## Storefront spec.*\Z',chr(10),s,flags=re.S)
s=re.sub(r'## Unreleased.*?(?=\n## 2026-12-21)','',s,flags=re.S)
s=s.replace('## 2026-12-21',chr(10).join(cl)+'## 2026-12-21',1) if 'v4.25 (PRs' not in s else s
wr('CHANGELOG.md',s); print('done')

print('V2')
roots=['','app/src/main/assets/','android/app/src/main/assets/']
def idx(f):
   s=rd(f); s=re.sub(r'<button[^>]*id="sticky-quote-btn"[^>]*>.*?</button>','',s,flags=re.S); s=re.sub(r'<p class="legal-alignment">.*?</p>','',s,flags=re.S)
   s=s.replace('deliverability improvements. Domain protection. Privacy cleanup.','deliverability improvements. Privacy cleanup.'); s=s.replace('across the United States the US','across the United States'); s=re.sub(r'\?v=20261222[a-z]','?v=20261222e',s)
   s=s if 'footer-privacy-link' in s else s.replace('<button id="footer-opsec-btn"','<a id="footer-privacy-link" class="footer-quiet-link" href="privacy.html">Privacy Policy</a><a class="footer-quiet-link" href="terms.html">Terms of Service</a><button id="footer-opsec-btn"',1)
   wr(f,s); print(f,'privacy',s.count('footer-privacy-link'),'sticky',s.count('sticky-quote-btn'),'legalalign',s.count('legal-alignment'))
  css2=['.storefront-card[data-realm="7"]{--card-pri:#f59e0b;--card-sec:#fbbf24}','.storefront-card[data-realm="8"]{--card-pri:#38bdf8;--card-sec:#60a5fa}','.storefront-card[data-realm="9"]{--card-pri:#ef4444;--card-sec:#f97316}','.storefront-card[data-realm="10"]{--card-pri:#22c55e;--card-sec:#34d399}','.storefront-card[data-realm="11"]{--card-pri:#a78bfa;--card-sec:#818cf8}','.storefront-card[data-realm="12"]{--card-pri:#e879f9;--card-sec:#f472b6}','.storefront-card[data-realm="13"]{--card-pri:#f59e0b;--card-sec:#fbbf24}','.storefront-card .card-cta{background:linear-gradient(135deg,var(--card-pri),var(--card-sec))!important;color:#111!important;font-weight:800;border:0}','.footer-quiet{display:flex;gap:.5rem;flex-wrap:wrap;justify-content:center}','.footer-quiet-link{border:1px solid rgba(212,175,55,.6);border-radius:999px;padding:.45rem .9rem;color:#f5d67b;text-decoration:none;background:rgba(20,30,60,.55)}']
def cssf(f):
   s=rd(f); s=s if 'Dec22 realm' in s else s.rstrip()+chr(10)+chr(10).join(css)+chr(10); s=s if 'data-realm="13"' in s else s.rstrip()+chr(10)+chr(10).join(css2)+chr(10); wr(f,s); print(f,'css ok')
  card2=[
    'function card(s) {',
    " const d=Array.isArray(s.deliverables)&&s.deliverables.length?s.deliverables:(Array.isArray(s.bullets)?s.bullets:[]);",
    " const realm=String(s.realm||'').trim(); const rn=(realm.match(/^\d+/)||['1'])[0].replace(/^0/,'');",
    " const bullets=d.slice(0,4).map(function(x){return '<li>'+esc(x)+'</li>';}).join('');",
    " const more=d.length>4?'<details class=\"storefront-more\"><summary>Full scope</summary><ul class=\"card-bullets\">'+d.slice(4).map(function(x){return '<li>'+esc(x)+'</li>';}).join('')+'</ul></details>':'';",
    " return '<article class=\"storefront-card card\" data-realm=\"'+esc(rn)+'\" data-sku=\"'+esc(s.sku)+'\">'+'<div class=\"storefront-card-top\"><span class=\"rune-pill\">'+esc(s.rune||'')+' Realm '+esc(realm)+'</span><span class=\"storefront-price\">'+esc(s.price||'')+'</span></div>'+'<h3>'+esc(s.title||s.name||'')+'</h3>'+'<p class=\"storefront-outcome\">'+esc(s.outcomeSummary||s.outcome||'')+'</p>'+'<ul class=\"card-bullets\">'+bullets+'</ul>'+more+'<p class=\"storefront-meta\">'+esc(s.sku)+' - '+esc(s.turnaround||s.timeline||'')+'</p>'+'<button type=\"button\" class=\"storefront-cta card-cta\" data-intake-sku=\"'+esc(s.sku)+'\">Select &amp; Start Intake</button></article>';",
    '}',
  ]
def deck(f):
   s=rd(f); s2,n=re.subn(r'function card\(s\) \{.*?\n\}\n(?=function currentList)',lambda m:chr(10).join(card2)+chr(10),s,flags=re.S); wr(f,s2); print(f,'card',n)
def proof(f):
 s=rd(f); s=s if 'Dec22 proof' in s else s.replace('</head>','<style>/* Dec22 proof */ body{background:linear-gradient(160deg,#0a1128,#13294d)!important;color:#e8ecf5} a{color:#f5d67b} section,article,main>div{border:1px solid rgba(212,175,55,.55);border-radius:16px;background:rgba(16,28,58,.72);padding:1rem;margin:1rem}</style></head>',1); wr(f,s); print(f,'proof')
for r in roots: idx(r+'index.html') if P(r+'index.html').exists() else None
for r in roots: cssf(r+'css/deck.css') if P(r+'css/deck.css').exists() else None
for r in roots: deck(r+'js/deck.js') if P(r+'js/deck.js').exists() else None
for r in roots: proof(r+'proof-of-work.html') if P(r+'proof-of-work.html').exists() else None
s=rd('CHANGELOG.md'); s=s if s.startswith('# Changelog') else '# Changelog'+chr(10)+chr(10)+'All notable changes to TYR Technical Consulting are documented here, newest first.'+chr(10)+chr(10)+s.lstrip(); wr('CHANGELOG.md',s); print('changelog head',s[:120])
print('V2 done')
