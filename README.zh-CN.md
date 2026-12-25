# KUNGEN — 冲绳新派松涛馆方法与数字教材

<!-- README_LANGUAGE_SWITCHER -->
**语言：** [English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)
<!-- /README_LANGUAGE_SWITCHER -->

![KUNGEN — Okinawan New-School Shotokan method and digital textbook](docs/uiux/hero.svg)

**作者原创的空手道方法体系与数字教材。**

KUNGEN 围绕 Kihon、Kata、Bunkai、Kumite 和作者设计的 Renkei 课程组织训练、术语与教学材料。传统空手道术语与 KUNGEN 自创概念分别说明；教材也记录方法的当前状态与适用边界，不将其描述为获得外部认证的标准。

## 方法结构

- **Kihon (基本)：** 单项技术与动作基础。
- **Kata (形)：** 用于学习姿势、节奏和原则的规范套路，并通过 Bunkai 进行分析。
- **Kumite (組手)：** 逐步开放、强调控制与安全的伙伴练习。
- **Renkei (連係)：** KUNGEN 自创的组合体系，包括短线性形式和扩展过渡。目录包含 50 个短形式和 50 个扩展形式；组合不会取代 Kihon 或 Kata。
- **Kuse、Torikomu、Motaseta：** 分别研究旋转序列、步法与重心转移，以及强调控制的摔投和安全倒地练习。

教学重点是先建立广泛而扎实的单项技术词汇，再从中选取组合进入 Renkei 练习库。

## 数字教材与学习资源

教材以 Markdown 编写，涵盖方法架构、技术库、Kihon/Kata/Renkei/Bunkai/Kumite 指引、术语表、研究材料、课程计划和视觉规范。

推荐入口：

- [冲绳新派松涛馆 — 方法总标准](docs/method/okinawan-new-school-shotokan.md)
- [方法架构](docs/method/architecture.md)
- [技术库](docs/method/technique-library.md)
- [Kihon / Renkei / Kata / Bunkai / Kumite 体系](docs/method/technique-system.md)
- [100 个 Renkei 形式目录](docs/method/combination-catalog.md)
- [学习地图](docs/curriculum/learning-map.md)
- [52 周年度课程](docs/curriculum/annual-program.md)
- [术语表](docs/reference/glossary.md)

在仓库根目录生成离线教材：

```bash
python tools/build_offline.py
```

生成内容位于 `dist/offline`，并打包为 `dist/kungen-offline.zip`。解压后打开 `index.html` 即可阅读。

## 安全与适用范围

KUNGEN 是作者方法与教材，不代表获得武术联合会认可、官方竞赛地位或教练资格认证。具有风险的摔投、绞技和伙伴动作不应被转化为无人监督的家庭操作说明。练习需要合适场地、循序渐进的教学和合格教练现场指导；安全与控制优先于得分和游戏化机制。

## 项目状态与许可

**Foundation / draft methodology（基础 / 草案方法）。** 仓库包含方法概念、编辑结构、学习地图和数字教材，不代表获认可的传承体系或认证等级课程。

代码和文本采用 Apache License 2.0。KUNGEN 名称、徽标和品牌符号不会仅因该许可证而自动成为可自由使用的资产。更多内容见 [CONFORMANCE.md](CONFORMANCE.md)、[文档索引](docs/README.md) 和 [英文 README](README.md)。
