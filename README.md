# Kungen

<p align="center"><strong>A karate handbook, authored training method, and digital learning library.</strong></p>
<p align="center">[English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)</p>

<p align="center"><img src="docs/assets/editorial/kungen-brandboard-v3.svg" alt="Kungen visual identity preview" width="100%"></p>

## Overview

Kungen organizes karate study through a structured curriculum, technique references, training notes, and a digital handbook. Its materials distinguish established terminology and sourced history from authored concepts.

## Highlights

- Learning map, curriculum plans, and practice references.
- Kihon, kata, bunkai, kumite, and movement-study material.
- Visual technique atlases and editorial templates.
- Online and offline handbook publishing.

## Build the offline handbook

~~~sh
python -m pip install -r requirements.txt
python tools/build_offline.py
~~~

The offline output is written to dist/offline.

## Scope and safety

Kungen is a personal learning and reference system, not an official federation, certification authority, or claim of authenticated lineage. Partner-dependent and higher-risk practice requires suitable instruction and supervision.

**Explore:** [Core methodology](docs/method/core-methodology.md) · [Learning map](docs/curriculum/learning-map.md) · [Training safety](docs/safety/safeguarding.md) · [Documentation](docs/) · [License](LICENSE)
## Repository Atlas

A generated map of the product surfaces, module roots, architecture registries, entry points, tests and CI delivery paths.

Run `python tools/repository_atlas.py` to create `ATLAS.html` (interactive dashboard) and `ATLAS.md` (GitHub-renderable map). Run `python tools/repository_atlas.py --check` to validate discovered architecture JSON files.

The **Repository Atlas** GitHub Actions workflow publishes both reports as a downloadable artifact on pushes to `main`; it can also be started manually from Actions.
