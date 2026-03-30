---
name: "pdf-master"
description: "全能PDF处理工具，支持PDF阅读、文本提取、表格提取、公式处理、PDF转Word、批量处理等所有功能。当用户需要处理PDF文件、提取内容、转换格式或分析PDF数据时使用。"
---

# PDF Master - 全能PDF处理工具

## 功能概述

PDF Master 是一个功能全面的PDF处理工具集，整合了PDF阅读、文本提取、表格提取、数学公式处理、PDF转Word转换、批量处理等所有功能。针对中文文档和学术PDF进行了深度优化。

## 核心功能模块

### 1. PDF阅读与预览
- **PDF转图片**：将PDF页面渲染为高清PNG图片（300 DPI）
- **HTML预览**：生成美观的HTML阅读界面
- **页面导航**：支持指定页码范围查看

### 2. 文本提取
- **全文提取**：提取PDF中的所有文本内容
- **分页提取**：支持指定页码范围提取
- **智能分段**：自动识别段落和章节结构
- **编码修复**：自动处理中文编码问题

### 3. 表格提取
- **自动识别**：智能识别PDF中的表格
- **数据导出**：提取为结构化数据格式
- **格式保留**：保持表格的行列结构

### 4. 公式处理
- **公式检测**：自动识别数学公式
- **高清渲染**：将公式转换为高清图像
- **LaTeX支持**：保留公式原始格式

### 5. PDF转Word
- **基础转换**：快速转换为Word文档
- **高级转换**：优化排版和格式保留
- **中文优化**：针对中文文档特殊处理
- **批量转换**：支持整个文件夹批量处理

### 6. 批量处理
- **文件夹处理**：批量处理多个PDF文件
- **自动分类**：按文件类型自动分类输出
- **进度显示**：实时显示处理进度

## 工具脚本清单

### 核心脚本

1. **pdf_master.py** - PDF Master主程序（推荐）
   ```bash
   # 获取PDF信息
   python pdf_master.py info "file.pdf"
   
   # 提取文本
   python pdf_master.py extract "file.pdf" --format text --start 1 --end 5
   
   # 提取表格
   python pdf_master.py tables "file.pdf" --format text
   
   # 转换为Word（高级模式）
   python pdf_master.py convert "file.pdf" --mode advanced
   
   # 批量处理
   python pdf_master.py batch "folder_path"
   ```

2. **pdf_extractor.py** - 基础PDF提取工具
3. **optimized_pdf_converter.py** - 优化版PDF转Word
4. **formula_pdf_converter.py** - 公式友好型转换器
5. **comprehensive_pdf_converter.py** - 综合转换器
6. **advanced_pdf_converter.py** - 高级转换器
7. **process_references.py** - 批量处理工具

## 快速开始

### 场景1：提取PDF文本
```bash
python scripts/pdf_master.py extract "论文.pdf" --format text --start 1 --end 10
```

### 场景2：PDF转Word（推荐）
```bash
python scripts/pdf_master.py convert "论文.pdf" --mode advanced
```

### 场景3：批量处理文件夹
```bash
python scripts/pdf_master.py batch "参考文献文件夹"
```

### 场景4：提取表格数据
```bash
python scripts/pdf_master.py tables "数据报告.pdf" --format text
```

## 技术特点

### 智能识别
- **标题识别**：根据字体大小和粗细自动识别标题级别
- **段落检测**：智能识别段落边界和结构
- **列表识别**：自动识别项目符号和编号列表
- **表格检测**：自动识别表格结构

### 中文优化
- **字体设置**：使用宋体（中文）+ Times New Roman（英文）
- **编码处理**：自动处理GBK、UTF-8等编码
- **排版优化**：1.5倍行距，符合中文阅读习惯
- **标点处理**：正确处理中文标点符号

### 图像处理
- **高DPI渲染**：支持216 DPI高清图像提取
- **智能缩放**：自动调整图像大小适应页面
- **格式优化**：PNG格式，质量95%
- **居中显示**：图像自动居中排版

### 公式处理
- **符号检测**：自动识别数学符号（∑、∫、√、α、β等）
- **高清转换**：公式转换为高清图像
- **边界检测**：智能裁剪公式区域
- **批量处理**：支持大量公式批量转换

## 输出质量

### 文本质量
- 完整保留原文内容
- 正确处理中文编码
- 智能识别段落结构
- 保留原始字体样式

### 格式质量
- 标题层级正确
- 列表格式保留
- 表格结构完整
- 图像清晰度高

### 文件大小
- Word文件通常比PDF小50-90%
- 图像质量可调
- 支持压缩选项

## 故障排除

### 常见问题1：依赖安装失败
```bash
pip install pymupdf python-docx pillow
```

### 常见问题2：中文显示乱码
- 确保系统安装了宋体、黑体等中文字体
- 检查文件编码是否为UTF-8

### 常见问题3：公式转换失败
- 使用pdf_master.py convert --mode advanced获得最佳效果
- 确保PDF中的公式是矢量图形而非图像

### 常见问题4：转换速度慢
- 大型PDF（>100页）需要更长时间
- 包含大量图像的PDF处理较慢
- 建议分批处理超大文档

## 最佳实践

### 学术论文处理
1. 使用 pdf_master.py convert --mode advanced 获得最佳效果
2. 检查公式是否正确转换
3. 验证表格数据完整性
4. 手动调整特殊格式

### 批量文档处理
1. 使用 pdf_master.py batch 批量处理
2. 按文件类型分类存放
3. 定期检查处理结果
4. 备份原始PDF文件

### 商务文档处理
1. 使用 optimized_pdf_converter.py 快速转换
2. 重点检查表格和图表
3. 验证页眉页脚
4. 调整页面边距

## 版本信息

- **版本**：2.0.0
- **更新日期**：2026-03-29
- **更新内容**：
  - 整合所有PDF处理功能
  - 新增PDF Master主程序
  - 优化中文处理
  - 增强公式识别
  - 改进图像质量

## 依赖要求

```bash
# 必需依赖
pip install pymupdf python-docx pillow

# 可选依赖（用于高级功能）
pip install numpy matplotlib pandas
```

## 使用示例

### 示例1：处理单篇论文
```bash
# 转换为Word
python scripts/pdf_master.py convert "毕业论文.pdf" --mode advanced

# 输出：毕业论文.docx
```

### 示例2：提取关键信息
```bash
# 获取PDF信息
python scripts/pdf_master.py info "报告.pdf"

# 提取前5页文本
python scripts/pdf_master.py extract "报告.pdf" --start 1 --end 5
```

### 示例3：批量处理参考文献
```bash
# 处理整个文件夹
python scripts/pdf_master.py batch "参考文献文件夹"

# 自动生成Word文件
```

## 注意事项

1. **文件大小限制**：单个PDF建议不超过500MB
2. **页数限制**：建议单次处理不超过200页
3. **图像质量**：高清转换会生成较大文件
4. **编码问题**：确保PDF使用标准编码
5. **版权保护**：部分加密PDF可能无法处理

## 更新日志

### v2.0.0 (2026-03-29)
- 整合所有PDF处理功能
- 新增PDF Master主程序
- 优化中文文档处理
- 增强数学公式识别
- 改进图像提取质量
- 统一工具入口

### v1.5.0 (2026-03-28)
- 新增公式友好型转换器
- 优化表格提取功能
- 改进批量处理能力

### v1.0.0 (2026-03-27)
- 初始版本发布
- 基础PDF转Word功能
- 文本和表格提取

---

**PDF Master** - 让PDF处理变得简单高效！
