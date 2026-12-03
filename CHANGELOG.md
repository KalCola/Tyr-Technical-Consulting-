# Changelog

Newest first, short bullets — the TL;DR of what changed in this repo.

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
