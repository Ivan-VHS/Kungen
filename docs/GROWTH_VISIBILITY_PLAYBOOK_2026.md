# KUNGEN — поисковая видимость, доверие и развитие учебной методики

**Назначение:** сделать учебные материалы доступными и понятными, сохраняя точность терминологии и честно обозначая авторские элементы. Это план развития, а не утверждение о росте трафика или признании методики.

## Позиционирование
An author-developed Okinawan New-School Shotokan training method and digital handbook organized around Kihon, Kata, Bunkai, Kumite and the authored Renkei curriculum.

**Аудитория:** karate students, instructors, martial-arts researchers and readers seeking structured explanations of technique, kata application and training progressions.

**Поисковые намерения:** learn Kihon fundamentals, study Kata and Bunkai, understand Kumite practice, navigate Renkei lessons and distinguish established karate terminology from KUNGEN-authored material.

**Тематические направления:** Okinawan Shotokan karate; Kihon Kata Bunkai Kumite; karate digital handbook; karate training methodology; Renkei curriculum.

**Ограничение заявлений:** Clearly distinguish widely established karate terminology and practice from original KUNGEN interpretations and the authored Renkei curriculum. Do not claim external certification, official federation endorsement, universal effectiveness or guaranteed self-defence outcomes.

## SEO и Google Visibility
- Согласовать публичную страницу, README, handbook, glossary, учебные материалы и релизные заметки. Одинаково обозначать термины, уровень подготовки, требования к практике и авторский статус.
- Создавать тематические руководства, отвечающие конкретным вопросам: основы Kihon, структура Kata, разбор Bunkai, принципы Kumite, progression для обучения и отдельные главы Renkei.
- Для каждой страницы использовать самостоятельный title и meta description, один понятный H1, смысловые заголовки, внутренние ссылки и alt-тексты к настоящим схемам/фотографиям.
- Разделять традиционную терминологию, авторские пояснения и экспериментальные учебные предложения. Не создавать SEO-страницы, повторяющие один и тот же материал с заменой ключевых слов.
- Структурированные данные должны описывать только информацию, видимую на сайте. Не добавлять неподтверждённые награды, рейтинги, отзывы, сертификаты, affiliation или обещания результата.
- Canonical и sitemap добавлять после подтверждения публичного домена и пути развертывания. Затем подтвердить сайт в Google Search Console и следить за индексированием, запросами, показами, кликами и CTR.

## Поисковые боты и публичные границы
Индексировать учебные страницы, определения и публичные публикации. Не публиковать личные данные учеников, частные планы занятий, приватную переписку, внутренние панели и черновики. Для внутреннего интерфейса, случайно опубликованного в сети, использовать `noindex`; `robots.txt` не является контролем доступа и не гарантирует деиндексацию. Не закрывать CSS/JS, необходимые для отображения публичной страницы.

## AMP
AMP не нужен для интерактивного учебника и не даёт самостоятельного преимущества в ранжировании. Оставить главы, изображения и навигацию на основной версии сайта. Рассматривать AMP можно лишь для отдельной редакционной статьи при реальной необходимости и сохранении эквивалентного содержания/действий и canonical-связи.

## SERM — репутация и обратная связь
Опирайтесь на проверяемые исправления, публичные issues, историю редакций и реальные отзывы. Ответы на замечания должны уточнять источник термина, уровень материала, границы авторской интерпретации и способ сообщить об ошибке. Не создавать фиктивные отзывы, рейтинги, endorsements и заявления о сертификации.

## SMM — образовательное распространение
Публиковать короткие уроки, диаграммы, пояснения к технике, разбор последовательности и ссылку на полную главу. Показывать правильные ограничения упражнений и требования к подготовке; не выдавать демонстрацию за универсальную инструкцию самообороны. Использовать профильные сообщества и UTM-метки, без накрутки и массового спама.

## CRM и жизненный цикл ученика
Не требовать аккаунт для чтения открытых глав. Контакты собирать только при добровольной записи на занятия, семинар, рассылку или консультацию. В таблице использовать псевдонимный ID; контактные и любые чувствительные сведения не включать в общий growth workbook. Хранить такие данные отдельно, с согласием, ограничением доступа и сроком удаления. Этапы: читатель → подписчик → заинтересованный ученик → участник практики/семинара → участник сообщества / партнёр.

