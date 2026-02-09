# 安裝和使用指南

## 📚 教材格式

本教材提供以下格式：

1. **Markdown 格式**（當前）：可直接閱讀，也可用任何文字編輯器打開
2. **MOBI 格式**：✨ **Kindle 專用格式（推薦）**
3. **EPUB 格式**：適合 iPad、Kobo 等電子書閱讀器
4. **PDF 格式**（可選）：適合列印或電腦閱讀

---

## 🚀 快速開始

### 方法一：直接閱讀 Markdown（最簡單）

你現在就可以開始學習！直接打開以下文件：

```
1. 00-introduction.md        # 先讀前言
2. stage1-basic/lesson01.md  # 第1課
3. stage1-basic/lesson02.md  # 第2課
4. ...依此類推
```

**推薦工具：**
- **VSCode** + Markdown 預覽
- **Typora**（優秀的 Markdown 編輯器）
- **Obsidian**（知識管理工具）
- **直接用文字編輯器**

---

### 方法二：轉換為 Kindle MOBI 格式（推薦）

#### 選項 A：一鍵轉換為 MOBI（Kindle 專用）

```bash
# 在終端機中執行：
cd nihongo-n3-textbook
./setup_and_convert_mobi.sh
```

這個腳本會：
1. ✅ 檢查並協助安裝 Calibre（如需要）
2. ✅ 自動創建 Python 虛擬環境
3. ✅ 安裝必要套件
4. ✅ 生成 MOBI 文件（Kindle 格式）

完成後，你會得到 `nihongo-n3-textbook.mobi` 文件，可直接傳送到 Kindle！

#### 選項 B：轉換為 EPUB（適合 iPad、Kobo 等）

```bash
cd nihongo-n3-textbook
./setup_and_convert.sh
```

完成後得到 `nihongo-n3-textbook.epub` 文件。

#### 選項 B：使用 Pandoc

如果你有安裝 pandoc：

```bash
# 安裝 pandoc (macOS)
brew install pandoc

# 轉換為 EPUB
pandoc -o nihongo-n3.epub --metadata title="日語N3完全攻略教材" \
    00-introduction.md \
    stage1-basic/lesson*.md \
    stage2-intermediate/lesson*.md \
    stage3-upper-intermediate/lesson*.md \
    stage4-n3-prep/lesson*.md \
    appendix/*.md
```

#### 選項 C：手動安裝（進階用戶）

```bash
# 創建虛擬環境
python3 -m venv venv

# 啟動虛擬環境
source venv/bin/activate

# 安裝套件
pip install ebooklib markdown2

# 執行轉換
python convert_to_epub.py

# 停用虛擬環境
deactivate
```

---

## 📱 將 EPUB 傳送到閱讀裝置

### Kindle（使用 MOBI 格式）

**方法1：Email（最推薦）✨**
1. 找到你的 Kindle 郵箱
   - 設定 → 你的內容和裝置 → 偏好設定 → 個人文件設定
   - 通常是 `username@kindle.com`
2. 將 `nihongo-n3-textbook.mobi` 作為附件發送到該郵箱
3. 幾分鐘後書會自動出現在你的 Kindle 上
4. ✅ 支援雲端同步和跨裝置閱讀

**方法2：USB 連接**
1. 用 USB 線連接 Kindle 到電腦
2. 將 `nihongo-n3-textbook.mobi` 複製到 Kindle 的 `documents` 文件夾
3. 安全移除 Kindle
4. 在 Kindle 上即可看到新書

**方法3：Send to Kindle App**
1. 下載安裝 Amazon 的「Send to Kindle」應用
2. 右鍵點擊 MOBI 文件
3. 選擇「Send to Kindle」
4. 選擇你的裝置並發送

### iPad / iPhone

1. 將 EPUB 文件傳到你的裝置（AirDrop、iCloud、Email 等）
2. 用「檔案」app 打開
3. 選擇「用 Books 打開」

### Android

1. 將 EPUB 文件傳到裝置
2. 安裝 EPUB 閱讀器（推薦：Google Play Books、Moon+ Reader）
3. 用閱讀器 app 打開文件

### 電腦

**macOS:**
- 雙擊 EPUB 文件，用 Books app 打開

**Windows:**
- 下載 Calibre: https://calibre-ebook.com/
- 用 Calibre 打開 EPUB 文件

---

## 🛠 轉換為其他格式

### 轉換為 PDF

使用 pandoc:

```bash
pandoc -o nihongo-n3.pdf --pdf-engine=xelatex \
    -V CJKmainfont="Noto Sans CJK JP" \
    00-introduction.md stage1-basic/lesson*.md
```

或使用 Calibre:
1. 打開 Calibre
2. 添加 EPUB 文件
3. 點擊「轉換書籍」
4. 選擇輸出格式為 PDF

### 轉換為 MOBI（Kindle 舊格式）

使用 Calibre:
1. 打開 Calibre
2. 添加 EPUB 文件
3. 點擊「轉換書籍」
4. 選擇輸出格式為 MOBI

---

## 🔧 故障排除

### 問題：Python 套件安裝失敗

**解決方案：**
使用虛擬環境（見選項 C）或使用 pandoc（見選項 B）

### 問題：中文顯示不正確

**解決方案：**
確保你的閱讀器支援中文字體。如果使用 pandoc 生成 PDF，請指定中文字體：

```bash
-V CJKmainfont="Noto Sans CJK TC"  # 繁體中文
```

### 問題：EPUB 在 Kindle 上無法打開

**解決方案：**
Kindle 較老的型號可能不支援 EPUB。請轉換為 MOBI 格式（使用 Calibre）。

### 問題：檔案大小太大

**解決方案：**
如果要分階段學習，可以只轉換需要的章節：

```bash
# 只轉換階段一
pandoc -o stage1.epub 00-introduction.md stage1-basic/lesson*.md
```

---

## 📖 推薦的學習工具

### 閱讀器

1. **Kindle** - 最適合長時間閱讀
2. **iPad + Apple Books** - 支援筆記和高亮
3. **電腦 + VSCode** - 可以邊學邊做筆記

### 輔助工具

1. **Anki** - 間隔重複記憶卡（記單字）
   - https://apps.ankiweb.net/

2. **Jisho.org** - 線上日語字典
   - https://jisho.org/

3. **HiNative** - 向母語者提問
   - https://hinative.com/

4. **NHK Easy News** - 簡單日語新聞
   - https://www3.nhk.or.jp/news/easy/

---

## 💡 學習建議

### 使用電子書的優勢

1. **隨時隨地學習**：在通勤時、休息時都能學習
2. **內建字典**：長按單字即可查詢（部分閱讀器）
3. **進度同步**：多裝置間同步閱讀進度
4. **筆記功能**：高亮和筆記會保存
5. **調整字體**：根據需要調整字體大小

### 學習流程建議

1. **早上**：在 Kindle/iPad 上複習前一課（15分鐘）
2. **白天**：學習新課（30-45分鐘）
3. **晚上**：在電腦上做練習題和筆記（20-30分鐘）

---

## 🆘 需要幫助？

如果遇到任何技術問題：

1. 檢查本文件的「故障排除」部分
2. 確保已安裝所有必要軟體
3. 查看 README.md 中的更多資訊

---

## 📅 更新日誌

- **2026-02-09**: 初始版本
  - 包含前言和前3課
  - EPUB 轉換腳本
  - 完整的詞彙和文法附錄

---

**準備好開始學習了嗎？**

1. 選擇你喜歡的格式（Markdown 或 EPUB）
2. 從 00-introduction.md 開始
3. 按照自己的節奏學習

がんばってください！（加油！）
