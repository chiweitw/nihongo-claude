#!/bin/bash
# 日語N3教材 MOBI 轉換設置腳本（Kindle 專用）

echo "==================================="
echo "日語N3教材 → Kindle MOBI 轉換"
echo "==================================="
echo ""

# 檢查 Python 3
if ! command -v python3 &> /dev/null; then
    echo "❌ 錯誤：未找到 Python 3"
    echo "請先安裝 Python 3: https://www.python.org/downloads/"
    exit 1
fi

echo "✓ 找到 Python 3"

# 檢查 Calibre
if ! command -v ebook-convert &> /dev/null; then
    echo ""
    echo "⚠️  未找到 Calibre"
    echo ""
    echo "要轉換為 MOBI 格式，需要安裝 Calibre："
    echo ""
    echo "  brew install --cask calibre"
    echo ""
    echo "或訪問：https://calibre-ebook.com/download"
    echo ""
    read -p "是否現在安裝 Calibre? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "正在安裝 Calibre..."
        brew install --cask calibre

        if [ $? -ne 0 ]; then
            echo ""
            echo "❌ 安裝失敗"
            echo "請手動安裝：https://calibre-ebook.com/download"
            exit 1
        fi

        echo "✓ Calibre 安裝完成"
    else
        echo ""
        echo "安裝 Calibre 後再執行此腳本"
        exit 0
    fi
fi

echo "✓ 找到 Calibre"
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
echo "📥 安裝 Python 套件..."

# 啟動虛擬環境並安裝套件
source venv/bin/activate
pip install --upgrade pip > /dev/null 2>&1
pip install ebooklib markdown2

echo "✓ 套件安裝完成"
echo ""

# 執行轉換腳本
echo "📚 開始轉換..."
echo ""

python convert_to_mobi.py

# 停用虛擬環境
deactivate

echo ""
echo "完成！"
