# Nihongo Claude - 日語N3學習教材

> 由 Claude 協助製作的日語 N3 完全攻略教材

## 📱 快速轉換電子書格式

支援三種格式：**EPUB** / **MOBI** / **PDF**

```bash
# 方式1：使用快捷腳本（互動式選單）
./quick-convert.sh

# 方式2：進入教材目錄手動轉換
cd nihongo-n3-textbook
./setup_and_convert.sh        # EPUB 格式
./setup_and_convert_mobi.sh   # MOBI 格式 (Kindle)
./setup_and_convert_pdf.sh    # PDF 格式
```

## 📚 專案結構

```
nihongo-claude/                    # 專案根目錄
├── README.md                      # 本文件
├── CLAUDE.md                      # Claude Code 指引
├── quick-convert.sh               # 快速轉換腳本
└── nihongo-n3-textbook/          # 教材內容目錄
    ├── stage1-basic/              # 階段一課程
    ├── stage2-intermediate/       # 階段二課程
    ├── stage3-upper-intermediate/ # 階段三課程
    ├── stage4-n3-prep/           # 階段四課程
    ├── appendix/                  # 附錄（詞彙表、文法參考）
    └── convert_to_*.py           # 格式轉換腳本
```

**教材內容：**
- 包含前 3 課詳細內容
- 完整的詞彙表和文法參考
- 支援轉換為 **EPUB** / **MOBI** / **PDF** 三種格式
- 輸出檔名：`nihongo-claude.{epub,mobi,pdf}`

## 🚀 開始學習

```bash
cd nihongo-n3-textbook
open QUICKSTART.md        # 閱讀快速開始指南
open 00-introduction.md   # 閱讀前言
open stage1-basic/lesson01.md  # 開始第一課
```

## 📖 完整指南

- [`nihongo-n3-textbook/QUICKSTART.md`](nihongo-n3-textbook/QUICKSTART.md) - 快速開始
- [`nihongo-n3-textbook/KINDLE_GUIDE.md`](nihongo-n3-textbook/KINDLE_GUIDE.md) - Kindle 完整使用指南
- [`nihongo-n3-textbook/INSTALL.md`](nihongo-n3-textbook/INSTALL.md) - 安裝和轉換詳細說明
- [`nihongo-n3-textbook/README.md`](nihongo-n3-textbook/README.md) - 教材完整說明

## 🎯 專案特色

- 📝 **Markdown 原生格式** - 易於編輯和版本控制
- 📚 **多格式輸出** - 一鍵轉換為 EPUB、MOBI、PDF
- 🎓 **結構化學習** - 4 階段共 30 課的完整規劃
- 🤖 **Claude 協作** - 由 AI 協助製作的高品質教材

---

がんばってください！🎌
