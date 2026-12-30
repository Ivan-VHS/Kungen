# Kungen: Karate School and Methodology Handbook

> **Shared style canon:** [Ivan-VHS / Infernal Systems](IVAN_VHS_STYLE_MANIFESTO.md) · [AI context](SYSTEM_CONTEXT.prompt)


> A structured handbook for the Kungen martial-arts school, documenting its training method, technical curriculum, school identity and governance.

**English** · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

## About Kungen

Kungen is an authored, neo-modern Okinawan Shotokan school and teaching framework. Shotokan forms its technical and educational foundation; additional methods and training modules are documented as extensions rather than claims of an ancient lineage.

## What the handbook contains

- School identity, principles and historical context.
- A structured technical curriculum for kihon, combinations, kata and bunkai.
- Kumite, movement, distance management and adaptive training methods.
- Lesson design, class formats, assessment and instructor development.
- Home-practice guidance, safety and safeguarding.
- Governance, document control and a roadmap for external recognition.

## Kungen Learning Studio

Launch the native Tk/ttk application from the repository root:

~~~bash
python -m pip install -r requirements.txt
python kungen_app.py
~~~

The application has four connected work areas:

- **Overview:** local corpus and study-state summary with direct routes to the core doctrine, learning map, catalogue and journal.
- **Handbook:** navigation from `mkdocs.yml`, offline full-corpus search, read-only Markdown rendering, bookmarks, recent pages and adjustable text size.
- **Technique Library:** searchable/filterable projection of `data/technique-catalog.json`, showing each stable ID, terminology, editorial status, language review and practice restrictions.
- **Study Journal:** local practice notes with date, optional duration and optional technique link; records can be removed or exported to CSV.

Markdown and `data/technique-catalog.json` remain canonical read-only sources. The current technique catalogue contains candidate records; the application does not approve techniques or infer rank, certification, lineage or permission to practice. The journal is a personal study log, not an assessment record. Bookmarks, recent pages and journal entries are stored under the user's local configuration directory. No browser, WebView or network runtime is used.

## Documentation site

The handbook is built with MkDocs Material.

Requirements: Python 3.11 or newer is recommended.

~~~bash
python -m pip install -r requirements.txt
mkdocs serve
~~~

Build the static documentation site:

~~~bash
mkdocs build --strict
~~~

The generated site is written to the configured site directory.

## Recognition and status

Kungen is documented as an independent authored school and methodology. This repository does not claim that Kungen is already recognized as a separate sport, belongs to a particular federation, or holds official instructor or competition authority. Draft policies and internal standards are not state regulations or external accreditation.

## Start reading

The handbook's main navigation is defined in mkdocs.yml. Begin with the school overview and continue through the methodology, practice, curriculum, governance and safety sections.

## Contributing and license

For editorial and technical contributions, see [CONTRIBUTING.md](CONTRIBUTING.md). Licensing terms are in [LICENSE](LICENSE).
