# Repository Structure Profile — Kungen

**Normative reference:** [Ivan-VHS Repository Structure Standard](https://github.com/Ivan-VHS/DAK/blob/main/docs/REPOSITORY_STRUCTURE_STANDARD.md).

This is a documentation-first repository profile. It describes the existing MkDocs handbook structure and does not introduce an application source tree or empty test directories.

## Canonical layout

| Concern | Existing canonical location | Responsibility |
|---|---|---|
| Project entry | README*.md, REPOSITORY_ORDER.md | Handbook purpose, repository ordering principles and navigation |
| Published documentation source | docs/ | Primary handbook pages, chapters and editorial structure |
| Structured source data | data/ | Data records used by the handbook or tooling; schema/provenance to be documented |
| Editorial templates | templates/ | Reusable document, page or governance templates |
| Control center | control-center/ | Management/reference material and control-plane assets |
| Documentation tooling | tools/ | Build, validation, index generation and maintenance helpers |
| Site configuration | mkdocs.yml, requirements.txt | MkDocs navigation/theme/plugins and pinned Python dependencies |
| GitHub automation | .github/workflows/ | Documentation validation and handbook publication |
| Supporting resources | assets/ where present in docs or data | Images, diagrams and media with documented provenance |

## Change rules

- Preserve REPOSITORY_ORDER.md as the existing local guide; reconcile it with the shared standard instead of creating another competing order policy.
- docs/ is the published-content source; generated MkDocs output belongs in the build environment and must not be committed as generated output.
- data/ files need a clear schema, owner, source and update process.
- templates/ should contain reusable templates, not copies of completed handbook chapters.
- Do not create src/, packages/ or tests/ unless a real executable product or validation suite is introduced.
