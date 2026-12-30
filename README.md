# KUNGEN — моя рабочая тетрадь по карате

![KUNGEN](docs/uiux/hero.svg)

Я веду этот репозиторий как личную рабочую систему: собираю здесь основу карате, свои методические идеи, тренировочные заметки, справочные материалы и то, что ещё предстоит проверить. Это не федерация, не заявление о древней линии передачи и не готовая официальная программа аттестации.

**Главное здесь — практика.** Текст должен помогать понять движение, заметить ошибку и безопасно продолжить обучение. Красивое название или большой каталог сами по себе ничего не доказывают.

## С чего начать

1. [Домашняя практика и безопасность](docs/practice/home-practice.md) — что можно делать самостоятельно, а что требует зала и инструктора.
2. [Ядро KUNGEN](docs/method/okinawan-new-school-shotokan.md) — основа: kihon, kata, bunkai, kumite и этика додзё.
3. [Каталог одиночных техник](docs/method/technique-library.md) — сначала отдельное движение, затем связка.
4. [Ката и bunkai](docs/method/kata-and-bunkai.md) — форма и разбор возможных принципов.
5. [Renkei](docs/method/renkei.md) — авторские короткие учебные комбинации.
6. [Дневник практики](docs/practice/training-notes.md) — фиксировать реальные наблюдения, ошибки и следующий шаг.

Не нужно читать весь репозиторий перед тренировкой. Выбери одну тему, работай спокойно и возвращайся к заметкам после занятия.

## Основа и авторские разделы

В основе — обычный учебный круг карате: **кихон → ката и bunkai → кумитэ**, поддержанный уважением, самоконтролем и ответственностью за партнёра.

В KUNGEN также есть авторские рабочие разделы:

- **Renkei** — короткие учебные связки.
- **Kuse** — работа с вращением и сменой направления.
- **Torikomu** — шаг, постановка стоп и перенос веса.
- **Motaseta** — отдельная партнёрская область, требующая очного обучения.
- **Бамбук и минимальная амплитуда** — способы внимательнее работать с опорой и убирать лишнее движение.
- **Главный ритм** — музыкально-двигательный ориентир, а не обязательный метроном.

Авторские идеи прямо обозначаются как авторские. Исторические сведения, традиционная терминология и личные выводы не смешиваются.

## Как понимать материалы

Каталоги и программы — рабочие подборки, а не обязательный объём для каждого ученика. Количество ката или связок не является мерой мастерства. Часть страниц описывает идеи и требует практической либо инструкторской проверки. Наличие текста или схемы не подтверждает эффективность техники.

[Практический стандарт репозитория](docs/reference/practitioner-standard.md) объясняет, как здесь писать, проверять и обновлять материалы. [Дневник практики](docs/practice/training-notes.md) помогает вести собственные записи. [Карта репозитория](docs/reference/repository-map.md) показывает, где учебник, практика, исследования, дизайн и техническая инфраструктура.

## Справочные и технические разделы

- [История карате и Shotokan](docs/school/history.md) — исторический контекст с источниками и оговорками.
- [Глоссарий](docs/reference/glossary.md) — термины и их рабочие значения.
- [Источники](docs/reference/sources.md) — литература и внешние материалы.
- [Сравнительное исследование](docs/research/comparative-martial-arts-150.md) — справочная подборка, а не доказательство превосходства KUNGEN.
- [Безопасность и safeguarding](docs/safety/safeguarding.md) — принципы защиты участников.
- [Спортивный контур](docs/sport/index.md) и [дорожная карта признания](docs/recognition/recognition-roadmap.md) — отдельные проекты; их черновой статус не означает официального признания.

Дизайн, цифровой Control Center, CI и инструменты публикации — вспомогательная часть репозитория. Они должны служить учебнику, а не заслонять его.

- **Kihon (基本):** individual techniques and the foundations of movement.
- **Kata (形):** formal sequences for studying form, rhythm and principles; analysis is developed through Bunkai.
- **Kumite (組手):** partner practice with progressive access, control and safety.
- **Renkei (連係):** KUNGEN's authored grammar of combinations, with short linear forms and extended transitions. The catalogue contains 50 short forms and 50 extended forms; existing F/X identifiers are retained. Combinations do not replace Kihon or Kata.
- **Kuse:** an authored study lineage of rotational sequences.
- **Torikomu:** an authored system of steps, foot placement and weight transfer.
- **Motaseta:** an authored field for throwing culture, falling and safe partner practice.

Материалы написаны в Markdown. Чтобы собрать локальную версию, установи зависимости из `requirements.txt` и выполни:

## Japanese name and terminology

The official brand spelling is **KUNGEN**. Its katakana form is **クンゲン**, a phonetic rendering of the authored name, not a Japanese word with a claimed dictionary meaning. The discipline itself uses the established term Karate-dō / 空手道. Unverified kanji are not used as an official logo or translation of the name.

~~~
python -m pip install -r requirements.txt
python tools/build_offline.py
```

Результат появится в `dist/offline` и `dist/kungen-offline.zip`.

## Статус и границы

KUNGEN — авторская работа в развитии. Здесь могут быть черновики, исследования, схемы, упражнения и предложения. Официальный статус, спортивное признание, квалификации инструкторов и результаты независимой проверки указываются только при наличии реальных документов.

Личная практика дома остаётся бесконтактной. Броски, падения, подсечки, удушающие действия, болевые воздействия и свободный спарринг не осваиваются по тексту в одиночку. Для партнёрской работы нужны согласие, подходящий зал, подготовка и квалифицированный надзор.

Исходная лицензия текстов и кода — Apache License 2.0. Название KUNGEN и фирменная символика не становятся свободными для использования только в силу лицензии.
