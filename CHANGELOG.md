## 2026-12-30 - 3D card personal face adds Tyr Production YouTube button (cache 20261230g)

- Added one button to the personal face of assets/3d_card.html: "▶ Tyr Production" linking to https://www.youtube.com/@Tyr-Production, placed after the GitHub button, matching the existing card-btn pattern. Business face untouched; no other card content changed.
- Cache/SW bumped to 20261230g on all pages; both APK mirrors synced identical to root.

## 2026-12-30 - /card audit corrections + card off homepage onto standalone /card (cache 20261230g)

- Audit corrections on the full /card page: FAQ "How long does it take?" rewritten as a full sentence (timeline quoted after inquiry, depends on content/customization) instead of the bare "Quoted After Inquiry"; comma splice fixed in card.html copy ("…the content attached to it. Terms are agreed in plain words before work starts."); MOD-FRM-05 service-code line added to the flat QR card section. FAQ "What does it cost?" already carried the full plain-English answer (no set price, quote before work, creator pricing negotiable and not listed).
- The business card now lives on its own standalone page (/card) only: the homepage's embedded 3D card render (storefront page 0) is retired — the hero "View Digital Business Card" button now links straight to /card, ?page=0 deep links redirect to /card, and in-app navigation to page 0 routes to /card via new small js/card-redirect.js (deck.js itself untouched, so the 37-service deck, featured five, and filters are unchanged).
- Cache/SW bumped to 20261230g on all pages; both APK mirrors synced identical to root.

## 2026-12-30 - Homepage brand logo now links to the business card (cache 20261230g)

