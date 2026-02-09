#!/usr/bin/env python3
"""
日語N3教材 MOBI 轉換腳本
將 Markdown 教材轉換為 Kindle 可讀的 MOBI 格式
"""

import os
import sys
import glob
import subprocess
from pathlib import Path

try:
    from ebooklib import epub
    import markdown2
except ImportError:
    print("請先安裝必要的套件：")
    print("pip install ebooklib markdown2")
    sys.exit(1)

# 教材基本資訊
BOOK_TITLE = "日語N3完全攻略教材"
BOOK_AUTHOR = "Claude"
BOOK_LANGUAGE = "zh-TW"
EPUB_FILE = "nihongo-n3-textbook.epub"
MOBI_FILE = "nihongo-n3-textbook.mobi"

def read_markdown_file(file_path):
    """讀取 Markdown 文件"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def markdown_to_html(markdown_content):
    """將 Markdown 轉換為 HTML"""
    return markdown2.markdown(
        markdown_content,
        extras=['tables', 'fenced-code-blocks', 'break-on-newline']
    )

def create_chapter(title, content, file_name):
    """創建 EPUB 章節"""
    chapter = epub.EpubHtml(
        title=title,
        file_name=file_name,
        lang=BOOK_LANGUAGE
    )
    chapter.content = f'<h1>{title}</h1>{content}'
    return chapter

def check_calibre():
    """檢查是否安裝了 Calibre"""
    try:
        result = subprocess.run(['ebook-convert', '--version'],
                              capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def convert_epub_to_mobi(epub_file, mobi_file):
    """使用 Calibre 將 EPUB 轉換為 MOBI"""
    print(f"\n📱 將 EPUB 轉換為 MOBI...")

    try:
        cmd = [
            'ebook-convert',
            epub_file,
            mobi_file,
            '--language', 'zh-TW',
            '--authors', BOOK_AUTHOR,
            '--title', BOOK_TITLE,
            '--mobi-file-type', 'both',  # 同時生成舊版和新版格式
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            print(f"✓ MOBI 文件生成成功：{mobi_file}")
            return True
        else:
            print(f"✗ 轉換失敗：{result.stderr}")
            return False

    except Exception as e:
        print(f"✗ 轉換過程出錯：{e}")
        return False

def create_epub():
    """創建 EPUB 電子書"""

    # 創建 EPUB 書籍對象
    book = epub.EpubBook()

    # 設置書籍元數據
    book.set_identifier('nihongo-n3-textbook-001')
    book.set_title(BOOK_TITLE)
    book.set_language(BOOK_LANGUAGE)
    book.add_author(BOOK_AUTHOR)

    # 收集所有章節
    chapters = []
    spine = ['nav']

    # 讀取並添加前言
    print("處理：前言")
    intro_md = read_markdown_file('00-introduction.md')
    intro_html = markdown_to_html(intro_md)
    intro_chapter = create_chapter('前言', intro_html, 'intro.xhtml')
    book.add_item(intro_chapter)
    chapters.append(intro_chapter)
    spine.append(intro_chapter)

    # 處理各階段的課程
    stages = [
        ('stage1-basic', '階段一：初級復習與鞏固'),
        ('stage2-intermediate', '階段二：初級進階'),
        ('stage3-upper-intermediate', '階段三：中級前期'),
        ('stage4-n3-prep', '階段四：中級後期與N3準備'),
    ]

    for stage_dir, stage_name in stages:
        stage_path = Path(stage_dir)
        if not stage_path.exists():
            print(f"跳過：{stage_dir}（目錄不存在）")
            continue

        # 獲取該階段的所有課程文件（按數字排序）
        lesson_files = sorted(glob.glob(f'{stage_dir}/lesson*.md'))

        if not lesson_files:
            print(f"跳過：{stage_dir}（沒有課程文件）")
            continue

        print(f"\n處理：{stage_name}")

        for lesson_file in lesson_files:
            # 從文件名提取課程編號
            lesson_name = Path(lesson_file).stem
            print(f"  - {lesson_name}")

            # 讀取並轉換 Markdown
            lesson_md = read_markdown_file(lesson_file)

            # 提取標題（第一行的 # 標題）
            lines = lesson_md.split('\n')
            title = lines[0].replace('# ', '') if lines and lines[0].startswith('# ') else lesson_name

            # 轉換為 HTML
            lesson_html = markdown_to_html(lesson_md)

            # 創建章節
            chapter = create_chapter(
                title,
                lesson_html,
                f'{lesson_name}.xhtml'
            )

            # 添加到書籍
            book.add_item(chapter)
            chapters.append(chapter)
            spine.append(chapter)

    # 添加附錄
    print(f"\n處理：附錄")
    appendix_files = sorted(glob.glob('appendix/*.md'))
    for appendix_file in appendix_files:
        appendix_name = Path(appendix_file).stem
        print(f"  - {appendix_name}")

        appendix_md = read_markdown_file(appendix_file)
        lines = appendix_md.split('\n')
        title = lines[0].replace('# ', '') if lines and lines[0].startswith('# ') else appendix_name

        appendix_html = markdown_to_html(appendix_md)
        chapter = create_chapter(title, appendix_html, f'{appendix_name}.xhtml')

        book.add_item(chapter)
        chapters.append(chapter)
        spine.append(chapter)

    # 添加目錄
    book.toc = tuple(chapters)

    # 添加導航文件
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())

    # 添加 CSS 樣式（針對 Kindle 優化）
    style = '''
    @namespace epub "http://www.idpf.org/2007/ops";
    body {
        font-family: serif;
        line-height: 1.6;
        margin: 1em;
    }
    h1 {
        font-size: 1.8em;
        margin-top: 1em;
        margin-bottom: 0.8em;
        page-break-before: always;
    }
    h2 {
        font-size: 1.5em;
        margin-top: 1.2em;
        margin-bottom: 0.6em;
    }
    h3 {
        font-size: 1.2em;
        margin-top: 1em;
        margin-bottom: 0.5em;
    }
    table {
        border-collapse: collapse;
        width: 100%;
        margin: 1em 0;
        font-size: 0.9em;
    }
    th, td {
        border: 1px solid #999;
        padding: 0.5em;
        text-align: left;
    }
    th {
        background-color: #ddd;
    }
    code {
        font-family: monospace;
        background-color: #f0f0f0;
    }
    pre {
        background-color: #f0f0f0;
        padding: 0.5em;
        overflow-x: auto;
        font-size: 0.85em;
    }
    '''

    nav_css = epub.EpubItem(
        uid="style_nav",
        file_name="style/nav.css",
        media_type="text/css",
        content=style
    )
    book.add_item(nav_css)

    # 設置 spine（閱讀順序）
    book.spine = spine

    # 寫入 EPUB 文件
    print(f"\n生成 EPUB 文件：{EPUB_FILE}")
    epub.write_epub(EPUB_FILE, book, {})
    print(f"✓ EPUB 文件已生成")

    return True

def main():
    """主函數"""

    print("=" * 50)
    print("日語N3教材 → Kindle MOBI 格式轉換")
    print("=" * 50)
    print()

    # 步驟1：生成 EPUB
    print("📚 步驟 1/2：生成 EPUB 文件")
    print("-" * 50)

    if not create_epub():
        print("\n✗ EPUB 生成失敗")
        sys.exit(1)

    # 步驟2：轉換為 MOBI
    print("\n📱 步驟 2/2：轉換為 MOBI 格式")
    print("-" * 50)

    if not check_calibre():
        print("\n⚠️  未檢測到 Calibre")
        print()
        print("要轉換為 MOBI 格式，你需要安裝 Calibre：")
        print()
        print("macOS:")
        print("  brew install --cask calibre")
        print()
        print("或下載安裝：")
        print("  https://calibre-ebook.com/download")
        print()
        print(f"安裝後，執行以下命令手動轉換：")
        print(f"  ebook-convert {EPUB_FILE} {MOBI_FILE}")
        print()
        print(f"或者你也可以：")
        print(f"1. 用 Calibre 打開 {EPUB_FILE}")
        print(f"2. 點擊「轉換書籍」")
        print(f"3. 選擇輸出格式為 MOBI")
        print()
        sys.exit(0)

    # 執行轉換
    if convert_epub_to_mobi(EPUB_FILE, MOBI_FILE):
        print()
        print("=" * 50)
        print("✓ 成功！")
        print("=" * 50)
        print()
        print(f"已生成以下文件：")
        print(f"  📖 {EPUB_FILE}")
        print(f"  📱 {MOBI_FILE} ← 傳送這個到 Kindle")
        print()
        print("📲 如何傳送到 Kindle：")
        print()
        print("方法1 - USB 連接：")
        print("  1. 用 USB 線連接 Kindle 到電腦")
        print(f"  2. 將 {MOBI_FILE} 複製到 Kindle 的 documents 文件夾")
        print("  3. 安全移除 Kindle")
        print()
        print("方法2 - Email（推薦）：")
        print(f"  1. 發送 {MOBI_FILE} 到你的 Kindle 郵箱")
        print("     (格式：username@kindle.com)")
        print("  2. 幾分鐘後書會自動出現在 Kindle 上")
        print()
        print("方法3 - Send to Kindle App：")
        print("  1. 安裝 Amazon 的 Send to Kindle 應用")
        print("  2. 右鍵點擊文件，選擇「Send to Kindle」")
        print()
    else:
        print("\n✗ MOBI 轉換失敗")
        print(f"\n你可以手動使用 Calibre 轉換 {EPUB_FILE}")
        sys.exit(1)

if __name__ == '__main__':
    main()
