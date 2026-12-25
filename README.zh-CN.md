# KUNGEN — 冲绳新派松涛馆

<!-- README_LANGUAGE_SWITCHER -->
**语言：** [English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)
<!-- /README_LANGUAGE_SWITCHER -->

![KUNGEN — Okinawan New-School Shotokan method and digital textbook](docs/uiux/hero.svg)

**作者原创的空手道学校、方法体系与数字教材。**

KUNGEN 围绕 Kihon、Kata、Bunkai、Kumite 和作者设计的 Renkei 课程组织训练、术语与教学材料。教材区分公认的空手道术语与 KUNGEN 自创概念，并记录方法的当前状态和边界，不将其描述为获得外部认证的标准。

## 仓库结构

- **方法与训练：** [training/](training/) · [slices/](slices/) · [data/](data/) · [research/](research/)
- **出版与素材：** [docs/](docs/) · [assets/](assets/) · [templates/](templates/) · [design-system/](design-system/)
- **数字界面：** [control-center/](control-center/) · [mini-apps/](mini-apps/)
- **验证：** [tests/](tests/)
- **工具：** [.github/](.github/) · [scripts/](scripts/) · [tools/](tools/)
- **发行与治理：** [integrations/](integrations/) · [distribution/](distribution/) · [audit/](audit/) · [.architecture/](.architecture/) · [.ecosystem/](.ecosystem/) · [.vhs/](.vhs/)

## 方法结构

- **Kihon (基本)：** 单项技术与动作基础。
- **Kata (形)：** 用于学习姿势、节奏和原则的规范套路，并通过 Bunkai 进行分析。
- **Kumite (組手)：** 逐步开放、强调控制与安全的伙伴练习。
- **Renkei (連係)：** KUNGEN 自创的组合体系，包括短线性形式和扩展过渡。目录包含 50 个短形式和 50 个扩展形式，保留既有 F/X 标识。组合不会取代 Kihon 或 Kata。
- **Kuse：** 自创的旋转序列研究脉络。
- **Torikomu：** 自创的步法、脚部放置和重心转移体系。
- **Motaseta：** 自创的摔投文化、倒地和安全伙伴练习领域。

教学重点是**先建立广泛而扎实的单项技术词汇，再选择组合进入 Renkei 练习库**。扩展形式不会将每个组合变成强制的实战脚本。

## 日文名称与术语

品牌官方拼写为 **KUNGEN**。片假名写作 **クンゲン**，这是作者名称的语音转写，并非声称具有词典含义的日语单词。学科本身采用规范名称 Karate-dō / 空手道。未经核实的汉字不会用作官方标志或名称翻译。

## 教材与方法文档

Markdown 教材是项目的主要事实来源，涵盖学校身份、训练原则、技术内容、课程、视觉规范、研究资料与治理。

### 学校身份与方法标准

- [Okinawan New-School Shotokan KUNGEN](docs/method/okinawan-new-school-shotokan.md) — 方法、术语、训练与进阶的核心标准。
- [学校身份](docs/school/identity.md) · [KUNGEN 道场训](docs/school/dojo-kun.md)
- [Plague Flyte 质量标准](docs/school/plague-flyte-standard.md) — 作者原创的动作与教学质量标准；SHIN–GI–TAI 作为辅助教学视角。
- [冲绳与 Shotokan 的历史基础](docs/school/history.md)

### 技术库与训练

