import os,re,glob,shutil,sys
R=lambda f:open(f,errors='ignore').read() if os.path.exists(f) else ''
def W(f,s):open(f,'w').write(s);print('write',f,len(s))
def rep(f,old,new,label=''):
 s=R(f)
 if old in s:W(f,s.replace(old,new));print('OK',f,label or old[:50])
 else:print('MISS',f,label or old[:80])
def rx(f,pat,new,label='',flags=re.I):
 s=R(f);n=len(re.findall(pat,s,flags))
 if n:W(f,re.sub(pat,new,s,flags=flags));print('OKRX',f,label,n)
 else:print('MISSRX',f,label,pat[:80])
SERVICE="Service area &amp; hours: TYR Technical Consulting is a service-area business with no public storefront or walk-in address. Most work is 100% remote for clients across the United States. On-site work is by appointment only, when agreed in writing, within the Northwest Alabama service area. Most-active hours are Tuesday-Friday 10 a.m.-6 p.m. and Saturday 10 a.m.-2 p.m. Central Time; these are not on-call or emergency hours. You may submit an inquiry online at any time (24-hour inquiry intake only); that does not mean TYR is monitoring, responding, or available 24 hours a day."
BROWSE='By using this website, submitting an intake form, or engaging TYR services, you agree to the <a href="privacy-policy.html">Privacy Policy</a>, the <a href="terms.html">Terms of Service / Service Agreement Disclosure</a>, and the legal disclaimers on this site. If you do not agree, do not use this website, submit an intake form, or engage TYR services. This use-based acceptance does not replace a signed agreement, invoice terms, or a factual declaration where one is required; if a signed agreement conflicts with these pages, the signed agreement controls for that engagement.'
DISCLAIM="Examples, audits, proofs, samples, scores, and savings or cost figures on this site are illustrative and based on the information available when they were prepared. They are not a guarantee of savings, security, compliance, search ranking, revenue, or any other outcome, and they are not legal, tax, accounting, engineering, or other licensed professional advice. Verify findings and get qualified advice before acting on them."
FOOT='<p class="legal-alignment" style="max-width:900px;margin:1rem auto;font-size:.9rem;line-height:1.6">'+SERVICE+'</p><p class="legal-alignment" style="max-width:900px;margin:1rem auto;font-size:.9rem;line-height:1.6">'+BROWSE+'</p><p class="legal-alignment" style="max-width:900px;margin:1rem auto;font-size:.9rem;line-height:1.6">'+DISCLAIM+'</p>'
if '--mirrors' in sys.argv:
 for d in ['android/app/src/main/assets','app/src/main/assets']:
  if not os.path.isdir(d):print('no mirror',d);continue
  names=set(os.path.basename(x) for x in glob.glob(d+'/*.html'))|{'terms.html','privacy-policy.html','index.html','examples.html'}
  for n in sorted(names):
   if os.path.exists(n):shutil.copyfile(n,os.path.join(d,n));print('mirror',d,n)
  for sub in ['js','css','data']:
   for x in glob.glob(os.path.join(d,sub,'*')):
    src=os.path.join(sub,os.path.basename(x))
    if os.path.isfile(src):shutil.copyfile(src,x);print('mirrorfile',x)
 sys.exit()
# print 24h contexts before changes
for f in sorted(glob.glob('*.html')+glob.glob('js/*.js')+glob.glob('data/*')+['README.md','llms.txt']):
 s=R(f)
 for m in re.finditer(r'24\s?-?h|24-hour|24 hour',s,re.I):print('24CTX',f,re.sub(r'\s+',' ',s[max(0,m.start()-70):m.start()+120]))
