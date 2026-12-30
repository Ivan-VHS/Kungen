## KUNGEN brandbook v3.0\n\nThe current identity standard is [docs/design/brand-system-spec-v3.md](docs/design/brand-system-spec-v3.md); the design tokens are in [data/brand-tokens.json](data/brand-tokens.json).\n\n---\n\n# Kungen — System Control Center

Open the interactive navigator at [control-center/](control-center/). Its local validation entry point is `control-center/validate.py`.

Единая навигация по curriculum, kihon, kata, bunkai, kumite, Renkei, учебным материалам, оцениванию, governance и редакционным графическим ресурсам. Исторические факты отделены от авторских разработок.

## Запуск

Из корня репозитория: `python -m http.server 8080 --directory control-center`

Откройте `http://localhost:8080`.

## Проверка

`python control-center/validate.py`

## Главное приложение

**KUNGEN Digital Handbook** — `docs/index.md`

Главная учебная и навигационная поверхность школы; offline edition собирается отдельным build tool.

## Слои проекта

### Системные приложения

- **Digital Handbook Index** — `docs/index.md`: Главная точка навигации по учебнику. [primary]
- **Offline Handbook Builder** — `tools/build_offline.py`: Сборка локальной версии учебника. [tool]

### Вспомогательные приложения

- **Governance Validator** — `tools/validate_governance.py`: Проверка управления и readiness-данных. [tool]
- **Technique Catalogue** — `data/technique-catalog.json`: Машиночитаемый каталог техники. [docs]
- **Readiness Records** — `data/governance/readiness.json`: Данные готовности и допуска. [docs]

### Системы и подсистемы

- **Method System** — `docs/method`: Kihon, kata, bunkai, kumite и авторские технические блоки. [docs]
- **Curriculum System** — `docs/curriculum`: Циклы, учебные карты и программы. [docs]
- **School Governance** — `docs/governance`: Управление изменениями и передача знаний. [docs]
- **Technique Catalogue** — `data/technique-catalog.json`: Структурированный реестр техники. [docs]

### Фреймворки и учебные контракты

- **Competency Framework** — `docs/education/competency-framework.md`: Критерии компетенций и прогрессии. [docs]
- **Readiness Schema** — `data/schemas/readiness.schema.json`: Структура допуска и readiness. [docs]
- **Method Architecture** — `docs/method/architecture.md`: Связи разделов учебной системы. [docs]
- **Conformance Standard** — `CONFORMANCE.md`: Требования проверки материалов. [docs]

### Графика и дизайн

- **Visual Identity** — `docs/design/visual-identity.md`: Норматив визуальной идентичности. [docs]
- **KUNGEN Brandboard** — `docs/assets/editorial/kungen-brandboard-v3.svg`: Векторный обзор визуальной системы. [docs]
- **KUNGEN Mark** — `docs/assets/identity/kungen-mark.svg`: Основной векторный знак школы. [docs]
- **Lesson Card Template** — `docs/assets/editorial/lesson-card-template.svg`: Шаблон учебной карточки. [docs]

### Остальные программные и редакционные слои

- **Structured Data** — `data`: Каталоги, governance records и схемы. [docs]
- **Editorial Templates** — `templates`: Шаблоны публикаций и учебных материалов. [docs]
- **Documentation Site** — `mkdocs.yml`: Конфигурация цифрового учебника. [tool]
- **GitHub Workflows** — `.github/workflows`: Проверка документации и публикация handbook. [tool]

## Definition of done

Наличие пути в каталоге не означает полной реализации. Готовность подтверждается согласованными кодом, тестами, документацией, совместимостью и CI evidence. Контентные материалы, инструменты публикации и документационные контракты маркируются отдельно.
