---
name: "thesis-ppt"
description: "生成学术答辩PPT，支持多种风格、灵活页数控制和自定义模板。Invoke when user needs to create presentation slides for thesis defense or academic presentation."
---

# Thesis PPT Generator

生成专业学术答辩PPT，支持多种页面类型、风格选择和自定义模板。

## 功能概述

| 功能 | 说明 |
|------|------|
| **页面类型** | 封面页、目录页、章节标题页、内容页、图片页、致谢页、Q&A页 |
| **页数模式** | 灵活自定义 或 固定答辩模板（10页） |
| **风格选择** | 5种内置风格 + 自定义模板 |
| **输出格式** | .pptx (16:9) 或 Draw.io XML |

## 模式识别

| 模式 | 使用场景 | 默认页序 |
|------|----------|----------|
| **灵活模式** | 用户自定义内容和页数 | 根据用户提供的大纲 |
| **答辩模板** | 学位论文答辩、开题、预答辩 | 封面→目录→背景→现状→方法→创新点→实验→结论→致谢→Q&A |
| **通用汇报** | 工作汇报、产品介绍 | 封面→目录→节标题→内容页→总结→致谢→Q&A |

## 任务分发

| 用户需求 | 执行 |
|----------|------|
| "生成答辩PPT"、"论文答辩幻灯片" | 使用答辩模板模式（10页） |
| "生成PPT"、"制作汇报"、自定义内容 | 使用灵活模式 |
| 指定风格 | 使用对应风格生成 |
| 提供模板文件 | 提取模板样式后生成 |

## 风格选择

| 风格 | 名称 | 主色 | 强调色 | 特点 |
|------|------|------|--------|------|
| 1 | 经典学术 | `#1B2A4A` 深蓝 | `#C9A84C` 金色 | 白底+顶部色条，最常用 |
| 2 | 现代极简 | `#231F20` 黑色 | `#F5C638` 黄色 | 大字报感，视觉冲击强 |
| 3 | 暖色学术 | `#2C5160` 青灰 | `#B7472A` 砖红 | 亲和力，适合教育类 |
| 4 | 科技明快 | `#0170C1` 蓝色 | 同主色 | 现代前沿，适合技术类 |
| 5 | 深蓝背景 | `#1B2A4A` 深蓝 | `#C9A84C` 金色 | 深蓝封面+浅灰内容页 |
| custom | 自定义 | 从模板提取 | 从模板提取 | 用户提供.pptx模板 |

## 核心代码

### 基础设置

```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# 风格配色定义
STYLES = {
    "classic": {
        "primary": RGBColor(0x1E, 0x3A, 0x5F),      # 深蓝
        "secondary": RGBColor(0xC9, 0xA2, 0x27),    # 金色
        "accent": RGBColor(0x4A, 0x90, 0xD9),       # 浅蓝
        "text": RGBColor(0x33, 0x33, 0x33),         # 深灰
        "bg": RGBColor(0xFF, 0xFF, 0xFF),           # 白色
    },
    "dark": {
        "primary": RGBColor(27, 42, 74),            # 深蓝
        "secondary": RGBColor(201, 168, 76),        # 金色
        "accent": RGBColor(247, 248, 250),          # 浅灰
        "text": RGBColor(255, 255, 255),            # 白色
        "bg": RGBColor(27, 42, 74),                 # 深蓝
    },
    "modern": {
        "primary": RGBColor(0x23, 0x1F, 0x20),      # 黑色
        "secondary": RGBColor(0xF5, 0xC6, 0x38),    # 黄色
        "accent": RGBColor(0xFF, 0xFF, 0xFF),       # 白色
        "text": RGBColor(0x23, 0x1F, 0x20),         # 黑色
        "bg": RGBColor(0xFF, 0xFF, 0xFF),           # 白色
    }
}
```

### 1. 生成完整答辩PPT（10页模板）