# Terms page cloned from privacy for identical head/nav/footer styling
priv=R('privacy-policy.html')
legal=''
m=re.search(r'<p[^>]*>(?:(?!</p>).)*LEGAL DISCLAIMER:.*?</p>',priv,re.S|re.I)
if m:legal=m.group(0);print('legal extracted',len(legal))
else:print('MISS legal disclaimer extraction')
terms_body='''<main class="container" style="max-width:900px;margin:0 auto;padding:2rem 1rem;line-height:1.7">
<h1>Terms of Service / Service Agreement Disclosure</h1>
<p><strong>Effective / last updated: December 21, 2026.</strong> TYR Technical Consulting is operated by Caleb as a sole proprietorship (doing business as TYR Technical Consulting). TYR is a service-area business with no public storefront, walk-in location, or public street address. Do not send mail or visit in person unless TYR gives you an address in writing for a specific engagement.</p>
<h2>1. Agreement by use, intake, or engagement</h2><p>'''+BROWSE+'''</p>
<h2>2. Service area and hours</h2><p>'''+SERVICE+'''</p>
<h2>3. Scope of services</h2><p>TYR provides technical consulting such as websites, email and account-security setup, cost and technology audits, documentation, and related implementation help, only as described in a quote, invoice, statement of work, or signed agreement for your engagement (the &quot;scope&quot;). Work outside the scope, new features, new pages, new integrations, data cleanup, training, travel, and third-party fees are not included unless the scope says they are. TYR may decline work that is unlawful, unsafe, deceptive, outside its competence, or that would require a license TYR does not hold.</p>
<h2>4. Flat-rate and hourly work</h2><p>Some services are flat-rate for a defined deliverable; others are hourly or capped-hourly. The quote or invoice controls which model applies, what is included, and any cap. Flat-rate means the stated price for the stated scope, not unlimited work or unlimited revisions. Hourly time is billed for work actually performed, including meetings, research, implementation, testing, and documentation, in the increments stated in the quote or invoice. Estimates are good-faith estimates, not guarantees, unless TYR states a fixed price for a fixed scope in writing.</p>
<h2>5. Payment</h2><p>Payment terms, deposits, milestones, due dates, late-payment consequences, and refund terms are those in the quote, invoice, or signed agreement. TYR may pause work, withhold final delivery files, or decline new work while an undisputed invoice is overdue, subject to applicable law and any signed agreement. Card payments are processed by Stripe or another processor named on the invoice; TYR does not receive or store your full card number. You are responsible for taxes and third-party charges that the scope assigns to you. If no refund term is stated, amounts paid for work already performed and third-party costs already incurred are not refundable, and any unused prepaid amount for work not yet performed will be handled as stated in the signed agreement or, if none, refunded less work performed and costs incurred.</p>
<h2>6. Deliverables, ownership, and no lock-in</h2><p>When you have paid in full for a deliverable, the final deliverable created specifically for you is yours outright, to use, move, modify, or have another provider maintain, with no TYR lock-in, hostage fee, or required TYR maintenance plan. TYR retains ownership of its pre-existing tools, templates, know-how, and general methods, and third-party software, fonts, images, themes, plugins, and services remain subject to their own licenses and terms. You are responsible for keeping your own backups and for the accounts, domains, hosting, and licenses registered in your name. TYR will provide reasonable handover information for paid deliverables as described in the scope.</p>
<h2>7. Your responsibilities</h2><p>You must provide accurate information, timely feedback, lawful content, and access you are authorized to grant. You are responsible for reviewing deliverables, prices, claims, policies, and factual statements about your business before publication, and for obtaining legal, tax, accounting, engineering, accessibility, privacy, or other licensed advice where your business needs it. Do not send passwords, full card numbers, government IDs, health information, or other highly sensitive data through an intake form unless TYR specifically asks for it through a secure method.</p>
<h2>8. Revisions and changes</h2><p>Revisions included in the scope are corrections or refinements within the original scope. A change in direction, added scope, replacement content after approval, or work caused by inaccurate or late client information may require a change order, added flat fee, or hourly billing, which TYR will identify before doing the added work where practical. Approval of a draft, proof, audit, or deliverable means you accept its factual content and direction for the next step.</p>
<h2>9. Timelines and availability</h2><p>Dates and turnaround statements are targets based on prompt client feedback and third-party availability, not guarantees, unless a signed agreement expressly guarantees a date. Most-active hours are Tuesday-Friday 10 a.m.-6 p.m. and Saturday 10 a.m.-2 p.m. Central Time. TYR is not an on-call, emergency, or 24-hour response service unless a signed agreement expressly says so for a specific engagement. Online intake may be submitted at any time; submission alone does not create an emergency, a response-time promise, or an engagement.</p>
<h2>10. Audits, proofs, examples, and no guaranteed outcome</h2><p>'''+DISCLAIM+''' Audit findings depend on the systems, records, and access made available. Security, email-authentication, website, and cost work can reduce risk or cost, but no provider can guarantee that a site, mailbox, account, or business will never be compromised, lose ranking, incur cost, or face a third-party outage or policy change.</p>
<h2>11. Third parties</h2><p>TYR may recommend or configure third-party services such as hosting, domain, email, analytics, form, payment, or security providers. Those providers have their own terms, privacy policies, pricing, uptime, and support. TYR is not responsible for a third party changing, suspending, or discontinuing its service, except to the extent a signed agreement expressly makes TYR responsible. See the <a href="privacy-policy.html">Privacy Policy</a> for FormSubmit, the assistant mailbox copy, browser localStorage, Google Analytics, Microsoft Clarity, Stripe, retention, and deletion.</p>
<h2>12. Confidentiality and data</h2><p>TYR will use client information only to evaluate, provide, invoice, and support the services, and as described in the Privacy Policy. Working copies of client files are deleted after delivery subject to the retention exceptions in the Privacy Policy for invoices, tax, legal, security, and dispute records and for copies held by email, form, payment, analytics, or backup providers under their own policies.</p>
<h2>13. Liability limits in plain English</h2><p>To the fullest extent allowed by law, TYR is not liable for indirect, incidental, consequential, special, punitive, lost-profit, lost-revenue, lost-data, or business-interruption damages arising from the website or services. TYR total liability for a claim arising from a specific service is limited to the amount you paid TYR for that specific service. Nothing in these terms limits liability that cannot be limited by law, or liability for TYR intentional misconduct. You agree to be responsible for claims, costs, and losses caused by content, instructions, access, or materials you provide that infringe rights, violate law, or breach these terms, except to the extent caused by TYR.</p>
<h2>14. Not legal or licensed professional advice</h2><p>TYR technical consulting is not legal, tax, accounting, financial, medical, or professional-engineering (PE) advice, and no attorney-client, accountant-client, engineer-client, or other licensed professional relationship is created by using this website, submitting intake, or engaging TYR for technical services. Get qualified licensed advice for those matters.</p>
<h2>15. Cancellation and termination</h2><p>Either party may cancel future work as stated in the quote, invoice, or signed agreement. If no term is stated, either party may stop future work by written notice; you pay for work performed and costs incurred through the stop date, and TYR will provide paid-for deliverables in their then-current state where practical.</p>
<h2>16. Changes to these terms</h2><p>TYR may update these terms and the Privacy Policy by posting a new version on this website with a new effective date. The version in effect when you submit intake or engage services, together with any signed agreement, governs that engagement unless the signed agreement says otherwise.</p>
<h2>17. Contact</h2><p>Use the contact or intake method on <a href="index.html">tyrprotocol.pro</a>. TYR is a sole proprietorship and service-area business; no public address is published. Most-active hours are Tuesday-Friday 10 a.m.-6 p.m. and Saturday 10 a.m.-2 p.m. Central Time, not on-call.</p>
'''+legal+'\n</main>'
if priv:
 t=priv
 t=re.sub(r'<title>.*?</title>','<title>Terms of Service / Service Agreement Disclosure | TYR Technical Consulting</title>',t,flags=re.S|re.I)
 t=t.replace('privacy-policy.html','terms.html')
 t=re.sub(r'(<meta[^>]+(?:name|property)=["\'](?:description|og:title|og:description|twitter:title|twitter:description)["\'][^>]+content=["\'])[^"\']*',r'\g<1>Terms of Service and service agreement disclosure for TYR Technical Consulting: scope, flat-rate and hourly work, ownership with no lock-in, payment, revisions, service area, hours, disclaimers, and liability limits in plain English.',t,flags=re.I)
 if re.search(r'<main.*?</main>',t,re.S|re.I):t=re.sub(r'<main.*?</main>',lambda _:terms_body,t,count=1,flags=re.S|re.I)
 elif '</header>' in t and '<footer' in t:t=re.sub(r'(</header>).*?(<footer)',lambda m:m.group(1)+terms_body+m.group(2),t,count=1,flags=re.S|re.I)
 else:print('MISS terms body anchor')
 # restore privacy links that should point to privacy, not terms, in body already correct; footer handled below
 W('terms.html',t)
