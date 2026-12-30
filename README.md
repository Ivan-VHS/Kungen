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

## Native offline reader

Launch the native Tk/ttk reader from the repository root:

~~~bash
python -m pip install -r requirements.txt
python kungen_app.py
~~~

The reader loads its section tree from `mkdocs.yml`, searches the local `docs/**/*.md` corpus, and stores bookmarks and recent-reading state in the user's local configuration directory. It is read-only: Markdown remains the canonical source and no browser/WebView runtime is used.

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


## Market, enterprise and growth strategy

See the [2027 market positioning, enterprise packaging, SaaS fit, SEO and 90-day growth plan](docs/GROWTH_VISIBILITY_PLAYBOOK_2026.md). It distinguishes current capabilities from commercial roadmap items and defines measurable adoption goals.


## Product site and market operations

- **Public product page source:** [product-site/index.html](product-site/index.html)
- **Quick start, team evaluation and alternatives:** [product-site/guides/](product-site/guides/)
- **Market, demo and enterprise runbook:** [marketing/GO_TO_MARKET_SYSTEM.md](marketing/GO_TO_MARKET_SYSTEM.md)
- **Privacy-safe CRM import template:** [marketing/crm/lead-import-template.csv](marketing/crm/lead-import-template.csv)
- **Search and growth strategy:** [docs/GROWTH_VISIBILITY_PLAYBOOK_2026.md](docs/GROWTH_VISIBILITY_PLAYBOOK_2026.md)

The product site is a static source in this repository. Its quality workflow checks titles, descriptions, headings, structured data, local links and accessibility basics. After this change is merged, enable **Settings → Pages → Build and deployment → Source: GitHub Actions** to publish it. Verify the generated Pages URL before adding canonical URLs, a sitemap or a custom domain. The CRM template contains pseudonymous IDs only; keep contact data in an approved CRM, not in Git.
