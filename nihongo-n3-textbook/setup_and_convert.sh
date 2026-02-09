#!/bin/bash
# 日語N3教材 EPUB 轉換設置腳本

echo "==================================="
echo "日語N3教材 EPUB 轉換工具"
echo "==================================="
echo ""

# 檢查 Python 3
if ! command -v python3 &> /dev/null; then
    echo "❌ 錯誤：未找到 Python 3"
    echo "請先安裝 Python 3: https://www.python.org/downloads/"
    exit 1
fi

echo "✓ 找到 Python 3"
echo ""

# 創建虛擬環境
if [ ! -d "venv" ]; then
    echo "📦 創建虛擬環境..."
    python3 -m venv venv
    echo "✓ 虛擬環境創建完成"
else
    echo "✓ 虛擬環境已存在"
fi

echo ""
echo "📥 安裝必要套件..."

# 啟動虛擬環境並安裝套件
source venv/bin/activate
pip install --upgrade pip > /dev/null 2>&1
pip install ebooklib markdown2

echo "✓ 套件安裝完成"
echo ""

# 執行轉換腳本
echo "📚 開始轉換為 EPUB..."
echo ""

python convert_to_epub.py

echo ""
echo "==================================="
echo "完成！"
echo "==================================="
echo ""
echo "EPUB 文件已生成：nihongo-n3-textbook.epub"
echo ""
echo "📖 使用方法："
echo ""
echo "1. 傳送到 Kindle："
echo "   - USB 連接：將 .epub 文件複製到 Kindle 的 documents 文件夾"
echo "   - Email：發送到你的 Kindle 郵箱（@kindle.com）"
echo ""
echo "2. 在電腦上閱讀："
echo "   - macOS: 使用 Books 應用"
echo "   - Windows: 使用 Calibre 或其他 EPUB 閱讀器"
echo ""
echo "3. 在手機/平板上閱讀："
echo "   - iOS: Apple Books"
echo "   - Android: Google Play Books, Moon+ Reader 等"
echo ""

# 停用虛擬環境
deactivate
