# Kungen — Application Core & UI Reachability Map

## Product boundary

**One product:** Kungen Digital Handbook and Learning Workbench.  
**Canonical source:** versioned curriculum, technique, terminology, provenance, safety and assessment records.  
**Current publication surface:** MkDocs/Material static output. This is a publication artifact, not the target runtime application shell.

## Application kernel

The Kungen application kernel owns curriculum loading, stable-ID lookup, prerequisites, technique/terminology search, source/provenance display, learner bookmarks and notes, offline cache, accessibility preferences and deterministic publication/export. The native UI is a projection of the canonical content model.

## Native Workbench UI map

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

## Native rules

- Implement a native application/reader shell using the repository's supported native stack; keep Markdown/MkDocs as source and publication tooling only.
- Do not ship an HTML/CSS/JavaScript runtime UI or WebView as the application.
- Preserve source provenance and distinguish sourced history, authored interpretation and personal observation.
- Digital progress never implies rank, certification, lineage or permission to teach.

## Completion gate

Build a source inventory from all curriculum/content files and stable IDs, then compare it with search, navigation and detail routes. Every learner-facing record must be reachable from the native app, work offline, preserve citations/images and display relevant safety/provenance notes. The static site and printed handbook must remain deterministic exports of the same content.