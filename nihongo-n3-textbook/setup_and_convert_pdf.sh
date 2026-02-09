#!/bin/bash
# 日語N3教材 PDF 轉換設置腳本

echo "==================================="
echo "日語N3教材 → PDF 轉換"
echo "==================================="
echo ""

# 檢查 Python 3
if ! command -v python3 &> /dev/null; then
    echo "❌ 錯誤：未找到 Python 3"
    echo "請先安裝 Python 3: https://www.python.org/downloads/"
    exit 1
fi

echo "✓ 找到 Python 3"

# 檢查系統類型並安裝依賴
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    echo ""
    echo "檢查系統依賴..."

    if ! command -v brew &> /dev/null; then
        echo "⚠️  未找到 Homebrew"
        echo ""
        echo "要安裝 PDF 轉換所需的依賴，建議先安裝 Homebrew："
        echo ""
        echo '/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'
        echo ""
        read -p "是否繼續不安裝依賴? (y/n) " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            exit 0
        fi
    else
        # 檢查並安裝必要的系統依賴
        DEPS_NEEDED=false

        if ! brew list pango &> /dev/null; then
            DEPS_NEEDED=true
        fi

        if ! brew list cairo &> /dev/null; then
            DEPS_NEEDED=true
        fi

        if ! brew list gdk-pixbuf &> /dev/null; then
            DEPS_NEEDED=true
        fi

        if [ "$DEPS_NEEDED" = true ]; then
            echo ""
            echo "需要安裝系統依賴（pango, cairo, gdk-pixbuf）"
            read -p "是否現在安裝? (y/n) " -n 1 -r
            echo
            if [[ $REPLY =~ ^[Yy]$ ]]; then
                echo "正在安裝系統依賴..."
                brew install pango cairo gdk-pixbuf

                if [ $? -ne 0 ]; then
                    echo ""
                    echo "❌ 依賴安裝失敗"
                    echo "請手動執行：brew install pango cairo gdk-pixbuf"
                    exit 1
                fi

                echo "✓ 系統依賴安裝完成"
            fi
        else
            echo "✓ 系統依賴已安裝"
        fi
    fi

elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    # Linux
    echo ""
    echo "⚠️  Linux 系統需要安裝以下依賴："
    echo ""
    echo "  Ubuntu/Debian:"
    echo "    sudo apt-get install libpango-1.0-0 libcairo2 libgdk-pixbuf2.0-0"
    echo ""
    echo "  Fedora/CentOS:"
    echo "    sudo yum install pango cairo gdk-pixbuf2"
    echo ""
    read -p "已經安裝依賴了嗎? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 0
    fi
fi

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
pip install weasyprint markdown2

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Python 套件安裝失敗"
    echo ""
    echo "如果遇到 weasyprint 安裝問題，請確保已安裝系統依賴："
    echo ""
    echo "  macOS: brew install pango cairo gdk-pixbuf"
    echo "  Linux: sudo apt-get install libpango-1.0-0 libcairo2 libgdk-pixbuf2.0-0"
    echo ""
    deactivate
    exit 1
fi

echo "✓ 套件安裝完成"
echo ""

# 執行轉換腳本
echo "📚 開始轉換為 PDF..."
echo ""

python convert_to_pdf.py

# 停用虛擬環境
deactivate

echo ""
echo "完成！"
