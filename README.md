<div align="center">
<img src="docs/visual-atlas/assets/kungen-hero.svg" alt="Kungen karate school visual identity" width="100%" />

# Kungen — Karate School, Curriculum & Methodology Handbook

**An independently authored Shotokan-based school handbook for practice, teaching, safety and governance.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Discipline-Karate-171717?style=for-the-badge" alt="Karate" />
<img src="https://img.shields.io/badge/Foundation-Okinawan%20Shotokan-f0c94a?style=for-the-badge" alt="Okinawan Shotokan foundation" />
<img src="https://img.shields.io/badge/Reader-Reaper%20%28.rpr%29-171717?style=for-the-badge" alt="Reaper-governed offline reader" />
<img src="https://img.shields.io/badge/README-4_languages-f0c94a?style=for-the-badge" alt="Four languages" />
</div>

Kungen brings the identity, methodology, curriculum and operating guidance of the school into one version-controlled reference. Shotokan is the technical and educational foundation; additional methods are documented as authored extensions, not as claims of an ancient lineage.

## What the handbook covers

- **School identity:** principles, terminology, historical context and the structure of the authored methodology.
- **Technical curriculum:** kihon, combinations, kata, bunkai and progression between training stages.
- **Partner practice:** kumite, distance management, movement, timing and adaptive drills.
- **Teaching system:** lesson design, class formats, assessment, instructor development and home practice.
- **Safety and safeguarding:** training safety, supervision, conduct and participant protection.
- **Governance:** document control, internal standards and a roadmap for possible external review.

<p align="center">
<img src="docs/assets/editorial/kungen-brandboard-v3.svg" alt="Kungen visual identity and editorial brand board" width="49%" />
<img src="docs/assets/editorial/kungen-three-movement-profiles.svg" alt="Kungen three movement profiles" width="49%" />
</p>

## Read offline

Kungen's reader workflow and navigation policy are authored in Reaper; Markdown remains the canonical handbook source. From the repository root, run the Reaper application entry point:

```bash
python -m pip install -r requirements.txt
python kungen_app.py
```

The Reaper application layer owns section navigation, search semantics, bookmarks and recent-reading policy. Native presentation and filesystem access are host adapters. Markdown remains the canonical, read-only source.

## Build the documentation site

```bash
python -m pip install -r requirements.txt
mkdocs serve
```

Create a strict production build:

```bash
mkdocs build --strict
```

## Methodology and provenance

This is a contemporary, independently authored handbook built on a Shotokan technical and educational foundation. Historical references, authored extensions, training guidance and external recognition are kept distinct; the project does not claim an undocumented ancient lineage or unverified institutional accreditation.

## Start reading

- [Documentation configuration](mkdocs.yml)
- [Curriculum and school materials](docs/)
- [Contributing](CONTRIBUTING.md)
- [License](LICENSE)


Markdown remains the canonical authored handbook content. Reaper owns reader behavior and validation; any legacy UI/site generator is a transitional host, not a second source of curriculum truth.

## Reaper-first architecture

Reaper (`.rpr`) is the canonical language for this repository's application logic, domain rules, workflow orchestration, validation, tests and developer tools. Native components are retained only for the documented platform, ABI, hardware, rendering, media or real-time boundaries. Python is not an accepted target dependency for shipped runtime or first-party tooling; remaining legacy paths are migration work and must be replaced behavior-first with parity evidence. See [Reaper-first architecture](docs/REAPER_FIRST_ARCHITECTURE_V1.md).

## Maintainer

[ Ivan-VHS ](https://github.com/Ivan-VHS)

## Visual asset upscaling

This repository includes the optional [VHS Upscale Fabric workflow](upscaling/README.md) for bounded, offline image enlargement. Install its isolated dependency with `python -m pip install -r tools/requirements-upscale.txt`, then run `python tools/upscale_assets.py path/to/image.png --scale 2`. The repository profile and its schema are in `upscaling/`; original source assets are never overwritten.
