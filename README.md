# Kungen: Karate School and Methodology Handbook

> **Product experience:** [IVHS Modern Product System 2027](docs/IVHS_MODERN_PRODUCT_SYSTEM_2027.md)

> **Design system:** [Shared IVHS design system](design-system/README.md) · [Color](design-system/IVHS_COLOR_SYSTEM_V1.md) · [Typography](design-system/TYPOGRAPHY_SYSTEM_V1.md)


> **Experience system:** [IVHS Design System 2027](https://github.com/Ivan-VHS/Reaper/blob/chore/ivhs-experience-system-2026-12/docs/IVHS_DESIGN_SYSTEM_2027.md) · [Local product profile](docs/IVHS_EXPERIENCE_PROFILE.md)

> Карта проектов: [единый каталог проектов Ivan-VHS](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_INDEX.md).
> **Unified experience:** [IVHS Unified Experience 2027](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVHS_UNIFIED_EXPERIENCE_2027.md)

> **Design convergence:** [IVHS Visual Convergence 2027](https://github.com/Ivan-VHS/Reaper/blob/main/docs/PORTFOLIO_DESIGN_CONVERGENCE_2027.md) · [Product naming](https://github.com/Ivan-VHS/Reaper/blob/main/docs/PRODUCT_NAMING_STANDARD.md)

**Unified UI/UX 2026:** shared components, accessibility and motion contract; [50-pattern product UX specification](docs/UTKA_UNIFIED_UI_UX_2026.md) (design inventory, not an implementation-status claim). The generated handbook now loads a shared 2027 visual adapter for navigation, search, reading surfaces, catalogues, tables, callouts and controls; see [Handbook Visual System 2027](docs/design/IVHS_HANDBOOK_VISUAL_SYSTEM_2027.md).

![KUNGEN — visual concept board](docs/uiux/concept-board.svg)

> **Visual concept:** [Open board](docs/uiux/concept-board.svg) · [Refresh specification](docs/uiux/CONCEPT_REFRESH_2026.md) — concept reference, not a live build screenshot.

## About Kungen

Kungen is an authored, neo-modern Okinawan Shotokan school and teaching framework. Shotokan forms its technical and educational foundation; additional methods and training modules are documented as extensions rather than claims of an ancient lineage.

## What the handbook contains

- School identity, principles and historical context.
- A structured technical curriculum for kihon, combinations, kata and bunkai.
- Kumite, movement, distance management and adaptive training methods.
- Lesson design, class formats, assessment and instructor development.
- Home-practice guidance, safety and safeguarding.
- Governance, document control and a roadmap for external recognition.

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
