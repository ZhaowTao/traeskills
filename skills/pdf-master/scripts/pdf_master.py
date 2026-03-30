#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF Master - 全能PDF处理工具
整合所有PDF处理功能：阅读、提取、转换、批量处理
"""

import os
import sys
import argparse
import tempfile
import re
from pathlib import Path
from datetime import datetime

# 导入必要的库
try:
    import fitz  # PyMuPDF
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
    from docx.oxml.ns import qn
    from docx.enum.style import WD_STYLE_TYPE
    from PIL import Image
    import io
    import json
except ImportError:
    print("正在安装必要的依赖...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pymupdf", "python-docx", "pillow", "-q"])
    import fitz
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
    from docx.oxml.ns import qn
    from docx.enum.style import WD_STYLE_TYPE
    from PIL import Image
    import io
    import json


class PDFMaster:
    """PDF Master - 全能PDF处理工具"""
    
    def __init__(self):
        self.doc = None
        self.current_page = 0
        
    def clean_text(self, text):
        """清理文本"""
        if not text:
            return ""
        text = ''.join(c for c in text if ord(c) >= 32 or c in '\n\t')
        text = re.sub(r'[ \t]+', ' ', text)
        text = re.sub(r'\n{3,}', '\n\n', text)
        return text.strip()
    
    def get_pdf_info(self, pdf_path):
        """获取PDF信息"""
        doc = fitz.open(pdf_path)
        info = {
            "file": str(pdf_path),
            "pages": len(doc),
            "metadata": doc.metadata,
            "size": Path(pdf_path).stat().st_size
        }
        doc.close()
        return info
    
    def extract_text(self, pdf_path, start_page=None, end_page=None):
        """提取文本"""
        doc = fitz.open(pdf_path)
        total_pages = len(doc)
        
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
    
    def extract_tables(self, pdf_path):
        """提取表格"""
        doc = fitz.open(pdf_path)
        tables = []
        
        for page_num in range(len(doc)):
            page = doc[page_num]
            try:
                for table in page.find_tables().tables:
                    table_data = []
                    for row in table.extract():
                        table_data.append([cell.strip() if cell else "" for cell in row])
                    if table_data:
                        tables.append({
                            "page": page_num + 1,
                            "data": table_data
                        })
            except:
                pass
        
        doc.close()
        return tables
    
    def detect_heading_level(self, text, font_size, is_bold):
        """检测标题级别"""
        if not text or len(text) > 100:
            return 0
        
        if font_size >= 18 or (is_bold and font_size >= 16):
            return 1
        elif font_size >= 14 or (is_bold and font_size >= 12):
            return 2
        elif font_size >= 12 and is_bold:
            return 3
        
        if re.match(r'^[\d一二三四五六七八九十]+[、.．]', text):
            return 2
        if text.endswith('：') or text.endswith(':'):
            return 3
        
        return 0
    
    def set_chinese_font(self, run, font_name='宋体', font_size=10.5, bold=False):
        """设置中文字体"""
        run.font.name = 'Times New Roman'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
        run.font.size = Pt(font_size)
        run.font.bold = bold
    
    def convert_to_word(self, pdf_path, output_path=None, mode='advanced'):
        """转换为Word"""
        pdf_path = Path(pdf_path)
        if output_path is None:
            output_path = pdf_path.with_suffix(".docx")
        else:
            output_path = Path(output_path)
        
        print(f"开始转换: {pdf_path.name}")
        print(f"模式: {mode}")
        
        doc = fitz.open(pdf_path)
        total_pages = len(doc)
        print(f"总页数: {total_pages}")
        
        self.doc = Document()
        style = self.doc.styles['Normal']
        style.font.name = 'Times New Roman'
        style._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        style.font.size = Pt(10.5)
        
        for page_num in range(total_pages):
            print(f"处理第 {page_num + 1}/{total_pages} 页...")
            
            page = doc[page_num]
            if page_num > 0:
                self.doc.add_page_break()
            
            blocks = page.get_text("dict")["blocks"]
            
            for block in blocks:
                if "lines" not in block:
                    continue
                
                block_text = []
                max_font_size = 0
                is_bold = False
                has_formula = False
                
                for line in block["lines"]:
                    line_text = ""
                    for span in line["spans"]:
                        text = span["text"]
                        font_size = span.get("size", 10)
                        flags = span.get("flags", 0)
                        
                        if any(c in text for c in ['∑', '∫', '√', 'α', 'β', 'π', '≤', '≥', '≠']):
                            has_formula = True
                        
                        max_font_size = max(max_font_size, font_size)
                        if flags & 2 ** 4:
                            is_bold = True
                        
                        line_text += text
                    
                    if line_text.strip():
                        block_text.append(line_text)
                
                if not block_text:
                    continue
                
                full_text = "\n".join(block_text)
                
                if has_formula and len(full_text) < 200 and mode == 'advanced':
                    try:
                        bbox = block["bbox"]
                        rect = fitz.Rect(bbox)
                        zoom = 3
                        mat = fitz.Matrix(zoom, zoom)
                        pix = page.get_pixmap(matrix=mat, clip=rect)
                        
                        img_data = pix.tobytes("png")
                        img = Image.open(io.BytesIO(img_data))
                        
                        temp_img_path = output_path.with_suffix('.temp.png')
                        img.save(temp_img_path, 'PNG', quality=95)
                        
                        para = self.doc.add_paragraph()
                        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        run = para.add_run()
                        img_width = min(img.width / 150, 6)
                        run.add_picture(str(temp_img_path), width=Inches(img_width))
                        para.paragraph_format.space_before = Pt(6)
                        para.paragraph_format.space_after = Pt(6)
                        
                        temp_img_path.unlink()
                    except Exception as e:
                        print(f"公式处理失败: {e}")
                        self.add_text_block(full_text, max_font_size, is_bold)
                else:
                    self.add_text_block(full_text, max_font_size, is_bold)
        
        self.doc.save(output_path)
        doc.close()
        
        print(f"\n转换完成: {output_path}")
        pdf_size = pdf_path.stat().st_size
        docx_size = output_path.stat().st_size
        print(f"原PDF大小: {pdf_size / 1024:.2f} KB")
        print(f"Word大小: {docx_size / 1024:.2f} KB")
        
        return output_path
    
    def add_text_block(self, text, font_size=10.5, bold=False):
        """添加文本块"""
        if not text.strip():
            return
        
        heading_level = self.detect_heading_level(text, font_size, bold)
        
        if heading_level > 0:
            self.doc.add_heading(self.clean_text(text), level=heading_level)
        else:
            para = self.doc.add_paragraph()
            run = para.add_run(self.clean_text(text))
            self.set_chinese_font(run, font_size=font_size, bold=bold)
            para.paragraph_format.space_after = Pt(6)
            para.paragraph_format.line_spacing = 1.5
    
    def batch_process(self, folder_path, output_folder=None):
        """批量处理"""
        folder = Path(folder_path)
        if not folder.exists():
            print(f"错误：文件夹 {folder_path} 不存在")
            return
        
        if output_folder:
            output_folder = Path(output_folder)
            output_folder.mkdir(exist_ok=True)
        else:
            output_folder = folder
        
        pdf_files = list(folder.glob("*.pdf"))
        if not pdf_files:
            print("错误：文件夹中没有PDF文件")
            return
        
        print(f"找到 {len(pdf_files)} 个PDF文件，开始处理...")
        
        for pdf_file in pdf_files:
            print(f"\n处理文件：{pdf_file.name}")
            try:
                output_file = output_folder / pdf_file.with_suffix(".docx").name
                self.convert_to_word(pdf_file, output_file)
                print(f"✓ 转换成功")
            except Exception as e:
                print(f"✗ 转换失败: {e}")
        
        print("\n所有文件处理完成！")


def main():
    parser = argparse.ArgumentParser(description="PDF Master - 全能PDF处理工具")
    parser.add_argument("command", choices=["info", "extract", "tables", "convert", "batch"],
                        help="要执行的命令")
    parser.add_argument("input", help="输入文件或文件夹路径")
    parser.add_argument("--output", "-o", help="输出文件路径")
    parser.add_argument("--start", "-s", type=int, help="起始页码")
    parser.add_argument("--end", "-e", type=int, help="结束页码")
    parser.add_argument("--mode", "-m", choices=["basic", "advanced"], default="advanced",
                        help="转换模式")
    parser.add_argument("--format", "-f", choices=["json", "text"], default="text",
                        help="输出格式")
    
    args = parser.parse_args()
    
    master = PDFMaster()
    input_path = Path(args.input)
    
    if args.command == "info":
        info = master.get_pdf_info(input_path)
        if args.format == "json":
            print(json.dumps(info, ensure_ascii=False, indent=2))
        else:
            print(f"文件: {info['file']}")
            print(f"页数: {info['pages']}")
            print(f"大小: {info['size']} 字节")
            print("元数据:")
            for key, value in info['metadata'].items():
                if value:
                    print(f"  {key}: {value}")
    
    elif args.command == "extract":
        result = master.extract_text(input_path, args.start, args.end)
        if args.format == "json":
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            for page in result["pages"]:
                print(f"=== 第 {page['page_number']} 页 ===")
                print(page['text'])
                print()
    
    elif args.command == "tables":
        tables = master.extract_tables(input_path)
        if args.format == "json":
            print(json.dumps(tables, ensure_ascii=False, indent=2))
        else:
            for i, table in enumerate(tables):
                print(f"=== 表格 {i+1} (第 {table['page']} 页) ===")
                for row in table['data']:
                    print("\t".join(row))
                print()
    
    elif args.command == "convert":
        output_path = args.output if args.output else input_path.with_suffix(".docx")
        master.convert_to_word(input_path, output_path, args.mode)
    
    elif args.command == "batch":
        master.batch_process(input_path, args.output)


if __name__ == "__main__":
    main()
