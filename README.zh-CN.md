# Kungen — 空手道学校、课程与教学方法手册

> 独立编写的冲绳 Shotokan 系学校手册，涵盖教学方法、技术课程、训练实践、安全规范与组织治理。

[English (US)](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · **简体中文**

Kungen 将学校定位、教学方法、课程体系和运行规范整理为一份可版本管理的参考手册。Shotokan 是技术与教学基础；其他训练模块作为作者制定的扩展记录，不宣称属于古老传承谱系。

## 手册内容

- **学校定位：** 原则、术语、历史背景和自编方法体系结构。
- **技术课程：** kihon、组合技术、kata、bunkai 以及不同训练阶段的进阶顺序。
- **双人训练：** kumite、距离管理、移动、时机控制和适应性练习。
- **教学体系：** 课程设计、课堂形式、评估、教练培养和居家练习。
- **安全与保护：** 训练安全、监督、行为规范和参与者保护。
- **组织治理：** 文档控制、内部标准以及未来外部评审路线。

## 离线阅读

Kungen 提供原生 Tk/ttk 阅读器。在仓库根目录执行：

```bash
python -m pip install -r requirements.txt
python kungen_app.py
```

阅读器从 `mkdocs.yml` 加载章节树，在本地 `docs/**/*.md` 文档库中搜索，并将书签和最近阅读状态保存在用户本地配置目录。它是只读工具：Markdown 仍是唯一规范来源，不使用浏览器或 WebView 运行时。

## 构建文档网站

手册使用 MkDocs Material。推荐 Python 3.11 或更新版本。

```bash
python -m pip install -r requirements.txt
mkdocs serve
```

严格构建静态网站：

```bash
mkdocs build --strict
```

## 项目状态与认可说明

Kungen 是独立编写的学校与教学方法。仓库不宣称其已被正式认定为独立运动项目、隶属于某个特定协会、获得政府批准，或拥有外部教练/赛事管理授权。内部政策和标准草案不是国家法规，也不等同于外部认证。

## 从这里开始

主导航定义在 [mkdocs.yml](mkdocs.yml)。建议先阅读学校概览，再依次了解教学方法、训练实践、课程体系、治理和安全章节。

## 贡献与许可证

编辑和技术贡献方式见 [CONTRIBUTING.md](CONTRIBUTING.md)。授权条款见 [LICENSE](LICENSE)。

## 搜索关键词

Shotokan 空手道课程 · 冲绳空手道方法 · kihon kata bunkai · kumite 训练 · 空手道课程设计 · 武术教练手册 · 空手道训练安全
