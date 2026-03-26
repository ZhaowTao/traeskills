---
name: "thesis-format-checker"
description: "自动检查论文中的图、表、参考文献格式。Invoke when user asks '检查论文格式' or '图/表编号是否正确' or after generating thesis."
---

# Thesis Format Checker

自动检查论文格式，包括图/表编号连续性、标题完整性、参考文献引用正确性。

## When to Use

- 用户询问"检查论文格式"
- 用户询问"图/表编号是否正确"
- 生成论文后自动调用
- 用户怀疑格式有问题时

## Capabilities

1. **图编号检查**
   - 检查图编号是否按章节连续（图3-1, 图3-2...）
   - 报告缺失或重复的图编号
   - 检查图标题是否存在

2. **表编号检查**
   - 检查表编号是否按章节连续（表3-1, 表3-2...）
   - 报告缺失或重复的表编号
   - 检查表标题是否存在

3. **参考文献检查**
   - 检查正文引用与参考文献列表是否匹配
   - 报告未引用的文献
   - 报告引用但未列出的文献

## Usage

```python
# 检查论文格式
from thesis_format_checker import check_thesis_format

result = check_thesis_format("path/to/thesis.docx")
print(result.report)
```

## Output Format

```
=== 论文格式检查报告 ===

【图编号检查】
✓ 图3-1 系统架构图
✓ 图3-2 数据库E-R图
✗ 缺少图3-3（检测到图3-2后直接是图3-4）

【表编号检查】
✓ 表3-1 系统模块划分
✓ 表4-1 采集字段设计

【标题检查】
✗ 图5-3 缺少标题
✗ 表7-2 缺少标题

【参考文献检查】
✓ 所有引用都有对应文献
✗ 文献[12]未被引用
```

## Implementation Notes

- 使用python-docx读取Word文档
- 使用正则表达式匹配图/表编号
- 检查标题在图/表前后1-3个段落内