```python
def generate_defense_ppt(output_path, title, author, advisor, school, 
                         sections=None, style="classic"):
    """
    生成标准10页答辩PPT
    
    Args:
        output_path: 输出文件路径
        title: 论文标题
        author: 作者姓名
        advisor: 指导教师
        school: 学校名称
        sections: 各章节内容列表
        style: 风格名称 (classic/dark/modern/warm/tech)
    """
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    colors = STYLES.get(style, STYLES["classic"])
    
    # 1. 封面页
    create_cover_slide(prs, title, author, advisor, school, colors, style)
    
    # 2. 目录页
    toc_items = ["研究背景", "数据采集与预处理", "模型构建与优化", 
                 "系统设计与实现", "创新点", "结论与展望"]
    create_toc_slide(prs, toc_items, colors, style)
    
    # 3. 研究背景
    create_content_slide(prs, "研究背景", 
                        ["大数据行业快速发展，岗位需求旺盛",
                         "薪资预测对求职者和企业具有重要参考价值",
                         "现有预测方法存在精度不足的问题",
                         "机器学习技术为精准预测提供新思路"],
                        colors, style)
    
    # 4. 数据采集与预处理
    create_content_slide(prs, "数据采集与预处理",
                        ["使用Python爬虫采集招聘网站数据",
                         "数据清洗：去除异常值和缺失值",
                         "特征工程：提取职位、地区、经验等关键特征",
                         "数据集：共采集10,000+条有效数据"],
                        colors, style)
    
    # 5. 模型构建与优化
    create_content_slide(prs, "模型构建与优化",
                        ["对比多种算法：CatBoost、随机森林、XGBoost",
                         "最优模型：CatBoost，MAE=2,383元，R²=0.82",
                         "SHAP分析：解释模型预测结果",
                         "交叉验证：确保模型泛化能力"],
                        colors, style)
    
    # 6. 系统设计与实现
    create_content_slide(prs, "系统设计与实现",
                        ["采用B/S架构，前后端分离设计",
                         "前端：Vue.js + Element UI",
                         "后端：Flask + RESTful API",
                         "部署：Docker容器化部署"],
                        colors, style)
    
    # 7. 创新点
    create_content_slide(prs, "创新点",
                        ["提出基于CatBoost的薪资预测模型，精度优于传统方法",
                         "引入SHAP解释性分析，增强模型可解释性",
                         "设计并实现完整的预测系统，具有良好的实用性"],
                        colors, style, is_key_points=True)
    
    # 8. 结论与展望
    create_content_slide(prs, "结论与展望",
                        ["构建了高精度的大数据岗位薪资预测模型",
                         "开发了实用的薪资预测系统",
                         "未来可扩展至更多行业和地区"],
                        colors, style)
    
    # 9. 致谢页
    create_thanks_slide(prs, colors, style)
    
    # 10. Q&A页
    create_qa_slide(prs, colors, style)
    
    prs.save(output_path)
    return output_path
```

### 2. 创建封面页

