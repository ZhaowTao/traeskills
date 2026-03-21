---
name: "thesis-figures"
description: "生成论文所需的学术图表，包括架构图、流程图、性能对比图、ER图等。Invoke when user needs to create charts, figures, or diagrams for thesis/papers."
---

# Thesis Figures Generator

生成专业学术论文所需的各类图表。

## 功能概述

| 图表类型 | 说明 | 触发关键词 |
|----------|------|-----------|
| **系统架构图** | 三层架构（数据层、服务层、展示层）或四层架构（展示层、接口层、业务逻辑层、数据持久层） | 系统架构、架构图、分层结构 |
| **流程图** | 数据处理流程、系统工作流程 | 流程图、数据流程、工作流程 |
| **性能对比图** | MAE、R²、RMSE等指标对比 | 性能对比、MAE、R²、模型对比 |
| **特征重要性图** | 显示各特征对预测的贡献度 | 特征重要性、SHAP、贡献度 |
| **雷达图** | 多模型综合性能对比 | 雷达图、综合对比 |
| **ER图** | 数据库实体关系图，含PK/FK标注 | ER图、实体关系图、数据库关系图 |
| **序列图** | 系统交互序列 | 序列图、时序图、交互图 |

## 任务分发

根据用户需求选择对应功能：

| 用户需求 | 执行 |
|----------|------|
| 系统架构图、三层架构、四层架构 | 生成架构图（300 DPI） |
| ER图、实体关系图、数据库关系图 | 生成ER图（300 DPI） |
| 流程图、数据流程、工作流程 | 生成流程图（300 DPI） |
| 性能对比、MAE、R²、模型对比 | 生成性能对比图（300 DPI） |
| 特征重要性、SHAP、贡献度 | 生成特征重要性图（300 DPI） |
| 雷达图、综合对比 | 生成雷达图（300 DPI） |
| 序列图、时序图、交互图 | 生成序列图（300 DPI） |

## 核心代码

### 基础设置

```python
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 学术配色方案
COLORS = {
    'primary': '#2E86AB',      # 深蓝色
    'secondary': '#A23B72',    # 紫红色
    'tertiary': '#F18F01',     # 橙色
    'success': '#3A7D44',      # 绿色
    'layer_bg': '#E8EEF5',     # 层背景色（浅蓝）
    'border': '#333333',       # 边框色
    'text': '#333333',         # 文字色
    'arrow': '#666666',        # 箭头色
}
```

### 1. 生成系统架构图（三层架构）

```python
def generate_architecture_3layer(output_path):
    """生成三层架构图：数据层、服务层、展示层"""
    fig, ax = plt.subplots(1, 1, figsize=(14, 10), dpi=300)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # 展示层
    display_layer = mpatches.FancyBboxPatch(
        (1, 7.5), 12, 2, boxstyle='round,pad=0.1',
        facecolor=COLORS['primary'], alpha=0.8
    )
    ax.add_patch(display_layer)
    ax.text(7, 8.5, '展示层 (Presentation Layer)', 
            ha='center', va='center', fontsize=14, color='white', fontweight='bold')
    ax.text(3, 8, 'Web前端', ha='center', va='center', fontsize=11, color='white')
    ax.text(7, 8, '移动端APP', ha='center', va='center', fontsize=11, color='white')
    ax.text(11, 8, 'API接口', ha='center', va='center', fontsize=11, color='white')

    # 服务层
    service_layer = mpatches.FancyBboxPatch(
        (1, 4.5), 12, 2, boxstyle='round,pad=0.1',
        facecolor=COLORS['secondary'], alpha=0.8
    )
    ax.add_patch(service_layer)
    ax.text(7, 5.5, '服务层 (Service Layer)', 
            ha='center', va='center', fontsize=14, color='white', fontweight='bold')
    ax.text(3, 5, '数据处理', ha='center', va='center', fontsize=11, color='white')
    ax.text(7, 5, '模型预测', ha='center', va='center', fontsize=11, color='white')
    ax.text(11, 5, '用户管理', ha='center', va='center', fontsize=11, color='white')

    # 数据层
    data_layer = mpatches.FancyBboxPatch(
        (1, 1.5), 12, 2, boxstyle='round,pad=0.1',
        facecolor=COLORS['success'], alpha=0.8
    )
    ax.add_patch(data_layer)
    ax.text(7, 2.5, '数据层 (Data Layer)', 
            ha='center', va='center', fontsize=14, color='white', fontweight='bold')
    ax.text(3, 2, 'MySQL', ha='center', va='center', fontsize=11, color='white')
    ax.text(7, 2, 'Redis', ha='center', va='center', fontsize=11, color='white')
    ax.text(11, 2, '文件存储', ha='center', va='center', fontsize=11, color='white')

    # 箭头
    ax.annotate('', xy=(7, 7.5), xytext=(7, 6.5), 
                arrowprops=dict(arrowstyle='->', color='gray', lw=2))
    ax.annotate('', xy=(7, 4.5), xytext=(7, 3.5), 
                arrowprops=dict(arrowstyle='->', color='gray', lw=2))

    plt.title('系统架构图', fontsize=16, fontweight='bold', pad=20)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
```

