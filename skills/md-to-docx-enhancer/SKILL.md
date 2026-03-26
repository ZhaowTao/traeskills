---
name: "md-to-docx-enhancer"
description: "优化Markdown转Word过程，自动处理表格标题、图片标题、章节编号。Invoke when converting Markdown to Word for thesis generation."
---

# Markdown to Docx Enhancer

优化Markdown转Word过程，自动处理表格标题、图片标题、章节编号等格式问题。

## When to Use

- 生成论文时将Markdown转换为Word
- 用户需要优化转换格式
- 处理表格/图片标题时

## Capabilities

1. **表格标题自动处理**
   - 在表格之前插入表格标题
   - 标题格式：居中、加粗、宋体
   - 支持Markdown表格语法

2. **图片标题自动处理**
   - 在图片之后插入图片标题
   - 标题格式：居中、10号字
   - 支持Markdown图片语法

3. **章节编号自动处理**
   - 自动为章节添加正确编号
   - 维护章节层级关系
   - 支持1级、2级、3级标题

4. **自定义样式模板**
   - 支持加载自定义Word样式模板
   - 应用模板中的字体、间距、页边距

## Usage

```python
from md_to_docx_enhancer import convert_md_to_docx

convert_md_to_docx(
    markdown_content,
    output_path="thesis.docx",
    template_path="template.docx"  # 可选
)
```

## Markdown Format Support

### 表格标题
```markdown
表3-1 系统模块划分

| 模块 | 功能 |
|------|------|
| 用户管理 | 注册登录 |
```

### 图片标题
```markdown
![系统架构图](figures/arch.png)

图3-1 系统架构图
```

### 章节标题
```markdown
# 第1章 绪论
## 1.1 研究背景
### 1.1.1 问题提出
```

## Implementation Notes

- 使用python-docx处理Word文档
- 使用正则表达式解析Markdown
- 表格标题在表格之前，图片标题在图片之后
- 支持自定义样式模板
