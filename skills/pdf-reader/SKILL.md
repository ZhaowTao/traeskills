---
name: "pdf-reader"
description: "将PDF转换为图片和HTML预览，阅读PDF文档内容。Invoke when user asks to read, view, or extract content from PDF files."
---

# PDF Reader

将PDF文档转换为可阅读的格式，支持HTML预览和OCR文字识别。

## 功能概述

1. **PDF转图片** - 使用PyMuPDF将PDF每一页渲染为高清PNG图片（300 DPI）
2. **HTML预览** - 生成美观的HTML阅读界面，可在浏览器中查看所有页面
3. **OCR识别** - 提取图片中的文字内容（需要安装Tesseract或使用在线工具）

## 核心代码

### PDF转图片

```python
import fitz

def pdf_to_images(pdf_path, output_dir, dpi=300):
    doc = fitz.open(pdf_path)
    zoom = dpi / 72
    mat = fitz.Matrix(zoom, zoom)

    for page_num in range(len(doc)):
        page = doc[page_num]
        pix = page.get_pixmap(matrix=mat, alpha=False)
        image_path = f"{output_dir}/page_{page_num+1:04d}.png"
        pix.save(image_path)

    doc.close()
```

### 生成HTML预览

```python
def generate_html_preview(image_dir, output_filename):
    # 创建精美的HTML阅读界面
    # 支持响应式布局、页面导航、悬停效果
    pass
```

## 使用场景

- 用户想要"阅读"PDF文件内容
- 用户想要"查看"PDF里的内容
- 用户想要将PDF转换为可编辑格式
- 用户想要把PDF放到知识库

## 依赖安装

```bash
pip install pymupdf
```

## 输出结构

```
project/
├── raw_pdfs/                    # 原始PDF
├── temp_images/                 # 转换的图片
│   └── document_name/
│       ├── page_0001.png
│       └── ...
├── preview/                     # HTML预览
│   └── document_preview.html
└── final_docs/                  # 文档摘要
    └── document_summary.md
```

## 使用示例

用户说："帮我读取这个PDF文件" 或 "我想看看这个PDF里有什么"

1. 调用pdf_to_images()将PDF转为图片
2. 调用generate_html_preview()生成HTML预览
3. 打开HTML文件让用户查看