### 2. 生成系统架构图（四层架构）

```python
def generate_architecture_4layer(output_path):
    """生成四层架构图：展示层、接口层、业务逻辑层、数据持久层"""
    fig, ax = plt.subplots(1, 1, figsize=(14, 12), dpi=300)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 12)
    ax.axis('off')

    # 展示层
    display_layer = mpatches.FancyBboxPatch(
        (1, 9.5), 12, 2, boxstyle='round,pad=0.1',
        facecolor='#E8EEF5', edgecolor=COLORS['border'], linewidth=2
    )
    ax.add_patch(display_layer)
    ax.text(7, 10.5, '展示层 (Presentation Layer)', 
            ha='center', va='center', fontsize=14, color=COLORS['text'], fontweight='bold')
    ax.text(3, 10, 'Web前端', ha='center', va='center', fontsize=11, color=COLORS['text'])
    ax.text(7, 10, '移动端APP', ha='center', va='center', fontsize=11, color=COLORS['text'])
    ax.text(11, 10, 'API接口', ha='center', va='center', fontsize=11, color=COLORS['text'])

    # 接口层
    interface_layer = mpatches.FancyBboxPatch(
        (1, 7), 12, 2, boxstyle='round,pad=0.1',
        facecolor='#D4E5F7', edgecolor=COLORS['border'], linewidth=2
    )
    ax.add_patch(interface_layer)
    ax.text(7, 8, '接口层 (Interface Layer)', 
            ha='center', va='center', fontsize=14, color=COLORS['text'], fontweight='bold')
    ax.text(4, 7.5, 'REST API', ha='center', va='center', fontsize=11, color=COLORS['text'])
    ax.text(10, 7.5, 'WebSocket', ha='center', va='center', fontsize=11, color=COLORS['text'])

    # 业务逻辑层
    service_layer = mpatches.FancyBboxPatch(
        (1, 4.5), 12, 2, boxstyle='round,pad=0.1',
        facecolor='#C0D8F0', edgecolor=COLORS['border'], linewidth=2
    )
    ax.add_patch(service_layer)
    ax.text(7, 5.5, '业务逻辑层 (Business Logic)', 
            ha='center', va='center', fontsize=14, color=COLORS['text'], fontweight='bold')
    ax.text(3, 5, '数据处理', ha='center', va='center', fontsize=11, color=COLORS['text'])
    ax.text(7, 5, '模型预测', ha='center', va='center', fontsize=11, color=COLORS['text'])
    ax.text(11, 5, '用户管理', ha='center', va='center', fontsize=11, color=COLORS['text'])

    # 数据持久层
    data_layer = mpatches.FancyBboxPatch(
        (1, 2), 12, 2, boxstyle='round,pad=0.1',
        facecolor='#A8C8E8', edgecolor=COLORS['border'], linewidth=2
    )
    ax.add_patch(data_layer)
    ax.text(7, 3, '数据持久层 (Data Persistence)', 
            ha='center', va='center', fontsize=14, color=COLORS['text'], fontweight='bold')
    ax.text(3, 2.5, 'MySQL', ha='center', va='center', fontsize=11, color=COLORS['text'])
    ax.text(7, 2.5, 'Redis', ha='center', va='center', fontsize=11, color=COLORS['text'])
    ax.text(11, 2.5, '文件存储', ha='center', va='center', fontsize=11, color=COLORS['text'])

    # 箭头
    ax.annotate('', xy=(7, 9.5), xytext=(7, 9), 
                arrowprops=dict(arrowstyle='->', color=COLORS['arrow'], lw=2))
    ax.annotate('', xy=(7, 7), xytext=(7, 6.5), 
                arrowprops=dict(arrowstyle='->', color=COLORS['arrow'], lw=2))
    ax.annotate('', xy=(7, 4.5), xytext=(7, 4), 
                arrowprops=dict(arrowstyle='->', color=COLORS['arrow'], lw=2))

    plt.title('系统架构图', fontsize=16, fontweight='bold', pad=20)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
```

