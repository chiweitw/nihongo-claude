# 📱 Kindle 使用完整指南

## 快速開始（3 步驟）

### 步驟 1：生成 MOBI 文件

```bash
cd nihongo-n3-textbook
./setup_and_convert_mobi.sh
```

完成後會得到：`nihongo-n3-textbook.mobi`

---

### 步驟 2：傳送到 Kindle

**推薦方法：Email**

1. **找到你的 Kindle 郵箱**
   - 登入 Amazon 帳戶：https://www.amazon.com/mycd
   - 進入：設定 → 你的內容和裝置 → 偏好設定 → 個人文件設定
   - 查看「傳送至 Kindle 電子郵件地址」
   - 格式通常是：`你的名稱_數字@kindle.com`

2. **發送文件**
   - 用你註冊 Amazon 的郵箱發送
   - 收件人：你的 Kindle 郵箱
   - 附件：`nihongo-n3-textbook.mobi`
   - 主旨：可留空或寫「日語教材」

3. **等待同步**
   - 2-5 分鐘後，書會出現在 Kindle 上
   - 確保 Kindle 已連接 Wi-Fi

---

### 步驟 3：開始學習！

打開 Kindle，找到「日語N3完全攻略教材」，開始學習！

---

## 詳細說明

### 方法比較

| 方法 | 優點 | 缺點 |
|------|------|------|
| **Email** ⭐ | • 最方便<br>• 支援雲端同步<br>• 可在多個裝置閱讀<br>• 自動備份 | • 需要網路<br>• 文件大小限制（50MB） |
| **USB** | • 不需網路<br>• 速度快<br>• 無文件大小限制 | • 需要連接線<br>• 不支援雲端同步 |
| **Send to Kindle App** | • 方便快捷<br>• 支援雲端同步 | • 需要安裝應用 |

---

## 使用 Email 方法的詳細步驟

### 1. 查找 Kindle 郵箱

#### 在電腦上：
1. 訪問：https://www.amazon.com/mycd
2. 登入你的 Amazon 帳戶
3. 點擊「Preferences」（偏好設定）
4. 找到「Personal Document Settings」（個人文件設定）
5. 查看「Send-to-Kindle Email Settings」
6. 你會看到類似 `username_123@kindle.com` 的郵箱

#### 在 Kindle 上：
1. 點擊右上角的「⋮」（選單）
2. 設定 → 你的帳戶 → Send-to-Kindle 電子郵件地址

### 2. 設定授權郵箱（重要！）

為了安全，Amazon 只接受授權郵箱發送的文件。

1. 在 Amazon 的個人文件設定頁面
2. 找到「Approved Personal Document E-mail List」（授權的電子郵件清單）
3. 點擊「Add a new approved e-mail address」
4. 輸入你要用來發送文件的郵箱
5. 點擊「Add Address」

### 3. 發送文件

打開你的郵件客戶端：

```
收件人：username_123@kindle.com（你的 Kindle 郵箱）
主旨：日語N3教材（可選）
附件：nihongo-n3-textbook.mobi
內文：（可留空）
```

**重要提醒：**
- ✅ 必須使用授權的郵箱發送
- ✅ 文件大小不超過 50MB
- ✅ 一次最多可發送 25 個附件
- ✅ 支援的格式：MOBI, DOC, PDF 等

### 4. 檢查 Kindle

1. 確保 Kindle 已連接 Wi-Fi
2. 等待 2-5 分鐘（通常很快）
3. 書會出現在「圖書館」中
4. 如果沒有出現，嘗試手動同步：
   - 點擊右上角的「⋮」
   - 選擇「同步我的 Kindle」

---

## 使用 USB 方法的詳細步驟

### 1. 連接 Kindle

1. 用 USB 線連接 Kindle 到電腦
2. Kindle 會顯示「USB 驅動器模式」
3. 在電腦上會看到 Kindle 作為外接硬碟

### 2. 複製文件

#### macOS:
```bash
# 方式1：使用 Finder
# 打開 Finder，找到 Kindle 磁碟
# 拖拽 nihongo-n3-textbook.mobi 到 documents 文件夾

# 方式2：使用命令列
cp nihongo-n3-textbook.mobi /Volumes/Kindle/documents/
```

#### Windows:
```
1. 打開「我的電腦」或「此電腦」
2. 找到 Kindle 磁碟
3. 打開 documents 文件夾
4. 複製 nihongo-n3-textbook.mobi 到此文件夾
```

### 3. 安全移除

#### macOS:
1. 在 Finder 側邊欄找到 Kindle
2. 點擊旁邊的退出圖標（⏏）
3. 或拖拽 Kindle 圖標到垃圾桶

#### Windows:
1. 右鍵點擊任務欄的「安全移除硬體」圖標
2. 選擇「退出 Kindle」
3. 等待提示「可以安全移除硬體」

### 4. 在 Kindle 上查看

拔掉 USB 線後，書會立即出現在圖書館中。

---

## 使用 Send to Kindle App

### 安裝應用

#### macOS:
```bash
# 下載並安裝
# 訪問：https://www.amazon.com/sendtokindle
```

#### Windows:
1. 訪問：https://www.amazon.com/sendtokindle
2. 下載並安裝應用

### 使用方法

1. 右鍵點擊 `nihongo-n3-textbook.mobi`
2. 選擇「Send to Kindle」
3. 選擇要發送到的裝置
4. 點擊「Send」