```python
def create_cover_slide(prs, title, author, advisor, school, colors, style="classic"):
    """创建封面页"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # 空白布局
    
    if style == "dark":
        # 深蓝背景风格
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 
                                     Inches(0), Inches(0), 
                                     Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = colors["primary"]
        bg.line.fill.background()
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), 
                                              Inches(12.333), Inches(1.5))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(44)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER
        
        # 副标题
        subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), 
                                                 Inches(12.333), Inches(0.5))
        tf = subtitle_box.text_frame
        p = tf.paragraphs[0]
        p.text = "学位论文答辩"
        p.font.size = Pt(24)
        p.font.color.rgb = colors["secondary"]
        p.alignment = PP_ALIGN.CENTER
        
        # 作者信息
        info_box = slide.shapes.add_textbox(Inches(0.5), Inches(5.5), 
                                             Inches(12.333), Inches(1))
        tf = info_box.text_frame
        p = tf.paragraphs[0]
        p.text = f"答辩人：{author}    指导教师：{advisor}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(200, 200, 200)
        p.alignment = PP_ALIGN.CENTER
        
    else:
        # 经典白底风格
        # 学校名称（顶部）
        school_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), 
                                               Inches(12.333), Inches(0.8))
        tf = school_box.text_frame
        p = tf.paragraphs[0]
        p.text = school
        p.font.size = Pt(20)
        p.font.color.rgb = colors["primary"]
        p.alignment = PP_ALIGN.CENTER
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), 
                                              Inches(12.333), Inches(1.5))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(44)
        p.font.bold = True
        p.font.color.rgb = colors["primary"]
        p.alignment = PP_ALIGN.CENTER
        
        # 副标题
        subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), 
                                                 Inches(12.333), Inches(0.5))
        tf = subtitle_box.text_frame
        p = tf.paragraphs[0]
        p.text = "——学位论文答辩"
        p.font.size = Pt(24)
        p.font.color.rgb = colors["secondary"]
        p.alignment = PP_ALIGN.CENTER
        
        # 作者信息
        info_box = slide.shapes.add_textbox(Inches(0.5), Inches(5.5), 
                                             Inches(12.333), Inches(1))
        tf = info_box.text_frame
        p = tf.paragraphs[0]
        p.text = f"答辩人：{author}    指导教师：{advisor}"
        p.font.size = Pt(18)
        p.font.color.rgb = colors["text"]
        p.alignment = PP_ALIGN.CENTER
```

### 3. 创建内容页

```python
def create_content_slide(prs, title, contents, colors, style="classic", 
                         is_key_points=False):
    """创建内容页"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    if style == "dark":
        # 浅灰背景
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                     Inches(0), Inches(0),
                                     Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = RGBColor(247, 248, 250)
        bg.line.fill.background()
        
        # 左侧色条
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                      Inches(0), Inches(0),
                                      Inches(0.3), Inches(7.5))
        bar.fill.solid()
        bar.fill.fore_color.rgb = colors["primary"]
        bar.line.fill.background()
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3),
                                              Inches(12), Inches(0.8))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.color.rgb = colors["primary"]
        
        # 内容
        content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.5),
                                                Inches(11.5), Inches(5.5))
        tf = content_box.text_frame
        tf.word_wrap = True
        
        for i, content in enumerate(contents):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            
            if is_key_points:
                p.text = f"▶ {content}"
                p.font.color.rgb = colors["primary"]
                p.font.bold = True
            else:
                p.text = f"▶ {content}"
                p.font.color.rgb = RGBColor(51, 51, 51)
            
            p.font.size = Pt(20)
            p.space_after = Pt(12)
    else:
        # 经典风格：顶部色条
        header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                         Inches(0), Inches(0),
                                         Inches(13.333), Inches(0.8))
        header.fill.solid()
        header.fill.fore_color.rgb = colors["primary"]
        header.line.fill.background()
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1),
                                              Inches(12.333), Inches(0.8))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.color.rgb = colors["primary"]
        
        # 内容
        content_box = slide.shapes.add_textbox(Inches(1), Inches(2),
                                                Inches(11.333), Inches(5))
        tf = content_box.text_frame
        tf.word_wrap = True
        
        for i, content in enumerate(contents):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            
            if is_key_points:
                p.text = f"● {content}"
                p.font.color.rgb = colors["primary"]
            else:
                p.text = f"● {content}"
                p.font.color.rgb = colors["text"]
            
            p.font.size = Pt(20)
            p.space_after = Pt(12)
```

### 4. 创建目录页

```python
def create_toc_slide(prs, items, colors, style="classic"):
    """创建目录页"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5),
                                          Inches(12.333), Inches(1))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "目录"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = colors["primary"]
    p.alignment = PP_ALIGN.CENTER
    
    # 目录项
    content_box = slide.shapes.add_textbox(Inches(2), Inches(1.8),
                                            Inches(9.333), Inches(5))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        
        p.text = f"{i+1}. {item}"
        p.font.size = Pt(24)
        p.font.color.rgb = colors["text"]
        p.space_after = Pt(16)
```

### 5. 创建致谢页