### 3. 生成ER图

```python
def generate_er_diagram(output_path):
    """生成数据库ER图"""
    fig, ax = plt.subplots(1, 1, figsize=(14, 10), dpi=300)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # 实体：用户表
    user_entity = mpatches.FancyBboxPatch(
        (1, 6), 3, 3, boxstyle='round,pad=0.05',
        facecolor='white', edgecolor=COLORS['primary'], linewidth=2
    )
    ax.add_patch(user_entity)
    ax.text(2.5, 8.7, '用户表 (User)', ha='center', va='center', 
            fontsize=12, fontweight='bold', color=COLORS['primary'])
    ax.text(2.5, 8.2, 'PK: id', ha='center', va='center', fontsize=10)
    ax.text(2.5, 7.7, 'username', ha='center', va='center', fontsize=10)
    ax.text(2.5, 7.2, 'email', ha='center', va='center', fontsize=10)
    ax.text(2.5, 6.7, 'created_at', ha='center', va='center', fontsize=10)

    # 实体：订单表
    order_entity = mpatches.FancyBboxPatch(
        (8, 6), 3, 3, boxstyle='round,pad=0.05',
        facecolor='white', edgecolor=COLORS['secondary'], linewidth=2
    )
    ax.add_patch(order_entity)
    ax.text(9.5, 8.7, '订单表 (Order)', ha='center', va='center', 
            fontsize=12, fontweight='bold', color=COLORS['secondary'])
    ax.text(9.5, 8.2, 'PK: id', ha='center', va='center', fontsize=10)
    ax.text(9.5, 7.7, 'FK: user_id', ha='center', va='center', fontsize=10)
    ax.text(9.5, 7.2, 'amount', ha='center', va='center', fontsize=10)
    ax.text(9.5, 6.7, 'status', ha='center', va='center', fontsize=10)

    # 关系线
    ax.annotate('', xy=(8, 7.5), xytext=(4, 7.5),
                arrowprops=dict(arrowstyle='-', color=COLORS['arrow'], lw=2))
    ax.text(6, 7.8, '1:N', ha='center', va='center', fontsize=10, fontweight='bold')

    plt.title('数据库ER图', fontsize=16, fontweight='bold', pad=20)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
```

### 4. 生成性能对比图

```python
def generate_performance_comparison(output_path, models, mae_values, r2_values=None):
    """生成模型性能对比图"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), dpi=300)
    
    # MAE对比
    colors_list = [COLORS['primary'], COLORS['secondary'], COLORS['tertiary'], COLORS['success']]
    bars1 = ax1.bar(models, mae_values, color=colors_list[:len(models)])
    ax1.set_ylabel('MAE (元)', fontsize=12)
    ax1.set_title('模型性能对比 - MAE', fontsize=14, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    
    # 在柱子上添加数值
    for bar, val in zip(bars1, mae_values):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{val:.2f}', ha='center', va='bottom', fontsize=10)
    
    # R²对比（如果有）
    if r2_values:
        bars2 = ax2.bar(models, r2_values, color=colors_list[:len(models)])
        ax2.set_ylabel('R²', fontsize=12)
        ax2.set_title('模型性能对比 - R²', fontsize=14, fontweight='bold')
        ax2.set_ylim(0, 1)
        ax2.grid(axis='y', alpha=0.3)
        
        for bar, val in zip(bars2, r2_values):
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'{val:.4f}', ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
```

### 5. 生成特征重要性图

