---
name: "thesis-toolkit"
description: "本科与硕士学位论文全流程工具箱，支持大纲审核、章节仿写、参考文献、润色、防AIGC、中英互译、Word文档处理、格式转换等。Invoke when user needs to write, polish, or process thesis documents."
---

# Thesis Toolkit - 论文全流程工具箱

本科与硕士学位论文全流程工具箱，覆盖从大纲审核到最终文档处理的所有环节。

## 功能概述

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

## 任务分发

根据用户需求选择对应功能：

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

## 详细功能

### 1. 大纲审核

**适用场景**：用户需要审核/优化论文大纲

| 学科类型 | 触发条件 | 执行文件 |
|----------|----------|----------|
| 理工科 | 计算机、电子、机械、土木等 | `reference/outline-review-science.md` |
| 文科 | 文学、经管、教育、法学、传媒等 | `reference/outline-review-liberal.md` |

**审核要点**：
- 结构完整性（摘要、绪论、正文、结论、参考文献）
- 章节逻辑关系
- 标题层级规范
- 内容平衡性

---

### 2. 章节仿写

**适用场景**：用户需要仿写论文章节

#### 通用仿写（理工/文科均可）

| 任务 | 执行文件 |
|------|----------|
| 通用章节仿写 | `reference/structure-imitate-general.md` |

#### 理工科专用

| 章节类型 | 执行文件 |
|----------|----------|
| 绪论 | `reference/structure-imitate-science-introduction.md` |
| 摘要 | `reference/structure-imitate-science-abstract.md` |
| 实验章节 | `reference/structure-imitate-science-experiment.md` |

#### 文科专用

| 章节类型 | 执行文件 |
|----------|----------|
| 绪论 | `reference/structure-imitate-liberal-introduction.md` |
| 摘要 | `reference/structure-imitate-liberal-abstract.md` |
| 文献综述/理论章节 | `reference/structure-imitate-liberal-literature-review.md` |
| 案例分析/调研实证 | `reference/structure-imitate-liberal-case-analysis.md` |
| 对策与建议 | `reference/structure-imitate-liberal-policy.md` |

**仿写原则**：
- 提供参考范文 + 论文大纲 + 个人草稿
- 保持学术风格一致性
- 信息零丢失（不删除实验参数、数据、核心论点）
- Word适配：中文与英文/数字/公式之间加空格，使用全角中文标点

---

### 3. 参考文献

**适用场景**：用户需要参考文献匹配与格式化

| 任务 | 执行文件 |
|------|----------|
| 参考文献获取（GB/T 7714格式） | `reference/references.md` |
| 参考文献融合 | `reference/merge.md` |

**输出格式**：
- 期刊论文：`[序号] 作者. 题名[J]. 刊名, 年, 卷(期): 起止页码.`
- 学位论文：`[序号] 作者. 题名[D]. 保存地: 保存单位, 年份.`
- 专著：`[序号] 作者. 书名[M]. 版本. 出版地: 出版者, 出版年.`

---

### 4. 润色优化

**适用场景**：用户需要润色论文内容

| 适用类型 | 执行文件 |
|----------|----------|
| 通用润色 | `reference/polish.md` |
| 实验章节（理工科） | `reference/polish-science-experiment.md` |
| 文科章节 | `reference/polish-liberal.md` |

**润色要点**：
- 提升学术表达
- 优化句式结构
- 统一术语使用
- 保持逻辑连贯

---

### 5. 缩写与扩写

| 任务 | 执行文件 | 说明 |
|------|----------|------|
| 缩写 | `reference/abbreviate.md` | 精简内容，保留核心论点 |
| 扩写 | `reference/expand.md` | 扩展论述，增加细节 |

---

### 6. 防AIGC（去AI痕迹）

**适用场景**：用户需要降低AI生成痕迹

| 任务 | 执行文件 |
|------|----------|
| 防AIGC处理 | `reference/anti-aigc.md` |

**处理策略**：
- 替换AI高频词汇（"显著提升"→"有所提高"，"极大增强"→"得到增强"）
- 调整句式结构，避免过于规整
- 增加具体数据和个人观点
- 目标：AI检测概率 < 30%

