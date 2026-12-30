# KUNGEN — Okinawan New-School Shotokan

> **Project Atlas:** [Interactive module explorer](PROJECT_ATLAS.html) · [Architecture map](PROJECT_ATLAS.md) · [Control Center](control-center/index.html)


<p align="center"><strong>A karate handbook, authored training method, and digital learning library.</strong></p>
<p align="center">[English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)</p>

![KUNGEN — Okinawan New-School Shotokan method and digital textbook](docs/uiux/hero.svg)

**An author-developed karate school, method and digital handbook.**

KUNGEN organizes practice, terminology and teaching material around Kihon, Kata, Bunkai, Kumite and the authored Renkei curriculum. It distinguishes established karate terminology from concepts authored specifically for KUNGEN, and records the current status and limits of the method rather than presenting it as an externally certified standard.

> **Product experience:** [IVHS Modern Product System 2027](docs/IVHS_MODERN_PRODUCT_SYSTEM_2027.md)

- **Method and training:** [training/](training/) · [slices/](slices/) · [data/](data/) · [research/](research/)
- **Publication and assets:** [docs/](docs/) · [assets/](assets/) · [templates/](templates/) · [design-system/](design-system/)
- **Digital surfaces:** [control-center/](control-center/) · [mini-apps/](mini-apps/)
- **Verification:** [tests/](tests/)
- **Tooling:** [.github/](.github/) · [scripts/](scripts/) · [tools/](tools/)
- **Release and governance:** [integrations/](integrations/) · [distribution/](distribution/) · [audit/](audit/) · [.architecture/](.architecture/) · [.ecosystem/](.ecosystem/) · [.vhs/](.vhs/)

## Method structure

- **Kihon (基本):** individual techniques and the foundations of movement.
- **Kata (形):** formal sequences for studying form, rhythm and principles; analysis is developed through Bunkai.
- **Kumite (組手):** partner practice with progressive access, control and safety.
- **Renkei (連係):** KUNGEN's authored grammar of combinations, with short linear forms and extended transitions. The catalogue contains 50 short forms and 50 extended forms; existing F/X identifiers are retained. Combinations do not replace Kihon or Kata.
- **Kuse:** an authored study lineage of rotational sequences.
- **Torikomu:** an authored system of steps, foot placement and weight transfer.
- **Motaseta:** an authored field for throwing culture, falling and safe partner practice.

The teaching priority is **a broad, high-quality vocabulary of individual techniques first, followed by a selected Renkei library**. Extended forms do not turn every combination into a mandatory combat scenario.

## Japanese name and terminology

The official brand spelling is **KUNGEN**. Its katakana form is **クンゲン**, a phonetic rendering of the authored name, not a Japanese word with a claimed dictionary meaning. The discipline itself uses the established term Karate-dō / 空手道. Unverified kanji are not used as an official logo or translation of the name.

## Handbook and method documentation

The Markdown handbook is the primary source of truth. It covers method identity, training principles, technical material, curriculum, visual standards, research notes and governance.

### School identity and method standards

- [Okinawan New-School Shotokan KUNGEN](docs/method/okinawan-new-school-shotokan.md) — governing method standard for terminology, practice and progression.
- [School identity](docs/school/identity.md) · [KUNGEN Dōjō-kun](docs/school/dojo-kun.md)
- [Plague Flyte quality standard](docs/school/plague-flyte-standard.md) — an authored, non-personalized movement and teaching-quality standard; SHIN–GI–TAI is a supporting pedagogical lens.
- [Historical basis: Okinawa and Shotokan](docs/school/history.md)

### Technique library and practice