# Privacy additions
add='''<section class="legal-alignment"><h2>Agreement by use</h2><p>'''+BROWSE+'''</p><h2>Service area, hours, and contact</h2><p>'''+SERVICE+''' TYR Technical Consulting is operated by Caleb as a sole proprietorship and is a service-area business; no public storefront, walk-in location, or public street address is published.</p><h2>What the named services do</h2><p><strong>FormSubmit</strong> delivers intake-form submissions by email; do not put passwords, full card numbers, government IDs, health information, or other highly sensitive data in the form. A copy may be sent to an assistant mailbox (CC) so inquiries are not lost; that mailbox is used only to receive, triage, and respond to inquiries and project messages. <strong>Browser localStorage</strong> stays on your device and may hold your intake draft, consent choice, and site preferences; TYR cannot read or delete localStorage on your device, and you can clear it in your browser or through Cookie Settings where offered. <strong>Google Analytics and Microsoft Clarity</strong> are used for site measurement and usability; anonymous measurement may be on by default, Accept enables fuller measurement as described in the consent banner, Decline keeps measurement in its anonymous or limited mode, and you can change your choice through Cookie Settings or by clearing site data. <strong>Stripe</strong> processes card payments; TYR does not receive or store your full card number, and Stripe keeps payment records under its own policy.</p><h2>Retention and deletion</h2><p>TYR keeps inquiry, project, invoice, and support records only as long as reasonably needed to respond, provide services, prove what was agreed and paid, meet tax, accounting, legal, security, and dispute obligations, and then deletes or de-identifies them where practical. Working copies of client files are deleted after delivery, subject to those retention needs and to copies that may remain for a time in email, FormSubmit, assistant-mailbox, Stripe, analytics, hosting, or backup systems under those providers own retention policies; TYR cannot directly delete a provider copy that only the provider controls, but will tell you which provider holds it and help you direct a request where practical. To request access, correction, or deletion of personal information TYR controls, contact TYR through the website intake or the email address TYR used with you, describe the information, and be ready to verify that the request is yours. TYR may keep the minimum record needed to show that a request was handled, to complete a transaction, or to meet a legal obligation.</p><h2>Examples and audits</h2><p>'''+DISCLAIM+'</p></section>'
s=R('privacy-policy.html')
if 'legal-alignment' not in s:
 if legal and legal in s:s=s.replace(legal,add+legal)
 elif '</main>' in s:s=s.replace('</main>',add+'</main>',1)
 else:s=s.replace('</body>',add+'</body>',1)
 s=re.sub(r'(Last updated|Effective)[^<]{0,40}',r'\g<1>: December 21, 2026',s,count=1,flags=re.I)
 W('privacy-policy.html',s)
