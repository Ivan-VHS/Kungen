# Native UI migration — Kungen

**Branch:** `native-ui/migration-20261228`  
**Inventory:** 4 HTML, 14 CSS, 3 JavaScript files.

## HTML entry points

- `PROJECT_ATLAS.html`
- `control-center/index.html`
- `mini-apps/index.html`
- `product-site/index.html`

## Native destination

Kungen is primarily an authored learning handbook and offline reference library, not an interactive application. Its canonical content should remain structured Markdown with provenance, terminology notes and safety boundaries. The product landing page can become a Markdown product brief; static visual assets stay SVG/PNG.

The current MkDocs offline output is HTML. A genuinely HTML-free distribution needs a separate native/document format target (for example a signed PDF/EPUB package or a native offline reader) before the current publication workflow is removed. A browser wrapper is not considered a native replacement.

## Acceptance criteria

Preserve the full curriculum, Kihon/Kata/Bunkai/Kumite and Renkei references, safety notes, source citations and authored/verified distinctions. Do not generate unverified lineage or certification claims. Every exported offline package must contain a version and integrity manifest.

**Status:** content migration design recorded; a native offline reader/exporter is still required. Existing handbook HTML is not falsely marked as converted.
