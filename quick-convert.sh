#!/bin/bash
# 快速轉換腳本（在 nihongo 目錄下執行）
# 支援轉換為 EPUB / MOBI / PDF 格式

echo "==================================="
echo "📚 日語N3教材轉換工具"
echo "==================================="
echo ""
echo "請選擇要轉換的格式："
echo ""
echo "  1) EPUB  - 通用電子書格式（推薦）"
echo "  2) MOBI  - Kindle 專用格式"
echo "  3) PDF   - 可列印格式"
echo "  4) 全部  - 轉換所有格式"
echo ""
read -p "請輸入選項 (1-4): " choice

cd nihongo-n3-textbook

case $choice in
    1)
        echo ""
        echo "🚀 啟動 EPUB 格式轉換..."
        ./setup_and_convert.sh
        ;;
    2)
        echo ""
        echo "🚀 啟動 MOBI 格式轉換..."
        ./setup_and_convert_mobi.sh
        ;;
    3)
        echo ""
        echo "🚀 啟動 PDF 格式轉換..."
        ./setup_and_convert_pdf.sh
        ;;
    4)
        echo ""
        echo "🚀 啟動全部格式轉換..."
        echo ""
        echo "1/3 轉換 EPUB..."
        ./setup_and_convert.sh
        echo ""
        echo "2/3 轉換 MOBI..."
        ./setup_and_convert_mobi.sh
        echo ""
        echo "3/3 轉換 PDF..."
        ./setup_and_convert_pdf.sh
        echo ""
        echo "==================================="
        echo "✅ 全部格式轉換完成！"
        echo "==================================="
        ;;
    *)
        echo ""
        echo "❌ 無效選項，請重新執行腳本"
        exit 1
        ;;
esac