- [Core methodology — Emptiness and Bamboo](docs/method/core-methodology.md)
- [Method architecture](docs/method/architecture.md) · [Technique library](docs/method/technique-library.md)
- [Kihon / Renkei / Kata / Bunkai / Kumite system](docs/method/technique-system.md)
- [Kata and Bunkai](docs/method/kata-and-bunkai.md) · [Kumite and bout conduct](docs/method/kumite.md)
- [100-form Renkei catalogue](docs/method/combination-catalog.md) — 50 short linear forms and 50 extended forms; see the [machine-readable index](data/renkei-index.json).
- [Earlier Renkei name archive](docs/method/feathers.md)
- [Adaptive Taijutsu](docs/method/adaptive-taijutsu.md) — movement reading, effort economy, maai and extended-form methodology.
- [Selective Combat Synthesis](docs/method/selective-combat-synthesis.md) — a protocol for selecting and adapting principles from external systems.
- [Five KUNGEN boundary conditions](docs/method/five-boundary-conditions.md) — five authored, non-contact studies of boundary, signal checking, overview, autonomy and resources.
- [KUNGEN-18 forms](docs/method/kungen-18-forms.md) — 18 authored principles, 36 study forms and 18 coordination exercises.
- [Bamboo principle](docs/method/bamboo-principle.md) · [Soft-power contour](docs/method/soft-power-contour.md)
- [Plague Flyte: mid-range and 50 extended forms](docs/method/plague-flyte-midrange.md) — commentary on X-01–X-50 and comparative mid-range methodology.
- [Kuse](docs/method/kuse.md) · [Maai, taisabaki and initiative](docs/method/maai-and-initiative.md)
- [Torikomu](docs/method/torikomu.md) · [Motaseta and grappling](docs/method/motaseta.md)
- [Mono no aware](docs/philosophy/mono-no-aware.md)
- [Practical exercise complex](docs/practice/practical-complex.md) · [Home practice](docs/practice/home-practice.md)

### Curriculum and reference

- [Learning map](docs/curriculum/learning-map.md)
- [52-week annual KUNGEN curriculum](docs/curriculum/annual-program.md) — learning route, age-related tracks, weekly rhythm and competency checks.
- [12-week introductory cycle](docs/curriculum/12-week-plan.md)
- [KUNGEN-18 principles](docs/method/kungen-18-principles.md) — 18 authored principles integrated into the school's ethics and methodology.
- [Ten KUNGEN quality axes](docs/method/ten-quality-axes.md) — ten non-personalized observation and correction criteria.
- [18-week KUNGEN-18 learning cycle](docs/curriculum/kungen-18-week-cycle.md) — supplementary programme with adaptations for children, teens and adults.
- [Glossary](docs/reference/glossary.md) · [Sources and editorial notes](docs/reference/sources.md)
- [Material integration register](docs/reference/material-integration.md)

### Visual identity and editorial system

- [Visual identity and emblem](docs/design/visual-identity.md)
- [KUNGEN System Specification v2.0](docs/design/brand-system-spec-v2.md) — the current brand book: Violet / Grey / White / Raven Black, Point Field and Prism Facets.
- [KUNGEN Quiet Prism](docs/design/kungen-quiet-prism.md) — authored geometric visual language, illustration styles and graphic components.
- [Editorial architecture and graphic applications v2.1](docs/design/editorial-and-graphic-applications.md) — templates for video, lesson cards, schedules, posters, certificates, dojo wayfinding and uniform.
- [KUNGEN Visual OS — Structural Inversion v1.0](docs/design/kungen-semiuzor-editorial-system.md) — YouTube media language, KATA/BUNKAI/MOKUSO templates, editing, sound, editorial voice and release control.
- [Full-figure human illustration standard](docs/design/HUMAN_ILLUSTRATION_STANDARD_V1.md) — anatomy, drawing and pose-review requirements.
- [Full-figure character concept sheet](docs/assets/techniques/kungen-character-concept-sheet.svg) — six coordinated poses for teaching materials.
- Identity assets: [horizontal wordmark](docs/assets/identity/kungen-wordmark-horizontal.svg) · [avatar](docs/assets/identity/kungen-avatar.svg) · [gi patch](docs/assets/identity/kungen-gi-patch.svg)
- Editorial assets: [video cover](docs/assets/editorial/kungen-video-cover-template.svg) · [lesson card](docs/assets/editorial/lesson-card-template.svg) · [schedule board](docs/assets/editorial/schedule-board-template.svg) · [event poster](docs/assets/editorial/event-poster-template.svg) · [certificate](docs/assets/editorial/certificate-template.svg) · [dojo wayfinding](docs/assets/environment/dojo-wayfinding-template.svg)
- Masters and thumbnails: [channel banner](docs/assets/editorial/kungen-channel-banner.svg) · [visual board v2](docs/assets/editorial/kungen-brandboard-v2.svg) · [KATA thumbnail](docs/assets/editorial/kungen-thumbnail-kata.svg) · [BUNKAI thumbnail](docs/assets/editorial/kungen-thumbnail-bunkai.svg) · [MOKUSO thumbnail](docs/assets/editorial/kungen-thumbnail-mokuso.svg) · [video lower third](docs/assets/editorial/kungen-video-lower-third.svg) · [Quiet Cover](docs/assets/editorial/kungen-quiet-cover-template.svg)

