# Kungen

<p align="center"><strong>空手道手册、原创训练方法与数字学习资料库。</strong></p>
<p align="center">[English (US)](README.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md)</p>

<p align="center"><img src="docs/assets/editorial/kungen-brandboard-v3.svg" alt="Kungen visual identity preview" width="100%"></p>

[Project Atlas](https://cdn.jsdelivr.net/gh/Ivan-VHS/Kungen@main/PROJECT_ATLAS.html) · [Manifest](project-atlas/atlas.json) · [Atlas builder](tools/project_atlas.py)

## 项目概览

Kungen 通过结构化课程、技术参考、训练笔记、视觉图谱和数字手册来组织空手道学习。其编辑体系明确区分既定术语和有来源支持的历史材料，以及原创教学说明、个人解读和训练进阶建议。仓库支持在线阅读和离线手册生成。

## 学习领域

- 用于结构化学习的课程计划和学习地图。
- Kihon、kata、bunkai、kumite、站姿、姿态和动作研究参考资料。
- 技术图谱、编辑模板和视觉学习材料。
- 训练笔记和循序渐进的练习记录。
- 在线文档与离线手册构建。

## 建议学习路径

通过学习地图选择学习主题，并在练习前阅读对应技术参考。将术语、历史背景和个人解读清楚区分。对于每项技术，检查来源、前置要求、安全说明和关联资料。将个人观察记录为学习笔记，而不是适用于所有流派或传承的普遍结论。构建手册时，应检查生成内容中的链接、图像和引用是否完整。

1. 选择课程主题并阅读对应的参考页面。
2. 检查前置要求、术语、来源和安全说明。
3. 只在自身经验和现有监督范围内进行练习。
4. 记录观察，并结合来源材料进行复核。

## 架构与编辑原则

课程和方法文档组织学习路径；技术参考描述概念和练习材料；视觉图谱提供编辑和教学上下文；手册构建流程将选定内容整理为离线出版物。该仓库是原创学习资料库，并非官方协会或认证体系。既定空手道术语和有来源支持的历史资料，必须与原创解释和提出的训练方法区分开来。

## 构建离线手册

~~~sh
python -m pip install -r requirements.txt
python tools/build_offline.py
~~~

离线输出写入 `dist/offline`。构建完成后，请检查该目录，确认出版内容包含预期页面和资源。

## 内容质量与安全

高质量的参考页面应说明适用范围、前置条件、术语、资料来源和安全背景。历史性陈述应附有引用，不应将某个流派的做法描述为普遍标准。若视觉示例并非权威技术标准，应明确标记为示意图。请从读者角度检查离线手册：导航、图片路径、排版、链接目标以及重要警告是否仍然醒目。

如果训练说明可能被误解为无需监督的高风险练习，应明确适用水平和所需监督。教育内容应鼓励安全练习并尊重训练伙伴。

## 状态与负责任的使用

Kungen 是个人学习和参考系统，并非官方协会、认证机构，也不声称拥有经过认证的传承体系。技术说明属于教育材料，不能替代合格教练的面对面指导。需要搭档的训练、摔投、关节控制、对练及其他高风险练习，必须在适当监督、双方同意、防护措施和合适环境下进行。完成数字课程并不代表获得段位、资质或教学资格。

Kungen 用于支持谨慎的学习、反思和学习材料整理。它不能替代合格教练、负责任的道场或搭档训练所需的判断力。

## 参与贡献

贡献应提升内容清晰度、可追溯性、可访问性和学习安全。历史或技术性陈述应引用来源；原创解读应标记为作者内容。课程结构、技术条目和视觉资源的改动应便于审查。未经许可，不要发布可识别训练伙伴身份的视频或私人照片。不要宣称认证、官方隶属关系、已验证传承或保证的自卫效果。

## 文档

[核心方法](docs/method/core-methodology.md) · [学习地图](docs/curriculum/learning-map.md) · [训练安全](docs/safety/safeguarding.md) · [文档](docs/) · [Reaper handbook-integrity 集成](reaper-ops/handbook_integrity.rpr) · [集成契约](reaper-ops/README.md) · [许可证](LICENSE) · [许可与协作](LICENSING_AND_COLLABORATION.md)

---

<p align="center"><sub>Kungen · Karate learning library · Editorially traceable material · Four languages</sub></p>