- [核心方法：虚空与竹](docs/method/core-methodology.md)
- [方法架构](docs/method/architecture.md) · [技术库](docs/method/technique-library.md)
- [Kihon / Renkei / Kata / Bunkai / Kumite 体系](docs/method/technique-system.md)
- [Kata 与 Bunkai](docs/method/kata-and-bunkai.md) · [Kumite 与对练管理](docs/method/kumite.md)
- [100 个 Renkei 形式目录](docs/method/combination-catalog.md) — 50 个短线性形式与 50 个扩展形式；另见[机器索引](data/renkei-index.json)。
- [Renkei 旧名称档案](docs/method/feathers.md)
- [Adaptive Taijutsu](docs/method/adaptive-taijutsu.md) — 动作阅读、力量经济、maai 与扩展形式方法。
- [Selective Combat Synthesis](docs/method/selective-combat-synthesis.md) — 选择和适配外部系统原则的流程。
- [KUNGEN 五个边界条件](docs/method/five-boundary-conditions.md) — 边界、信号检查、概览、自主性与资源的五个非接触练习。
- [KUNGEN-18 训练形式](docs/method/kungen-18-forms.md) — 18 个原创原则、36 个学习形式和 18 个协调练习。
- [竹之原则](docs/method/bamboo-principle.md) · [柔力轮廓](docs/method/soft-power-contour.md)
- [Plague Flyte：中距离与 50 个扩展形式](docs/method/plague-flyte-midrange.md) — X-01 至 X-50 的说明与中距离比较方法。
- [Kuse](docs/method/kuse.md) · [Maai、taisabaki 与主动权](docs/method/maai-and-initiative.md)
- [Torikomu](docs/method/torikomu.md) · [Motaseta 与摔投](docs/method/motaseta.md)
- [Mono no aware](docs/philosophy/mono-no-aware.md)
- [实践练习组合](docs/practice/practical-complex.md) · [家庭练习](docs/practice/home-practice.md)

### 课程与参考

- [学习地图](docs/curriculum/learning-map.md)
- [52 周年度课程](docs/curriculum/annual-program.md) — 学习路线、年龄分组、每周节奏和能力检查。
- [12 周入门周期](docs/curriculum/12-week-plan.md)
- [KUNGEN-18 原则](docs/method/kungen-18-principles.md) — 融入学校伦理与方法的 18 条原创原则。
- [KUNGEN 十个质量维度](docs/method/ten-quality-axes.md) — 十项非个人化观察与纠正标准。
- [KUNGEN-18 的 18 周学习周期](docs/curriculum/kungen-18-week-cycle.md) — 为儿童、青少年和成人提供适配的补充课程。
- [术语表](docs/reference/glossary.md) · [来源与编辑说明](docs/reference/sources.md)
- [材料整合登记表](docs/reference/material-integration.md)

### 视觉识别与编辑系统

- [视觉识别与徽章](docs/design/visual-identity.md)
- [KUNGEN System Specification v2.0](docs/design/brand-system-spec-v2.md) — 当前品牌手册：Violet / Grey / White / Raven Black、Point Field 和 Prism Facets。
- [KUNGEN Quiet Prism](docs/design/kungen-quiet-prism.md) — 原创几何视觉语言、插画风格和图形组件。
- [编辑架构与图形应用 v2.1](docs/design/editorial-and-graphic-applications.md) — 视频、课程卡片、日程、海报、证书、道场导视和制服模板。
- [KUNGEN Visual OS — Structural Inversion v1.0](docs/design/kungen-semiuzor-editorial-system.md) — YouTube 媒体语言、KATA/BUNKAI/MOKUSO 模板、剪辑、声音、编辑风格与发布控制。
- [全身人物插画标准](docs/design/HUMAN_ILLUSTRATION_STANDARD_V1.md) — 解剖、绘画和姿势审核要求。
- [全身人物概念图](docs/assets/techniques/kungen-character-concept-sheet.svg) — 六个协调姿势。
- 品牌素材：[横向字标](docs/assets/identity/kungen-wordmark-horizontal.svg) · [头像](docs/assets/identity/kungen-avatar.svg) · [道服贴章](docs/assets/identity/kungen-gi-patch.svg)
- 编辑素材：[视频封面](docs/assets/editorial/kungen-video-cover-template.svg) · [课程卡](docs/assets/editorial/lesson-card-template.svg) · [日程板](docs/assets/editorial/schedule-board-template.svg) · [活动海报](docs/assets/editorial/event-poster-template.svg) · [证书](docs/assets/editorial/certificate-template.svg) · [道场导视](docs/assets/environment/dojo-wayfinding-template.svg)
- 主视觉与缩略图：[频道横幅](docs/assets/editorial/kungen-channel-banner.svg) · [视觉板 v2](docs/assets/editorial/kungen-brandboard-v2.svg) · [KATA 缩略图](docs/assets/editorial/kungen-thumbnail-kata.svg) · [BUNKAI 缩略图](docs/assets/editorial/kungen-thumbnail-bunkai.svg) · [MOKUSO 缩略图](docs/assets/editorial/kungen-thumbnail-mokuso.svg) · [视频 lower third](docs/assets/editorial/kungen-video-lower-third.svg) · [Quiet Cover](docs/assets/editorial/kungen-quiet-cover-template.svg)

