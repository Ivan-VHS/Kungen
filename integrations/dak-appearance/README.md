# DAK appearance adapter — Ivan-VHS/Kungen

Scope: curriculum browser, lesson reader, navigation and training dashboards.

Signal Gold, Ivory and Blackline theme tokens are supplied as an opt-in presentation layer. The owning UI must import `theme.css` and set `data-dak-theme` on its root. The current contribution does not restyle lesson content automatically.

Surfaces: curriculum.chrome, lesson.reader, course.navigation, progress.panel.

Guard: Does not change curriculum content, safety guidance, grading or learning progress.

Run `node --test integrations/dak-appearance/adapter.test.mjs`. Canonical contract: https://github.com/Ivan-VHS/DAK/blob/main/distribution/dak-appearance-theme-contract.v1.json
