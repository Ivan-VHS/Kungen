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

## Принципы редакции

1. Сначала объяснение и контекст, затем классификация, затем практика.
2. Авторские положения отделяются от истории карате и общепринятой терминологии.
3. Техника описывается с ясными границами применимости и рисками.
4. Опасные бросковые и удушающие действия не превращаются в пошаговые домашние инструкции.
5. Ни один текст не заменяет очную проверку преподавателем.
6. Пояса, баллы и игровые механики не являются смысловым центром Kungen.
7. Уважение, самоконтроль и безопасность партнёра важнее результата упражнения.

## Статус

**Foundation / Draft methodology.** Репозиторий содержит базовую редакцию концепции, методическую структуру, учебную карту и цифровой учебник. Это не заявление о признанной федерацией линии передачи и не сертифицированная программа аттестации.

Исходная лицензия репозитория — Apache License 2.0. Название Kungen, эмблема и фирменная символика не становятся свободными для использования только в силу лицензии на тексты и код.


## Управление и спортивное развитие

Текущий курс — развитие KUNGEN как авторской школы и методики внутри признанного вида спорта «карате». Пакет пилотных мероприятий имеет статус **draft** и ограничен бесконтактными форматами для взрослых 18+; он не устанавливает официальные правила соревнований, не создаёт государственные квалификации и не означает членство в федерации или признание KUNGEN как отдельного вида спорта.

- [Карта соответствия и текущих доказательств](CONFORMANCE.md)
- [Пилотный спортивный пакет KUNGEN — проект внутренних неофициальных форматов 18+](docs/sport/index.md)
- [Дорожная карта спортивного признания](docs/recognition/recognition-roadmap.md)
- [Матрица соответствия и доказательств](docs/recognition/conformance-matrix.md)
- [Проект устава управления](docs/governance/governance-charter.md)
- [Управление изменениями и ратификация](docs/governance/change-control.md)
- [Каркас правил соревнований](docs/rules/competition-framework.md)
- [Безопасность и safeguarding](docs/safety/safeguarding.md)
- [Компетенции инструкторов и судей](docs/education/competency-framework.md)

Машиночитаемый статус документов находится в `data/governance/readiness.json`; CI проверяет соответствие реестра YAML-frontmatter документов.

## Дополнительные функциональные модули

- [Пятиосие KUNGEN](docs/school/five-functional-pillars.md) — пять неперсонифицированных функциональных опор методики.
- [«Кромка океана» и хвойная тропа](docs/method/shoreline-and-conifer.md) — пляжная практика и природоведческая линия.
- [Kumite — ритм-контур и опорное давление](docs/method/kumite-pressure-rhythm.md) — два авторских формата партнёрской координации.
- [Контур решимости](docs/method/resolve-control.md) — ясное намерение, короткая линия, собранная защита и торможение.

## Polyglot Native

Optional native interop module: [ABI, build instructions and project-specific boundaries](modules/polyglot-native/README.md) · [C ABI header](modules/polyglot-native/include/ivhs_polyglot.h) · [smoke test](modules/polyglot-native/tests/polyglot_smoke.c).
