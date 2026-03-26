---
name: "figure-generator"
description: "生成论文所需的图表（系统架构图、流程图、ER图）。Invoke when user needs '系统架构图' or '流程图' or 'ER图' or any thesis diagram."
---

# Figure Generator

生成论文所需的图表，包括系统架构图、流程图、ER图，自动处理中文显示和布局优化。

## When to Use

- 用户需要"系统架构图"
- 用户需要"流程图"
- 用户需要"ER图"
- 需要生成任何论文图表时

## Capabilities

1. **系统架构图生成**
   - 支持三层架构（表示层、业务层、数据层）
   - 自动处理中文显示（STHeiti字体）
   - 优化布局避免元素重叠

2. **流程图生成**
   - 支持标准流程图元素
   - 开始/结束（椭圆）
   - 处理（矩形）
   - 判断（菱形）
   - 自动连接节点

3. **ER图生成**
   - 支持实体、属性、关系
   - 使用不同颜色区分实体类型
   - 自动布局避免重叠

4. **布局优化**
   - 检测元素重叠
   - 自动调整位置
   - 保持对齐和间距

## Usage

```python
from figure_generator import FigureGenerator

fg = FigureGenerator()

# 生成系统架构图
fg.draw_system_architecture(
    layers=["表示层", "业务层", "数据层"],
    components={
        "表示层": ["前端页面", "LayUI框架"],
        "业务层": ["Flask API", "薪资预测"],
        "数据层": ["MySQL", "模型文件"]
    },
    output_path="figures/arch.png"
)

# 生成流程图
fg.draw_flowchart(
    steps=["开始", "登录", "验证", "成功"],
    decisions={"验证": ["成功", "失败"]},
    output_path="figures/flow.png"
)

# 生成ER图
fg.draw_er_diagram(
    entities=["User", "Prediction"],
    relationships=[("User", "Prediction", "1:N")],
    output_path="figures/er.png"
)
```

## Output Format

- 格式：PNG
- 分辨率：300 DPI
- 尺寸：根据内容自动调整
- 中文支持：使用STHeiti字体

## Implementation Notes

- 使用PIL/Pillow绘制图形
- 自动检测中文字体（STHeiti）
- 布局算法使用网格系统
- 支持自定义颜色和样式
