# KUNGEN — Karate School and Methodology

> An authored karate school and learning handbook with an Okinawan historical context and a Shotokan-derived technical and teaching framework.

**English** · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

## About KUNGEN

KUNGEN is a modern, independent karate style. Its active curriculum is karate-only: Kihon, Kata, Bunkai, Renkei/KUNGEN Compact Sequences, Maai/Taisabaki, Kumite and Shinsa. Okinawan history provides cultural context; Shotokan is the principal technical and pedagogical reference. KUNGEN's own teaching criteria are identified as contemporary authored methods.

KUNGEN does not claim ancient lineage, uninterrupted succession, JKA affiliation, external federation recognition or instructor accreditation.

## Handbook

- Official [KUNGEN Karate Style Standard](docs/method/kungen-karate-style-standard.md).
- Machine-readable [style profile](data/karate/style-profile.v1.json) and [profile schema](data/schemas/karate-style-profile.schema.json).
- [Karate core syllabus](docs/curriculum/karate-core-syllabus.md).
- Technique catalogue, kata, bunkai and Renkei.
- Maai, footwork, movement, kumite and assessment.
- Lesson design, safe practice, safeguarding and dojo organisation.
- History, terminology, editorial governance and comparative research archive.

Comparative research about other disciplines is archival reference only. It is not a source of techniques or requirements for the active KUNGEN curriculum.

## Native offline reader

```bash
python -m pip install -r requirements.txt
python kungen_app.py
```

The read-only Tk/ttk reader loads its section tree from `mkdocs.yml` and searches the local Markdown corpus.

## Documentation site

```bash
python -m pip install -r requirements.txt
mkdocs serve
mkdocs build --strict
python tools/validate_karate_scope.py
python tools/validate_technique_catalogues.py
```

## Status

KUNGEN is documented as an independent authored school and methodology. This repository does not claim recognition as a separate sport, affiliation with a federation or external instructor/competition authority. Internal policies are not external accreditation.

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE).