## ROI и KPI
Измерять завершение вводных глав, возвраты к материалам, добровольную запись на семинары, качество вопросов и время устранения ошибок. Не считать просмотры страниц доказательством эффективности учебной техники.
- CTR = clicks / impressions.
- Engagement rate = meaningful engagements / reach.
- Lead rate = opted-in enquiries / relevant sessions.
- CAC = attributable outreach cost / new paying participants.
- ROI = (attributed gross profit − attributable campaign cost) / attributable campaign cost.
Определить окно атрибуции и учитывать только реальные поступления и валовую прибыль.

## Google Sheets
Скопировать `growth/google_sheets_dashboard.gs` в **Extensions → Apps Script** новой Google-таблицы и запустить `setupGrowthWorkbook()`. Скрипт создаёт Campaigns, CRM, Reputation, Content и Dashboard, а также вычисляет CTR, lead rate, CAC, ROAS и ROI по валовой прибыли. Скрипт работает только с активной таблицей. Использовать UTM-поля последовательно. Не записывать имена/контакты учеников, медицинские или иные чувствительные сведения, пароли и приватные данные.

## Аудит и внедрение
Запустить `python growth/search_visibility_audit.py` из корня репозитория; `--strict` включает строгий режим.

1. Проверить терминологию, авторские и традиционные элементы, а также требования к уровню подготовки.
2. Выпустить одну полную вводную главу и одну визуальную демонстрацию с реальными материалами.
3. Подтвердить публичный домен, canonical, sitemap и Search Console.
4. Распространить учебный материал через релевантные сообщества с UTM-разметкой.
5. Ежемесячно анализировать качество онбординга, повторные чтения, обращения и затраты на поддержку.

**Основное целевое действие:** A student selects a clearly labeled lesson, understands its prerequisites and follows a documented practice progression safely.


## 2027 market positioning, institutional offer and competitive plan

### Market position
Position Kungen as an **authored karate curriculum and instructor methodology with a structured offline handbook**. The product is educational content and a teaching framework—not a generic gym-management application and not a claim of ancient lineage or external federation recognition.

**Primary buyers:** independent karate schools, club owners, instructors and curriculum designers. **Daily users:** instructors preparing lessons and students following structured practice material.

### Competitive frame
The nearest alternatives fall into two groups: martial-arts curriculum/education content and dojo administration platforms such as Zen Planner and Kicksite. Administration products solve scheduling, billing and membership workflows; Kungen's differentiated value is a coherent technical syllabus, teaching methodology, safety guidance and controlled school documentation. Do not claim feature parity with gym-management SaaS. References: [Zen Planner](https://www.zenplanner.com/), [Kicksite](https://kicksite.com/).

### Commercial packaging
- **Public Handbook:** selected methodology material, terminology and introductory training resources.
- **School License:** authorized use of curriculum documents, lesson structures and instructor materials within one school.
- **Instructor Program (future):** structured training, assessment materials, instructor workshops and documented renewal/quality processes.
- **Institutional / Multi-school License:** controlled distribution, versioned curriculum updates and instructor onboarding support.

Any instructor credential or school recognition must be described as an internal Kungen program unless an external body formally recognizes it. Define child safeguarding, insurance, instructor eligibility and liability boundaries before selling institutional programs.

### SaaS fit and revenue model
Kungen is not inherently a SaaS product. A **licensed curriculum plus instructor training** is the natural first commercial model. A later companion learning portal can provide controlled syllabus versions, student progress journals and instructor resources; do not add subscription billing before there is a real recurring learning/service value. The offline reader remains useful and should not require an account.

### SEO and conversion architecture
Build a main page for a structured Shotokan karate curriculum, supported by topic guides for kihon, kata, bunkai, kumite, distance management, lesson planning, home practice and training safety. Target phrases: Shotokan karate curriculum, karate instructor handbook, kihon kata bunkai guide, karate lesson plans, martial arts training methodology. Explain which material is traditional Shotokan foundation and which is Kungen-authored extension. Use meaningful photographs, detailed movement illustrations and accessible captions rather than generic stock imagery.

### Market activity: first 90 days
1. **Days 1–30:** publish the school philosophy, curriculum map, glossary and one complete sample lesson with safety notes.
2. **Days 31–60:** record a demonstration of a foundational technique and a lesson-planning walkthrough; invite instructors to review clarity and progression.
3. **Days 61–90:** run a small instructor feedback workshop, revise the curriculum from documented feedback and publish a versioned handbook release.

### Growth scorecard
Track handbook completion, returning readers, instructor feedback, lesson-plan reuse, school-license inquiries, training-program interest and safety/documentation issues. Do not infer student outcomes from page views or claim martial arts accreditation from internal documents.

### Proof gates
Maintain version control, source references, terminology consistency, safeguarding rules and clear authorship. Every recognition, grading or credential statement must identify the issuing authority and current status.