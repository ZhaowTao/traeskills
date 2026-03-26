---
name: "thesis-version-manager"
description: "管理论文版本和变更记录，自动生成版本号、CHANGELOG。Invoke when user says '提交新版本' or '生成CHANGELOG' or '对比版本'."
---

# Thesis Version Manager

管理论文的不同版本和变更记录，自动生成版本号、CHANGELOG、版本对比。

## When to Use

- 用户说"提交新版本"
- 用户说"生成CHANGELOG"
- 用户说"对比版本"
- 需要记录修改历史时

## Capabilities

1. **版本号自动生成**
   - 自动检测当前最新版本
   - 生成递增版本号（v1, v2, v3...）
   - 记录版本时间戳

2. **修改摘要记录**
   - 提示用户输入修改内容摘要
   - 支持分类标签（格式修复、内容更新、bug修复）
   - 保存到版本历史

3. **CHANGELOG自动生成**
   - 收集所有版本记录
   - 生成格式化的CHANGELOG.md
   - 按时间倒序排列

4. **版本对比**
   - 对比两个版本之间的差异
   - 高亮显示新增、删除、修改
   - 生成差异报告

## Usage

```python
from thesis_version_manager import VersionManager

vm = VersionManager("path/to/thesis/project")

# 创建新版本
vm.create_version(summary="修复图5-3和图5-4顺序", tags=["格式修复"])

# 生成CHANGELOG
vm.generate_changelog()

# 对比版本
vm.compare_versions("v32", "v33")
```

## Version Record Format

```json
{
  "versions": [
    {
      "version": "v33",
      "date": "2025-03-26",
      "summary": "修复图和表编号顺序",
      "tags": ["格式修复"],
      "files_changed": ["03_chapter3_v11.md", "05_chapter5_v11.md"]
    }
  ]
}
```

## CHANGELOG Format

```markdown
# 论文改进日志

## 2025-03-26 版本 v33
- 修复图5-3和图5-4顺序颠倒问题
- 添加表3-1系统模块划分标题

## 2025-03-26 版本 v32
- 修复表格标题显示问题
```

## Implementation Notes

- 版本记录保存在`.thesis_versions.json`
- CHANGELOG.md自动生成在项目根目录
- 支持Git集成，自动获取提交信息
