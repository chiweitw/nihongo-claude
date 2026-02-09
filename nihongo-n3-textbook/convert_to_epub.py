#!/usr/bin/env python3
"""
日語N3教材 EPUB 轉換腳本
使用 ebooklib 將 Markdown 教材轉換為 Kindle 可讀的 EPUB 格式
"""

import os
import glob
from pathlib import Path
try:
    from ebooklib import epub
    import markdown2
except ImportError:
    print("請先安裝必要的套件：")
    print("pip install ebooklib markdown2")
    exit(1)

# 教材基本資訊
BOOK_TITLE = "日語N3完全攻略教材"
BOOK_AUTHOR = "Claude"
BOOK_LANGUAGE = "zh-TW"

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

def main():
    """主函數：創建 EPUB 電子書"""

    # 創建 EPUB 書籍對象
    book = epub.EpubBook()

    # 設置書籍元數據
    book.set_identifier('nihongo-n3-textbook-001')
    book.set_title(BOOK_TITLE)
    book.set_language(BOOK_LANGUAGE)
    book.add_author(BOOK_AUTHOR)

    # 添加封面（可選）
    # book.set_cover('cover.jpg', open('cover.jpg', 'rb').read())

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

    # 添加目錄
    book.toc = tuple(chapters)

    # 添加導航文件
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())

    # 添加 CSS 樣式
    style = '''
    @namespace epub "http://www.idpf.org/2007/ops";
    body {
        font-family: "Noto Sans CJK JP", "Yu Gothic", "Hiragino Sans", sans-serif;
        line-height: 1.8;
        margin: 2em;
    }
    h1 {
        color: #2c3e50;
        border-bottom: 2px solid #3498db;
        padding-bottom: 0.5em;
        margin-top: 1em;
    }
    h2 {
        color: #34495e;
        margin-top: 1.5em;
        border-left: 4px solid #3498db;
        padding-left: 0.5em;
    }
    h3 {
        color: #555;
        margin-top: 1.2em;
    }
    table {
        border-collapse: collapse;
        width: 100%;
        margin: 1em 0;
    }
    th, td {
        border: 1px solid #ddd;
        padding: 8px;
        text-align: left;
    }
    th {
        background-color: #3498db;
        color: white;
    }
    tr:nth-child(even) {
        background-color: #f2f2f2;
    }
    code {
        background-color: #f4f4f4;
        padding: 2px 4px;
        border-radius: 3px;
        font-family: "Courier New", monospace;
    }
    pre {
        background-color: #f4f4f4;
        padding: 1em;
        border-radius: 5px;
        overflow-x: auto;
    }
    blockquote {
        border-left: 4px solid #3498db;
        padding-left: 1em;
        margin-left: 0;
        color: #555;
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

    # 輸出文件名
    output_file = 'nihongo-n3-textbook.epub'

    # 寫入 EPUB 文件
    print(f"\n生成 EPUB 文件：{output_file}")
    epub.write_epub(output_file, book, {})

    print(f"\n✓ 成功！EPUB 文件已生成：{output_file}")
    print(f"\n你現在可以將此文件傳送到 Kindle 或其他電子書閱讀器。")
    print(f"\nKindle 使用方法：")
    print(f"1. 用 USB 連接 Kindle 到電腦")
    print(f"2. 將 {output_file} 複製到 Kindle 的 documents 文件夾")
    print(f"3. 安全移除 Kindle，即可閱讀")
    print(f"\n或者：")
    print(f"1. 發送 {output_file} 到你的 Kindle 郵箱")
    print(f"   (格式：username@kindle.com)")

if __name__ == '__main__':
    main()
