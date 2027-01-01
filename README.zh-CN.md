<!-- Kungen README · 简体中文 · top-tier repository identity v1 -->
<div align="center">
<img src="docs/visual-atlas/assets/kungen-hero.svg" alt="Kungen karate school visual identity" width="100%" />
<img src="docs/assets/editorial/kungen-brandboard-v3.svg" alt="Kungen visual identity and editorial brand board" width="49%" />
<img src="docs/assets/editorial/kungen-three-movement-profiles.svg" alt="Kungen three movement profiles" width="49%" />

# Kungen — 空手道学校、课程与教学法手册

**以 Shotokan 为基础、独立编写的训练、教学、安全与治理手册。**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Discipline-Karate-171717?style=for-the-badge" alt="Karate handbook" />
<img src="https://img.shields.io/badge/Foundation-Okinawan%20Shotokan-d4af37?style=for-the-badge" alt="Shotokan foundation" />
<img src="https://img.shields.io/badge/Reader-Reaper%20%28.rpr%29-171717?style=for-the-badge" alt="Reaper offline reader" />
</div>

## 项目概览

Kungen 将学校身份、方法论、课程和运营指南整合为一个版本化参考资料。Shotokan 是技术与教育基础；其他方法作为作者扩展记录，不将其描述为未经证实的古老传承。

## 手册内容

- 学校身份：原则、术语、历史背景和自编方法论结构。
- 技术课程：基本功、组合、型、拆解分析及训练阶段进阶。
- 双人练习：组手、距离管理、移动、时机与适应性训练。
- 教学体系：课程设计、班级形式、评估、教练发展与家庭练习。
- 安全与保护：训练安全、监督、行为规范和参与者保护。
- 治理：文档控制、内部标准及可能接受外部审查的路线图。

## 阅读与训练流程

了解学校原则 → 选择相应课程阶段 → 准备课程 → 在适当监督下训练 → 回顾进度与安全。

## 快速开始

离线阅读器使用 Reaper `.rpr` 工作流。安装 Reaper CLI/runtime，并从仓库根目录运行应用入口。

```bash
reaper kungen_app.rpr
```

## 方法论与来源

这是一本以 Shotokan 技术和教育传统为基础、当代独立编写的手册。历史参考、作者扩展、训练指南与外部认可彼此区分。本项目不声称拥有未经文献记录的古老传承，也不声称获得未经核实的机构认证。

## 架构职责

Markdown 是手册内容的规范只读来源。Reaper 负责阅读器行为、章节导航、搜索语义、书签、最近阅读策略与验证。原生呈现和文件系统访问由宿主适配器提供。

## 文档

- [Documentation configuration](config/mkdocs.yml)
- [Curriculum and school materials](docs/)
- [Contributing](docs/CONTRIBUTING.md)
- [License](LICENSE)

## 发布与维护

旧版 MkDocs 发布适配器正逐步退出，转向由 Reaper 管理的文档发布流程。离线阅读器不依赖网站生成。

Markdown is the canonical handbook source. The offline reader can be used without building or publishing a documentation website.

## 参与贡献与许可

Contributions should preserve provenance and distinguish documented material from authored extensions. See [CONTRIBUTING.md](docs/CONTRIBUTING.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). The handbook describes an independently authored methodology and does not imply unverified lineage or accreditation.</sub>
