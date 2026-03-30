# Trae Skills & Agents 配置集合

本仓库包含了一套精心设计的 Trae IDE Skills 和自定义 Agents，旨在提升开发效率和论文写作质量。

## 目录

- [Skills 技能](#skills-技能)
  - [整合后的核心 Skills](#整合后的核心-skills)
    - [1. thesis-figures - 论文图表生成器](#1-thesis-figures---论文图表生成器)
    - [2. thesis-ppt - 答辩PPT生成器](#2-thesis-ppt---答辩ppt生成器)
    - [3. thesis-toolkit - 论文全流程工具箱](#3-thesis-toolkit---论文全流程工具箱)
  - [独立 Skills](#独立-skills)
    - [4. pdf-reader - PDF阅读器](#4-pdf-reader---pdf阅读器)
    - [5. codegen-diagram - 代码生成图表](#5-codegen-diagram---代码生成图表)
    - [6. codegen-doc - 代码生成文档](#6-codegen-doc---代码生成文档)
    - [7. dev-workflow - 开发流程五步法](#7-dev-workflow---开发流程五步法)
    - [8. drawio-diagram - Draw.io图表生成](#8-drawio-diagram---drawio图表生成)
    - [9. md-report-summary - Markdown周报/汇报](#9-md-report-summary---markdown周报汇报)
    - [10. skill-create - Skill创建指南](#10-skill-create---skill创建指南)
    - [11. skill-prompt-convert - Skill与Prompt互转](#11-skill-prompt-convert---skill与prompt互转)
    - [12. academic-writing-assistant - 学术写作助手](#12-academic-writing-assistant---学术写作助手)
    - [13. figure-generator - 图表生成器](#13-figure-generator---图表生成器)
    - [14. md-to-docx-enhancer - Markdown转Word增强](#14-md-to-docx-enhancer---markdown转word增强)
    - [15. thesis-format-checker - 论文格式检查](#15-thesis-format-checker---论文格式检查)
    - [16. thesis-version-manager - 论文版本管理](#16-thesis-version-manager---论文版本管理)
    - [17. pdf-master - 全能PDF处理工具](#17-pdf-master---全能pdf处理工具)
- [Agents 智能体](#agents-智能体)
- [安装配置指南](#安装配置指南)
- [目录结构](#目录结构)
- [更新日志](#更新日志)

---

## Skills 技能

Skills 是 Trae IDE 的核心功能之一，通过定义特定的工作流程和指令，让 AI Agent 能够更专业地完成特定任务。

### 整合后的核心 Skills

以下 skills 经过整合优化，功能更强大、更完整：

---

#### 1. thesis-figures - 论文图表生成器

**功能描述**：生成论文所需的学术图表，包括架构图、流程图、性能对比图等。

**整合说明**：合并了原 `chart-generator` 和 `thesis-figures` 的所有功能。

**支持的图表类型**：
| 图表类型 | 说明 | 触发关键词 |
|----------|------|-----------|
| 系统架构图 | 三层架构或四层架构 | 系统架构、架构图、分层结构 |
| 流程图 | 数据处理流程、系统工作流程 | 流程图、数据流程、工作流程 |
| 性能对比图 | MAE、R²、RMSE等指标对比 | 性能对比、MAE、R²、模型对比 |
| 特征重要性图 | 显示各特征对预测的贡献度 | 特征重要性、SHAP、贡献度 |
| 雷达图 | 多模型综合性能对比 | 雷达图、综合对比 |
| ER图 | 数据库实体关系图，含PK/FK标注 | ER图、实体关系图、数据库关系图 |
| 序列图 | 系统交互序列 | 序列图、时序图、交互图 |

**输出格式**：PNG图片（300 DPI，适合论文打印）

**依赖安装**：
```bash
pip install matplotlib numpy
```

---

#### 2. thesis-ppt - 答辩PPT生成器

**功能描述**：生成学术答辩PPT，支持多种风格、灵活页数控制和自定义模板。

**整合说明**：合并了原 `ppt-generator`、`thesis-ppt` 和 `pptgen-drawio` 的所有功能。

**支持的页面类型**：封面页、目录页、章节标题页、内容页、图片页、致谢页、Q&A页

**页数模式**：
| 模式 | 使用场景 | 默认页数 |
|------|----------|----------|
| 灵活模式 | 用户自定义内容和页数 | 根据用户提供的大纲 |
| 答辩模板 | 学位论文答辩、开题、预答辩 | 10页 |

**风格选择**：5种内置风格 + 自定义模板

**依赖安装**：
```bash
pip install python-pptx
```

---

#### 3. thesis-toolkit - 论文全流程工具箱

**功能描述**：本科与硕士学位论文全流程工具箱，覆盖从大纲审核到最终文档处理的所有环节。

**整合说明**：合并了原 `paper-write` 和 `thesis-optimizer` 的所有功能。

**功能模块**：大纲审核、章节仿写、参考文献、润色优化、缩写扩写、防AIGC、中英互译、Word处理、格式转换、信息提取

**依赖安装**：
```bash
pip install python-docx pyyaml
```

---

### 独立 Skills

以下 skills 保持独立，具有独特功能：

---

#### 4. pdf-reader - PDF阅读器

**功能描述**：将PDF转换为图片和HTML预览，阅读PDF文档内容。

**主要功能**：
- PDF转高清PNG图片（300 DPI）
- 生成HTML预览页面
- OCR文字识别

**依赖安装**：
```bash
pip install pymupdf
```

---

#### 5. codegen-diagram - 代码生成图表

**功能描述**：基于当前项目/代码仓库生成 Draw.io 格式的可视化图表。

**独特价值**：从代码仓库自动提取信息生成图表，输出可编辑的Draw.io格式。

**支持的图表类型**：技术栈图、系统架构图、数据结构图、E-R图

**输出格式**：Draw.io XML（.drawio）

---

#### 6. codegen-doc - 代码生成文档

**功能描述**：基于当前项目/代码仓库生成各类文档。

**独特价值**：从代码自动生成文档，不编造内容。

**支持的文档类型**：论文章节、项目梳理、重点问题分析、简历项目描述

---

#### 7. dev-workflow - 开发流程五步法

**功能描述**：完整的软件开发流程指导，覆盖从需求到 Bug 修复的全生命周期。

**流程步骤**：需求理解 → 方案设计 → 代码实现 → 代码审查 → Bug 修复

**独特价值**：提供结构化的开发流程指导。

---

#### 8. drawio-diagram - Draw.io图表生成

**功能描述**：为深度学习模型、网络架构、算法流程等生成标准 Draw.io 格式图表。

**独特价值**：专门针对深度学习模型架构图，支持风格迁移。

**支持的模式**：从零生成、风格迁移

---

#### 9. md-report-summary - Markdown周报/汇报

**功能描述**：生成高质量 Markdown 格式的周报、工作汇报、总结、介绍等文档。

**独特价值**：专注于Markdown格式的报告生成。

**支持的文档类型**：周报、工作汇报、总结、介绍

---

#### 10. skill-create - Skill创建指南

**功能描述**：指导用户创建高质量的 Trae Agent Skills。

**独特价值**：提供Skill创建的最佳实践和规范。

---

#### 11. skill-prompt-convert - Skill与Prompt互转

**功能描述**：在 Skill（SKILL.md）与 Prompt（聊天框指令）两种格式之间相互转换。

**独特价值**：格式转换工具，方便Skill和Prompt的互转。

---

#### 12. academic-writing-assistant - 学术写作助手

**功能描述**：优化学术写作内容，降低AIGC检测率，优化学术用语，检查逻辑连贯性。

**独特价值**：专门针对学术论文的润色工具，降低AIGC检测率。

**触发关键词**：润色论文、降低AIGC、优化学术用语

---

#### 13. figure-generator - 图表生成器

**功能描述**：生成论文所需的各类学术图表。

**独特价值**：轻量级图表生成工具，支持多种图表类型。

**支持的图表类型**：架构图、流程图、性能对比图、柱状图、折线图、饼图

---

#### 14. md-to-docx-enhancer - Markdown转Word增强

**功能描述**：优化Markdown转Word过程，自动处理表格标题、图片标题、章节编号。

**独特价值**：解决Markdown转Word的格式问题，适合论文排版。

**触发关键词**：Markdown转Word、md转docx

---

#### 15. thesis-format-checker - 论文格式检查

**功能描述**：自动检查论文中的图、表、参考文献格式。

**独特价值**：确保论文格式符合学术规范，减少人工检查工作量。

**触发关键词**：检查论文格式、图/表编号、参考文献格式

---

#### 16. thesis-version-manager - 论文版本管理

**功能描述**：管理论文版本和变更记录，自动生成版本号、CHANGELOG。

**独特价值**：追踪论文修改历史，方便版本控制和协作。

**触发关键词**：提交新版本、生成CHANGELOG、对比版本

---

#### 17. pdf-master - 全能PDF处理工具

**功能描述**：全能PDF处理工具，支持PDF阅读、文本提取、表格提取、公式处理、PDF转Word、批量处理等所有功能。

**独特价值**：整合所有PDF处理功能，针对中文文档和学术PDF深度优化。

**核心功能**：
- PDF阅读与预览（转图片、HTML预览）
- 文本提取（分页、智能分段、编码修复）
- 表格提取（自动识别、结构化导出）
- 公式处理（公式检测、高清渲染）
- PDF转Word（基础/高级转换、中文优化）
- 批量处理（文件夹批量转换）

**触发关键词**：PDF转Word、PDF阅读、提取文本、PDF处理

---

## Agents 智能体

以下是自定义的 Trae 智能体，点击链接可直接导入 Trae 中使用。

### UI Designer - UI 设计师
**导入链接**：[https://s.trae.com.cn/a/8fdcb7](https://s.trae.com.cn/a/8fdcb7)

### Frontend Architect - 前端架构师
**导入链接**：[https://s.trae.com.cn/a/3fbe5a](https://s.trae.com.cn/a/3fbe5a)

### Backend Architect - 后端架构师
**导入链接**：[https://s.trae.com.cn/a/441a24](https://s.trae.com.cn/a/441a24)

### API Test Pro - API 测试工程师
**导入链接**：[https://s.trae.com.cn/a/1ea8bb](https://s.trae.com.cn/a/1ea8bb)

### AI Integration Engineer - AI 集成工程师
**导入链接**：[https://s.trae.com.cn/a/16c32c](https://s.trae.com.cn/a/16c32c)

### DevOps Architect - DevOps 工程师
**导入链接**：[https://s.trae.com.cn/a/bab503](https://s.trae.com.cn/a/bab503)

### Performance Expert - 性能优化师
**导入链接**：[https://s.trae.com.cn/a/7bb287](https://s.trae.com.cn/a/7bb287)

### 论文导师
**导入链接**：[https://s.trae.com.cn/a/07ae3f?region=cn](https://s.trae.com.cn/a/07ae3f?region=cn)

### Git 管家
**导入链接**：[https://s.trae.com.cn/a/13ab0c?region=cn](https://s.trae.com.cn/a/13ab0c?region=cn)

---

## 安装配置指南

### 安装 Skills

1. **克隆或下载本仓库**
   ```bash
   git clone https://github.com/ZhaowTao/traeskills.git
   ```

2. **复制 Skills 到 Trae 配置目录**

   **Windows 系统**：
   ```powershell
   Copy-Item -Path "traeskills\skills\*" -Destination "$env:USERPROFILE\.trae\skills\" -Recurse -Force
   ```

   **macOS / Linux 系统**：
   ```bash
   cp -r traeskills/skills/* ~/.trae/skills/
   ```

3. **重启 Trae IDE** 使 Skills 生效

### 导入 Agents

1. 点击上文中各个 Agent 对应的导入链接
2. 链接会自动在 Trae 中打开
3. 确认导入即可使用

**注意**：需要确保 Trae 版本为 0.6.0 或更高版本。

---

## 目录结构

```
traeskills/
├── skills/                          # Skills 技能文件夹
│   ├── thesis-figures/              # 论文图表生成器（整合后）
│   ├── thesis-ppt/                  # 答辩PPT生成器（整合后）
│   ├── thesis-toolkit/              # 论文全流程工具箱（整合后）
│   ├── pdf-reader/                  # PDF阅读器
│   ├── codegen-diagram/             # 代码生成图表
│   ├── codegen-doc/                 # 代码生成文档
│   ├── dev-workflow/                # 开发流程五步法
│   ├── drawio-diagram/              # Draw.io图表生成
│   ├── md-report-summary/           # Markdown周报/汇报
│   ├── skill-create/                # Skill创建指南
│   ├── skill-prompt-convert/        # Skill与Prompt互转
│   ├── academic-writing-assistant/  # 学术写作助手
│   ├── figure-generator/            # 图表生成器
│   ├── md-to-docx-enhancer/         # Markdown转Word增强
│   ├── thesis-format-checker/       # 论文格式检查
│   └── thesis-version-manager/      # 论文版本管理
│   └── pdf-master/                  # 全能PDF处理工具
└── README.md                        # 本文件
```

---

## 更新日志

### 2026年3月30日 - 新增 pdf-master

**新增的 Skills**：
| 新增 Skill | 功能描述 |
|------------|---------|
| `pdf-master` | 全能PDF处理工具，整合PDF阅读、文本提取、表格提取、公式处理、PDF转Word、批量处理 |

**更新说明**：
- 新增全能PDF处理工具 pdf-master
- 总计：**17 个 Skills**

---

### 2026年3月27日 - 新增5个Skills

**新增的 Skills**：
| 新增 Skill | 功能描述 |
|------------|---------|
| `academic-writing-assistant` | 学术写作助手，降低AIGC检测率 |
| `figure-generator` | 图表生成器，轻量级图表工具 |
| `md-to-docx-enhancer` | Markdown转Word增强 |
| `thesis-format-checker` | 论文格式检查 |
| `thesis-version-manager` | 论文版本管理 |

**更新说明**：
- 新增 5 个论文相关 Skills
- 总计：**17 个 Skills**

---

### 2026年3月 - Skills 整合优化

**删除的 Skills**（功能被整合覆盖）：
| 删除的 Skill | 整合到 | 原因 |
|-------------|--------|------|
| `chart-generator` | `thesis-figures` | 功能被完全覆盖 |
| `paper-write` | `thesis-toolkit` | 功能被完全覆盖 |
| `ppt-generator` | `thesis-ppt` | 功能被完全覆盖 |
| `pptgen-drawio` | `thesis-ppt` | 功能被完全覆盖 |

**保留的 Skills**：
- 3个整合后的核心 skills：`thesis-figures`、`thesis-ppt`、`thesis-toolkit`
- 8个独立 skills：`pdf-reader`、`codegen-diagram`、`codegen-doc`、`dev-workflow`、`drawio-diagram`、`md-report-summary`、`skill-create`、`skill-prompt-convert`

**总计**：16 个 skills

---

## 贡献指南

欢迎提交 Issue 和 Pull Request 来改进这些 Skills 和 Agents！

## 许可证

MIT License

---

**作者**：[ZhaowTao](https://github.com/ZhaowTao)

**最后更新**：2026年3月