- The homepage top-left brand logo + brand text (img#header-brand-logo in .brand-block) was not a link — Clarity recorded dead clicks on it (7.84% of sessions). It is now wrapped in <a class="brand-link" href="/card" aria-label="View digital business card">, per Caleb's decision that the logo should open the business card page. New .brand-link rule in css/deck.css mirrors .brand-block's flex layout, so there is no visual change; the h1 stays inside the brand text.
- Cache/SW bumped to 20261230g on all pages; both APK mirrors synced identical to root.

## 2026-12-30 - Audit fixes A4/A5/A6/B1/B2 (cache 20261230d)

- A4: homepage no-JS fallback list — fixed double-encoded entities (&amp;amp; -> &amp;) in 20 service names so they render "&" with JavaScript off.
- A5: homepage footer service links — "Dmarc Fix" -> "DMARC Fix", "Sop Blueprint" -> "SOP Blueprint".
- A6: Terms section 13 — "TYR's total liability" and "TYR's intentional misconduct" (possessives restored in the liability clause).
- B1: catalog.json githubUrl corrected to https://github.com/KalCola/Tyr-Technical-Consulting- (old kalcola/tyrs-technical-consultation- slug 404'd); homepage Catalog tool "GitHub Raw" preset now uses the same real slug.
- B2: Privacy Policy "Last Updated" bumped to December 30, 2026 (page carries the Dec 29 Cloudflare Web Analytics disclosure).
- Cache/SW bumped to 20261230d on all pages; both APK mirrors synced identical to root.

## 2026-12-30 - /card expanded to a full page + homepage steps spacing fix (cache 20261230c)

- Rewrote card.html as a full landing page in the Dec 29 pattern: plain-English intro (what a digital business card is), the live interactive 3D card embedded at the top as the demo (assets/3d_card.html, fullscreen link kept), full Custom 3D Business Card section (WEB-CARD-03) with the catalog description verbatim — including "Creator pricing is negotiable and is not listed — ask and we'll agree a price before any work starts." — full deliverables and scope, how-it-works steps, questions, Service schema, SKU line by both intake CTAs (pre-tagged to WEB-CARD-03), and a flat QR card section (MOD-FRM-05, $85) linking to the full digital-business-card-qr-code page. Pill-back to /#services-websites kept.
- Fixed the homepage "How it works" steps jamming together at phone width: .engagement-process ol now uses minmax(0,1fr) columns with break-word list items (long words like "scope/pricing" can no longer overflow into the next step), plus row spacing when stacked on small screens. Step wording unchanged.
- Cache/SW bumped to 20261230c on all pages; both APK mirrors synced identical to root.

## 2026-12-30 - 3D business card: creator pricing negotiable, not listed (cache 20261230c)

- Added to the WEB-CARD-03 Custom 3D Business Card description (catalog.json outcomeSummary, card.html, and the 3D section of digital-business-card-qr-code.html): "Creator pricing is negotiable and is not listed — ask and we'll agree a price before any work starts." Existing Inquire / no-set-price / clear-quote language unchanged.
- Cache/SW bumped to 20261230c on all pages; both APK mirrors synced identical to root.

## 2026-12-30 - QR business card page expanded to a full landing page (cache 20261230c)

- Rewrote digital-business-card-qr-code.html in the Dec 29 landing pattern: plain-English H1 "Digital Business Card with QR Code" (catalog name Draupnir), $85 price up front for MOD-FRM-05, catalog deliverables and scope, how-it-works steps, questions, Service schema, main SKU line by the CTA, intake pre-tagged to MOD-FRM-05, pill-back to /#services-websites.
- Added a full Custom 3D Business Card section (WEB-CARD-03, Inquire - no set price, clear quote before work starts) with its own SKU line and intake link pre-tagged to WEB-CARD-03.
- Cache/SW bumped to 20261230c on all pages; both APK mirrors synced identical to root.

## 2026-12-29 - Cloudflare Web Analytics beacon (cache 20261229c)

- Installed Cloudflare Web Analytics beacon (public site token) on all 22 root HTML pages + both APK mirrors via new js/cloudflare-analytics.js. Consent-gated like Clarity: beacon loads only after the Accept choice (tyr_gtag_consent=granted), declining/no choice keeps it off; pages without the banner count only visitors who previously accepted. CSP script-src/connect-src extended for static.cloudflareinsights.com / cloudflareinsights.com where a CSP meta exists. Privacy policy analytics disclosure updated. Cache/SW bumped to 20261229c; mirrors synced identical to root.

## 2026-12-29 - Featured five + hash filter (cache 20261229b)

- Featured five (monthly excluded): SVC-DOM-02, SVC-WEB-01, SVC-SOP-11, SVC-BCK-14, SVC-TAX-13 via new js/featured-filter.js (deck.js untouched, size gate avoided). Fragment hash filter #services-<category>, invalid hash shows all. Synced both APK mirrors.

## 2026-12-29 - Stale hosting/hours cleanup

- Fixed stale GitHub Pages hosting claims to Cloudflare Pages on /card, website-design page, catalog data, and SECURITY.md (root + both APK mirrors); synced llms.txt mirror hours to 7 days, 9:00 a.m.–5:00 p.m. CT. Repo grep: no 8043 remains.

## 2026-12-29 - Cloudflare migration + SEO landing pages (PR #55)

- Migrated hosting/DNS/proxy to Cloudflare Pages + Cloudflare DNS (Free plan); nameservers christina.ns.cloudflare.com / ian.ns.cloudflare.com; Dynadot is registrar only, its DNS records untouched (rollback snapshot retained). Mail records DNS-only, web proxied; Norse subdomains and gemini/bio redirects preserved.
- SEO landing structure live (PR #55 merged): 10 plain-English single-service landing pages + /card digital business card page, homepage static links, sitemap updated, checks green.
- Gap pending: featured-five / fragment hash-filter homepage JS did not land (deck.js push size gate); follow-up PR pending.

## 2026-12-28 - Homepage mobile CTA/pricing leak fix (cache 20261229b)

- Moved existing "Browse Services (From $65)" primary CTA from bottom of welcome section to directly under hero heading so pricing anchor + CTA are in first mobile viewport; no copy/pricing/hours changes, no duplicate controls. Synced both APK asset mirrors; cache/SW bumped to 20261229b.

## 2026-12-28 - Removed inactive secondary phone line (cache 20261228a)

- Removed secondary line (T-Mobile account no longer active) from homepage schema/footer/order modal, privacy policy, 404, catalog data, Play listing, and native app contact surfaces; primary (659) 666-9099 only. Synced both APK asset mirrors; cache/SW bumped to 20261228a. Hours unchanged (7 days, 9 a.m.–5 p.m. CT).

## 2026-12-27 - Full-scope audit remediation (hours, NAICS, mobile realm tags, consent banner, FAQ toggle)

- Synced remaining `Tue–Fri` / `Sat` hours copy across `index.html`, `404.html`, `career-conversion-privacy.html`, `digital-business-card-qr-code.html`, `small-business-cybersecurity-consulting.html`, `static-website-development.html`, `tyr-investment-privacy.html`, `llms.txt`, and `README.md` to canonical `"7 days a week, 9:00 a.m.–5:00 p.m. CT as needed"` (24/7 online intake, 24–72-hour target turnaround).
- Removed unlisted `541611` and retired `811212` references across Kotlin source files and `README.md`, aligning to active SAM.gov codes (`541511`, `541512`, `541519`).
- Reworded the homepage Sample pill to `"Samples / Proof of Work"` (service card names untouched), fixed mobile realm-tag wrapping in `css/deck.css`, shrunk the cookie consent banner copy to one plain-English line while preserving all ConsentV2/Clarity hooks, and tucked the lower FAQ and catalog count note under a dark `#060609`/`#dc2626` expandable `<details>` toggle.

## 2026-12-26 - compileSdk 37 and SDK Build Tools 37.0.0 alignment for PR #52

- **PR #52 follow-up (`fix/compile-sdk-37-pr52`):** Bumped `compileSdk` to `37` in `android/app/build.gradle` (keeping `targetSdk 36` and `minSdk 29`) and `app/build.gradle.kts`, and updated `.github/workflows/build-android-apk.yml` to install `platforms;android-37` and `build-tools;37.0.0` (keeping Java 21 and `gradle-version: '9.9.4'`) to align with PR #52's AndroidX bumps (`androidx.core 1.20.0`, `androidx.core-ktx 1.20.0`, `androidx.activity 1.13.1`, `androidx.webkit 1.18.0`).
  
## 2026-12-26 - Renovate dependency rules, AGP 9.5.3 / Gradle 9.6.0, and security/cleanup updates

- **Renovate dependency rules (`fix/renovate-deps-rules`):** Split `abiFilters` into separate `abiFilters.add("arm64-v8a")`, `abiFilters.add("armeabi-v7a")`, and `abiFilters.add("x86_64")` calls in `app/build.gradle.kts` to fix the root cause of the Maven Central 429 false-positive ABI lookup error (`arm64-v8a:armeabi-v7a`) on Dependency Dashboard #31 while keeping `prConcurrentLimit: 3`, `prHourlyLimit: 2`, grouped minor/patch updates, and major updates disabled.
- **PR #49**: Upgraded Android Gradle Plugin to `9.5.3`, migrated to `plugins` DSL and `layout.buildDirectory`, bumped `compileSdk`/`targetSdk` to `36` with `tools:targetApi="36"`, updated SDK Build Tools to `36.0.0`, SHA-pinned `gradle/actions/setup-gradle` v6.5.0 locked to Gradle `9.6.0`, and removed deprecation opt-outs.
- **PR #48**: Rewrote `SECURITY.md`, synced business hours, added `https://*.clarity.ms` CSP wildcard, configured `renovate.json` limits, SHA-pinned `pages-verify.yml`, added a 50-record cap in `js/deck.js`, cleaned up phrasing/NAICS entries in `js/growth-kit.js`, and fixed typos.

## 2026-12-25 - Microsoft Clarity CSP subdomain fix (`zvty86o3l2`)

- Added `https://c.clarity.ms` to `img-src` and added `https://u.clarity.ms` and `https://report.clarity.ms` to `connect-src` in `index.html` (explicit subdomains, no wildcard) so Clarity sync pixels, session upload beacons, and error reports are not blocked by CSP.

## 2026-12-23 - Unified card, proof, footer pills (20261223a)

- One storefront card component for featured/problem/catalog; original realm theme, no clipping.
- Proof box only on samples; homepage proof/evidence removed; drawer Proof kept; footer links are pills only.
- Cache/SW unified to 20261223a; CI overflow/duplicate + mobile screenshots 360/390/412 fresh and refresh.

# Changelog

All notable changes to TYR Technical Consulting are documented here, newest first.

## 2026-12-22 - v4.25 (PRs #16-#23, corrected)

Correction note: an earlier draft of this section omitted PRs #16-#23, left the storefront-spec notes at the bottom out of date order, and described regressions below as theme polish. That was wrong. This section replaces it, newest first.

### What merged
- #16 feat: frozen TYR storefront spec - featured six, problem filter, catalog rendering.
- #17 fix: duplicate dollar sign on catalog cards.
- #18 Storefront Integrity & Messaging Corrections - wording integrity checks.
- #19 fix: turnaround target, modal wording, footer duplicate.
- #20 fix(intake): delete undefined updateStatus, add _replyto + prevention CI - kept.
- #21 Fix Dec 22 mobile cache, proof card, legal duplicates, header Proof, card theme - partial; see regressions.
- #22 Fix menu Proof link placement on mobile (follow-up to #21) - drawer Proof kept; no desktop header Proof, matching the Dec 21 baseline.
- #23 Bump homepage asset version so menu Proof placement loads fresh.

### Regressions introduced Dec 22, corrected in v4.25
- Storefront cards lost the original realm theme: flat navy/red, no realm number, deliverables hidden behind a toggle, generic CTA. Restored per-realm border/gradient/price pill/CTA, realm pill, visible bullet deliverables, and Select & Start Intake.
- Footer Privacy Policy pill was lost and duplicate legal hyperlink rows remained. Privacy and OPSEC pills restored; duplicate hyperlink rows removed.
- Sticky mobile Request a Quote covered cards, proof, footer, and modal content. Removed; the bottom tier bar remains.
- Hero copy garbling (repeated Domain protection; across the United States the US) corrected.
- Proof box returned to the original gold/navy theme. Sample/fictional labels remain only on the fictional examples page, where they are accurate.
## 2026-12-21
- NAICS aligned to SAM.gov record: 541511 (primary), 541512, 541519, 811210; PSC DA01, DJ01, DF01, DE10, DG10. Removed 541611 from site display (not registered; listed only as proposed in README assessment). Capability statement 811212 flagged as not registered, not added. SAM.gov not edited; add/remove recommendations in README await Caleb approval and renewal-lock check.

- Microsoft Clarity is consent-gated: it loads only after Accept in the consent banner; Decline keeps Clarity off. Google Analytics anonymous measurement and consent choices are described in the Privacy Policy.
- Added the legal disclaimer / legal reference notice and kept its full text on the Privacy Policy, Terms, and proof-of-work pages rather than as a long homepage footer wall; homepage and secondary-page footers now carry short links and a brief notice.
- Fixed intake-form timeout handling so a slow submission does not leave the form stuck or silently lose the inquiry.
- Alignment cleanup: service-area and hours are stated consistently (100% remote across the United States; on-site by appointment only, when agreed in writing, within the Northwest Alabama service area; no public storefront or walk-in address; most-active Tuesday-Friday 10 a.m.-6 p.m. and Saturday 10 a.m.-2 p.m. Central Time, not on-call; 24-hour online inquiry intake only, not 24-hour response). Catalog 24-hour SLA/turnaround claims were softened to most-active-hours targets.
- Privacy Policy clarified FormSubmit delivery, assistant-mailbox copy, browser localStorage, Google Analytics / consent-gated Microsoft Clarity, Stripe, retention, and deletion requests.
- Added Terms of Service / Service Agreement Disclosure (scope, flat-rate and hourly work, deliverables and outright client ownership with no lock-in, payment, revisions, liability limits in plain English, and not legal/PE advice). By using the website, submitting intake, or engaging TYR services, visitors agree to the Privacy Policy, Terms, and legal disclaimers; if they do not agree, they should not use, submit, or engage. This does not replace a signed agreement or factual declaration where required. Intake acknowledgement references the Privacy Policy, Terms, and disclaimers.
- Added anonymized proof-of-work page: "When the internet drops every time it rains" (shared POTS+VDSL2 pair; 52 V dry, 46 V wet, 238 ohm loop resistance; generalized FEC/CRC/UAS telemetry; methods, evidence limits, regulatory framework, honest unresolved status), linked from the homepage and sample deliverables, with sitemap, llms.txt, deploy/verify allowlists, and APK mirrors synced.


Newest first, short bullets — the TL;DR of what changed in this repo.

## 2026-12-05

- Intake dispatch & fallbacks (`js/deck.js`): wired `handleIntakeFormSubmit` and `handleModalIntakeSubmit` to open `mailto:tyr@tyrprotocol.pro` (with `clover97@muse.ai` CC'd) on submit, and added one-tap Email `tyr@tyrprotocol.pro`, Fallback `clover97@muse.ai`, and SMS `(659) 666-9099` dispatch buttons to each Work Order card in the Active Work Orders Ledger (`6fda554`)
- Analytics & Consent Mode v2 (`index.html`, `js/analytics.js`): added `trackIntakeEvent()` (`generate_lead` and `intake_dispatch_click` with UTM metadata, zero PII) and `sms:` click tracking (`contact_method: "sms"`); kept anonymous cookieless GA4 pings active by default while gating Google Signals, demographics, and ad personalization (`allow_google_signals`, `allow_ad_personalization_signals`, `restricted_data_processing`) behind cookie consent acceptance (`b740002`, `276d487`, `1856a33`)

## 2026-12-02

- Intake leaks patched: form now lists all 37 SKUs (was 15); standard timeline corrected to 24–72 hours (was 7–14 days) with rush relabeled Priority Queue; business-card rate range corrected to $65–$545 (was $65–$495) — live files and app mirrors

- Catalog: added Custom 3D Business Card (WEB-CARD-03, inquire-only) — 37 services total
- Checkout: replaced two dead Stripe payment links ($185 starter page, $115 link hub); all 44 site checkout links verified live
- Repo cleanup: deleted 5 stale branches (only main remains); removed the fossil android/ tree; archived the src/ React prototype under tag archive/react-prototype-v3.1 and removed it from main
- Assets: logo shrunk from 870 KB JPG to 91 KB WebP; removed unused legacy styles.css and main.js
- App mirrors re-synced: stripe-checkout.js, deck.js and catalog.json byte-identical to the live site; 3d_card.html reconciled (two app media adaptations kept)
- Data: data/skus/ completed and regenerated from catalog.json — 37 of 37 SKUs
- CI: pages-verify now guards the Pages deploy file list against drift
- Docs: added docs/repo-layout.md (repo map) and this changelog; README SKU count corrected to 37
- Restored the android/ WebView app (removed in error during cleanup) — tree verified byte-identical to its pre-deletion state; APK build green again
- CI: Build Android APK workflow now skips docs-only changes

## Earlier

- 2026-11-28: Pages components and catalog sync merged (PR #11)
- 2026-11-15/16: React prototype in src/ last worked on (v3.1.0 era) — now archived, see above