## Online and offline handbook

Markdown files are the source of truth. The repository builds a web handbook with local search. To create the offline edition, install dependencies from `requirements.txt` and run:

```sh
python tools/build_offline.py
```

The result is written to `dist/offline` and packaged as `dist/kungen-offline.zip`. After extraction, open `index.html`.

## Authored nomenclature

- [KUNGEN authored nomenclature standard](docs/reference/naming-standard.md)
- [KUNGEN seven-field editorial pattern](docs/design/editorial-and-graphic-applications.md) — the authored seven-field model for presenting teaching materials.

## Editorial principles

1. Explanation and context come before classification, and classification comes before practice.
2. Authored concepts are distinguished from karate history and established terminology.
3. Techniques are described with clear applicability limits and risks.
4. Risk-bearing throws and chokes are not turned into step-by-step unsupervised home instructions.
5. No text replaces in-person review by a qualified instructor.
6. Belts, points and game mechanics are not the center of the method.
7. Respect, self-control and partner safety matter more than exercise results.

## Safety and scope

KUNGEN is an authored method and handbook, not a claim of federation recognition, official competitive status or certified instructor qualification. Risk-bearing partner work requires suitable space, progressive instruction and qualified in-person supervision. Safety and control take priority over scoring or gamification.

## Project status and licensing

**Foundation / Draft methodology.** The repository contains the foundational concept, method structure, learning map and digital handbook. It is not a claim of a federation-recognized lineage or a certified grading programme.

The repository's source materials are distributed under Apache License 2.0. The KUNGEN name, emblem and brand symbols are not made freely reusable by the code/text license alone.

## Governance and sport development

The current direction is to develop KUNGEN as an authored school and method within the recognized sport of karate. The pilot-event package is **draft** and limited to non-contact formats for adults aged 18+. It does not establish official competition rules, state qualifications, federation membership or recognition of KUNGEN as a separate sport.

- [Conformance and current evidence](CONFORMANCE.md)
- [KUNGEN pilot sport package](docs/sport/index.md) — draft internal, unofficial adult 18+ formats.
- [Sport recognition roadmap](docs/recognition/recognition-roadmap.md)
- [Conformance and evidence matrix](docs/recognition/conformance-matrix.md)
- [Governance charter draft](docs/governance/governance-charter.md)
- [Change control and ratification](docs/governance/change-control.md)
- [Competition rules framework](docs/rules/competition-framework.md)
- [Safety and safeguarding](docs/safety/safeguarding.md)
- [Instructor and judge competencies](docs/education/competency-framework.md)

Machine-readable document readiness is stored in `data/governance/readiness.json`; CI checks the registry against YAML frontmatter in the documents.

## Additional functional modules

- [Five KUNGEN pillars](docs/school/five-functional-pillars.md) — five non-personalized functional foundations of the method.
- [Shoreline and conifer path](docs/method/shoreline-and-conifer.md) — beach practice and nature-study line.
- [Kumite rhythm contour and support pressure](docs/method/kumite-pressure-rhythm.md) — two authored partner-coordination formats.
- [Resolve control](docs/method/resolve-control.md) — clear intent, short line, composed defense and braking.

## Product core audit

The selected main-application modules, observed implementation status, source paths and productization gates are recorded in [PRODUCT_CORE_AUDIT_V1.json](product-core/PRODUCT_CORE_AUDIT_V1.json). The manifest is an audited selection and integration contract; its status labels do not claim runtime or release verification.

## Installation and releases

Install the handbook package from the repository root:

```sh
python .ivhs-package-manager/installer.py
python .ivhs-package-manager/installer.py list
python .ivhs-package-manager/installer.py install kungen-handbook --target ~/Applications/Kungen
python .ivhs-package-manager/installer.py verify --target ~/Applications/Kungen
```

The user install path is `~/Applications/Kungen/kungen-handbook`. The installer copies selected materials to a user directory and does not launch programs automatically. Package IDs are listed in the [catalogue](.ivhs-package-manager/catalog.json); see the [installer guide](.ivhs-package-manager/README.md).

[GitHub Releases](https://github.com/Ivan-VHS/Kungen/releases) will contain installation archives after a compatible package is published.
