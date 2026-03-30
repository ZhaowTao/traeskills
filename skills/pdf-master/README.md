# PDF Master - 全能PDF处理工具包

## 📦 包含内容

本工具包包含PDF Master技能和所有相关的Python脚本，提供全面的PDF处理功能。

### 文件结构
```
pdf-master-complete/
├── skill/
│   └── SKILL.md              # Trae IDE技能文件
├── scripts/
│   ├── pdf_master.py         # 主程序（推荐）
│   ├── pdf_extractor.py      # 基础PDF提取
│   ├── optimized_pdf_converter.py  # 优化版转换
│   ├── formula_pdf_converter.py    # 公式处理
│   ├── comprehensive_pdf_converter.py  # 综合转换
│   ├── advanced_pdf_converter.py     # 高级转换
│   └── process_references.py         # 批量处理
├── docs/
│   └── (文档目录)
└── README.md                 # 本文件
```

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install pymupdf python-docx pillow
```

### 2. 安装Trae技能

**Windows:**
```powershell
# 创建技能目录
mkdir "%USERPROFILE%\.trae\skills\pdf-master"

# 复制技能文件
copy "skill\SKILL.md" "%USERPROFILE%\.trae\skills\pdf-master\"
```

**macOS/Linux:**
```bash
mkdir -p ~/.trae/skills/pdf-master
cp skill/SKILL.md ~/.trae/skills/pdf-master/
```

### 3. 重启Trae IDE

安装完成后，重启Trae IDE使技能生效。

## 📖 使用方法

### 命令行使用

```bash
# 进入scripts目录
cd scripts

# 获取PDF信息
python pdf_master.py info "文件.pdf"

# 提取文本
python pdf_master.py extract "文件.pdf" --start 1 --end 5

# 提取表格
python pdf_master.py tables "文件.pdf"

# 转换为Word（高级模式）
python pdf_master.py convert "文件.pdf" --mode advanced

# 批量处理文件夹
python pdf_master.py batch "文件夹路径"
```

### Trae IDE中使用

在Trae聊天框中输入：
- "帮我处理这个PDF文件"
- "将PDF转换为Word"
- "提取PDF中的表格"

## ✨ 功能特性

- **PDF阅读**：高清渲染，支持页面导航
- **文本提取**：智能分段，保留格式
- **表格提取**：自动识别，数据导出
- **公式处理**：高清转换，LaTeX支持
- **PDF转Word**：多种模式，中文优化
- **批量处理**：文件夹处理，进度显示

## 🔧 系统要求

- Python 3.7+
- Windows/macOS/Linux
- Trae IDE 0.6.0+（可选）

## 📋 依赖清单

```
pymupdf>=1.23.0
python-docx>=0.8.11
pillow>=9.0.0
```

## 📝 更新日志

### v2.0.0 (2026-03-29)
- 整合所有PDF处理功能
- 新增PDF Master主程序
- 优化中文文档处理
- 增强数学公式识别

## 🤝 使用建议

1. **学术论文**：使用 `pdf_master.py convert --mode advanced`
2. **批量处理**：使用 `pdf_master.py batch`
3. **快速转换**：使用 `optimized_pdf_converter.py`

## ⚠️ 注意事项

- 单个PDF建议不超过500MB
- 建议单次处理不超过200页
- 部分加密PDF可能无法处理

## 📞 技术支持

如有问题，请查看：
- SKILL.md 文件中的详细说明
- 各脚本文件的文档字符串
- GitHub仓库: https://github.com/ZhaowTao/traeskills

---

**PDF Master** - 让PDF处理变得简单高效！
