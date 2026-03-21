---
name: "ppt-generator"
description: "生成学术答辩PPT，包括封面、目录、内容页、图表页、致谢页等。Invoke when user needs to create presentation slides for thesis defense or academic presentation."
---

# PPT Generator

生成专业学术答辩PPT，支持多种页面类型和样式。

## 功能概述

1. **封面页** - 论文标题、学校、作者、导师、日期
2. **目录页** - 展示答辩结构
3. **章节标题页** - 每章开始的章节页
4. **内容页** - 带要点列表的内容展示
5. **图片页** - 插入图表、截图等
6. **致谢页** - 结束页

## 核心代码

### 基础设置

```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RgbColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# 学术配色
THEME_COLORS = {
    "primary": RgbColor(0x1E, 0x3A, 0x5F),      # 深蓝色
    "secondary": RgbColor(0xC9, 0xA2, 0x27),    # 金色
    "accent": RgbColor(0x4A, 0x90, 0xD9),       # 浅蓝色
    "text": RgbColor(0x33, 0x33, 0x33),         # 深灰色
}
```

### 生成完整PPT

```python
def generate_defense_ppt(
    output_path,
    title="论文标题",
    subtitle="答辩汇报",
    author="作者姓名",
    advisor="指导教师",
    date="2026年6月",
    school="学校名称",
    sections=None
):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # 1. 封面页
    create_title_slide(prs, title, subtitle, author, advisor, date, school)

    # 2. 目录页
    create_toc_slide(prs, [s["title"] for s in sections])

    # 3. 内容页
    for section in sections:
        create_section_slide(prs, section["title"], section_num)
        if "content" in section:
            create_content_slide(prs, section["title"], section["content"])
        if "image" in section:
            create_image_slide(prs, section["title"], section["image"])

    # 4. 致谢页
    create_thanks_slide(prs)

    prs.save(output_path)
```

### 页面类型

#### 封面页
- 学校名称（顶部）
- 论文标题（大字、深蓝色）
- 副标题（金色）
- 答辩人、指导教师、日期（底部）

#### 内容页
- 顶部色条（深蓝色）
- 标题（深蓝色）
- 要点列表（金色圆点）

#### 图片页
- 顶部色条
- 标题
- 居中图片（宽度10英寸）

## 使用场景

- 论文"答辩"需要PPT
- 学术"汇报"需要演示文稿
- 需要"生成PPT"
- 需要"制作答辩幻灯片"

## 依赖安装

```bash
pip install python-pptx
```

## 现有模块位置

- `thesis_core/ppt/generator.py` - 主PPT生成器

## 使用示例

```python
sections = [
    {
        "title": "研究背景",
        "content": [
            "大数据行业发展迅速",
            "薪资预测需求日益增长",
            "现有方法存在局限性"
        ]
    },
    {
        "title": "系统架构",
        "image": "docs/figures/system_architecture.png"
    },
    {
        "title": "实验结果",
        "content": [
            "随机森林模型MAE最低",
            "SHAP解释性分析有效",
            "系统运行稳定可靠"
        ]
    }
]

generate_defense_ppt(
    output_path="答辩PPT.pptx",
    title="大数据岗位薪资分析预测系统的设计与实现",
    author="你的名字",
    advisor="导师名字",
    school="XX大学",
    sections=sections
)
```

## 模板风格

- **classic** - 经典学术风格（深蓝+金色）
- **modern** - 现代简约风格（可选扩展）

## 输出

- `.pptx` 文件
- 16:9宽屏比例
- 适合学术答辩场合