---

## 常見問題

### ❓ 為什麼我的書沒有出現在 Kindle 上？

**檢查清單：**
- [ ] Kindle 是否連接 Wi-Fi？
- [ ] 發送郵箱是否在授權清單中？
- [ ] 文件格式是否正確（.mobi）？
- [ ] 文件大小是否超過 50MB？
- [ ] 嘗試手動同步 Kindle

### ❓ Email 方法失敗了怎麼辦？

1. **檢查是否收到退信**
   - 如果收到退信，閱讀錯誤訊息
   - 常見原因：郵箱未授權、文件太大、格式錯誤

2. **確認設定**
   - 重新檢查 Kindle 郵箱地址
   - 確認發送郵箱已授權

3. **嘗試其他方法**
   - 使用 USB 方法（最可靠）

### ❓ 如何在多個 Kindle 裝置上閱讀？

使用 Email 或 Send to Kindle App 方法發送的書會：
- ✅ 自動同步到你所有的 Kindle 裝置
- ✅ 同步閱讀進度
- ✅ 同步筆記和高亮

在 Amazon 個人文件設定頁面，你可以選擇要同步到哪些裝置。

### ❓ MOBI 文件太大無法通過 Email 發送？

**解決方案：**

1. **使用 USB 方法**（無大小限制）

2. **壓縮文件**（不推薦，可能影響格式）

3. **分章節轉換**：
   ```bash
   # 只轉換部分章節
   # 修改 convert_to_mobi.py 中的文件列表
   ```

### ❓ 在 Kindle 上文字顯示不正常？

**可能原因：**
- 中文字體問題（較舊的 Kindle 可能不完全支援中文）

**解決方案：**
1. 更新 Kindle 韌體到最新版本
2. 調整 Kindle 的字體設定
3. 如果問題持續，使用 Kindle App（手機/平板）代替

### ❓ 可以在 Kindle App（手機/平板）上閱讀嗎？

可以！
1. 通過 Email 方法發送 MOBI 文件
2. 在手機/平板上安裝 Kindle App
3. 登入同一個 Amazon 帳戶
4. 書會自動同步到 App 中

---

## Kindle 閱讀技巧

### 基本操作

| 操作 | 方法 |
|------|------|
| 翻頁 | 點擊螢幕右側或滑動 |
| 上一頁 | 點擊螢幕左側 |
| 目錄 | 點擊螢幕頂部或選單 |
| 查字典 | 長按單字 |
| 高亮 | 長按後拖拽文字 |
| 筆記 | 高亮後選擇「新增筆記」 |
| 書籤 | 點擊右上角 |
| 搜尋 | 選單 → 搜尋 |

### 學習優化設定

1. **調整字體大小**
   - 點擊頂部的「Aa」
   - 選擇舒適的字體大小
   - 建議：中等大小，方便長時間閱讀

2. **調整行距和邊距**
   - 同樣在「Aa」設定中
   - 推薦：標準行距

3. **設定書籤**
   - 每課開始時設定書籤
   - 方便快速跳轉

4. **使用筆記功能**
   - 遇到重要語法點時做筆記
   - 筆記會自動同步到雲端

### 學習建議

1. **每日閱讀計劃**
   - 早上：複習昨天的課程（15分鐘）
   - 晚上：學習新課（30-45分鐘）

2. **利用碎片時間**
   - 通勤時複習詞彙表
   - 休息時閱讀文化小知識

3. **做筆記**
   - 重點語法：高亮標記
   - 疑問：添加筆記待查
   - 易忘詞彙：做書籤

---

## 疑難排解

### Calibre 安裝問題

如果 `brew install --cask calibre` 失敗：

1. **手動下載安裝**
   - 訪問：https://calibre-ebook.com/download
   - 下載 macOS 版本
   - 拖拽到「應用程式」文件夾

2. **添加到 PATH**
   ```bash
   # 如果安裝後找不到 ebook-convert 命令
   export PATH="/Applications/calibre.app/Contents/MacOS:$PATH"

   # 或永久添加到 shell 配置
   echo 'export PATH="/Applications/calibre.app/Contents/MacOS:$PATH"' >> ~/.zshrc
   source ~/.zshrc
   ```

### Python 環境問題

如果遇到 Python 套件安裝問題：

```bash
# 使用虛擬環境（最安全）
python3 -m venv venv
source venv/bin/activate
pip install ebooklib markdown2
python convert_to_mobi.py
deactivate
```

---

## 其他電子書閱讀器

如果你使用其他電子書閱讀器：

| 裝置 | 格式 | 轉換方法 |
|------|------|----------|
| Kindle | MOBI | `./setup_and_convert_mobi.sh` |
| iPad/iPhone | EPUB | `./setup_and_convert.sh` |
| Kobo | EPUB | `./setup_and_convert.sh` |
| Android | EPUB | `./setup_and_convert.sh` |
| 電腦 | PDF/EPUB | Calibre 轉換 |

---

## 需要幫助？

如果遇到任何問題：

1. ✅ 重新閱讀本指南
2. ✅ 檢查 INSTALL.md
3. ✅ 查看 Amazon Kindle 支援頁面
4. ✅ 確保 Kindle 韌體是最新版本

---

**準備好在 Kindle 上學習日語了嗎？**

```bash
cd nihongo-n3-textbook
./setup_and_convert_mobi.sh
```

がんばってください！📱📚
