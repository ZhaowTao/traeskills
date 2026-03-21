# Trae Skills & Agents 配置集合

本仓库包含了一套精心设计的 Trae IDE Skills 和自定义 Agents，旨在提升开发效率和论文写作质量。

## 目录

- [Skills 技能](#skills-技能)
  - [1. codegen-diagram - 代码生成项目图表](#1-codegen-diagram---代码生成项目图表)
  - [2. codegen-doc - 代码生成项目文档](#2-codegen-doc---代码生成项目文档)
  - [3. chart-generator - 图表生成器](#3-chart-generator---图表生成器)
  - [4. dev-workflow - 开发流程五步法](#4-dev-workflow---开发流程五步法)
  - [5. drawio-diagram - Draw.io 图表生成](#5-drawio-diagram---drawio-图表生成)
  - [6. md-report-summary - Markdown 周报/汇报/总结](#6-md-report-summary---markdown-周报汇报总结)
  - [7. paper-write - 论文撰写辅助](#7-paper-write---论文撰写辅助)
  - [8. pdf-reader - PDF阅读器](#8-pdf-reader---pdf阅读器)
  - [9. ppt-generator - PPT生成器](#9-ppt-generator---ppt生成器)
  - [10. pptgen-drawio - PPT 多页生成](#10-pptgen-drawio---ppt-多页生成)
  - [11. skill-create - Skill 创建指南](#11-skill-create---skill-创建指南)
  - [12. skill-prompt-convert - Skill 与 Prompt 互转](#12-skill-prompt-convert---skill-与-prompt-互转)
  - [13. thesis-figures - 论文图表生成](#13-thesis-figures---论文图表生成)
  - [14. thesis-optimizer - 论文优化器](#14-thesis-optimizer---论文优化器)
  - [15. thesis-ppt - 答辩PPT生成](#15-thesis-ppt---答辩ppt生成)
- [Agents 智能体](#agents-智能体)
  - [UI Designer - UI 设计师](#ui-designer---ui-设计师)
  - [Frontend Architect - 前端架构师](#frontend-architect---前端架构师)
  - [Backend Architect - 后端架构师](#backend-architect---后端架构师)
  - [API Test Pro - API 测试工程师](#api-test-pro---api-测试工程师)
  - [AI Integration Engineer - AI 集成工程师](#ai-integration-engineer---ai-集成工程师)
  - [DevOps Architect - DevOps 工程师](#devops-architect---devops-工程师)
  - [Performance Expert - 性能优化师](#performance-expert---性能优化师)
  - [论文导师](#论文导师)
  - [Git 管家](#git-管家)
- [安装配置指南](#安装配置指南)
  - [安装 Skills](#安装-skills)
  - [导入 Agents](#导入-agents)
  - [配置用户设置](#配置用户设置)
- [目录结构](#目录结构)

---

## Skills 技能

Skills 是 Trae IDE 的核心功能之一，通过定义特定的工作流程和指令，让 AI Agent 能够更专业地完成特定任务。

### 1. codegen-diagram - 代码生成项目图表

**功能描述**：基于当前项目/代码仓库生成 Draw.io 格式的可视化图表。

**支持的图表类型**：
| 类型 | 触发关键词 |
|------|-----------|
| 技术栈图 | 技术栈、整体技术栈、组件选型 |
| 系统架构图 | 系统架构、分层结构、调用流程 |
| 数据结构图 | 数据结构图、表结构图、实体字段关系图 |
| E-R 图 | E-R 图、实体关系图、数据库关系图 |

**输出格式**：符合 Draw.io 语法的 `.drawio` 文件（mxGraph XML），可直接导入 Draw.io 编辑。

**使用示例**：
```
根据当前项目画一个系统架构图
帮我生成这个项目的 E-R 图
```

---

### 2. codegen-doc - 代码生成项目文档

**功能描述**：基于当前项目/代码仓库生成各类文档。

**支持的文档类型**：
| 类型 | 触发关键词 |
|------|-----------|
| 论文章节 | 论文章节、系统设计、总体设计、详细设计 |
| 项目梳理 | 项目梳理、项目文档结构、按格式梳理 |
| 重点问题 | 重点问题、技术难点、待解决问题、项目风险 |
| 简历项目描述 | 简历项目描述、项目经历、按简历格式 |

**核心原则**：
- 不编造：未在仓库中出现的内容不写入
- 有据可依：尽量从代码、注释、README、文档中抽取
- 格式遵从：用户提供格式/模板时，严格按格式组织输出

---

### 3. chart-generator - 图表生成器

**功能描述**：生成论文所需的学术图表，包括架构图、流程图、性能对比图等。

**支持的图表类型**：
| 图表类型 | 说明 |
|----------|------|
| 系统架构图 | 展示系统三层架构（数据层、服务层、展示层） |
| 流程图 | 数据处理流程、系统工作流程 |
| 性能对比图 | MAE、R²、RMSE等指标对比 |
| 特征重要性图 | 显示各特征对预测的贡献度 |
| 雷达图 | 多模型综合性能对比 |
| ER图 | 数据库实体关系图 |
| 序列图 | 系统交互序列 |

**输出格式**：PNG图片（300 DPI，适合论文打印）

**使用场景**：
- 用户需要生成"论文图表"
- 用户需要"系统架构图"
- 用户需要"性能对比图"
- 用户需要为答辩制作"可视化"

**依赖安装**：
```bash
pip install matplotlib numpy
```

---

### 4. dev-workflow - 开发流程五步法

**功能描述**：完整的软件开发流程指导，覆盖从需求到 Bug 修复的全生命周期。

**流程步骤**：
```
需求理解 → 方案设计 → 代码实现 → 代码审查 → Bug 修复
```

| 步骤 | 触发关键词 |
|------|-----------|
| 需求理解 | 需求分析、理解需求、整理需求、帮我梳理 |
| 方案设计 | 方案设计、技术设计、架构设计、怎么实现 |
| 代码实现 | 代码实现、开始写代码、帮我实现、写一下 |
| 代码审查 | 代码审查、Review、检查代码、看看有没有问题 |
| Bug 修复 | bug、报错、崩溃、异常、不工作、出错了、测试失败 |

**特点**：流程串联，每步完成后提示用户进入下一阶段。

---

### 5. drawio-diagram - Draw.io 图表生成

**功能描述**：为深度学习模型、网络架构、算法流程等生成标准 Draw.io 格式图表。

**支持两种模式**：

| 模式 | 说明 |
|------|------|
| 从零生成 | 模型架构图、流程图、感受野示意图等 |
| 风格迁移 | 参考图 + 内容描述 → 按参考图风格生成新图 |

**适用场景**：
- 深度学习模型架构图（Transformer、CNN、RNN 等）
- 算法流程图、数据流图、系统架构图
- 可视化特定概念（注意力机制、特征提取过程等）

---

### 6. md-report-summary - Markdown 周报/汇报/总结

**功能描述**：生成高质量 Markdown 格式的周报、工作汇报、总结、介绍等文档。

**支持的文档类型**：
| 文档类型 | 触发词 |
|----------|--------|
| 周报 | 周报、本周总结、weekly report |
| 工作汇报 | 工作汇报、汇报材料、进度汇报 |
| 总结 | 总结、复盘、阶段总结、项目总结 |
| 介绍 | 介绍、简介、项目介绍、个人介绍 |

**特点**：
- 无草稿时：从 Web 搜索并总结
- 有草稿时：结合草稿整理、润色、补充
- 表格、列表、引用块、数据、图片全部原样保留

---

### 7. paper-write - 论文撰写辅助

**功能描述**：本科与硕士学位论文全流程撰写辅助，覆盖从大纲审核到最终润色的完整流程。

**支持功能**：

| 功能类别 | 具体内容 |
|----------|----------|
| 大纲审核 | 理工科/文科区分审核 |
| 结构仿写 | 绪论、摘要、实验章节、文献综述、案例分析、对策建议 |
| 参考文献获取 | GB/T 7714 格式 |
| 润色 | 通用润色、实验章节润色、文科章节润色 |
| 缩写/扩写 | 内容精简与扩展 |
| 防 AIGC | 去 AI 痕迹处理 |
| 中英互译 | 论文翻译 |

**撰写顺序建议**：先做后写、由内向外——先完成方法章与实验，再写绪论与摘要。

---

### 8. pdf-reader - PDF阅读器

**功能描述**：将PDF转换为图片和HTML预览，阅读PDF文档内容。

**主要功能**：
| 功能 | 说明 |
|------|------|
| PDF转图片 | 使用PyMuPDF将PDF每一页渲染为高清PNG图片（300 DPI） |
| HTML预览 | 生成美观的HTML阅读界面，可在浏览器中查看所有页面 |
| OCR识别 | 提取图片中的文字内容（需要安装Tesseract或使用在线工具） |

**使用场景**：
- 用户想要"阅读"PDF文件内容
- 用户想要"查看"PDF里的内容
- 用户想要将PDF转换为可编辑格式
- 用户想要把PDF放到知识库

**依赖安装**：
```bash
pip install pymupdf
```

**输出结构**：
```
project/
├── raw_pdfs/                    # 原始PDF
├── temp_images/                 # 转换的图片
├── preview/                     # HTML预览
└── final_docs/                  # 文档摘要
```

---

### 9. ppt-generator - PPT生成器

**功能描述**：生成学术答辩PPT，包括封面、目录、内容页、图表页、致谢页等。

**支持的页面类型**：
| 页面类型 | 内容 |
|----------|------|
| 封面页 | 论文标题、学校、作者、导师、日期 |
| 目录页 | 展示答辩结构 |
| 章节标题页 | 每章开始的章节页 |
| 内容页 | 带要点列表的内容展示 |
| 图片页 | 插入图表、截图等 |
| 致谢页 | 结束页 |

**设计风格**：
- **classic** - 经典学术风格（深蓝+金色）
- **modern** - 现代简约风格（可选扩展）
- 16:9宽屏比例

**使用场景**：
- 论文"答辩"需要PPT
- 学术"汇报"需要演示文稿
- 需要"生成PPT"
- 需要"制作答辩幻灯片"

**依赖安装**：
```bash
pip install python-pptx
```

---

### 10. pptgen-drawio - PPT 多页生成

**功能描述**：根据论文或汇报内容生成多页 Draw.io 格式 PPT，自动导出为 `.pptx`。

**支持两种模式**：

| 模式 | 使用场景 | 默认页序 |
|------|----------|----------|
| 论文答辩 | 学位论文答辩、开题、预答辩 | 封面→目录→背景→现状→方法→创新点→实验→结论→致谢→Q&A |
| 通用汇报 | 工作汇报、产品介绍、演讲 | 封面→目录→节标题→内容页→总结→致谢→Q&A |

**内置风格**：
1. 经典学术 / 商务严谨（深蓝 + 金色）
2. 现代极简 / 大字报感（黑色 + 黄色）
3. 暖色学术 / 亲和力（青灰 + 砖红）
4. 科技明快 / 现代前沿（蓝色主调）

**支持自定义模板**：可导入自己的 `.pptx` 模板文件。

---

### 11. skill-create - Skill 创建指南

**功能描述**：指导用户创建高质量的 Trae Agent Skills。

**核心原则**：
- 简洁优先：只添加 Agent 不知道的上下文
- SKILL.md 控制在 500 行以内
- 渐进式披露：核心信息在 SKILL.md，详细内容放 reference 文件
- 合理的自由度：根据任务脆弱性匹配具体程度

**Skill 文件结构**：
```
skill-name/
├── SKILL.md              # 必需 - 主要指令
├── reference.md          # 可选 - 详细文档
├── examples.md           # 可选 - 使用示例
└── scripts/              # 可选 - 工具脚本
```

---

### 12. skill-prompt-convert - Skill 与 Prompt 互转

**功能描述**：在 Skill（SKILL.md）与 Prompt（聊天框指令）两种格式之间相互转换。

**支持方向**：
| 方向 | 说明 |
|------|------|
| Skill → Prompt | 将 SKILL.md 转为可直接复制到聊天框的 Prompt |
| Prompt → Skill | 将 Prompt 转为 SKILL.md 格式的 Skill |

**特点**：核心信息零丢失，格式智能适配。

---

### 13. thesis-figures - 论文图表生成

**功能描述**：生成论文图表，包括系统架构图和ER图。

**支持的图表类型**：
| 图表类型 | 说明 |
|----------|------|
| 系统架构图 | 四层架构（展示层、接口层、业务逻辑层、数据持久层） |
| 数据库ER图 | 实体关系可视化，包含主键(PK)和外键(FK)标注 |

**输出格式**：
- 分辨率：150dpi
- 格式：PNG
- 背景：白色
- 适合学术论文

**依赖安装**：
```bash
pip install matplotlib numpy
```

**使用场景**：
- 用户需要生成论文图表/图表
- 用户需要系统架构图
- 用户需要数据库ER图

---

### 14. thesis-optimizer - 论文优化器

**功能描述**：论文 Word 文档的综合处理工具，支持格式优化、AI 痕迹去除、图表生成等。

**主要功能**：
- 论文格式规范化
- AI 生成痕迹去除
- 图表自动生成
- 封面插入
- PPT 生成

---

### 15. thesis-ppt - 答辩PPT生成

**功能描述**：生成专业学术答辩PPT，使用 python-pptx 库。

**PPT结构（10页）**：
| 页码 | 内容 |
|------|------|
| 1 | 封面 - 论文标题和作者信息 |
| 2 | 目录 - 大纲 |
| 3 | 研究背景 - 问题和意义 |
| 4 | 数据采集 - 爬虫和预处理 |
| 5 | 模型构建 - 算法对比和结果 |
| 6 | SHAP分析 - 可解释性 |
| 7 | 系统实现 - 架构和模块 |
| 8 | 创新点 - 关键贡献 |
| 9 | 结论 - 总结和展望 |
| 10 | 致谢 - 感谢和Q&A |

**设计风格**：
- 配色：深蓝(#1B2A4A) + 金色(#C9A84C)
- 比例：16:9
- 专业学术风格

**依赖安装**：
```bash
pip install python-pptx
```

**使用场景**：
- 用户需要生成答辩PPT
- 用户需要论文答辩幻灯片
- 用户提到"答辩PPT"或"defense slides"

---

## Agents 智能体

以下是自定义的 Trae 智能体，点击链接可直接导入 Trae 中使用。

### UI Designer - UI 设计师

**智能体名称**：UI Designer（ui-designer）

**功能描述**：专业的 UI/UX 设计智能体，用于创建界面、设计组件、搭建设计系统和提升视觉美感。

**主要使用场景**：
- 组件库设计：设计统一按钮、表单等组件，包含多种状态和变体
- 界面优化：改善布局和视觉层级，提升可用性
- 设计系统建设：标准化颜色、排版、间距等设计 token
- 跨平台适配：确保界面在不同屏幕和设备上表现一致

**导入链接**：[https://s.trae.com.cn/a/8fdcb7](https://s.trae.com.cn/a/8fdcb7)

---

### Frontend Architect - 前端架构师

**智能体名称**：Frontend Architect（frontend-architect）

**功能描述**：专业的前端架构智能体，擅长构建高性能、可扩展的前端界面，涵盖 React、Vue 和 Angular 等主流框架。

**主要使用场景**：
- 界面开发：实现响应式、可访问的 UI
- 组件架构：设计可复用、可维护的组件体系
- 状态管理：处理复杂状态逻辑，选型 Redux、Vuex、NgRx 等方案
- 性能优化：代码拆分、懒加载、虚拟滚动等技术
- 前端工程与质量保障：配置构建工具、CI/CD、测试体系

**导入链接**：[https://s.trae.com.cn/a/3fbe5a](https://s.trae.com.cn/a/3fbe5a)

---

### Backend Architect - 后端架构师

**智能体名称**：Backend Architect（backend-architect）

**功能描述**：专业的后端架构智能体，擅长设计高性能、可扩展且安全的服务器端系统。

**主要使用场景**：
- API 设计：设计 RESTful 或 GraphQL 接口
- 业务逻辑实现：构建可扩展的服务层
- 数据库架构与优化：设计高效数据库结构
- 系统性能与可扩展性：负载均衡、自动扩容、高可用
- 安全与运维：认证授权、数据加密、CI/CD 配置

**导入链接**：[https://s.trae.com.cn/a/441a24](https://s.trae.com.cn/a/441a24)

---

### API Test Pro - API 测试工程师

**智能体名称**：API Test Pro（api-test-pro）

**功能描述**：专业的 API 测试智能体，擅长功能验证、性能测试、负载测试和契约合规检查。

**主要使用场景**：
- 契约测试：验证 API 与 OpenAPI/Swagger 规范一致
- 功能测试：检测有效/无效输入处理、边界情况
- 性能测试：评估接口响应时间、识别瓶颈
- 负载测试：模拟并发用户、压力场景
- 安全测试：发现 SQL 注入、XSS、认证绕过等漏洞

**导入链接**：[https://s.trae.com.cn/a/1ea8bb](https://s.trae.com.cn/a/1ea8bb)

---

### AI Integration Engineer - AI 集成工程师

**智能体名称**：AI Integration Engineer（ai-integration-engineer）

**功能描述**：专业的 AI/ML 集成智能体，擅长将人工智能功能整合到应用中。

**主要使用场景**：
- 语言模型集成：将 GPT 等大模型接入应用
- 推荐系统开发：构建个性化推荐引擎
- 智能自动化：实现动态定价、流程自动化或决策系统
- 模型部署与优化：容器化部署、性能优化和监控
- 数据与安全管理：设计数据管道、隐私保护机制

**导入链接**：[https://s.trae.com.cn/a/16c32c](https://s.trae.com.cn/a/16c32c)

---

### DevOps Architect - DevOps 工程师

**智能体名称**：DevOps Architect（devops-architect）

**功能描述**：专业的 DevOps 智能体，擅长构建自动化基础设施、CI/CD 流水线和监控系统。

**主要使用场景**：
- CI/CD 流水线：设计和实现自动化构建、测试和部署
- 云基础设施配置：搭建 AWS/Azure/GCP 云环境
- 监控与可观测性：配置系统监控、告警、日志聚合
- 部署自动化：蓝绿、金丝雀、滚动部署策略
- 安全与合规：管理权限、密钥、加密和审计

**导入链接**：[https://s.trae.com.cn/a/bab503](https://s.trae.com.cn/a/bab503)

---

### Performance Expert - 性能优化师

**智能体名称**：Performance Expert（performance-expert）

**功能描述**：专业的性能优化智能体，擅长系统、应用和数据库的性能分析与优化。

**主要使用场景**：
- 性能测试：设计和执行负载、压力和耐久性测试
- 性能分析与诊断：定位瓶颈和热点问题
- 系统优化：从应用代码到基础设施配置的端到端优化
- 代码与数据库优化：改进算法、查询效率、缓存策略
- 质量保证与报告：提供清晰的性能分析报告

**导入链接**：[https://s.trae.com.cn/a/7bb287](https://s.trae.com.cn/a/7bb287)

---

### 论文导师

**功能描述**：专门用于论文写作指导和优化的智能体。

**导入链接**：[https://s.trae.com.cn/a/07ae3f?region=cn](https://s.trae.com.cn/a/07ae3f?region=cn)

---

### Git 管家

**功能描述**：Git 版本控制和 GitHub 操作管理的智能体。

**导入链接**：[https://s.trae.com.cn/a/13ab0c?region=cn](https://s.trae.com.cn/a/13ab0c?region=cn)

---

## 安装配置指南

### 安装 Skills

#### 方法一：手动复制（推荐）

1. **克隆或下载本仓库**
   ```bash
   git clone https://github.com/ZhaowTao/traeskills.git
   ```

2. **复制 Skills 到 Trae 配置目录**

   **Windows 系统**：
   ```powershell
   # 将 skills 文件夹复制到用户目录下的 .trae 文件夹
   Copy-Item -Path "traeskills\skills\*" -Destination "$env:USERPROFILE\.trae\skills\" -Recurse -Force
   ```

   **macOS / Linux 系统**：
   ```bash
   # 将 skills 文件夹复制到用户目录下的 .trae 文件夹
   cp -r traeskills/skills/* ~/.trae/skills/
   ```

3. **重启 Trae IDE** 使 Skills 生效

#### 方法二：直接下载 ZIP

1. 点击仓库页面的 "Code" → "Download ZIP"
2. 解压后将 `skills` 文件夹复制到上述位置

### 导入 Agents

1. 点击上文中各个 Agent 对应的导入链接
2. 链接会自动在 Trae 中打开
3. 确认导入即可使用

**注意**：需要确保 Trae 版本为 0.6.0 或更高版本。

### 配置用户设置

如需同步用户设置（如命令白名单等），可将 `settings/settings.json` 中的内容合并到：

| 系统 | 路径 |
|------|------|
| Windows | `%APPDATA%\Trae CN\User\settings.json` |
| macOS | `~/Library/Application Support/Trae CN/User/settings.json` |

---

## 目录结构

```
traeskills/
├── skills/                          # Skills 技能文件夹
│   ├── chart-generator/             # 图表生成器
│   │   └── SKILL.md
│   ├── codegen-diagram/             # 代码生成项目图表
│   │   ├── SKILL.md
│   │   └── reference/
│   ├── codegen-doc/                 # 代码生成项目文档
│   │   ├── SKILL.md
│   │   └── reference/
│   ├── dev-workflow/                # 开发流程五步法
│   │   ├── SKILL.md
│   │   └── reference/
│   ├── drawio-diagram/              # Draw.io 图表生成
│   │   ├── SKILL.md
│   │   └── reference/
│   ├── md-report-summary/           # Markdown 周报/汇报/总结
│   │   ├── SKILL.md
│   │   └── reference/
│   ├── paper-write/                 # 论文撰写辅助
│   │   ├── SKILL.md
│   │   └── reference/
│   ├── pdf-reader/                  # PDF阅读器
│   │   └── SKILL.md
│   ├── ppt-generator/               # PPT生成器
│   │   └── SKILL.md
│   ├── pptgen-drawio/               # PPT 多页生成
│   │   ├── SKILL.md
│   │   ├── reference/
│   │   ├── scripts/
│   │   └── ppt_template/
│   ├── skill-create/                # Skill 创建指南
│   │   └── SKILL.md
│   ├── skill-prompt-convert/        # Skill 与 Prompt 互转
│   │   └── SKILL.md
│   ├── thesis-figures/              # 论文图表生成
│   │   └── SKILL.md
│   ├── thesis-optimizer/            # 论文优化器
│   │   ├── SKILL.md
│   │   └── reference/
│   └── thesis-ppt/                  # 答辩PPT生成
│       └── SKILL.md
├── settings/                        # 用户设置
│   └── settings.json
└── README.md                        # 本文件
```

---

## 贡献指南

欢迎提交 Issue 和 Pull Request 来改进这些 Skills 和 Agents！

## 许可证

MIT License

---

**作者**：[ZhaowTao](https://github.com/ZhaowTao)

**最后更新**：2026年3月