# Index and root pages
for f in sorted(glob.glob('*.html')):
 s=R(f)
 if 'terms.html' not in s:
  s2=re.sub(r'(<a[^>]+href=["\']privacy-policy\.html["\'][^>]*>.*?</a>)',r'\g<1> <a href="terms.html">Terms of Service</a>',s,count=1,flags=re.S|re.I)
  if s2==s and '</footer>' in s:s2=s.replace('</footer>','<p><a href="privacy-policy.html">Privacy Policy</a> <a href="terms.html">Terms of Service</a></p></footer>',1)
  s=s2
 if 'legal-alignment' not in s and '</footer>' in s:s=s.replace('</footer>',FOOT+'</footer>',1)
 W(f,s)
# Intake acknowledgement and forms on index
rep('index.html','I understand this form is emailed to TYR via FormSubmit, a copy is saved in my browser, and my files stay mine and are deleted after delivery.','I understand this form is emailed to TYR via FormSubmit (with a possible assistant-mailbox copy), a copy is saved in my browser localStorage, and my files stay mine; working copies are deleted after delivery subject to the Privacy Policy retention exceptions for invoices, tax, legal, security, and provider-held copies. I agree to the <a href="privacy-policy.html" target="_blank" rel="noopener">Privacy Policy</a>, <a href="terms.html" target="_blank" rel="noopener">Terms of Service / Service Agreement Disclosure</a>, and legal disclaimers. If I do not agree, I will not submit this form or engage TYR services.','intake checkbox')
s=R('index.html')
if 'intake-agreement-note' not in s:
 note='<p class="intake-agreement-note" style="font-size:.9rem;line-height:1.6">'+BROWSE+'</p>'
 s=s.replace('</form>',note+'</form>')
 W('index.html',s);print('forms noted',s.count('intake-agreement-note'))
