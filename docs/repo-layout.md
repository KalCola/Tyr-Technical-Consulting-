# Repo layout — what ships, and what is the source of truth

## What ships

- **Live website (tyrprotocol.pro):** the root-level plain HTML/CSS/JS — `index.html`,
  `css/`, `js/`, `components/`, `assets/`, `public/`, `data/`, `sw.js`, `404.html`,
  `manifest.webmanifest`, `CNAME`, `robots.txt`, `sitemap.xml`. There is no build
  step. It is deployed by `.github/workflows/jekyll-gh-pages.yml` (despite the name,
  no Jekyll is involved — `.nojekyll` is present), which copies an explicit
  allowlist of files/directories into `_site/`. `.github/workflows/pages-verify.yml`
  checks the same file set; a drift-guard step in it fails if the two lists diverge.
- **Android app:** the `app/` module plus the root Gradle files
  (`settings.gradle.kts`, `build.gradle.kts`, `gradle.properties`, `gradle/`,
  `gradlew*`), built by `.github/workflows/build-android-apk.yml`. The app embeds
  copies of the website under `app/src/main/assets/` (see mirror rules below).

## Source-of-truth rules

- `data/catalog.json` (root) is the canonical service catalog. The app copy at
  `app/src/main/assets/data/catalog.json` is a mirror and must stay byte-identical;
  re-copy it whenever the root file changes.
- App mirrors under `app/src/main/assets/` must be re-copied or reconciled whenever
  the corresponding root files change — never edited only in the app:
  - `js/stripe-checkout.js` — byte-identical to root as of 2026-12-02.
  - `assets/3d_card.html` — identical to root except two documented app media
    adaptations: the inline SVG emblem and the base64 logo.
  - `js/deck.js` — single file in both places. The app copy is an older, drifted
    version (132,501 B vs root 141,699 B) and still needs reconciliation. A split
    of root `deck.js` was attempted on 2026-12-02 and aborted: 99% of the file is
    one IIFE, so it cannot be split into independently loadable parts without
    rewriting it.
- `data/skus/*.json` are per-SKU files generated from `data/catalog.json`. Note:
  the 16 legacy files predate the current catalog and carry older deck data —
  flagged for the owner.

## Archived / historical

- The React/Vite/TypeScript prototype formerly in `src/` is archived under the
  tag `archive/react-prototype-v3.1` — see `docs/archive-react-prototype.md`.
- `GITHUB_RELEASE_v3.1.0.md` is a historical release note, not current versioning.
