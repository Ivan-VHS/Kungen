# Kungen — Karate School, Curriculum & Methodology Handbook

> A structured handbook for an independently authored Okinawan Shotokan-based school, covering its teaching method, technical curriculum, training practice, safety, and governance.

[English (US)](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

Kungen brings the identity, methodology, curriculum, and operating guidance of the school into one version-controlled reference. Shotokan is the technical and educational foundation; additional methods are documented as authored extensions rather than claims of an ancient lineage.

## What the handbook covers

- **School identity:** principles, terminology, historical context, and the structure of the authored methodology.
- **Technical curriculum:** kihon, combinations, kata, bunkai, and progression between training stages.
- **Partner practice:** kumite, distance management, movement, timing, and adaptive drills.
- **Teaching system:** lesson design, class formats, assessment, instructor development, and home practice.
- **Safety and safeguarding:** training safety, supervision, conduct, and participant protection.
- **Governance:** document control, internal standards, and a roadmap for possible external review.

## Read offline

Kungen includes a native Tk/ttk reader. From the repository root:

```bash
python -m pip install -r requirements.txt
python kungen_app.py
```

The reader builds its section tree from `mkdocs.yml`, searches the local `docs/**/*.md` corpus, and stores bookmarks and recent-reading state in the user's local configuration directory. It is read-only: Markdown remains the canonical source, with no browser or WebView runtime.

## Build the documentation site

The handbook uses MkDocs Material. Python 3.11 or newer is recommended.

```bash
python -m pip install -r requirements.txt
mkdocs serve
```

Build a strict static site:

```bash
mkdocs build --strict
```

## Status and recognition

Kungen is an independently authored school and methodology. This repository does not claim official recognition as a separate sport, affiliation with a particular federation, government approval, or external instructor/competition authority. Internal policies and draft standards are not state regulations or external accreditation.

## Start reading

The main navigation is defined in [mkdocs.yml](mkdocs.yml). Begin with the school overview, then follow the methodology, practice, curriculum, governance, and safety sections.

## Contributing and license

For editorial and technical contributions, see [CONTRIBUTING.md](CONTRIBUTING.md). Licensing terms are in [LICENSE](LICENSE).

## Search terms

Shotokan karate curriculum · Okinawan karate methodology · kihon kata bunkai · kumite training · karate lesson planning · martial arts instructor handbook · karate safety and safeguarding
