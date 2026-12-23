## Unreleased

- Fixed dead intake: deleted three undefined `updateStatus()` calls in `js/intake-notify.js` (no consumer; status list element is absent) that threw before the FormSubmit fetch; added `_replyto` from the customer email; fail-safe analytics/modal/nav helpers; button re-enabled on validation. Synced both APK mirrors; all asset versions + service worker bumped to 20261222c.
- Prevention CI (`scripts/prevention.mjs`, `scripts/smoke.mjs` in Pages Verify): undefined bare-function static check with file:line, `node --check` all JS root+mirrors, cache-version consistency, intake stub and headless homepage/intake smoke with stubbed FormSubmit. — Storefront Integrity & Messaging Corrections

- Fixed `&` in card titles rendering as `undefined` (esc ASI bug) in featured/catalog/modal/intake preselect.
- Removed duplicate 541512 and unlisted NAICS claims; registered NAICS are 541511, 541512, 541519, 811210.
- Corrected privacy, encrypted-channel, deliverability, turnaround-target and PCI SAQ-A messaging.
- Explained 37 services vs 23 storefront views; proof clean-loop baseline remains deferred (DOC-002), no invented number.
- Removed duplicate footer legal hyperlink rows; kept pill buttons and in-paragraph legal links.
- Theme polish (navy/cyan/gold/red), sticky mobile Request a Quote, sample fictional preview labels, intake_start event, a11y focus/tap targets, lazy images.
- Added storefront-integrity CI assertions to Pages Verify; synced both APK asset mirrors.

# Changelog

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

## Storefront spec (2026-12-22)
- Proof/Samples evidence cards, SAM.gov trust strip, engagement process.
- Featured six default, problem buttons, See all 37, triage intake.
- Card details trim, GA4 events, duplicate-copy bug fixes.
- Synced both APK asset mirrors.
