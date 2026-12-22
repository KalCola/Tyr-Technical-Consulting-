# Privacy Policy — TYR Technical Consulting

**Effective Date:** November 27, 2026
**Last Updated:** December 16, 2026
**Entity:** CALEB TR HOLCOMB d/b/a TYR Technical Consulting
**Website:** [https://tyrprotocol.pro](https://tyrprotocol.pro)
**Contact:** [tyr@tyrprotocol.pro](mailto:tyr@tyrprotocol.pro)

<!-- TEMPORARY WORDING (2026-12-16, Caleb): describes current FormSubmit-based
     intake routing accurately. Intent is to return to the zero-custody policy
     state once revenue affords TYR's own form routing endpoint. Do not restore
     the old absolutes until that system is live. -->

## 1. How Your Information Is Handled

Our operating principle is **zero custody**: your files stay yours, we keep no client database, and we never sell your data. Here is exactly how the current systems work, in plain English:

- **Intake form delivery:** When you submit the quote/intake form, your name, business name, email, phone, service selection, timeline, and project description are sent through **FormSubmit** (formsubmit.co), a third-party email delivery service, which emails them to `tyr@tyrprotocol.pro` with a copy (CC) to TYR's assistant mailbox. If that delivery fails, the site opens your own email app with the same details pre-filled instead. FormSubmit processes the submission to deliver the email; TYR does not run a server-side intake database.
- **Browser-local record:** The site also saves a copy of your work-order details in your own browser's local storage (`localStorage`) on your device, so you can see your submitted requests. That copy lives on your device only, is **not automatically deleted**, and stays until you clear your browser/site data.
- **Client files:** Files you share for a job (for example statements for a billing audit) are used only for that job and deleted after delivery. We do not keep raw financial statements or banking credentials in a database.
- **Hosted Payments:** All cardholder and payment processing is handled exclusively by Stripe Hosted Checkout (`buy.stripe.com`). TYR Technical Consulting never collects, processes, or stores raw payment card numbers.
- **Analytics tag:** The site loads Google's tag (Google Analytics 4, with a Google Ads configuration). Anonymized measurement runs by default (IP anonymization on, no advertising identifiers); advertising storage, ad user data, ad personalization, and Google Signals stay denied unless you grant consent through the site's cookie consent banner, and you can change that choice at any time from the same banner. Microsoft Clarity (zvty86o3l2) also loads for heatmaps/session replay with ConsentV2 denied by default (no consent cookies, anonymized) and granted only after Accept. Beyond the Google and Microsoft tags, there are no other advertising networks or behavioral tracking SDKs, and your data is never sold.

## 2. Information You Voluntarily Provide

When you submit a consultation request, quote intake, or email to `tyr@tyrprotocol.pro`, we use the contact and project details you provide solely to scope, deliver, and invoice your requested service.

## 3. Security & Vulnerability Reporting

Transport security (HTTPS / TLS 1.2+) is enforced across `tyrprotocol.pro` and the Android client (`cleartextTrafficPermitted="false"`). For security disclosures, see [SECURITY.md](SECURITY.md) and [.well-known/security.txt](.well-known/security.txt).


## Legal and Regulatory Reference Notice

This report contains factual observations, technical measurements, investigative findings, and references to laws, regulations, statutes, codes, standards, and other materials identified as potentially relevant to the matters examined.These references are provided for informational and investigative purposes only.

They are not legal advice, a legal opinion, or a determination of any party's legal rights, obligations, liability, or available remedies.

Laws, regulations, interpretations, and applicable requirements may change, and their applicability may depend on jurisdiction, circumstances, exceptions, and other limitations.The factual accuracy, current validity, interpretation, and applicability of cited legal and regulatory materials should be independently verified by a qualified legal representative before reliance or use in any legal, regulatory, or administrative proceeding.Please consult your legal representative to verify the cited authorities and determine their applicability to your circumstances.TYR Technical Consulting provides technical investigation, documentation, and research services.

It does not provide legal representation or legal services.
