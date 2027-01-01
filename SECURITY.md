# Security Policy

## Scope & Compliance Statement

**TYR Technical Consulting** (EIN: 42-XXX-X843) is a sole-proprietorship technical consulting practice.

> **Important:** TYR Technical Consulting is **NOT SOC 2 certified, SOC 2 audited, SOC 2 compliant, or SOC 2 attested** (Type I or Type II). We do not hold ISO 27001 or other third-party security certifications. Statements on this page describe our actual, evidence-based operational controls and third-party service dependencies across our active surfaces.

---

## 1. Surface (a): Website (`tyrprotocol.pro`)

- **Hosting & DNS**: Static site hosted on **Cloudflare Pages** with DNS/proxy via **Cloudflare** (Dynadot registrar only). TLS/HTTPS is enforced by Cloudflare.
- **Content Security Policy (CSP)**: Meta CSP restricts script, style, font, image, and connect sources to approved origins (including Google Tag/Analytics, Microsoft Clarity, Firebase/Firestore, and Stripe).
- **Forms & Intake**: Contact and intake forms submit to TYR's own intake database (a Firebase/Firestore project owned and controlled solely by TYR; public submissions are create-only under Firestore security rules and readable only by TYR). Intake details are reviewed manually by TYR. Do not submit passwords, payment card numbers, or SSNs through website forms.
- **Payments**: All payments are processed externally through **Stripe Hosted Checkout**. TYR Technical Consulting does not collect, process, or store raw payment card details on `tyrprotocol.pro`.
- **Browser Storage (`localStorage`)**: Used solely for client-side convenience (such as local work-order drafts/history capped at 50 entries and UI preferences). Users may clear site storage in their browser at any time.
- **Analytics & Consent**: Uses Google tag / GA4 & Google Ads (`GT-PZZMQNH9` / `G-15V05RL7XF`) and **Microsoft Clarity** (`zvty86o3l2`) configured with **Google Consent Mode v2**. Third-party analytics and session telemetry services are therefore active subject to consent settings and browser controls.

---

## 2. Surface (b): Android Apps (Closed Testing under TYR Dev)

Two Android applications are maintained under the **TYR Dev** developer account in closed testing:

1. **Career Conversion** (`pro.tyrprotocol.careerconversion`)
2. **TYR Investment**

- **WebView & Transport Hygiene**: Apps enforce HTTPS (`cleartextTrafficPermitted="false"`) via Android Network Security Configuration and disable automatic backup extraction where configured (`data-extraction-rules.xml` and `backup_rules.xml`).
- **Permissions**: Kept to minimum required install-time permissions (such as `INTERNET`). Dynamic Code Loading (DCL) of external executable bytecode (`.dex`, `.jar`, `.so`) is not used.
- **Third-Party Services**: Because apps may load web assets or link to external services (such as Stripe Hosted Checkout or Firebase), standard web/third-party service disclosures apply.

---

## 3. Surface (c): Shared Operational Security Controls

- **Key Platforms**: Source code and CI/CD run on **GitHub**, hosting on **Cloudflare Pages**; business email and documents run on **Microsoft 365 (M365)**; payments run on **Stripe**; domain registration runs on **Dynadot**, DNS/proxy on **Cloudflare**.
- **Access & MFA**: Multi-factor authentication (MFA) and offline recovery codes are maintained on primary administrative accounts across GitHub, M365, Stripe, and Dynadot.
- **CI/CD Hygiene**: GitHub Actions workflows pin third-party actions to full commit SHAs where applicable, and dependency updates are rate-limited and reviewed via Renovate before merging.
- **Client File Handling**: Any client files provided during an engagement are used for temporary review and retained only as approved by the client, then deleted upon project completion or request.

---

## 4. Reporting a Vulnerability

If you identify a potential security vulnerability in `tyrprotocol.pro`, this repository, or either TYR Dev Android application:

1. **Do NOT open a public GitHub issue.**
2. Email full technical details and reproduction steps directly to: **tyr@tyrprotocol.pro**
3. Include:
   - Affected surface, file, component, or URL
   - Step-by-step reproduction instructions or proof-of-concept
   - Potential impact assessment
4. **Response Target**:
   - Initial acknowledgement: within 24 hours.
   - Triage and remediation plan: within 72 hours for critical issues.
