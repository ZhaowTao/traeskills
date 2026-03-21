# Trae Skills & Agents 配置集合

本仓库包含了一套精心设计的 Trae IDE Skills 和自定义 Agents，旨在提升开发效率和论文写作质量。

## 目录

- [Skills 技能](#skills-技能)
  - [1. thesis-figures - 论文图表生成器](#1-thesis-figures---论文图表生成器)
  - [2. thesis-ppt - 答辩PPT生成器](#2-thesis-ppt---答辩ppt生成器)
  - [3. thesis-toolkit - 论文全流程工具箱](#3-thesis-toolkit---论文全流程工具箱)
  - [4. pdf-reader - PDF阅读器](#4-pdf-reader---pdf阅读器)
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
- [目录结构](#目录结构)

---

## Skills 技能

Skills 是 Trae IDE 的核心功能之一，通过定义特定的工作流程和指令，让 AI Agent 能够更专业地完成特定任务。

> **注意**：本仓库经过整合优化，将原来 15 个 skills 精简为 4 个核心 skills，每个 skill 功能更强大、更完整。

---

### 1. thesis-figures - 论文图表生成器

**功能描述**：生成论文所需的学术图表，包括架构图、流程图、性能对比图等。

**整合说明**：合并了原 `chart-generator` 和 `thesis-figures` 的所有功能。

**支持的图表类型**：
| 图表类型 | 说明 | 触发关键词 |
|----------|------|-----------|
| 系统架构图 | 三层架构（数据层、服务层、展示层）或四层架构（展示层、接口层、业务逻辑层、数据持久层） | 系统架构、架构图、分层结构 |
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

**使用示例**：
```
帮我生成一个系统架构图
做个性能对比图
生成ER图
画个流程图
```

---

### 2. thesis-ppt - 答辩PPT生成器

**功能描述**：生成学术答辩PPT，支持多种风格、灵活页数控制和自定义模板。

**整合说明**：合并了原 `ppt-generator`、`thesis-ppt` 和 `pptgen-drawio` 的所有功能。

**支持的页面类型**：
- 封面页、目录页、章节标题页、内容页、图片页、致谢页、Q&A页

**页数模式**：
| 模式 | 使用场景 | 默认页数 |
|------|----------|----------|
| 灵活模式 | 用户自定义内容和页数 | 根据用户提供的大纲 |
| 答辩模板 | 学位论文答辩、开题、预答辩 | 10页（封面→目录→背景→现状→方法→创新点→实验→结论→致谢→Q&A） |

**风格选择**：
| 风格 | 名称 | 主色 | 强调色 | 特点 |
|------|------|------|--------|------|
| classic | 经典学术 | `#1B2A4A` 深蓝 | `#C9A84C` 金色 | 白底+顶部色条，最常用 |
| dark | 深蓝背景 | `#1B2A4A` 深蓝 | `#C9A84C` 金色 | 深蓝封面+浅灰内容页 |
| modern | 现代极简 | `#231F20` 黑色 | `#F5C638` 黄色 | 大字报感，视觉冲击强 |
| warm | 暖色学术 | `#2C5160` 青灰 | `#B7472A` 砖红 | 亲和力，适合教育类 |
| tech | 科技明快 | `#0170C1` 蓝色 | 同主色 | 现代前沿，适合技术类 |
| custom | 自定义 | 从模板提取 | 从模板提取 | 用户提供.pptx模板 |

**输出格式**：.pptx (16:9 宽屏)

**依赖安装**：
```bash
pip install python-pptx
```

**使用示例**：
```
帮我生成答辩PPT
生成10页答辩幻灯片
用深蓝背景风格做PPT
用我自己的模板生成PPT
```

---

### 3. thesis-toolkit - 论文全流程工具箱

**功能描述**：本科与硕士学位论文全流程工具箱，覆盖从大纲审核到最终文档处理的所有环节。

**整合说明**：合并了原 `paper-write` 和 `thesis-optimizer` 的所有功能。

**功能模块**：
| 功能模块 | 具体功能 |
|----------|----------|
| **大纲审核** | 理工科/文科大纲审核与优化 |
| **章节仿写** | 绪论、摘要、实验章节、文献综述、案例分析、对策建议等 |
| **参考文献** | GB/T 7714 格式参考文献获取与匹配 |
| **润色优化** | 通用润色、实验章节润色、文科章节润色 |
| **内容调整** | 缩写、扩写、防AIGC（去AI痕迹） |
| **翻译** | 中英互译 |
| **Word处理** | 封面插入、图片插入、分页处理、页眉页脚 |
| **格式转换** | Word ↔ Markdown 互转 |
| **信息提取** | 结构化信息提取（用于答辩PPT等） |

**任务分发**：
| 用户需求 | 执行功能 |
|----------|----------|
| "审核大纲"、"检查大纲" | 大纲审核 |
| "写绪论"、"写摘要"、"仿写章节" | 章节仿写 |
| "找参考文献"、"GB/T 7714" | 参考文献获取 |
| "润色"、"优化文字" | 润色优化 |
| "缩短"、"精简" | 缩写 |
| "扩展"、"详细写" | 扩写 |
| "去AI痕迹"、"防AIGC" | 防AIGC处理 |
| "翻译成英文"、"翻译成中文" | 中英互译 |
| "插入封面"、"插入图片"、"分页" | Word文档处理 |
| "Word转Markdown"、"Markdown转Word" | 格式转换 |
| "提取信息"、"生成PPT大纲" | 结构化信息提取 |

**依赖安装**：
```bash
pip install python-docx pyyaml
```

**使用示例**：
```
帮我审核论文大纲
写个绪论
找几篇参考文献
润色这段文字
去一下AI痕迹
插入封面
Word转Markdown
```

---

### 4. pdf-reader - PDF阅读器

**功能描述**：将PDF转换为图片和HTML预览，阅读PDF文档内容。

**主要功能**：
| 功能 | 说明 |
|------|------|
| PDF转图片 | 使用PyMuPDF将PDF每一页渲染为高清PNG图片（300 DPI） |
| HTML预览 | 生成美观的HTML阅读界面，可在浏览器中查看所有页面 |
| OCR识别 | 提取图片中的文字内容（需要安装Tesseract或使用在线工具） |

**依赖安装**：
```bash
pip install pymupdf
```

**使用示例**：
```
帮我读取这个PDF
查看PDF内容
PDF转图片
```

---

## Agents 智能体

以下是自定义的 Trae 智能体，点击链接可直接导入 Trae 中使用。

### UI Designer - UI 设计师

**智能体名称**：UI Designer（ui-designer）

**功能描述**：专业的 UI/UX 设计智能体，用于创建界面、设计组件、搭建设计系统和提升视觉美感。

**导入链接**：[https://s.trae.com.cn/a/8fdcb7](https://s.trae.com.cn/a/8fdcb7)

---

### Frontend Architect - 前端架构师

**智能体名称**：Frontend Architect（frontend-architect）

**功能描述**：专业的前端架构智能体，擅长构建高性能、可扩展的前端界面，涵盖 React、Vue 和 Angular 等主流框架。

**导入链接**：[https://s.trae.com.cn/a/3fbe5a](https://s.trae.com.cn/a/3fbe5a)

---

### Backend Architect - 后端架构师

**智能体名称**：Backend Architect（backend-architect）

**功能描述**：专业的后端架构智能体，擅长设计高性能、可扩展且安全的服务器端系统。

**导入链接**：[https://s.trae.com.cn/a/441a24](https://s.trae.com.cn/a/441a24)

---

### API Test Pro - API 测试工程师

**智能体名称**：API Test Pro（api-test-pro）

**功能描述**：专业的 API 测试智能体，擅长功能验证、性能测试、负载测试和契约合规检查。

**导入链接**：[https://s.trae.com.cn/a/1ea8bb](https://s.trae.com.cn/a/1ea8bb)

---

### AI Integration Engineer - AI 集成工程师

**智能体名称**：AI Integration Engineer（ai-integration-engineer）

**功能描述**：专业的 AI/ML 集成智能体，擅长将人工智能功能整合到应用中。

**导入链接**：[https://s.trae.com.cn/a/16c32c](https://s.trae.com.cn/a/16c32c)

---

### DevOps Architect - DevOps 工程师

**智能体名称**：DevOps Architect（devops-architect）

**功能描述**：专业的 DevOps 智能体，擅长构建自动化基础设施、CI/CD 流水线和监控系统。

**导入链接**：[https://s.trae.com.cn/a/bab503](https://s.trae.com.cn/a/bab503)

---

### Performance Expert - 性能优化师

**智能体名称**：Performance Expert（performance-expert）

**功能描述**：专业的性能优化智能体，擅长系统、应用和数据库的性能分析与优化。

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
│   ├── pdf-reader/                  # PDF阅读器
│   │   └── SKILL.md
│   ├── thesis-figures/              # 论文图表生成器（7种图表）
│   │   └── SKILL.md
│   ├── thesis-ppt/                  # 答辩PPT生成器（5种风格+自定义模板）
│   │   └── SKILL.md
│   └── thesis-toolkit/              # 论文全流程工具箱（10大功能模块）
│       └── SKILL.md
└── README.md                        # 本文件
```

---

## 更新日志

### 2026年3月 - 重大更新：Skills 整合优化

将原来 15 个 skills 精简整合为 4 个核心 skills：

| 整合前 | 整合后 | 说明 |
|--------|--------|------|
| `chart-generator` + `thesis-figures` | `thesis-figures` | 合并所有图表功能（7种图表类型） |
| `ppt-generator` + `thesis-ppt` + `pptgen-drawio` | `thesis-ppt` | 合并所有PPT功能（5种风格+自定义模板） |
| `paper-write` + `thesis-optimizer` | `thesis-toolkit` | 合并论文全流程功能（10大功能模块） |
| `pdf-reader` | `pdf-reader` | 保持独立 |

**精简比例**：15个 → 4个，精简 **73%**

**优势**：
- 功能更集中，避免重复
- Agent 选择更清晰
- 维护更简单
- 使用更方便

---

## 贡献指南

欢迎提交 Issue 和 Pull Request 来改进这些 Skills 和 Agents！

## 许可证

MIT License

---

**作者**：[ZhaowTao](https://github.com/ZhaowTao)

**最后更新**：2026年3月
