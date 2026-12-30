# KUNGEN — окінавська методика New-School Shotokan

<!-- README_LANGUAGE_SWITCHER -->
**Мови:** [English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)
<!-- /README_LANGUAGE_SWITCHER -->

![KUNGEN — Okinawan New-School Shotokan method and digital textbook](docs/uiux/hero.svg)

**Авторська школа карате, методика та цифровий підручник.**

KUNGEN організовує практику, термінологію й навчальні матеріали навколо Kihon, Kata, Bunkai, Kumite та авторської програми Renkei. У матеріалах відокремлено усталену термінологію карате від понять, створених у KUNGEN, а також зафіксовано поточний статус і межі методики — без подання її як зовнішньо сертифікованого стандарту.

## Структура репозиторію

- **Методика й тренування:** [training/](training/) · [slices/](slices/) · [data/](data/) · [research/](research/)
- **Публікації та assets:** [docs/](docs/) · [assets/](assets/) · [templates/](templates/) · [design-system/](design-system/)
- **Цифрові поверхні:** [control-center/](control-center/) · [mini-apps/](mini-apps/)
- **Перевірка:** [tests/](tests/)
- **Інструменти:** [.github/](.github/) · [scripts/](scripts/) · [tools/](tools/)
- **Релізи й управління:** [integrations/](integrations/) · [distribution/](distribution/) · [audit/](audit/) · [.architecture/](.architecture/) · [.ecosystem/](.ecosystem/) · [.vhs/](.vhs/)

## Структура методики

- **Kihon (基本):** окремі техніки та основи руху.
- **Kata (形):** формалізовані послідовності для вивчення форми, ритму й принципів; аналіз розвивається через Bunkai.
- **Kumite (組手):** партнерська практика з поступовим допуском, контролем і безпекою.
- **Renkei (連係):** авторська граматика комбінацій KUNGEN із короткими лінійними формами та розширеними переходами. Каталог містить 50 коротких і 50 розширених форм; попередні F/X-ідентифікатори збережено. Комбінації не замінюють Kihon чи Kata.
- **Kuse:** авторський напрям дослідження обертальних послідовностей.
- **Torikomu:** авторська система кроків, постановки стоп і перенесення ваги.
- **Motaseta:** авторська сфера культури кидків, падінь і безпечної партнерської практики.

Навчальний пріоритет — **спочатку широкий і якісний словник окремих технік, потім відібрана бібліотека Renkei**. Розширені форми не перетворюють кожну комбінацію на обов'язковий бойовий сценарій.

## Японська назва й термінологія

Офіційне написання бренду — **KUNGEN**. Катаканою — **クンゲン**; це фонетичне відтворення авторської назви, а не японське слово із заявленим словниковим значенням. Для самої дисципліни використовується усталене позначення Karate-dō / 空手道. Неперевірені кандзі не застосовуються як офіційний логотип або переклад назви.

## Підручник і документація методики

Markdown-підручник є основним джерелом змісту. Він охоплює ідентичність школи, принципи тренування, технічні матеріали, навчальну програму, візуальні стандарти, дослідницькі нотатки та управління.

### Ідентичність школи й стандарти методики

- [Okinawan New-School Shotokan KUNGEN](docs/method/okinawan-new-school-shotokan.md) — головний стандарт методики, термінології, практики й допуску.
- [Ідентичність школи](docs/school/identity.md) · [KUNGEN Dōjō-kun](docs/school/dojo-kun.md)
- [Стандарт якості Plague Flyte](docs/school/plague-flyte-standard.md) — авторський неперсоніфікований стандарт якості руху й викладання; SHIN–GI–TAI використовується як допоміжна педагогічна оптика.
- [Історична основа: Окінава та Shotokan](docs/school/history.md)

### Бібліотека технік і практика