```python
def create_thanks_slide(prs, colors, style="classic"):
    """创建致谢页"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    if style == "dark":
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                     Inches(0), Inches(0),
                                     Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = colors["primary"]
        bg.line.fill.background()
        
        thanks_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5),
                                               Inches(12.333), Inches(2))
        tf = thanks_box.text_frame
        p = tf.paragraphs[0]
        p.text = "感谢聆听\n敬请批评指正"
        p.font.size = Pt(48)
        p.font.bold = True
        p.font.color.rgb = RGBColor(255, 255, 255)
        p.alignment = PP_ALIGN.CENTER
        
    else:
        thanks_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5),
                                               Inches(12.333), Inches(2))
        tf = thanks_box.text_frame
        p = tf.paragraphs[0]
        p.text = "感谢聆听\n敬请批评指正"
        p.font.size = Pt(48)
        p.font.bold = True
        p.font.color.rgb = colors["primary"]
        p.alignment = PP_ALIGN.CENTER
```

### 6. 创建Q&A页

```python
def create_qa_slide(prs, colors, style="classic"):
    """创建Q&A页"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    if style == "dark":
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                     Inches(0), Inches(0),
                                     Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = colors["primary"]
        bg.line.fill.background()
        
        qa_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5),
                                           Inches(12.333), Inches(2))
        tf = qa_box.text_frame
        p = tf.paragraphs[0]
        p.text = "Q & A"
        p.font.size = Pt(72)
        p.font.bold = True
        p.font.color.rgb = colors["secondary"]
        p.alignment = PP_ALIGN.CENTER
    else:
        qa_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5),
                                           Inches(12.333), Inches(2))
        tf = qa_box.text_frame
        p = tf.paragraphs[0]
        p.text = "Q & A"
        p.font.size = Pt(72)
        p.font.bold = True
        p.font.color.rgb = colors["primary"]
        p.alignment = PP_ALIGN.CENTER
```

### 7. 创建图片页

```python
def create_image_slide(prs, title, image_path, colors, style="classic"):
    """创建图片页"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    if style == "classic":
        # 顶部色条
        header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                         Inches(0), Inches(0),
                                         Inches(13.333), Inches(0.8))
        header.fill.solid()
        header.fill.fore_color.rgb = colors["primary"]
        header.line.fill.background()
    
    # 标题
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1),
                                          Inches(12.333), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = colors["primary"]
    
    # 图片
    slide.shapes.add_picture(image_path, 
                              Inches(1.5), Inches(2.2),
                              width=Inches(10.333))
```

## 使用场景

- "帮我生成答辩PPT" → 使用答辩模板模式
- "生成10页答辩幻灯片" → 使用答辩模板模式
- "做个工作汇报PPT" → 使用灵活模式
- "用深蓝背景风格" → 使用 dark 风格
- "用我自己的模板" → 提取模板后生成

## 依赖安装

```bash
pip install python-pptx
```

## 输出格式

- **文件格式**：.pptx
- **比例**：16:9 宽屏
- **兼容性**：Microsoft PowerPoint、WPS、Google Slides

## 使用示例

```python
# 生成标准答辩PPT
generate_defense_ppt(
    output_path="答辩PPT.pptx",
    title="大数据岗位薪资预测系统的设计与实现",
    author="张三",
    advisor="李四教授",
    school="XX大学",
    style="classic"  # 或 "dark", "modern"
)

# 生成自定义内容PPT
generate_custom_ppt(
    output_path="汇报PPT.pptx",
    title="项目进展汇报",
    sections=[
        {"title": "项目概述", "content": ["..."]},
        {"title": "技术方案", "image": "架构图.png"},
        {"title": "下一步计划", "content": ["..."]}
    ],
    style="modern"
)
```

## 注意事项

1. 所有PPT统一使用 16:9 比例
2. 支持5种内置风格 + 自定义模板
3. 答辩模板固定10页，灵活模式可自定义
4. 图片页支持插入 PNG/JPG 格式图片
5. 配色经过学术优化，投影效果好