---

### 7. 中英互译

| 翻译方向 | 执行文件 |
|----------|----------|
| 中 → 英 | `reference/zh-to-en.md` |
| 英 → 中 | `reference/en-to-zh.md` |

**翻译原则**：
- 保持学术术语准确性
- 符合目标语言表达习惯
- 保持原文逻辑结构

---

### 8. Word文档处理

**适用场景**：用户需要处理Word文档格式

| 功能 | 说明 | 关键技术 |
|------|------|----------|
| **封面插入** | 安全插入封面页 | 使用 `__copy__()` 方法，避免 `para.clear()` |
| **图片插入** | 在段落后插入图片 | 使用 `addnext()` 方法，避免 `insert_paragraph_before()` |
| **分页处理** | 在章节标题前添加分页符 | 自动识别章节标题 |
| **页眉页脚** | 从模板复制页眉页脚 | 保持格式一致性 |

**Python API示例**：

```python
from thesis_toolkit import ThesisProcessor

# 创建处理器
processor = ThesisProcessor("thesis.docx")

# 链式调用
processor \
    .load_template("template.docx") \
    .polish() \                    # 润色
    .insert_cover() \              # 插入封面
    .add_page_breaks() \           # 添加分页
    .save("output.docx")
```

---

### 9. 格式转换

| 转换方向 | 说明 | 依赖 |
|----------|------|------|
| Word → Markdown | 将.docx转换为结构化.md | python-docx |
| Markdown → Word | 将.md转换为.docx | pandoc |

**命令行示例**：

```bash
# Word转Markdown
python -m thesis_toolkit convert word2md thesis.docx -o thesis.md

# Markdown转Word
python -m thesis_toolkit convert md2word thesis.md -o thesis.docx --template template.docx
```

---

### 10. 结构化信息提取

**适用场景**：从论文中提取结构化信息（用于答辩PPT等）

| 任务 | 执行文件 |
|------|----------|
| 结构化信息提取 | `reference/extract-structured.md` |

**提取内容**：
- 论文标题、作者、摘要
- 研究背景与意义
- 研究方法与创新点
- 实验结果与结论
- 各章节核心内容

**输出格式**：JSON 或 Markdown 列表，便于后续处理

---

## 核心代码

### 基础设置