- [Основна методологія — Порожнеча і Бамбук](docs/method/core-methodology.md)
- [Архітектура методики](docs/method/architecture.md) · [Бібліотека технік](docs/method/technique-library.md)
- [Система Kihon / Renkei / Kata / Bunkai / Kumite](docs/method/technique-system.md)
- [Kata та Bunkai](docs/method/kata-and-bunkai.md) · [Kumite й ведення поєдинку](docs/method/kumite.md)
- [Каталог 100 форм Renkei](docs/method/combination-catalog.md) — 50 коротких лінійних і 50 розширених форм; див. [машинний індекс](data/renkei-index.json).
- [Архів попередньої назви Renkei](docs/method/feathers.md)
- [Adaptive Taijutsu](docs/method/adaptive-taijutsu.md) — читання руху, економія зусиль, maai та методика розширених форм.
- [Selective Combat Synthesis](docs/method/selective-combat-synthesis.md) — протокол відбору й адаптації принципів зовнішніх систем.
- [П'ять граничних умов KUNGEN](docs/method/five-boundary-conditions.md) — п'ять безконтактних етюдів: межа, перевірка сигналу, огляд, автономія та ресурс.
- [Форми KUNGEN-18](docs/method/kungen-18-forms.md) — 18 авторських принципів, 36 навчальних форм і 18 координаційних вправ.
- [Принцип бамбука](docs/method/bamboo-principle.md) · [Контур м'якої сили](docs/method/soft-power-contour.md)
- [Plague Flyte: середня дистанція та 50 розширених форм](docs/method/plague-flyte-midrange.md) — коментарі до X-01–X-50 і порівняльна методика середньої дистанції.
- [Kuse](docs/method/kuse.md) · [Maai, taisabaki та ініціатива](docs/method/maai-and-initiative.md)
- [Torikomu](docs/method/torikomu.md) · [Motaseta та боротьба](docs/method/motaseta.md)
- [Mono no aware](docs/philosophy/mono-no-aware.md)
- [Практичний комплекс вправ](docs/practice/practical-complex.md) · [Домашня практика](docs/practice/home-practice.md)

### Навчальна програма й довідники

- [Навчальна карта](docs/curriculum/learning-map.md)
- [Річна програма KUNGEN на 52 тижні](docs/curriculum/annual-program.md) — навчальний маршрут, вікові траєкторії, тижневий ритм і контроль компетенцій.
- [Вступний 12-тижневий цикл](docs/curriculum/12-week-plan.md)
- [Принципи KUNGEN-18](docs/method/kungen-18-principles.md) — 18 авторських принципів, інтегрованих в етику й методику школи.
- [Десять осей якості KUNGEN](docs/method/ten-quality-axes.md) — десять неперсоніфікованих критеріїв спостереження та корекції.
- [18-тижневий цикл KUNGEN-18](docs/curriculum/kungen-18-week-cycle.md) — додаткова програма з адаптаціями для дітей, підлітків і дорослих.
- [Глосарій](docs/reference/glossary.md) · [Джерела й редакційні примітки](docs/reference/sources.md)
- [Реєстр інтеграції матеріалів](docs/reference/material-integration.md)

### Візуальна ідентичність та редакційна система

- [Візуальна ідентичність та емблема](docs/design/visual-identity.md)
- [KUNGEN System Specification v2.0](docs/design/brand-system-spec-v2.md) — чинний брендбук: Violet / Grey / White / Raven Black, Point Field і Prism Facets.
- [KUNGEN Quiet Prism](docs/design/kungen-quiet-prism.md) — авторська геометрична візуальна мова, стилі ілюстрацій і графічні компоненти.
- [Редакційна архітектура та графічні застосування v2.1](docs/design/editorial-and-graphic-applications.md) — шаблони відео, навчальних карток, розкладу, афіш, сертифікатів, навігації dojo й форми.
- [KUNGEN Visual OS — Structural Inversion v1.0](docs/design/kungen-semiuzor-editorial-system.md) — медіамова YouTube, шаблони KATA/BUNKAI/MOKUSO, монтаж, звук, редакційний голос і контроль випуску.
- [Стандарт повнофігурної ілюстрації людини](docs/design/HUMAN_ILLUSTRATION_STANDARD_V1.md) — вимоги до анатомії, малюнка й перевірки поз.
- [Концепт-лист повнофігурних персонажів](docs/assets/techniques/kungen-character-concept-sheet.svg) — шість узгоджених поз для навчальних матеріалів.
- Айдентика: [горизонтальний wordmark](docs/assets/identity/kungen-wordmark-horizontal.svg) · [аватар](docs/assets/identity/kungen-avatar.svg) · [нашивка gi](docs/assets/identity/kungen-gi-patch.svg)
- Редакційні assets: [відеообкладинка](docs/assets/editorial/kungen-video-cover-template.svg) · [картка уроку](docs/assets/editorial/lesson-card-template.svg) · [дошка розкладу](docs/assets/editorial/schedule-board-template.svg) · [афіша події](docs/assets/editorial/event-poster-template.svg) · [сертифікат](docs/assets/editorial/certificate-template.svg) · [навігація dojo](docs/assets/environment/dojo-wayfinding-template.svg)
- Майстри й thumbnails: [банер каналу](docs/assets/editorial/kungen-channel-banner.svg) · [Visual Board v2](docs/assets/editorial/kungen-brandboard-v2.svg) · [KATA thumbnail](docs/assets/editorial/kungen-thumbnail-kata.svg) · [BUNKAI thumbnail](docs/assets/editorial/kungen-thumbnail-bunkai.svg) · [MOKUSO thumbnail](docs/assets/editorial/kungen-thumbnail-mokuso.svg) · [video lower third](docs/assets/editorial/kungen-video-lower-third.svg) · [Quiet Cover](docs/assets/editorial/kungen-quiet-cover-template.svg)

## Онлайн- та офлайн-підручник

Markdown-файли є основним джерелом істини. Репозиторій збирає з них вебпідручник із локальним пошуком. Щоб створити офлайн-версію, встанови залежності з `requirements.txt` і виконай:

```sh
python tools/build_offline.py
```

Результат буде в `dist/offline` і в архіві `dist/kungen-offline.zip`. Після розпакування відкрий `index.html`.

## Авторська номенклатура

- [Стандарт авторської номенклатури KUNGEN](docs/reference/naming-standard.md)
- [Семипольова редакційна модель KUNGEN](docs/design/editorial-and-graphic-applications.md) — авторська модель подання навчальних матеріалів.

## Редакційні принципи

1. Спершу пояснення й контекст, потім класифікація, після цього практика.
2. Авторські поняття відокремлюються від історії карате та усталеної термінології.
3. Техніки описуються з чіткими межами застосування й ризиками.
4. Ризиковані кидки й задушливі прийоми не перетворюються на покрокові домашні інструкції без нагляду.
5. Жоден текст не замінює очної перевірки кваліфікованим викладачем.
6. Пояси, бали й ігрові механіки не є центром методики.
7. Повага, самоконтроль і безпека партнера важливіші за результат вправи.

## Безпека та межі

KUNGEN — авторська методика й підручник, а не твердження про визнання федерацією, офіційний змагальний статус або сертифікацію інструкторів. Ризикована партнерська робота потребує належного простору, поступового навчання та очного нагляду кваліфікованого викладача. Безпека й контроль важливіші за бали чи гейміфікацію.

## Статус проєкту та ліцензування

**Foundation / Draft methodology.** Репозиторій містить базову концепцію, структуру методики, навчальну карту й цифровий підручник. Це не заява про визнану федерацією лінію передачі традиції або сертифіковану програму атестації.

Матеріали вихідного коду репозиторію поширюються за Apache License 2.0. Назва KUNGEN, емблема й брендова символіка не стають вільними для повторного використання лише через ліцензію на код і тексти.

## Управління та спортивний розвиток

Поточний напрям — розвиток KUNGEN як авторської школи й методики в межах визнаного виду спорту «карате». Пакет пілотних заходів має статус **draft** і обмежений безконтактними форматами для дорослих 18+. Він не встановлює офіційних правил змагань, державних кваліфікацій, членства у федерації чи визнання KUNGEN окремим видом спорту.

- [Відповідність і поточні докази](CONFORMANCE.md)
- [Пілотний спортивний пакет KUNGEN](docs/sport/index.md) — проєкт внутрішніх неофіційних форматів для дорослих 18+.
- [Дорожня карта спортивного визнання](docs/recognition/recognition-roadmap.md)
- [Матриця відповідності та доказів](docs/recognition/conformance-matrix.md)
- [Проєкт статуту управління](docs/governance/governance-charter.md)
- [Контроль змін і ратифікація](docs/governance/change-control.md)
- [Каркас правил змагань](docs/rules/competition-framework.md)
- [Безпека та safeguarding](docs/safety/safeguarding.md)
- [Компетенції інструкторів і суддів](docs/education/competency-framework.md)

Машиночитаний статус документів зберігається в `data/governance/readiness.json`; CI перевіряє відповідність реєстру YAML frontmatter документів.

## Додаткові функціональні модулі

- [П'ять стовпів KUNGEN](docs/school/five-functional-pillars.md) — п'ять неперсоніфікованих функціональних основ методики.
- [Узбережжя та хвойна стежка](docs/method/shoreline-and-conifer.md) — практика на березі й природознавча лінія.
- [Kumite: ритм-контур і опорний тиск](docs/method/kumite-pressure-rhythm.md) — два авторські формати партнерської координації.
- [Контур рішучості](docs/method/resolve-control.md) — ясний намір, коротка лінія, зібраний захист і гальмування.

## Product core audit

Відібрані модулі основного застосунку, спостережуваний стан реалізації, шляхи вихідного коду й productization gates записані в [PRODUCT_CORE_AUDIT_V1.json](PRODUCT_CORE_AUDIT_V1.json). Маніфест є перевіреним контрактом відбору й інтеграції; його статуси не означають runtime- або release-верифікації.

## Встановлення та релізи

Встановлення пакета handbook із кореня репозиторію:

```sh
python .ivhs-package-manager/installer.py
python .ivhs-package-manager/installer.py list
python .ivhs-package-manager/installer.py install kungen-handbook --target ~/Applications/Kungen
python .ivhs-package-manager/installer.py verify --target ~/Applications/Kungen
```

Шлях користувацького встановлення — `~/Applications/Kungen/kungen-handbook`. Інсталятор копіює вибрані матеріали до каталогу користувача й не запускає програми автоматично. ID пакетів наведені в [каталозі пакетів](.ivhs-package-manager/catalog.json) і [інструкції інсталятора](.ivhs-package-manager/README.md).

[GitHub Releases](https://github.com/Ivan-VHS/Kungen/releases) міститиме архіви після окремої публікації сумісного пакета.
