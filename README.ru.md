# Kungen — школа, методика и цифровой учебник

<!-- README_LANGUAGE_SWITCHER -->
**Языки:** [English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)
<!-- /README_LANGUAGE_SWITCHER -->

![KUNGEN — Okinawan New-School Shotokan method and digital textbook](docs/uiux/hero.svg)
## Repository map

Compact navigation by function; all source paths remain unchanged.

- **Method + training:** [training/](training/) · [slices/](slices/) · [data/](data/) · [research/](research/)
- **Publication + assets:** [docs/](docs/) · [assets/](assets/) · [templates/](templates/) · [design-system/](design-system/)
- **Digital surfaces:** [control-center/](control-center/) · [mini-apps/](mini-apps/)
- **Verification:** [tests/](tests/)
- **Tooling:** [.github/](.github/) · [scripts/](scripts/) · [tools/](tools/)
- **Release + governance:** [integrations/](integrations/) · [distribution/](distribution/) · [audit/](audit/) · [.architecture/](.architecture/) · [.ecosystem/](.ecosystem/) · [.vhs/](.vhs/)
## Локальная установка материалов

Для локальной копии цифрового учебника и отдельных материалов используй пакетный установщик из корня репозитория:

```sh
python .ivhs-package-manager/installer.py
python .ivhs-package-manager/installer.py list
python .ivhs-package-manager/installer.py install kungen-handbook --target ~/Applications/Kungen
python .ivhs-package-manager/installer.py verify --target ~/Applications/Kungen
```

Путь пользовательской установки: `~/Applications/Kungen/kungen-handbook`. Установщик переносит выбранные материалы в пользовательский каталог и не запускает программы автоматически. Дополнительные ID смотри в [каталоге пакетов](.ivhs-package-manager/catalog.json); полная процедура — в [руководстве установщика](.ivhs-package-manager/README.md).