```python
def generate_feature_importance(output_path, features, importance_values):
    """生成特征重要性图"""
    fig, ax = plt.subplots(figsize=(10, 8), dpi=300)
    
    # 排序
    sorted_idx = np.argsort(importance_values)
    features_sorted = [features[i] for i in sorted_idx]
    importance_sorted = [importance_values[i] for i in sorted_idx]
    
    # 水平条形图
    colors = [COLORS['primary'] if i > len(features)/2 else COLORS['secondary'] 
              for i in range(len(features))]
    bars = ax.barh(features_sorted, importance_sorted, color=colors)
    
    ax.set_xlabel('重要性', fontsize=12)
    ax.set_title('特征重要性分析', fontsize=14, fontweight='bold')
    ax.grid(axis='x', alpha=0.3)
    
    # 添加数值标签
    for bar, val in zip(bars, importance_sorted):
        width = bar.get_width()
        ax.text(width, bar.get_y() + bar.get_height()/2.,
                f'{val:.3f}', ha='left', va='center', fontsize=9, 
                bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
```

### 6. 生成雷达图

```python
def generate_radar_chart(output_path, models, metrics, scores):
    """生成雷达图对比多个模型"""
    fig, ax = plt.subplots(figsize=(10, 10), dpi=300, subplot_kw=dict(projection='polar'))
    
    angles = np.linspace(0, 2 * np.pi, len(metrics), endpoint=False).tolist()
    angles += angles[:1]  # 闭合
    
    colors = [COLORS['primary'], COLORS['secondary'], COLORS['tertiary']]
    
    for i, (model, score) in enumerate(zip(models, scores)):
        values = score.tolist()
        values += values[:1]  # 闭合
        ax.plot(angles, values, 'o-', linewidth=2, label=model, color=colors[i])
        ax.fill(angles, values, alpha=0.15, color=colors[i])
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(metrics, fontsize=11)
    ax.set_ylim(0, 1)
    ax.set_title('模型综合性能对比', fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
    ax.grid(True)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
```

### 7. 生成流程图

```python
def generate_flowchart(output_path, steps):
    """生成流程图"""
    fig, ax = plt.subplots(figsize=(12, len(steps) * 1.5 + 2), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, len(steps) * 1.5 + 2)
    ax.axis('off')
    
    colors = [COLORS['primary'], COLORS['secondary'], COLORS['tertiary'], 
              COLORS['success'], '#6B5B95', '#88B04B']
    
    for i, step in enumerate(steps):
        y_pos = len(steps) * 1.5 - i * 1.5
        
        # 绘制步骤框
        box = mpatches.FancyBboxPatch(
            (2, y_pos - 0.5), 8, 1, boxstyle='round,pad=0.1',
            facecolor=colors[i % len(colors)], alpha=0.8
        )
        ax.add_patch(box)
        
        # 步骤编号和内容
        ax.text(1.5, y_pos, f'{i+1}', ha='center', va='center', 
                fontsize=14, fontweight='bold', color='white',
                bbox=dict(boxstyle='circle', facecolor=colors[i % len(colors)]))
        ax.text(6, y_pos, step, ha='center', va='center', 
                fontsize=12, color='white', fontweight='bold')
        
        # 箭头
        if i < len(steps) - 1:
            ax.annotate('', xy=(6, y_pos - 0.6), xytext=(6, y_pos - 0.9),
                       arrowprops=dict(arrowstyle='->', color='gray', lw=2))
    
    plt.title('系统流程图', fontsize=16, fontweight='bold', pad=20)
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
```

## 使用场景

- 用户需要生成"论文图表"
- 用户需要"系统架构图"
- 用户需要"性能对比图"
- 用户需要"流程图"
- 用户需要"ER图"
- 用户需要"特征重要性图"
- 用户需要"雷达图"
- 用户需要"序列图"
- 用户需要为答辩制作"可视化"

## 依赖安装

```bash
pip install matplotlib numpy
```

## 输出格式

- **PNG图片**（300 DPI，适合论文打印）
- **背景**：白色
- **字体**：中英文兼容
- **配色**：学术风格，适合论文

## 使用示例

用户说：
- "帮我生成一个系统架构图" → 询问三层还是四层架构
- "做个性能对比图" → 询问模型和数据
- "生成ER图" → 询问实体和关系
- "画个流程图" → 询问流程步骤

## 注意事项

1. 所有图表统一输出 300 DPI PNG 格式
2. 支持中英文标签
3. 图表尺寸适合论文 A4 页面
4. 配色方案经过学术优化，打印效果好
