#!/usr/bin/env python3
"""
PDF 文本提取与转换工具
支持功能：文本提取、表格提取、转换为 Word 格式
"""

import sys
import json
import argparse
from pathlib import Path

try:
    import fitz  # PyMuPDF
except ImportError:
    print("正在安装 PyMuPDF...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pymupdf", "-q"])
    import fitz

try:
    import docx
    from docx.shared import Pt, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    print("正在安装 python-docx...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx", "-q"])
    import docx
    from docx.shared import Pt, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH


def extract_text(pdf_path, start_page=None, end_page=None):
    """
    从 PDF 中提取文本内容
    
    参数:
        pdf_path: PDF 文件路径
        start_page: 起始页码（从1开始）
        end_page: 结束页码（从1开始）
    
    返回:
        dict: 包含提取的文本和元数据
    """
    doc = fitz.open(pdf_path)
    total_pages = len(doc)
    
    # 确定处理的页面范围
    start = (start_page - 1) if start_page else 0
    end = end_page if end_page else total_pages
    start = max(0, min(start, total_pages - 1))
    end = max(start + 1, min(end, total_pages))
    
    result = {
        "file": str(pdf_path),
        "total_pages": total_pages,
        "extracted_pages": f"{start + 1}-{end}",
        "pages": []
    }
    
    for page_num in range(start, end):
        page = doc[page_num]
        text = page.get_text("text")
        result["pages"].append({
            "page_number": page_num + 1,
            "text": text.strip()
        })
    
    doc.close()
    return result


def extract_tables(pdf_path, page_numbers=None):
    """
    从 PDF 中提取表格数据
    
    参数:
        pdf_path: PDF 文件路径
        page_numbers: 要提取的页面列表，None 表示所有页面
    
    返回:
        list: 包含每个表格的二维数组
    """
    doc = fitz.open(pdf_path)
    tables = []
    
    page_range = page_numbers if page_numbers else range(len(doc))
    
    for page_num in page_range:
        if page_num >= len(doc):
            break
        page = doc[page_num]
        
        # 尝试提取表格
        for table in page.find_tables().tables:
            table_data = []
            for row in table.extract():
                table_data.append([cell.strip() if cell else "" for cell in row])
            if table_data:
                tables.append({
                    "page": page_num + 1,
                    "data": table_data
                })
    
    doc.close()
    return tables


def pdf_to_word(pdf_path, output_path=None, preserve_layout=True):
    """
    将 PDF 转换为 Word 文档
    
    参数:
        pdf_path: PDF 文件路径
        output_path: 输出 Word 文件路径，None 则自动生成
        preserve_layout: 是否尽量保持原始布局
    
    返回:
        str: 生成的 Word 文件路径
    """
    if output_path is None:
        output_path = str(Path(pdf_path).with_suffix(".docx"))
    
    doc = fitz.open(pdf_path)
    word_doc = docx.Document()
    
    # 设置默认字体和大小
    style = word_doc.styles['Normal']
    style.font.name = 'Arial'
    style.font.size = Pt(11)
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        
        # 添加页面标题
        if page_num > 0:
            word_doc.add_page_break()
        
        title = word_doc.add_heading(f'第 {page_num + 1} 页', level=2)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # 提取文本块并保持基本格式
        blocks = page.get_text("dict")["blocks"]
        
        for block in blocks:
            if "lines" in block:
                text_lines = []
                for line in block["lines"]:
                    line_text = ""
                    for span in line["spans"]:
                        line_text += span["text"]
                    text_lines.append(line_text)
                
                if text_lines:
                    paragraph_text = "\n".join(text_lines)
                    para = word_doc.add_paragraph(paragraph_text)
                    para.paragraph_format.space_after = Pt(6)
    
    word_doc.save(output_path)
    doc.close()
    
    return output_path


def get_pdf_info(pdf_path):
    """
    获取 PDF 文件的基本信息
    
    返回:
        dict: PDF 元数据
    """
    doc = fitz.open(pdf_path)
    
    info = {
        "file": str(pdf_path),
        "pages": len(doc),
        "metadata": doc.metadata,
        "size": Path(pdf_path).stat().st_size
    }
    
    doc.close()
    return info


def main():
    parser = argparse.ArgumentParser(description="PDF 处理工具")
    parser.add_argument("command", choices=["extract", "tables", "convert", "info"],
                        help="要执行的命令")
    parser.add_argument("file", help="PDF 文件路径")
    parser.add_argument("--output", "-o", help="输出文件路径")
    parser.add_argument("--start", "-s", type=int, help="起始页码")
    parser.add_argument("--end", "-e", type=int, help="结束页码")
    parser.add_argument("--format", "-f", choices=["json", "text"], default="json",
                        help="输出格式")
    
    args = parser.parse_args()
    pdf_path = Path(args.file)
    
    if not pdf_path.exists():
        print(f"错误：文件 {pdf_path} 不存在")
        sys.exit(1)
    
    if args.command == "extract":
        result = extract_text(pdf_path, args.start, args.end)
        if args.format == "json":
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            for page in result["pages"]:
                print(f"=== 第 {page['page_number']} 页 ===")
                print(page['text'])
                print()
    
    elif args.command == "tables":
        tables = extract_tables(pdf_path)
        if args.format == "json":
            print(json.dumps(tables, ensure_ascii=False, indent=2))
        else:
            for i, table in enumerate(tables):
                print(f"=== 表格 {i+1} (第 {table['page']} 页) ===")
                for row in table['data']:
                    print("\t".join(row))
                print()
    
    elif args.command == "convert":
        output_path = pdf_to_word(pdf_path, args.output)
        print(f"转换完成，输出文件：{output_path}")
    
    elif args.command == "info":
        info = get_pdf_info(pdf_path)
        if args.format == "json":
            print(json.dumps(info, ensure_ascii=False, indent=2))
        else:
            print(f"文件: {info['file']}")
            print(f"页数: {info['pages']}")
            print(f"大小: {info['size']} 字节")
            print(f"PDF 版本: {info['format_version']}")
            print("元数据:")
            for key, value in info['metadata'].items():
                if value:
                    print(f"  {key}: {value}")


if __name__ == "__main__":
    main()