# TYR Technical Consulting — Zero-Lock-In Storefront (tyrprotocol.pro)

[![Android Build & Test](https://github.com/KalCola/Tyr-Technical-Consulting-/actions/workflows/build-android-apk.yml/badge.svg)](https://github.com/KalCola/Tyr-Technical-Consulting-/actions)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Zero-Custody • 0-Day Purge](https://img.shields.io/badge/Zero--Custody-0--Day_Purge-emerald.svg)](SECURITY.md)

**TYR Technical Consulting** (`CALEB TR HOLCOMB d/b/a TYR`, Northwest Alabama & 100% Remote US) delivers flat-rate static websites, domain/email protection, billing/expense audits, and ongoing retainers starting at **$65** with **24–72h** delivery and **$0/mo** platform lock-in.

A React prototype of a future client-ops portal is archived under the tag `archive/react-prototype-v3.1` — see docs/archive-react-prototype.md.

---

## Live Links & Contact

- **Live Storefront**: [https://tyrprotocol.pro](https://tyrprotocol.pro)
- **Email**: [tyr@tyrprotocol.pro](mailto:tyr@tyrprotocol.pro)
- **Text / SMS**: `(659) 666-9099` *(24-hour inquiry intake only (not 24-hour response or on-call); voice by appointment)*
- **NAICS Codes**: `541511` (Primary), `541512`, `541519`, `811210`

---

## Key Storefront Features (v4.24)

1. **Welcome & About Us Landing (`#welcome-landing`)**:
   - Plain-English storefront introduction detailing flat-rate deliverables, zero-lock-in ownership, and service coverage.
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
| **Static Hosting** | GitHub Pages with custom domain (`CNAME`) and HTTPS | `CNAME` |
| **Entity & Tax** | CALEB TR HOLCOMB d/b/a TYR (NAICS `541512`, `541611`) | `OPSEC & Legal Vault` |

---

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
| `CNAME`, `.nojekyll`, `404.html` | GitHub Pages custom domain and static routing configuration |

## Legal & Entity

- **Entity**: CALEB TR HOLCOMB d/b/a TYR Technical Consulting
- **Service Area**: Northwest Alabama & 100% Remote US
- **License**: [Apache License 2.0](LICENSE)
- **Security & Compliance**: [SECURITY.md](SECURITY.md) | [PRIVACY_POLICY.md](PRIVACY_POLICY.md)

---

## Repository overview

- **What this repo is:** the source for [tyrprotocol.pro](https://tyrprotocol.pro) (TYR Technical Consulting) plus its Android companion app.
- **What ships:** the live website is the root-level plain HTML/CSS/JS, deployed to GitHub Pages by `.github/workflows/jekyll-gh-pages.yml` from an explicit file list. The shipping Android app is the WebView wrapper in `android/`, built by the APK workflow (`.github/workflows/build-android-apk.yml`), which bundles the website into the APK; `app/` is a next-generation native project in development.
- **Source of truth:** `data/catalog.json` is the canonical catalog. The app embeds mirrors of site files under `app/src/main/assets/` — those copies must be re-copied/reconciled whenever the root files change. `data/skus/*.json` are per-SKU files generated from `data/catalog.json`.
- **Pointers:** `docs/repo-layout.md` has the full repo map and mirror rules; `CHANGELOG.md` has the recent-changes TL;DR.

## Service area, hours, and agreement by use

TYR Technical Consulting is a sole-proprietorship, service-area business with no public storefront or walk-in address. Most work is 100% remote across the United States; on-site work is by appointment only, when agreed in writing, within the Northwest Alabama service area. Most-active hours are Tuesday-Friday 10 a.m.-6 p.m. and Saturday 10 a.m.-2 p.m. Central Time; not on-call or emergency service. Online inquiry intake may be submitted at any time (24-hour inquiry intake only, not 24-hour response). By using the website, submitting intake, or engaging TYR services, you agree to the [Privacy Policy](privacy-policy.html), [Terms of Service / Service Agreement Disclosure](terms.html), and legal disclaimers; if you do not agree, do not use, submit, or engage. This does not replace a signed agreement or factual declaration where required.

## Tonight: consent, legal, intake, alignment, and proof of work (2026-12-21)

- Microsoft Clarity is consent-gated (loads only after Accept; Decline keeps it off). See [Privacy Policy](privacy-policy.html) for Google Analytics, FormSubmit, assistant-mailbox copy, localStorage, Stripe, retention, and deletion.
- Legal disclaimer / legal reference notice lives in full on the [Privacy Policy](privacy-policy.html), [Terms of Service](terms.html), and [proof-of-work](proof-of-work.html) pages. Homepage and secondary-page footers keep short links and a brief notice instead of a long legal wall.
- Intake-form timeout handling was fixed so slow submissions do not leave the form stuck.
- Service area and hours: 100% remote across the United States; on-site by appointment only, when agreed in writing, within the Northwest Alabama service area; sole proprietorship / service-area business with no public storefront or walk-in address; most-active Tuesday-Friday 10 a.m.-6 p.m. and Saturday 10 a.m.-2 p.m. Central Time, not on-call; 24-hour online inquiry intake only, not 24-hour response.
- By using the website, submitting intake, or engaging TYR services, visitors agree to the Privacy Policy, Terms of Service / Service Agreement Disclosure, and legal disclaimers; if they do not agree, they should not use, submit, or engage. This does not replace a signed agreement or factual declaration where required.
- Anonymized [proof of work](proof-of-work.html): shared POTS+VDSL2 pair failing in wet weather, diagnosed at the NID (52 V dry, 46 V wet, 238 ohm), with methods, evidence limits, regulatory framework, and honest unresolved status. Linked from the homepage and [sample deliverables](examples.html).
- See [CHANGELOG.md](CHANGELOG.md).
