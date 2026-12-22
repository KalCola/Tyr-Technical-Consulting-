import os,re,json,glob
changed=[]
def edit(p,fn):
  if not os.path.exists(p): return
  s=open(p,errors='ignore').read(); t=fn(s)
  if t!=s: open(p,'w').write(t); changed.append(p)
def generic(s):
  s=s.replace('across the United States across','across the United States')
  s=s.replace('across the United States, across','across the United States')
  s=re.sub(r'Email that lands in inboxes','Email authentication, domain protection and deliverability improvements',s)
  s=re.sub(r'email that lands in inboxes','email authentication, domain protection and deliverability improvements',s)
  s=s.replace('lands in inboxes','improves deliverability (no guaranteed inbox placement)')
  s=re.sub(r'Direct engagement via encrypted channel\. No long-term lock-in\. Zero raw intake data stored[^<]*','Direct engagement by email or text. Email and SMS are not encrypted channels \u2014 please do not send sensitive information by ordinary email or SMS. No centralized client database. Intake is processed through email, with a local browser copy retained on your device. No long-term lock-in.',s)
  s=s.replace('Zero raw intake data stored','No centralized client database. Intake is processed through email, with a local browser copy retained on your device')
  s=s.replace('via encrypted channel','by email or text (email and SMS are not encrypted channels; do not send sensitive information by ordinary email or SMS)')
  s=s.replace('encrypted channel','email or text (not an encrypted channel)')
  s=re.sub(r'PCI-DSS v4\.0 SAQ-A Compliant','Stripe hosted checkout infrastructure; TYR completes the merchant SAQ-A validation questionnaire (not a PCI certification badge)',s)
  s=re.sub(r'PCI-DSS SAQ-A compliant','Stripe hosted checkout; TYR merchant SAQ-A validation questionnaire (not a certification)',s)
  s=s.replace('PCI-DSS SAQ-A','Stripe hosted checkout; TYR SAQ-A questionnaire (not a certification)')
  s=s.replace('PCI SAQ-A compliant','Stripe hosted checkout; TYR SAQ-A questionnaire (not a certification)')
  for sep in [' \u00b7 ',' \u2022 ',', ',' / ',' | ',' - ']:
    s=s.replace('541512'+sep+'541512','541512')
    s=s.replace(sep+'541611','')
    s=s.replace('541611'+sep,'')
  s=s.replace('541611','541511')
  s=re.sub(r'within 24 hours','within a 24\u201372 hour target window (not guaranteed)',s)
  s=s.replace('24h turnaround','24\u201372h target turnaround (not guaranteed)')
  s=s.replace('24-hour target most-active','24\u201372h target (not guaranteed), most active')
  s=re.sub(r'<p class="legal-links"[^>]*>.*?</p>','',s,flags=re.S)
  s=re.sub(r'<p[^>]*>\s*Full legal.*?</p>','',s,flags=re.S)
  return s
files=[]
for pat in ['*.html','js/*.js','css/*.css','components/*.html','data/*.json','data/skus/*.json','assets/*.html','README.md']:
  files+=glob.glob(pat)
for p in sorted(set(files)):
  if p=='CHANGELOG.md': continue
  edit(p,generic)
# catalog: source of truth corrections
def catalog(s):
  c=json.loads(s)
  c['naicsDescriptions']={'541511':'Custom Computer Programming Services','541512':'Computer Systems Design Services','541519':'Other Computer Related Services','811210':'Electronic and Precision Equipment Repair and Maintenance'}
  if 'entity' in c:
    e=c['entity']
    if isinstance(e,dict):
      for k in list(e):
        if 'naics' in k.lower(): e[k]=['541511','541512','541519','811210'] if isinstance(e[k],list) else '541511, 541512, 541519, 811210'
  def walk(x):
    if isinstance(x,dict):
      for k,v in x.items():
        if k=='turnaround' and isinstance(v,str):
          m=re.search(r'(24|48)\s*[-\u2013]\s*(48|72)',v)
          if m: x[k]=m.group(1)+'\u2013'+m.group(2)+'h target (not guaranteed)'
          elif re.search(r'24\s*(-hour|h| hour)',v): x[k]='24h target (not guaranteed)'
          elif 'hour' in v.lower() or re.search(r'\dh',v): x[k]=v.strip()+' target (not guaranteed)' if 'target' not in v else v
        else: walk(v)
    elif isinstance(x,list):
      for v in x: walk(v)
  walk(c)
  return json.dumps(c,indent=2,ensure_ascii=False)+'\n'
