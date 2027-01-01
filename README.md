<!-- Kungen README · English · top-tier repository identity v1 -->
<div align="center">
<img src="docs/visual-atlas/assets/kungen-hero.svg" alt="Kungen karate school visual identity" width="100%" />
<img src="docs/assets/editorial/kungen-brandboard-v3.svg" alt="Kungen visual identity and editorial brand board" width="49%" />
<img src="docs/assets/editorial/kungen-three-movement-profiles.svg" alt="Kungen three movement profiles" width="49%" />

# Kungen — Karate School, Curriculum & Methodology Handbook

**An independently authored Shotokan-based handbook for practice, teaching, safety and governance.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Discipline-Karate-171717?style=for-the-badge" alt="Karate handbook" />
<img src="https://img.shields.io/badge/Foundation-Okinawan%20Shotokan-d4af37?style=for-the-badge" alt="Shotokan foundation" />
<img src="https://img.shields.io/badge/Reader-Reaper%20%28.rpr%29-171717?style=for-the-badge" alt="Reaper offline reader" />
</div>

## Overview

Kungen brings the identity, methodology, curriculum and operating guidance of the school into one version-controlled reference. Shotokan is the technical and educational foundation; additional methods are documented as authored extensions, not as claims of an ancient lineage.

## Handbook contents

- School identity: principles, terminology, historical context and the structure of the authored methodology.
- Technical curriculum: kihon, combinations, kata, bunkai and progression between training stages.
- Partner practice: kumite, distance management, movement, timing and adaptive drills.
- Teaching system: lesson design, class formats, assessment, instructor development and home practice.
- Safety and safeguarding: training safety, supervision, conduct and participant protection.
- Governance: document control, internal standards and a roadmap for possible external review.

## Reading and practice flow

Read the school principles → select the relevant curriculum stage → prepare the lesson → practice with appropriate supervision → review progress and safety.

## Quick start

The offline reader uses Reaper `.rpr` workflows. Install the Reaper CLI/runtime and run the application entry point from the repository root.

```bash
reaper kungen_app.rpr
```

## Methodology and provenance

This is a contemporary, independently authored handbook built on a Shotokan technical and educational foundation. Historical references, authored extensions, training guidance and external recognition are kept distinct. The project does not claim an undocumented ancient lineage or unverified institutional accreditation.

## Architecture ownership

Markdown remains the canonical, read-only handbook source. Reaper owns reader behavior, section navigation, search semantics, bookmarks, recent-reading policy and validation. Native presentation and filesystem access are host adapters.

## Documentation

- [Documentation configuration](config/mkdocs.yml)
- [Curriculum and school materials](docs/)
- [Contributing](docs/CONTRIBUTING.md)
- [License](LICENSE)

## Publishing and maintenance

The legacy MkDocs publishing adapter is being retired in favor of a Reaper-owned documentation workflow. The offline reader does not depend on site generation.

Markdown is the canonical handbook source. The offline reader can be used without building or publishing a documentation website.

## Contributing and license

Contributions should preserve provenance and distinguish documented material from authored extensions. See [CONTRIBUTING.md](docs/CONTRIBUTING.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). The handbook describes an independently authored methodology and does not imply unverified lineage or accreditation.</sub>
