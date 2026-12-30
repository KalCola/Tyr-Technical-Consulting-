# TYR Technical Consulting — Zero-Lock-In Storefront (tyrprotocol.pro)

[![Android Build & Test](https://github.com/KalCola/Tyr-Technical-Consulting-/actions/workflows/build-android-apk.yml/badge.svg)](https://github.com/KalCola/Tyr-Technical-Consulting-/actions)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Zero-Custody • 0-Day Purge](https://img.shields.io/badge/Zero--Custody-0--Day_Purge-emerald.svg)](SECURITY.md)

**TYR Technical Consulting** (`CALEB TR HOLCOMB d/b/a TYR`, Northwest Alabama & 100% Remote US) delivers flat-rate simple jobs (hourly by complexity for larger work): static websites, domain/email protection, billing/expense audits, and ongoing retainers starting at **$65** with **24–72h** delivery and **$0/mo** platform lock-in.

A React prototype of a future client-ops portal is archived under the tag `archive/react-prototype-v3.1` — see docs/archive-react-prototype.md.

---

## Live Links & Contact

- **Live Storefront**: [https://tyrprotocol.pro](https://tyrprotocol.pro)
- **Email**: [tyr@tyrprotocol.pro](mailto:tyr@tyrprotocol.pro)
- **Text / SMS**: `(659) 666-9099` *(24-hour inquiry intake only (not 24-hour response or on-call); voice by appointment; primary line only — secondary line retired Dec 28, 2026)*
- **NAICS Codes**: `541511` (Primary), `541512`, `541519`, `811210`

---

## Key Storefront Features (v4.26)

Cache/SW 20261230g. Dec 30, 2026: QR business card page expanded to a full landing page (MOD-FRM-05, $85, plus a Custom 3D Business Card section, WEB-CARD-03). Dec 29, 2026: Cloudflare Pages + DNS/proxy hosting; 10 SEO landing pages + [/card](https://tyrprotocol.pro/card) live (PR #55). Landing pages: [domain/email setup](https://tyrprotocol.pro/domain-email-setup), [website design NW Alabama](https://tyrprotocol.pro/website-design-northwest-alabama), [DMARC fix](https://tyrprotocol.pro/dmarc-fix) and 7 more linked from homepage.

1. **Welcome & About Us Landing (`#welcome-landing`)**:
   - Plain-English storefront introduction detailing flat-rate simple-job deliverables (hourly by complexity for larger work), zero-lock-in ownership, and service coverage.
2. **Dual-Filter Catalog**:
   - Top tier bar (`Personal`, `Business`, `Monthly Ongoing`) paired with a static category bottom bar (`All`, `Web & Intake`, `Network & Security`, `Admin & Finance`), displaying **37 SKUs** sorted **$65–$545** low-to-high.
3. **Streamlined Intake & Checkout**:
   - Direct **Quote & Schedule** intake or **Pay Now** via Stripe Hosted Checkout.
4. **Consolidated OPSEC & Legal Vault**:
   - Client files stay yours; working copies deleted after delivery (see Privacy Policy retention exceptions) policy, cryptographic baselines, Entity/Tax disclosures, and internal catalog/diagnostic controls.
5. **Interactive 3D Digital Business Card (`?page=0`, `assets/3d_card.html`)**:
   - Touch/mouse drag-to-rotate 3D business card with dynamic vector sheen and direct contact actions.

---

## Security & Operational Baseline

| Control Area | Implementation | Reference |
| :--- | :--- | :--- |
| **Data Custody** | Zero-Custody • 0-Day Purge after engagement | `SECURITY.md` |
| **Payments** | Stripe Hosted Checkout (no cardholder data stored locally) | `tyrprotocol.pro` |
| **Static Hosting** | Cloudflare Pages + Cloudflare DNS/proxy, custom domains apex + www, HTTPS | Cloudflare dashboard |
| **Entity & Tax** | CALEB TR HOLCOMB d/b/a TYR (NAICS `541512`, `541511`) | `OPSEC & Legal Vault` |

---

## Prevention Checks (CI)

Pages Verify runs `node scripts/prevention.mjs` and `node scripts/smoke.mjs` on every push/PR:

- Static check: every bare function called in `js/*.js` (root + both APK mirrors) and inline scripts in `index.html` must be defined in a loaded script/page or guarded with `typeof`; failures report `file:line`. Only explicit browser/JS globals are allowlisted.
- Syntax: `node --check` on every JS file, root + mirrors.
- Cache consistency: every js/css `?v=` must equal the current release in `sw.js` (`CACHE_NAME -v<release>`); mixed/stale versions fail CI. Bump all of them together.
- Intake stub: submit success/failure/throwing-analytics with a stubbed fetch (no real email) — fetch once, `_replyto` present, `generate_lead` on success, order preserved locally on failure, button re-enabled.
- Headless smoke: homepage featured six with no `undefined`, problem filter subset, See all 37, intake success/failure with FormSubmit intercepted locally.

**Fail-safe rule:** analytics, status, and localStorage helpers must be wrapped (try/catch or typeof guard) so a helper failure can never block the intake/checkout fetch. Never add a function that only exists to be called — if a call points at nothing, delete the call.

## Building from Source

```bash
# Clone the repository
git clone https://github.com/KalCola/Tyr-Technical-Consulting-.git
cd Tyr-Technical-Consulting-

# Run debug build & unit tests
./gradlew testDebugUnitTest assembleDebug

# Build signed release AAB (requires keystore configuration)
./gradlew bundleRelease
```

## Repository Structure

| Path | Purpose |
| :--- | :--- |
| `index.html` | Main storefront entry point (`tyrprotocol.pro`) |
| `assets/3d_card.html` | Interactive 3D digital business card (`?page=0`) |
| `css/`, `js/`, `components/`, `data/` | Storefront styles, catalog logic, UI components, and SKU data |
| `app/`, `android/`, `gradle/` | Android application source and Gradle build configuration |
| `.github/workflows/` | CI/CD build, test, and deployment workflows |
| `404.html`, `_redirects`, `_headers` | Cloudflare Pages static routing, redirects and headers |

## Legal & Entity

- **Entity**: CALEB TR HOLCOMB d/b/a TYR Technical Consulting
- **Service Area**: Northwest Alabama & 100% Remote US
- **License**: [Apache License 2.0](LICENSE)
- **Security & Compliance**: [SECURITY.md](SECURITY.md) | [PRIVACY_POLICY.md](PRIVACY_POLICY.md)

---

## Repository overview

- **What this repo is:** the source for [tyrprotocol.pro](https://tyrprotocol.pro) (TYR Technical Consulting) plus its Android companion app.
- **What ships:** the live website is the root-level plain HTML/CSS/JS, deployed to Cloudflare Pages from this repo (main branch, no build command, root output); nameservers christina/ian.ns.cloudflare.com, Dynadot registrar only. The shipping Android app is the WebView wrapper in `android/`, built by the APK workflow (`.github/workflows/build-android-apk.yml`), which bundles the website into the APK; `app/` is a next-generation native project in development.
- **Source of truth:** `data/catalog.json` is the canonical catalog. The app embeds mirrors of site files under `app/src/main/assets/` — those copies must be re-copied/reconciled whenever the root files change. `data/skus/*.json` are per-SKU files generated from `data/catalog.json`.
- **Pointers:** `docs/repo-layout.md` has the full repo map and mirror rules; `CHANGELOG.md` has the recent-changes TL;DR.

## Service area, hours, and agreement by use

TYR Technical Consulting is a sole-proprietorship, service-area business with no public storefront or walk-in address. Most work is 100% remote across the United States; on-site work is by appointment only, when agreed in writing, within the Northwest Alabama service area. Active hours are 7 days a week, 9:00 a.m.–5:00 p.m. CT as needed; not on-call or emergency service. Online inquiry intake may be submitted at any time (24-hour inquiry intake only, not 24-hour response). By using the website, submitting intake, or engaging TYR services, you agree to the [Privacy Policy](privacy-policy.html), [Terms of Service / Service Agreement Disclosure](terms.html), and legal disclaimers; if you do not agree, do not use, submit, or engage. This does not replace a signed agreement or factual declaration where required.

## Tonight: consent, legal, intake, alignment, and proof of work (2026-12-21)

- Microsoft Clarity is consent-gated (loads only after Accept; Decline keeps it off). See [Privacy Policy](privacy-policy.html) for Google Analytics, FormSubmit, assistant-mailbox copy, localStorage, Stripe, retention, and deletion.
- Legal disclaimer / legal reference notice lives in full on the [Privacy Policy](privacy-policy.html), [Terms of Service](terms.html), and [proof-of-work](proof-of-work.html) pages. Homepage and secondary-page footers keep short links and a brief notice instead of a long legal wall.
- Intake-form timeout handling was fixed so slow submissions do not leave the form stuck.
- Service area and hours: 100% remote across the United States; on-site by appointment only, when agreed in writing, within the Northwest Alabama service area; sole proprietorship / service-area business with no public storefront or walk-in address; active hours: 7 days a week, 9:00 a.m.–5:00 p.m. CT as needed, not on-call; 24/7 online intake only (24–72-hour target turnaround, not 24-hour response).
- By using the website, submitting intake, or engaging TYR services, visitors agree to the Privacy Policy, Terms of Service / Service Agreement Disclosure, and legal disclaimers; if they do not agree, they should not use, submit, or engage. This does not replace a signed agreement or factual declaration where required.
- Anonymized [proof of work](proof-of-work.html): shared POTS+VDSL2 pair failing in wet weather, diagnosed at the NID (52 V dry, 46 V wet, 238 ohm), with methods, evidence limits, regulatory framework, and honest unresolved status. Linked from the homepage and [sample deliverables](examples.html).
- See [CHANGELOG.md](CHANGELOG.md).

## NAICS alignment vs SAM.gov (2026-12-21)

Site display shows only SAM.gov-registered codes. Proposed codes below are **not registered** and must not be presented as registered. SAM.gov was not edited; any add/remove needs Caleb approval and a renewal-lock check first.

Registered (keep all): 541511 Custom Computer Programming Services (primary - custom programming, websites, apps); 541512 Computer Systems Design Services (systems design, security, networks); 541519 Other Computer Related Services (other computer support/installation/recovery); 811210 Electronic and Precision Equipment Repair and Maintenance (electronics/precision diagnostics and repair). PSC: DA01, DJ01, DF01, DE10, DG10.

Removed from site display: 541511 Administrative Management and General Management Consulting Services - shown on site but not in SAM record.

NAICS aligned to active SAM.gov codes: 541511 (Custom Computer Programming Services, primary), 541512 (Computer Systems Design Services), and 541519 (Other Computer Related Services). Unlisted/retired codes have been removed from storefront and app copy.

Proposed assessment (2022 NAICS titles): Add 541690 Other Scientific and Technical Consulting Services (diagnostics/technical consulting beyond computer-specific work, e.g. telecom plant audit) - priority. Add 541511 Administrative Management and General Management Consulting Services only if pursuing billing/admin/general management consulting for government - already marketed, so either register it or keep it off the site. Consider 541430 Graphic Design Services (web/graphic design in static-site/branding work). Consider 611420 Computer Training only if training is an actual offer. Lower priority 541618 Other Management Consulting Services (overlaps 541511). Skip for now 541513 Computer Facilities Management Services (managed facilities/outsourced IT operations; conflicts with no-lock-in positioning unless managed services are offered) and 541990 All Other Professional, Scientific, and Technical Services (catch-all, vague). Remove: none of the registered four. Apps assessment: Career Conversion and TYR Investment Android apps, subscriptions, and teaching. Add 513210 Software Publishers (2022 title; own apps/subscriptions are software products, not only custom work for a client) - priority alongside 541690. Keep 541511 Custom Computer Programming Services as primary (app and custom development), keep 541512 Computer Systems Design Services and 541519 Other Computer Related Services. Consider 518210 Computing Infrastructure Providers, Data Processing, Web Hosting, and Related Services (2022 title) only if TYR provides hosting/data processing/cloud infrastructure to others; merely using cloud services or app backends is not enough. Consider 611420 Computer Training for teaching in apps/courses if training is an actual offer. TYR Investment is education only - no financial advice and no account linking - so no finance NAICS is proposed on that basis. Recommendation only; SAM.gov not edited.

## Storefront catalog
Home shows Proof/Samples evidence, featured six by default,
problem filters, and See all 37. Catalog renders from data/catalog.json;
sync site edits to both APK asset mirrors before release.


## Catalog counts

37 services vs 23 storefront views: `data/catalog.json` is the source of truth for the 37 individual service SKUs, pricing and categories. The 23 storefront views are grouped pages/drawer views that organize those SKUs; views are not additional services. This README is explanatory only.

Registered NAICS: 541511, 541512, 541519, 811210.