```python
import docx
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

class ThesisToolkit:
    """论文全流程工具箱"""
    
    def __init__(self, doc_path=None):
        self.doc = Document(doc_path) if doc_path else Document()
        self.template = None
    
    def load_template(self, template_path):
        """加载模板文件"""
        self.template = Document(template_path)
        return self
    
    def polish(self, style="general"):
        """
        润色文档
        
        Args:
            style: 润色风格 (general/science-experiment/liberal)
        """
        # 遍历所有段落
        for para in self.doc.paragraphs:
            # 替换AI高频词
            text = para.text
            text = self._remove_ai_phrases(text)
            
            # 优化句式
            text = self._optimize_sentences(text, style)
            
            if text != para.text:
                para.text = text
        
        return self
    
    def _remove_ai_phrases(self, text):
        """去除AI痕迹"""
        replacements = {
            "显著提升": "有所提高",
            "极大增强": "得到增强",
            "卓越表现": "表现良好",
            "不仅如此": "此外",
            "值得一提的是": "需要指出的是",
        }
        for old, new in replacements.items():
            text = text.replace(old, new)
        return text
    
    def _optimize_sentences(self, text, style):
        """根据风格优化句式"""
        if style == "science-experiment":
            # 实验章节：客观、准确、数据驱动
            pass
        elif style == "liberal":
            # 文科章节：论述充分、逻辑清晰
            pass
        return text
    
    def insert_cover(self, title, author, advisor, school, date=None):
        """插入封面页"""
        if self.template:
            # 从模板复制封面
            for para in self.template.paragraphs[:3]:  # 假设前3段是封面
                new_para = self.doc.add_paragraph()
                new_para._p.append(para._p.__copy__())
        else:
            # 创建默认封面
            title_para = self.doc.add_paragraph()
            title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = title_para.add_run(title)
            run.font.size = Pt(22)
            run.font.bold = True
            
            info_para = self.doc.add_paragraph()
            info_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            info_para.add_run(f"\n作者：{author}\n")
            info_para.add_run(f"指导教师：{advisor}\n")
            info_para.add_run(f"学校：{school}\n")
        
        return self
    
    def add_page_breaks(self):
        """在章节标题前添加分页符"""
        chapter_keywords = ["第1章", "第2章", "第3章", "第4章", "第5章",
                           "第一章", "第二章", "第三章", "第四章", "第五章",
                           "绪论", "结论", "参考文献", "致谢"]
        
        for para in self.doc.paragraphs:
            if any(keyword in para.text for keyword in chapter_keywords):
                # 在段落前插入分页符
                para.insert_paragraph_before().add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
        
        return self
    
    def insert_image(self, image_path, caption=None, width=Inches(5)):
        """插入图片"""
        # 添加图片
        self.doc.add_picture(image_path, width=width)
        
        # 添加图注
        if caption:
            caption_para = self.doc.add_paragraph()
            caption_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            caption_para.add_run(f"图 {caption}").font.size = Pt(10)
        
        return self
    
    def save(self, output_path):
        """保存文档"""
        self.doc.save(output_path)
        return output_path


# 便捷函数
def process_thesis(word_path, template_path=None, output_path=None, 
                   polish=True, insert_cover=True, add_page_breaks=True):
    """
    一站式论文处理
    
    Args:
        word_path: 输入Word文件路径
        template_path: 模板文件路径（可选）
        output_path: 输出文件路径
        polish: 是否润色
        insert_cover: 是否插入封面
        add_page_breaks: 是否添加分页符
    
    Returns:
        输出文件路径
    """
    toolkit = ThesisToolkit(word_path)
    
    if template_path:
        toolkit.load_template(template_path)
    
    if polish:
        toolkit.polish()
    
    if insert_cover:
        toolkit.insert_cover("标题", "作者", "导师", "学校")
    
    if add_page_breaks:
        toolkit.add_page_breaks()
    
    output = output_path or word_path.replace(".docx", "_processed.docx")
    return toolkit.save(output)
```

---

## 使用场景

| 用户指令 | 执行功能 |
|----------|----------|
| "帮我审核论文大纲" | 大纲审核 |
| "写个绪论" | 章节仿写（绪论） |
| "找几篇参考文献" | 参考文献获取 |
| "润色这段文字" | 润色优化 |
| "精简一下" | 缩写 |
| "写详细点" | 扩写 |
| "去一下AI痕迹" | 防AIGC |
| "翻译成英文" | 中英互译 |
| "插入封面" | Word文档处理 |
| "Word转Markdown" | 格式转换 |
| "提取论文要点" | 结构化信息提取 |

---

## 依赖安装

```bash
pip install python-docx pyyaml
```

可选依赖：
```bash
pip install pandoc  # 用于Markdown转换
```

---

## 输出标准

- **文档格式**：.docx（Word 2010+兼容）
- **参考文献格式**：GB/T 7714-2015
- **AI检测概率**：< 30%
- **风格评分**：70+/100

---

## 注意事项

1. **撰写顺序**：先做后写、由内向外——先完成方法章与实验，再写绪论与摘要
2. **信息零丢失**：严禁删除实验参数、数据、核心论点
3. **去AI化**：避免使用"显著提升""极大增强""卓越表现"等AI高频词
4. **Word适配**：中文与英文/数字/公式之间加空格，使用全角中文标点
5. **封面处理**：使用 `__copy__()` 方法，避免 `para.clear()`
6. **图片插入**：使用 `addnext()` 方法，避免 `insert_paragraph_before()`

---

## 参考文件

详见 `reference/` 目录：
- `outline-review-*.md` - 大纲审核指南
- `structure-imitate-*.md` - 章节仿写模板
- `references.md` - 参考文献获取
- `polish*.md` - 润色指南
- `anti-aigc.md` - 防AIGC处理
- `*-to-*.md` - 翻译指南
- `word-processing.md` - Word文档处理
- `format-convert.md` - 格式转换