## 在线与离线教材

Markdown 文件是主要内容来源。仓库可将它们构建为带本地搜索的网页教材。安装 `requirements.txt` 中的依赖并运行：

```sh
python tools/build_offline.py
```

结果写入 `dist/offline`，并打包为 `dist/kungen-offline.zip`。解压后打开 `index.html`。

## 作者术语体系

- [KUNGEN 自创术语标准](docs/reference/naming-standard.md)
- [KUNGEN 七字段编辑模型](docs/design/editorial-and-graphic-applications.md) — 教学材料的七字段展示模型。

## 编辑原则

1. 先说明与背景，再分类，最后进入练习。
2. 作者原创概念与空手道历史及公认术语明确区分。
3. 技术说明包含适用范围和风险边界。
4. 有风险的摔投与绞技不会写成可在无人监督下照做的家庭步骤。
5. 任何文本都不能替代合格教师的现场指导。
6. 腰带、积分和游戏机制不是方法的中心。
7. 尊重、自我控制和伙伴安全高于练习结果。

## 安全与适用范围

KUNGEN 是作者原创的方法与教材，不代表获得联合会认可、官方竞赛地位或教练资格认证。存在风险的伙伴练习需要合适场地、循序渐进的教学和合格教师现场指导。安全与控制优先于得分或游戏化机制。

## 项目状态与许可

**Foundation / Draft methodology。** 仓库包含基础概念、方法结构、学习地图和数字教材，不代表获得联合会认可的传承体系或认证等级课程。

仓库源材料采用 Apache License 2.0。KUNGEN 名称、徽章和品牌符号不会仅因代码/文本许可证而自动成为可自由复用的资产。

## 治理与体育发展

当前方向是在公认的空手道运动体系内发展 KUNGEN 作为作者原创学校与方法。试点活动包仍为 **draft**，仅限成人 18+ 的非接触形式；它不制定官方比赛规则、不创建国家资格、不代表加入联合会，也不表示 KUNGEN 被认可为独立运动项目。

- [合规与现有证据](CONFORMANCE.md)
- [KUNGEN 试点体育方案](docs/sport/index.md) — 成人 18+ 的内部非官方形式草案。
- [体育认可路线图](docs/recognition/recognition-roadmap.md)
- [合规与证据矩阵](docs/recognition/conformance-matrix.md)
- [治理章程草案](docs/governance/governance-charter.md)
- [变更控制与批准](docs/governance/change-control.md)
- [竞赛规则框架](docs/rules/competition-framework.md)
- [安全与 safeguarding](docs/safety/safeguarding.md)
- [教练与裁判能力](docs/education/competency-framework.md)

机器可读的文档就绪状态保存在 `data/governance/readiness.json`；CI 会检查登记表与文档 YAML frontmatter 的一致性。

## 其他功能模块

- [KUNGEN 五大支柱](docs/school/five-functional-pillars.md) — 方法的五个非个人化功能基础。
- [海岸线与针叶林小径](docs/method/shoreline-and-conifer.md) — 海滩练习与自然观察方向。
- [Kumite 节奏轮廓与支撑压力](docs/method/kumite-pressure-rhythm.md) — 两种原创伙伴协调形式。
- [决心控制](docs/method/resolve-control.md) — 明确意图、短线、防守稳定和制动。

## Product core 审计

[PRODUCT_CORE_AUDIT_V1.json](PRODUCT_CORE_AUDIT_V1.json) 记录选定的主应用模块、观察到的实现状态、源码路径和产品化门槛。这是审计后的选择与集成契约；状态标签不代表 runtime 或 release 已验证。

## 安装与发行

从仓库根目录安装 handbook package：

```sh
python .ivhs-package-manager/installer.py
python .ivhs-package-manager/installer.py list
python .ivhs-package-manager/installer.py install kungen-handbook --target ~/Applications/Kungen
python .ivhs-package-manager/installer.py verify --target ~/Applications/Kungen
```

用户安装路径为 `~/Applications/Kungen/kungen-handbook`。安装器只复制所选材料到用户目录，不会自动启动程序。包 ID 见[软件包目录](.ivhs-package-manager/catalog.json)和[安装器指南](.ivhs-package-manager/README.md)。

[GitHub Releases](https://github.com/Ivan-VHS/Kungen/releases) 将在兼容安装包单独发布后提供归档。