[GitHub Releases](https://github.com/Ivan-VHS/Kungen/releases) — опубликованные установочные архивы появятся только после отдельной публикации совместимого пакета.

## Устройство школы

- **Кихон (基本)** — отдельная техника и основа движения.
- **Ката (形)** — формализованная последовательность для изучения формы, ритма и принципов; её разбор ведётся через bunkai.
- **Кумитэ (組手)** — партнёрская работа с постепенным допуском и контролем.
- **Renkei (連係)** — действующая авторская грамматика комбинаций KUNGEN: короткие линейные формы и расширенные переходы; прежние F/X-идентификаторы сохранены.
- **Каталог Renkei** — 50 коротких линейных и 50 расширенных учебных форм; полные последовательности и индекс связок ведутся раздельно.
- **Kuse** — авторская генеалогия вращательных последовательностей.
- **Torikomu** — авторская система шагов, постановки стоп и переноса веса.
- **Motaseta** — авторская область бросковой культуры, падений и безопасной партнёрской работы.

Приоритет школы: **сначала широкий и качественный словарь отдельных техник, затем отобранная библиотека Renkei**. Связки не заменяют Kihon и Kata. Расширенные формы не превращают каждую комбинацию в обязательный боевой сценарий.

## Японское имя и терминология

Официальное написание бренда — **KUNGEN**. Фонетическая запись на катакане — **クンゲン**; это передача звучания авторского имени, а не японское слово с заявленным словарным значением. Для самой дисциплины используется корректное обозначение Karate-dō / 空手道. Непроверенные кандзи не используются как официальный логотип или перевод имени.

## Навигация по учебнику

- [Единый стандарт: Okinawan New-School Shotokan Kungen](docs/method/okinawan-new-school-shotokan.md) — главный норматив школы для методики, терминологии и допуска.

- [Идентичность и основание школы](docs/school/identity.md)
- [Додзё-кун Kungen](docs/school/dojo-kun.md)
- [Plague Flyte — единый методический стандарт качества](docs/school/plague-flyte-standard.md) — неперсонифицированный авторский стандарт качества движения и преподавания; традиционная триада SHIN–GI–TAI используется внутри него как вспомогательная педагогическая оптика.
- [Историческая основа Окинавы и Shotokan](docs/school/history.md)
- [Визуальная система и эмблема](docs/design/visual-identity.md)
- [KUNGEN — SYSTEM SPECIFICATION v2.0](docs/design/brand-system-spec-v2.md) — действующий брендбук: Violet / Grey / White / Raven Black, Point Field и Prism Facets.
- [KUNGEN QUIET PRISM — авторский графический язык](docs/design/kungen-quiet-prism.md) — оригинальная геометрическая система, иллюстрационные стили и графические компоненты.
- [Редакционная архитектура и полный прикладной графический пакет v2.1](docs/design/editorial-and-graphic-applications.md) — единые шаблоны видео, учебных карточек, расписания, афиш, сертификатов, навигации додзё и формы.
- [KUNGEN Visual OS — Structural Inversion v1.0](docs/design/kungen-semiuzor-editorial-system.md) — медиаязык YouTube, шаблоны KATA/BUNKAI/MOKUSO, монтаж, звук, редакционный голос и контроль выпуска.
- [KUNGEN horizontal wordmark](docs/assets/identity/kungen-wordmark-horizontal.svg) · [Avatar](docs/assets/identity/kungen-avatar.svg) · [Gi patch](docs/assets/identity/kungen-gi-patch.svg)
- [Video cover](docs/assets/editorial/kungen-video-cover-template.svg) · [Lesson card](docs/assets/editorial/lesson-card-template.svg) · [Schedule board](docs/assets/editorial/schedule-board-template.svg) · [Event poster](docs/assets/editorial/event-poster-template.svg) · [Certificate](docs/assets/editorial/certificate-template.svg) · [Dojo wayfinding](docs/assets/environment/dojo-wayfinding-template.svg)
- [KUNGEN channel banner master](docs/assets/editorial/kungen-channel-banner.svg) — широкая обложка канала в действующей палитре.
- [KUNGEN Visual Board v2.0](docs/assets/editorial/kungen-brandboard-v2.svg) — векторный обзор палитры, основного знака, точечной и призматической систем.
- [KATA thumbnail](docs/assets/editorial/kungen-thumbnail-kata.svg) · [BUNKAI thumbnail](docs/assets/editorial/kungen-thumbnail-bunkai.svg) · [MOKUSO thumbnail](docs/assets/editorial/kungen-thumbnail-mokuso.svg) · [Video lower third](docs/assets/editorial/kungen-video-lower-third.svg) — специализированные медиамастера.
- [KUNGEN Quiet Cover Template](docs/assets/editorial/kungen-quiet-cover-template.svg) — образец редакционной обложки серии.
- [Полная методология Kungen — Пустота и Бамбук](docs/method/core-methodology.md)
- [Архитектура метода](docs/method/architecture.md)
- [Каталог одиночных техник](docs/method/technique-library.md)
- [Единый стандарт Kihon / Renkei / Kata / Bunkai / Kumite](docs/method/technique-system.md)
- [Визуальный атлас техники и связок](docs/method/visual-technique-atlas.md) — полнофигурные анатомические иллюстрации; палочные силуэты запрещены.
- [Стандарт полнофигурной иллюстрации человека](docs/design/HUMAN_ILLUSTRATION_STANDARD_V1.md) — требования к анатомии, рисунку и проверке технических поз.
- [Лист полнофигурных персонажей KUNGEN](docs/assets/techniques/kungen-character-concept-sheet.svg) — шесть согласованных поз для учебных материалов.
- [Ката и bunkai](docs/method/kata-and-bunkai.md)
- [Архив: прежнее название Renkei](docs/method/feathers.md)
- [Каталог 100 связок Renkei](docs/method/combination-catalog.md) — 50 коротких линейных и 50 расширенных форм; [машинный индекс](data/renkei-index.json).
- [Адаптивное тайдзюцу](docs/method/adaptive-taijutsu.md) — чтение движения, экономия усилия, maai и методика расширенных форм.
- [Selective Combat Synthesis](docs/method/selective-combat-synthesis.md) — протокол отбора и адаптации принципов внешних систем.
- [Сравнительный анализ 150 боевых систем](docs/research/comparative-martial-arts-150.md) — единая матрица и границы выводов.
- [Пять предельных условий KUNGEN](docs/method/five-boundary-conditions.md) — пять авторских бесконтактных этюдов: граница, проверка сигнала, обзор, автономия и ресурс.
- [KUNGEN-18 — учебные формы](docs/method/kungen-18-forms.md) — 18 авторских принципов, 36 учебных форм и 18 координационных этюдов.
- [Метод бамбука](docs/method/bamboo-principle.md) — тихая стойка, минимальная амплитуда, короткий шаг, бамбуковая ось и игольчатое внимание.
- [Контур мягкой силы KUNGEN](docs/method/soft-power-contour.md) — авторская ветвь мягкого перехода, краткой технической собранности и дыхания.
- [Plague Flyte: средняя дистанция и 50 расширенных форм](docs/method/plague-flyte-midrange.md) — комментарии к X-01—X-50 и сравнительная методика средней дистанции.
- [Kuse](docs/method/kuse.md)
- [Maai, taisabaki и инициатива](docs/method/maai-and-initiative.md)
- [Torikomu](docs/method/torikomu.md)
- [Motaseta и борьба](docs/method/motaseta.md)
- [Кумитэ и ведение поединка](docs/method/kumite.md)
- [Mono no aware](docs/philosophy/mono-no-aware.md)
- [Практический комплекс упражнений](docs/practice/practical-complex.md) — пять блоков: тихая стойка, Бамбук и Игла, минимальная амплитуда, короткое перемещение и восстановление.
- [Домашняя практика](docs/practice/home-practice.md)
- [Учебная карта](docs/curriculum/learning-map.md)
- [Годовая программа Kungen на 52 недели](docs/curriculum/annual-program.md) — сжатый учебный маршрут, возрастные траектории, недельный ритм и контроль компетенций.
- [12-недельный вводный цикл](docs/curriculum/12-week-plan.md)
- [Глоссарий](docs/reference/glossary.md)
- [Источники и редакционные примечания](docs/reference/sources.md)
- [KUNGEN-18 — принципы](docs/method/kungen-18-principles.md) — восемнадцать авторских принципов, встроенных в этику и методику школы.
- [Десять осей качества KUNGEN](docs/method/ten-quality-axes.md) — десять неперсонифицированных критериев наблюдения и коррекции.
- [Учебный цикл KUNGEN-18 на 18 недель](docs/curriculum/kungen-18-week-cycle.md) — дополнительная программа с адаптациями для детей, подростков и взрослых.
- [Визуальная система KUNGEN QUIET PRISM](docs/design/kungen-quiet-prism.md) — атлас мотивов и графическая система, согласованная с палитрой v2.0.
- [Реестр интеграции материалов](docs/reference/material-integration.md)
- [Единый стандарт документации](docs/UNIFIED_DOCUMENTATION_STANDARD.md)
- [Контроль документации](docs/DOCUMENTATION_CONTROL.md)
- [Стандарт уплотнения документации](docs/DOCUMENTATION_COMPRESSION_STANDARD.md)

## Онлайн- и офлайн-учебник

Материалы написаны в Markdown и являются первичным источником истины. Из них собирается веб-учебник с локальным поиском. Для чтения без сети установи зависимости из `requirements.txt` и выполни:

```sh
python tools/build_offline.py
```

Результат появится в `dist/offline` и в архиве `dist/kungen-offline.zip`. После распаковки открой `index.html`.


## Авторская номенклатура

- [Стандарт авторской номенклатуры KUNGEN](docs/reference/naming-standard.md).
- [Семиузор KUNGEN](docs/design/editorial-and-graphic-applications.md) — собственная семипольная модель подачи учебных материалов.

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


## Product core audit

The selected main-application modules, observed implementation status, source paths and productization gates are recorded in [PRODUCT_CORE_AUDIT_V1.json](product-core/PRODUCT_CORE_AUDIT_V1.json). The manifest is an audited selection and integration contract; its status labels do not claim runtime or release verification.
