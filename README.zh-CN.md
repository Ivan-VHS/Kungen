<div align="center">
<img src="docs/visual-atlas/assets/kungen-hero.svg" alt="Kungen 空手道学校视觉形象" width="100%" />

# Kungen — 空手道学校、课程与教学方法手册

**独立编写的 Shotokan 基础学校手册，涵盖训练、教学、安全与治理。**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Discipline-Karate-171717?style=for-the-badge" alt="空手道" />
<img src="https://img.shields.io/badge/Foundation-Okinawan%20Shotokan-f0c94a?style=for-the-badge" alt="冲绳 Shotokan 基础" />
<img src="https://img.shields.io/badge/Reader-Offline%20Tk%2Fttk-171717?style=for-the-badge" alt="离线阅读器" />
<img src="https://img.shields.io/badge/README-4_languages-f0c94a?style=for-the-badge" alt="四种语言" />
</div>

Kungen 将学校身份、方法论、课程体系和运营指南整合为一个版本化参考库。Shotokan 是其技术与教学基础；其他方法作为独立编写的扩展进行记录，而不宣称拥有未经证明的古老传承谱系。

## 手册内容

- **学校身份：**原则、术语、历史背景以及自主编写的方法体系结构。
- **技术课程：**kihon、组合动作、kata、bunkai 和训练阶段进阶。
- **双人练习：**kumite、距离管理、移动、时机与适应性训练。
- **教学体系：**课程设计、课堂形式、评估、教练培养和家庭练习。
- **安全与保护：**训练安全、监督、行为规范和参与者保护。
- **治理：**文档控制、内部标准以及未来外部评审路线图。

<p align="center">
<img src="docs/assets/editorial/kungen-brandboard-v3.svg" alt="Kungen 品牌视觉系统" width="49%" />
<img src="docs/assets/editorial/kungen-three-movement-profiles.svg" alt="Kungen 三种动作轮廓" width="49%" />
</p>

## 离线阅读

Kungen 提供原生 Tk/ttk 阅读器。在仓库根目录运行：

```bash
python -m pip install -r requirements.txt
python kungen_app.py
```

阅读器根据 mkdocs.yml 建立章节树，在本地 Markdown 资料中搜索，并将书签与最近阅读记录保存在用户本地配置目录。Markdown 是规范来源；阅读器为只读模式，不依赖浏览器或 WebView。

## 构建文档网站

```bash
python -m pip install -r requirements.txt
mkdocs serve
```

执行严格的生产构建：

```bash
mkdocs build --strict
```

## 方法论与来源

本项目是以 Shotokan 技术和教学体系为基础的现代独立编写手册。历史来源、自主扩展、训练指导和外部认可分别记录；项目不声称未经文档证明的古老传承或未核实的机构认证。

## 开始阅读

- [文档配置](mkdocs.yml)
- [课程与学校资料](docs/)
- [贡献指南](CONTRIBUTING.md)
- [许可证](LICENSE)

## 项目维护者

[ Ivan-VHS ](https://github.com/Ivan-VHS)