edit('data/catalog.json',catalog)
# deck: esc ASI bug + turnaround label + intake_start + sticky bind + proof hierarchy
def deck(s):
  s=re.sub(r"function esc\(s\) \{ return String\(s == null \? '' : s\)\.replace\(/\[&<>\"'\]/g, function \(c\) \{ return\s*\n\s*\(\{'&':'&amp;','<':'&lt;','>':'&gt;'\}\[c\] \|\| c\); \}\); \}", "function esc(s) { return String(s == null ? '' : s).replace(/[&<>\"']/g, function (c) { return ({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c] || c); }); }", s)
  s=s.replace('541512 \u2022 541511','541511 \u2022 541512')
  if 'function turnaroundLabel' not in s:
    s=s.replace('function esc(s)', "function turnaroundLabel(s) { var v=String(s||''); var m=v.match(/(24|48)\\s*[-\\u2013]\\s*(48|72)/); if (m) return m[1]+'\\u2013'+m[2]+'h target'; if (/24\\s*(-hour|h| hour)/.test(v)) return '24h target'; return v.replace(/\\s*\\(not guaranteed\\)/,''); }\n  function esc(s)",1)
  s=s.replace("esc(s.turnaround || 'Scoped')","esc(turnaroundLabel(s.turnaround || 'Scoped'))")
  s=s.replace('class=\"storefront-card-cta\"','class=\"storefront-card-cta\" aria-label=\"Start with this service\"')
  if 'intake_start' not in s:
    s=s.replace("function openIntake(service) {", "function openIntake(service) { try { if (window.trackTyrEvent) window.trackTyrEvent('intake_start', {service: service || ''}); } catch (e) {}",1)
  if 'sticky-quote-btn' not in s:
    s=s.replace("var navIntakeBtn = document.getElementById('nav-intake-btn');", "var navIntakeBtn = document.getElementById('nav-intake-btn'); var stickyQuoteBtn = document.getElementById('sticky-quote-btn'); if (stickyQuoteBtn) stickyQuoteBtn.addEventListener('click', function () { openIntake(''); });",1)
  return s
edit('js/deck.js',deck)
# index inserts
def index(s):
  if 'sticky-quote-btn' not in s:
    s=s.replace('<nav class="bottom-service-nav"','<button type="button" id="sticky-quote-btn" class="sticky-quote-cta" aria-label="Request a quote">Request a Quote</button>\n  <nav class="bottom-service-nav"',1)
  if '37 services are individual' not in s:
    s=s.replace('id="catalog-status"','id="catalog-status"',1)
    s=re.sub(r'(<p class="catalog-drawer-note">[^<]*</p>)',r'\1<p class="catalog-count-note">37 services are the individual SKUs in the catalog; 23 storefront views are the grouped pages and drawer views that organize them. Views are not additional services.</p>',s,count=1)
    if '37 services are individual' not in s:
      s=s.replace('</section>','<p class="catalog-count-note">37 services are the individual SKUs in the catalog; 23 storefront views are the grouped pages and drawer views that organize them. Views are not additional services.</p></section>',1)
  if 'local browser copy is saved on this device when you submit' not in s:
    s=s.replace('<form id="intake-form"','<p class="intake-privacy-note">No centralized client database. Intake is processed through email (FormSubmit, with a copy to the TYR mailbox), and a local browser copy is saved on this device when you submit. Email and SMS are not encrypted channels \u2014 please do not send sensitive information by ordinary email or SMS.</p><form id="intake-form"',1)
  return s
edit('index.html',index)
# privacy headline + localStorage evidence
def privacy(s):
  if 'No centralized client database' not in s:
    s=re.sub(r'(<h1[^>]*>.*?</h1>)',r'\1<p class="privacy-headline"><strong>No centralized client database. Intake is processed through email, with a local browser copy retained on your device.</strong> When you submit intake, the form is sent through FormSubmit email processing with a copy to the TYR mailbox, and this browser saves a local copy (localStorage key <code>tyr_work_orders</code>, up to the 50 most recent submissions) on your device only. That local copy is not transmitted before you submit, has no automatic expiry in the site code, and can be deleted by clearing this site\'s browser data. Email and SMS are not encrypted channels; please do not send sensitive information by ordinary email or SMS.</p>',s,count=1,flags=re.S)
  return s
for p in ['privacy-policy.html','privacy.html']: edit(p,privacy)
# proof clean-loop deferred
def proof(s):
  if 'Clean-loop baseline' not in s:
    s=s.replace('</main>','<section class="clean-loop-note"><h2>Clean-loop baseline</h2><p>Deferred (DOC-002): no numeric clean-loop baseline is published until a source-supported modeled value with stated gauge, length and temperature assumptions is documented. No number is claimed here.</p></section></main>',1)
  return s
for p in ['proof-of-work.html','proof.html']: edit(p,proof)
# examples preview affordance + fictional labels
def examples(s):
  if 'sample-preview-thumb' not in s:
    s=re.sub(r'(<article class="sample-card">)',r'\1<div class="sample-preview-thumb" aria-hidden="true"><span>FICTIONAL SAMPLE</span><span class="sample-preview-watermark">Preview \u2014 fictional data</span></div>',s)
  return s
edit('examples.html',examples)
print('changed',changed)
