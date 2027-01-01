<div align="center">
<img src="docs/visual-atlas/assets/kungen-hero.svg" alt="Kungen karate school visual identity" width="100%" />

# Kungen — Karate School, Curriculum & Methodology Handbook

**An independently authored Shotokan-based school handbook for practice, teaching, safety and governance.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Discipline-Karate-171717?style=for-the-badge" alt="Karate" />
<img src="https://img.shields.io/badge/Foundation-Okinawan%20Shotokan-f0c94a?style=for-the-badge" alt="Okinawan Shotokan foundation" />
<img src="https://img.shields.io/badge/Reader-Offline%20Tk%2Fttk-171717?style=for-the-badge" alt="Offline reader" />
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

Kungen includes a native Tk/ttk reader. From the repository root:

```bash
python -m pip install -r requirements.txt
python kungen_app.py
```

The reader builds its section tree from mkdocs.yml, searches the local Markdown corpus and stores bookmarks and recent-reading state in the user's local configuration directory. Markdown remains the canonical source; the reader is read-only and does not require a browser or WebView runtime.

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

## Maintainer

[ Ivan-VHS ](https://github.com/Ivan-VHS)

## Visual asset upscaling

This repository includes the optional [VHS Upscale Fabric workflow](upscaling/README.md) for bounded, offline image enlargement. Install its isolated dependency with `python -m pip install -r tools/requirements-upscale.txt`, then run `python tools/upscale_assets.py path/to/image.png --scale 2`. The repository profile and its schema are in `upscaling/`; original source assets are never overwritten.
