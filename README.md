# Kungen

<p align="center"><strong>A karate handbook, authored training method, and digital learning library.</strong></p>
<p align="center">[English (US)](README.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md)</p>

<p align="center"><img src="docs/assets/editorial/kungen-brandboard-v3.svg" alt="Kungen visual identity preview" width="100%"></p>

[Project Atlas](https://cdn.jsdelivr.net/gh/Ivan-VHS/Kungen@main/PROJECT_ATLAS.html) · [Manifest](project-atlas/atlas.json) · [Atlas builder](tools/project_atlas.py)

## Overview

Kungen organizes karate study through a structured curriculum, technique references, training notes, visual atlases, and a digital handbook. Its editorial model distinguishes established terminology and sourced historical material from authored teaching notes, interpretations, and practice progressions. The repository supports both online reading and a generated offline handbook.

## Learning areas

- Curriculum plans and a learning map for structured study.
- Kihon, kata, bunkai, kumite, stance, posture, and movement-study references.
- Technique atlases, editorial templates, and visual learning material.
- Training notes and progression-oriented practice records.
- Online documentation and an offline handbook build.

## Suggested study path

Use the learning map to choose a study area, then read the relevant technique reference before practising. Keep terminology, historical context, and personal interpretation distinct. For a technique entry, check its source references, prerequisites, safety notes, and related material. Record observations as learning notes, not as universal claims about every school or lineage. When building the handbook, verify that links, images, and references are present in the generated output.

1. Choose a curriculum topic and read its reference page.
2. Review prerequisites, terminology, sources, and safety notes.
3. Practise only within your experience and the supervision available.
4. Record observations and review them against the source material.

## Architecture and editorial model

The curriculum and method documents organize the learning path; technique references describe concepts and practice material; visual atlases provide editorial and instructional context; the handbook build assembles selected material into an offline publication. The repository is an authored learning library, not an official federation or certification system. Established karate terminology and cited history should remain distinguishable from original explanations and proposed training methods.

## Build the offline handbook

~~~sh
python -m pip install -r requirements.txt
python tools/build_offline.py
~~~

The offline output is written to `dist/offline`. Review that directory after the build and verify that the publication contains the expected pages and assets.

## Content quality and safety

A useful reference page should state its scope, prerequisites, terminology, source basis, and safety context. Keep historical claims cited and avoid presenting one school's variation as universal. Visual examples should be labelled as illustrative where they are not a definitive technical standard. Review the offline handbook as a reader would: check navigation, image paths, typography, link targets, and whether important warnings remain visible.

Where training guidance could be misread as an instruction for unsupervised high-risk activity, clarify the intended level and required supervision. Educational content should encourage safe practice and respect for training partners.

## Status and responsible use

Kungen is a personal learning and reference system, not an official federation, certification authority, or claim of authenticated lineage. Technique descriptions are educational material and cannot replace qualified in-person instruction. Partner-dependent drills, throws, joint controls, sparring, and other higher-risk practice require suitable supervision, consent, protective measures, and an appropriate training environment. Do not infer rank, qualification, or permission to teach from completion of a digital curriculum.

Kungen is intended to support careful study, reflection, and organization of learning material. It does not replace a qualified instructor, a responsible dojo, or the judgement required for partner practice.

## Contributing

Contributions should improve clarity, traceability, accessibility, and safe learning. Cite sources for historical or technical assertions; label original interpretations as authored material. Keep changes to curriculum structure, technique content, and visual assets reviewable. Do not publish identifiable training-partner footage or private photographs without permission. Avoid claims of certification, official affiliation, lineage authentication, or guaranteed self-defence outcomes.

## Documentation

[Core methodology](docs/method/core-methodology.md) · [Learning map](docs/curriculum/learning-map.md) · [Training safety](docs/safety/safeguarding.md) · [Documentation](docs/) · [Reaper handbook-integrity integration](reaper-ops/handbook_integrity.rpr) · [Integration contract](reaper-ops/README.md) · [License](LICENSE) · [Licensing & collaboration](LICENSING_AND_COLLABORATION.md)

---

<p align="center"><sub>Kungen · Karate learning library · Editorially traceable material · Four languages</sub></p>
