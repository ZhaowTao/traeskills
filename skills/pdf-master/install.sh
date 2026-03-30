#!/bin/bash

echo "=========================================="
echo "   PDF Master - 安装程序"
echo "=========================================="
echo ""

# 检查Python
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未检测到Python3，请先安装Python 3.7+"
    exit 1
fi

echo "[1/4] 正在安装依赖..."
pip3 install pymupdf python-docx pillow -q
if [ $? -ne 0 ]; then
    echo "[错误] 依赖安装失败"
    exit 1
fi
echo "[✓] 依赖安装完成"

echo ""
echo "[2/4] 正在安装Trae技能..."
mkdir -p ~/.trae/skills/pdf-master
cp skill/SKILL.md ~/.trae/skills/pdf-master/
echo "[✓] Trae技能安装完成"

echo ""
echo "[3/4] 设置执行权限..."
chmod +x scripts/*.py
echo "[✓] 权限设置完成"

echo ""
echo "[4/4] 安装完成！"
echo ""
echo "=========================================="
echo "使用方法:"
echo "  1. 重启Trae IDE"
echo "  2. 在Trae中输入: 帮我处理PDF文件"
echo "  3. 或在命令行中使用:"
echo "     python3 scripts/pdf_master.py convert 文件.pdf"
echo "=========================================="
