#!/usr/bin/env python3
"""
处理参考文献文件夹中的PDF文件
功能：1. 提取文本内容（阅读）
      2. 转换为Word文件
"""

import os
import sys
from pathlib import Path

# 参考文献文件夹路径
REFERENCES_DIR = Path(r"g:\bs\lw\参考文献")
# PDF处理脚本路径
PDF_EXTRACTOR = Path(r"g:\bs\scripts\pdf_extractor.py")

def process_pdf_files():
    """处理参考文献文件夹中的所有PDF文件"""
    # 确保参考文献文件夹存在
    if not REFERENCES_DIR.exists():
        print(f"错误：参考文献文件夹 {REFERENCES_DIR} 不存在")
        return
    
    # 获取所有PDF文件
    pdf_files = list(REFERENCES_DIR.glob("*.pdf"))
    if not pdf_files:
        print("错误：参考文献文件夹中没有PDF文件")
        return
    
    print(f"找到 {len(pdf_files)} 个PDF文件，开始处理...")
    
    for pdf_file in pdf_files:
        print(f"\n处理文件：{pdf_file.name}")
        
        # 1. 提取文本内容（阅读）
        print("1. 提取文本内容...")
        text_output = pdf_file.with_suffix(".txt")
        os.system(f'python "{PDF_EXTRACTOR}" extract "{pdf_file}" --format text > "{text_output}"')
        print(f"   文本提取完成，保存到：{text_output.name}")
        
        # 2. 转换为Word文件
        print("2. 转换为Word文件...")
        word_output = pdf_file.with_suffix(".docx")
        os.system(f'python "{PDF_EXTRACTOR}" convert "{pdf_file}" -o "{word_output}"')
        print(f"   转换完成，保存到：{word_output.name}")
    
    print("\n所有文件处理完成！")

if __name__ == "__main__":
    process_pdf_files()