# KUNGEN — Okinawan New-School Shotokan

<!-- README_LANGUAGE_SWITCHER -->
**Read this in:** [English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)
<!-- /README_LANGUAGE_SWITCHER -->

![KUNGEN — Okinawan New-School Shotokan method and digital textbook](docs/uiux/hero.svg)

**An author-developed karate method and digital handbook.**

KUNGEN organizes practice, terminology and teaching material around Kihon, Kata, Bunkai, Kumite and the author's Renkei curriculum. Traditional karate terminology is distinguished from KUNGEN-specific concepts; the handbook records the method's current status and limits rather than presenting it as an externally certified standard.

## Method structure

- **Kihon (基本):** individual techniques and movement foundations.
- **Kata (形):** formal sequences used to study form, rhythm and principles; analysis is developed through Bunkai.
- **Kumite (組手):** partner practice with progressive access, control and safety.
- **Renkei (連係):** KUNGEN's authored grammar of combinations, with short linear forms and extended transitions. The catalogue contains 50 short forms and 50 extended forms; combinations do not replace Kihon or Kata.
- **Kuse, Torikomu and Motaseta:** authored study areas for rotational sequences, footwork/weight transfer, and throwing/falling culture with controlled partner practice.

The teaching priority is a broad, high-quality vocabulary of individual techniques before selecting combinations for the Renkei library.

## Digital handbook and learning resources

The handbook is authored in Markdown and includes the method architecture, technique library, Kihon/Kata/Renkei/Bunkai/Kumite guidance, glossary, research notes, curriculum and visual standards.

Useful starting points:

- [Okinawan New-School Shotokan — governing method standard](docs/method/okinawan-new-school-shotokan.md)
- [Method architecture](docs/method/architecture.md)
- [Technique library](docs/method/technique-library.md)
- [Kihon / Renkei / Kata / Bunkai / Kumite system](docs/method/technique-system.md)
- [100-form Renkei catalogue](docs/method/combination-catalog.md)
- [Learning map](docs/curriculum/learning-map.md)
- [52-week annual curriculum](docs/curriculum/annual-program.md)
- [Glossary](docs/reference/glossary.md)
- [Visual identity and design system](docs/design/visual-identity.md)

Build the offline handbook from the repository root:

```bash
python tools/build_offline.py
```

The generated site is written to `dist/offline` and packaged as `dist/kungen-offline.zip`. Open `index.html` after extracting the archive.

## Safety and scope

KUNGEN is an authored method and handbook, not a claim of federation recognition, official sporting status or certified instructor qualification. Risk-bearing throws, chokes and partner actions are not presented as unsupervised home instructions. Practice requires suitable space, progressive instruction and qualified in-person supervision; safety and control take priority over scoring or game mechanics.

## Project status and licensing

**Foundation / draft methodology.** The repository contains the method concept, editorial structure, learning map and digital handbook. It does not represent an officially recognized lineage or a certified grading programme.

The repository's code and text are distributed under Apache License 2.0. The KUNGEN name, emblem and brand symbols are not made freely reusable by that license alone. See [CONFORMANCE.md](CONFORMANCE.md), the [documentation index](docs/README.md) and the original Russian handbook in [README.ru.md](README.ru.md).
