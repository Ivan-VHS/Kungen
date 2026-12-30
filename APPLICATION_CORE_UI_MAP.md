# Kungen — Application Core & UI Reachability Map

## Product boundary

**One product:** Kungen Learning Studio — Digital Handbook, Technique Library and Personal Study Journal.  
**Canonical source:** versioned curriculum, technique, terminology, provenance, safety and assessment records.  
**Native application entry:** `kungen_app.py` (Tk/ttk offline Learning Studio).  
**Publication surface:** MkDocs/Material remains the deterministic static/offline publication target.

## Application kernel

The Kungen application kernel owns curriculum loading, stable-ID lookup, prerequisites, technique/terminology search, source/provenance display, learner bookmarks and notes, offline cache, accessibility preferences and deterministic publication/export. The native UI is a projection of the canonical content model.

## Implemented native Reader surface\n\n- Canonical navigation is loaded from `mkdocs.yml`.\n- The Sections, Search, Bookmarks and Recent tabs are native Treeview projections.\n- Search reads the full local `docs/**/*.md` corpus without network access.\n- The read-only Text surface renders headings, emphasis, code, lists, quotes and tables.\n- Bookmark and recent-reading state is stored in the user's local configuration directory.\n\n## Native Workbench UI map

| Module | Main UI destination | Required reachable actions |
|---|---|---|
| Handbook | Library | Navigate the full handbook and search by topic/level |
| Curriculum Core | Curriculum | Inspect principles, progression and prerequisites |
| Technique Registry | Techniques | Browse, filter and inspect canonical technique records |
| Kihon / Kata / Bunkai | Practice | Read forms, applications and linked techniques |
| Renkei / Idō | Combinations | Explore combinations and movement progressions |
| Terminology | Glossary | Search sourced terms and Kungen-authored terms with provenance |
| Safety and Assessment | Safety / Assessment | Inspect prerequisites, supervision, safety notes and review criteria |
| Shinsa | Progress | Store instructor-reviewed progression records without implying certification |
| Publication Press | Export | Generate offline handbook, print and publication outputs |

## Native visual contract

The Tk/ttk reader loads its semantic palette from `data/brand-tokens.json` through `load_reader_palette()`. Color roles (canvas, panel, text, muted text, accent, hover and selection) map to stable Kungen token IDs; the reader must not carry a parallel hard-coded palette. Brand-token changes are covered by `tests/test_native_reader.py`.

## Main application surfaces

| Surface | Canonical source | User outcome |
|---|---|---|
| Overview | Handbook inventory, technique catalog and local state | Entry point, quick routes and explicit safety/status boundaries |
| Handbook | `mkdocs.yml` + `docs/**/*.md` | Offline navigation, search, reading, bookmarks and recent pages |
| Technique Library | `data/technique-catalog.json` | Search/filter stable technique IDs and inspect terminology, editorial status and practice constraints |
| Study Journal | Local `reader-state.v1.json` | Record dated personal study notes, optional duration and a linked catalogue item; export CSV |

The technique library is a read-only projection. Candidate entries remain candidates; the application does not approve curriculum records or infer lineage. The personal journal does not imply assessment, rank or certification. Journal records remain local to the user's device and are not written into the canonical handbook.

## Native rules

- Keep `kungen_app.py` as the native application shell; keep Markdown/MkDocs as source and publication tooling only.
- Do not ship an HTML/CSS/JavaScript runtime UI or WebView as the application.
- Preserve source provenance and distinguish sourced history, authored interpretation and personal observation.
- Digital progress never implies rank, certification, lineage or permission to teach.

## Completion gate

Build a source inventory from all curriculum/content files and stable IDs, then compare it with search, navigation and detail routes. Every learner-facing record must be reachable from the native app, work offline, preserve citations/images and display relevant safety/provenance notes. The static site and printed handbook must remain deterministic exports of the same content.