# Ambiguous service-area / 24h language across site text files
for f in sorted(glob.glob('*.html')+glob.glob('js/*.js')+glob.glob('data/*')+['README.md','llms.txt']):
 if f in ('terms.html','privacy-policy.html'):continue
 s=R(f);o=s
 s=re.sub(r'Northwest Alabama\. 100% remote','Northwest Alabama service area for agreed on-site work; 100% remote across the United States',s,flags=re.I)
 s=re.sub(r'24h async','24-hour inquiry intake only (not 24-hour response or on-call)',s,flags=re.I)
 s=re.sub(r'24-hour response(?! or on-call)','response during most-active hours (not 24-hour or on-call)',s,flags=re.I)
 s=re.sub(r'24h response','response during most-active hours (not 24-hour or on-call)',s,flags=re.I)
 s=re.sub(r'24-hour support','support during most-active hours (not 24-hour or on-call)',s,flags=re.I)
 s=re.sub(r'Zero-Custody 0-Day Purge','Client files stay yours; working copies deleted after delivery (see Privacy Policy retention exceptions)',s,flags=re.I)
 if s!=o:W(f,s);print('aligned',f)
# Examples disclaimer near top if not already in footer only
s=R('examples.html')
if 'examples-disclaimer' not in s:
 d='<p class="examples-disclaimer" style="max-width:900px;margin:1rem auto;line-height:1.6"><strong>Disclaimer:</strong> '+DISCLAIM+'</p>'
 s=re.sub(r'(</h1>)',r'\g<1>'+d,s,count=1,flags=re.I) if '</h1>' in s else s.replace('</main>',d+'</main>',1)
 W('examples.html',s)
# Allowlists, sitemap, llms, service worker, sync list
for f in glob.glob('.github/workflows/*.yml')+['sw.js','scripts/sync.js']:
 s=R(f)
 if 'privacy-policy.html' in s and 'terms.html' not in s:
  W(f,s.replace('privacy-policy.html','privacy-policy.html terms.html').replace('privacy-policy.html,','privacy-policy.html, terms.html,').replace("'privacy-policy.html'","'privacy-policy.html','terms.html'"));print('allowlist',f)
 else:print('allowlist check',f,'terms' in s)
s=R('sitemap.xml')
if 'terms.html' not in s:
 entry='<url><loc>https://tyrprotocol.pro/terms.html</loc><lastmod>2026-12-21</lastmod></url>'
 s=s.replace('</urlset>',entry+'</urlset>') if '</urlset>' in s else s+entry
 W('sitemap.xml',s)
s=R('llms.txt')
if 'terms.html' not in s:
 W('llms.txt',s.rstrip()+'\nTerms of Service / Service Agreement Disclosure: https://tyrprotocol.pro/terms.html\nPrivacy Policy: https://tyrprotocol.pro/privacy-policy.html\nService area and hours: 100% remote across the United States; on-site by appointment only when agreed in writing within the Northwest Alabama service area; no public storefront or walk-in address; most-active Tue-Fri 10 a.m.-6 p.m. and Sat 10 a.m.-2 p.m. Central Time, not on-call; online inquiry intake may be submitted at any time and is not 24-hour response.\nBy using the website, submitting intake, or engaging TYR services, you agree to the Privacy Policy, Terms, and legal disclaimers; if you do not agree, do not use, submit, or engage. This does not replace a signed agreement or factual declaration where required.\n')
s=R('README.md')
if 'terms.html' not in s:
 W('README.md',s.rstrip()+'\n\n## Service area, hours, and agreement by use\n\nTYR Technical Consulting is a sole-proprietorship, service-area business with no public storefront or walk-in address. Most work is 100% remote across the United States; on-site work is by appointment only, when agreed in writing, within the Northwest Alabama service area. Most-active hours are Tuesday-Friday 10 a.m.-6 p.m. and Saturday 10 a.m.-2 p.m. Central Time; not on-call or emergency service. Online inquiry intake may be submitted at any time (24-hour inquiry intake only, not 24-hour response). By using the website, submitting intake, or engaging TYR services, you agree to the [Privacy Policy](privacy-policy.html), [Terms of Service / Service Agreement Disclosure](terms.html), and legal disclaimers; if you do not agree, do not use, submit, or engage. This does not replace a signed agreement or factual declaration where required.\n')
print('DONE')
