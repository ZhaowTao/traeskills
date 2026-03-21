---
name: "chart-generator"
description: "生成论文所需的学术图表，包括架构图、流程图、性能对比图等。Invoke when user needs to create charts, figures, or diagrams for thesis/papers."
---

# Chart Generator

生成专业学术论文所需的各类图表。

## 功能概述

1. **系统架构图** - 展示系统三层架构（数据层、服务层、展示层）
2. **流程图** - 数据处理流程、系统工作流程
3. **性能对比图** - MAE、R²、RMSE等指标对比
4. **特征重要性图** - 显示各特征对预测的贡献度
5. **雷达图** - 多模型综合性能对比
6. **ER图** - 数据库实体关系图
7. **序列图** - 系统交互序列

## 核心代码

### 基础设置

```python
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 学术配色
COLORS = {
    'primary': '#2E86AB',      # 深蓝色
    'secondary': '#A23B72',    # 紫红色
    'tertiary': '#F18F01',     # 橙色
    'success': '#3A7D44',      # 绿色
}
```

### 生成系统架构图

```python
def generate_system_architecture(output_path):
    fig, ax = plt.subplots(1, 1, figsize=(14, 10), dpi=300)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # 绘制各层：数据层、服务层、展示层
    # 使用 FancyBboxPatch 绘制带圆角的矩形
    pass
```

### 性能对比图

```python
def generate_performance_comparison(results):
    models = ['CatBoost', '随机森林', 'Ridge回归']
    mae_values = [3384.25, 2603.87, 6398.62]

    plt.figure(figsize=(10, 6))
    bars = plt.bar(models, mae_values, color=ACADEMIC_COLORS)
    plt.ylabel('MAE (元)')
    plt.title('模型性能对比 - 平均绝对误差')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
```

## 使用场景

- 用户需要生成"论文图表"
- 用户需要"系统架构图"
- 用户需要"性能对比图"
- 用户需要"流程图"
- 用户需要为答辩制作"可视化"

## 依赖安装

```bash
pip install matplotlib numpy
```

## 现有模块位置

| 文件 | 功能 |
|------|------|
| `thesis_core/figures/architecture.py` | 系统架构图 |
| `thesis_core/figures/flowchart.py` | 流程图 |
| `thesis_core/figures/er_diagram.py` | ER图 |
| `thesis_core/figures/sequence.py` | 序列图 |
| `scripts/generate_paper_figures.py` | 综合图表生成 |

## 输出格式

- PNG图片（300 DPI，适合论文打印）
- 支持透明背景
- 中英文标签兼容

## 使用示例

用户说："帮我生成一个系统架构图" 或 "做个性能对比图"

1. 确定图表类型
2. 准备数据（或使用模拟数据）
3. 调用对应函数生成图表
4. 保存为PNG文件
