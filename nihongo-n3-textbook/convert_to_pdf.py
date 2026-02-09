#!/usr/bin/env python3
"""
日語N3教材 PDF 轉換腳本
將 Markdown 教材轉換為 PDF 格式
"""

import os
import sys
import glob
from pathlib import Path

try:
    from weasyprint import HTML, CSS
    import markdown2
except ImportError:
    print("請先安裝必要的套件：")
    print("pip install weasyprint markdown2")
    sys.exit(1)

# 教材基本資訊
BOOK_TITLE = "日語N3完全攻略教材"
BOOK_AUTHOR = "Claude"
PDF_FILE = "nihongo-n3-textbook.pdf"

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

def create_full_html():
    """創建完整的 HTML 文檔"""

    # HTML 開頭
    html_parts = [
        '<!DOCTYPE html>',
        '<html lang="zh-TW">',
        '<head>',
        '    <meta charset="UTF-8">',
        f'    <title>{BOOK_TITLE}</title>',
        '</head>',
        '<body>',
        f'    <div class="cover">',
        f'        <h1>{BOOK_TITLE}</h1>',
        f'        <p class="author">作者：{BOOK_AUTHOR}</p>',
        '    </div>',
    ]

    # 讀取並添加前言
    print("處理：前言")
    intro_md = read_markdown_file('00-introduction.md')
    intro_html = markdown_to_html(intro_md)
    html_parts.append(f'    <div class="chapter">{intro_html}</div>')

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

        # 添加階段標題頁
        html_parts.append(f'    <div class="stage-title">')
        html_parts.append(f'        <h1>{stage_name}</h1>')
        html_parts.append(f'    </div>')

        for lesson_file in lesson_files:
            lesson_name = Path(lesson_file).stem
            print(f"  - {lesson_name}")

            # 讀取並轉換 Markdown
            lesson_md = read_markdown_file(lesson_file)
            lesson_html = markdown_to_html(lesson_md)

            # 添加章節
            html_parts.append(f'    <div class="chapter">{lesson_html}</div>')

    # 添加附錄
    print(f"\n處理：附錄")
    appendix_files = sorted(glob.glob('appendix/*.md'))
    if appendix_files:
        html_parts.append(f'    <div class="stage-title">')
        html_parts.append(f'        <h1>附錄</h1>')
        html_parts.append(f'    </div>')

        for appendix_file in appendix_files:
            appendix_name = Path(appendix_file).stem
            print(f"  - {appendix_name}")

            appendix_md = read_markdown_file(appendix_file)
            appendix_html = markdown_to_html(appendix_md)

            html_parts.append(f'    <div class="chapter">{appendix_html}</div>')

    # HTML 結尾
    html_parts.extend([
        '</body>',
        '</html>'
    ])

    return '\n'.join(html_parts)

def get_css_style():
    """返回 PDF 樣式"""
    return '''
    @page {
        size: A4;
        margin: 2.5cm 2cm 2cm 2cm;

        @top-center {
            content: "日語N3完全攻略教材";
            font-size: 10pt;
            color: #666;
        }

        @bottom-right {
            content: counter(page);
            font-size: 10pt;
            color: #666;
        }
    }

    body {
        font-family: "Noto Sans CJK JP", "Yu Gothic", "Hiragino Sans", "Microsoft JhengHei", sans-serif;
        font-size: 11pt;
        line-height: 1.8;
        color: #333;
    }

    /* 封面 */
    .cover {
        page-break-after: always;
        text-align: center;
        padding-top: 40%;
    }

    .cover h1 {
        font-size: 32pt;
        font-weight: bold;
        margin-bottom: 2em;
        color: #2c3e50;
    }

    .cover .author {
        font-size: 14pt;
        color: #666;
    }

    /* 階段標題頁 */
    .stage-title {
        page-break-before: always;
        page-break-after: always;
        text-align: center;
        padding-top: 40%;
    }

    .stage-title h1 {
        font-size: 24pt;
        font-weight: bold;
        color: #2c3e50;
        border-bottom: 3px solid #3498db;
        display: inline-block;
        padding-bottom: 0.5em;
    }

    /* 章節 */
    .chapter {
        page-break-before: avoid;
    }

    h1 {
        font-size: 20pt;
        font-weight: bold;
        color: #2c3e50;
        border-bottom: 2px solid #3498db;
        padding-bottom: 0.3em;
        margin-top: 1.5em;
        margin-bottom: 1em;
        page-break-after: avoid;
    }

    h2 {
        font-size: 16pt;
        font-weight: bold;
        color: #34495e;
        margin-top: 1.5em;
        margin-bottom: 0.8em;
        border-left: 4px solid #3498db;
        padding-left: 0.5em;
        page-break-after: avoid;
    }

    h3 {
        font-size: 13pt;
        font-weight: bold;
        color: #555;
        margin-top: 1.2em;
        margin-bottom: 0.6em;
        page-break-after: avoid;
    }

    p {
        margin: 0.8em 0;
        text-align: justify;
    }

    /* 表格 */
    table {
        width: 100%;
        border-collapse: collapse;
        margin: 1.5em 0;
        font-size: 10pt;
        page-break-inside: avoid;
    }

    th, td {
        border: 1px solid #ddd;
        padding: 8px 10px;
        text-align: left;
    }

    th {
        background-color: #3498db;
        color: white;
        font-weight: bold;
    }

    tr:nth-child(even) {
        background-color: #f9f9f9;
    }

    /* 代碼 */
    code {
        background-color: #f4f4f4;
        padding: 2px 6px;
        border-radius: 3px;
        font-family: "Courier New", Consolas, monospace;
        font-size: 10pt;
    }

    pre {
        background-color: #f4f4f4;
        padding: 1em;
        border-radius: 5px;
        overflow-x: auto;
        margin: 1em 0;
        page-break-inside: avoid;
    }

    pre code {
        background-color: transparent;
        padding: 0;
    }

    /* 引用 */
    blockquote {
        border-left: 4px solid #3498db;
        padding-left: 1em;
        margin: 1em 0 1em 1em;
        color: #555;
        font-style: italic;
    }

    /* 列表 */
    ul, ol {
        margin: 0.8em 0;
        padding-left: 2em;
    }

    li {
        margin: 0.4em 0;
    }

    /* 強調 */
    strong {
        font-weight: bold;
        color: #2c3e50;
    }

    em {
        font-style: italic;
        color: #555;
    }

    /* 連結 */
    a {
        color: #3498db;
        text-decoration: none;
    }

    /* 避免孤行寡行 */
    p {
        orphans: 3;
        widows: 3;
    }
    '''

def create_pdf():
    """創建 PDF 文件"""

    print("=" * 50)
    print("日語N3教材 → PDF 格式轉換")
    print("=" * 50)
    print()

    # 生成 HTML
    print("📄 步驟 1/2：生成 HTML 內容")
    print("-" * 50)
    html_content = create_full_html()
    print("✓ HTML 生成完成")

    # 轉換為 PDF
    print()
    print("📄 步驟 2/2：轉換為 PDF")
    print("-" * 50)

    try:
        # 創建 HTML 對象
        html_obj = HTML(string=html_content)

        # 創建 CSS 對象
        css_obj = CSS(string=get_css_style())

        # 生成 PDF
        print(f"正在生成 PDF 文件：{PDF_FILE}")
        html_obj.write_pdf(PDF_FILE, stylesheets=[css_obj])

        print()
        print("=" * 50)
        print("✓ 成功！")
        print("=" * 50)
        print()
        print(f"已生成 PDF 文件：{PDF_FILE}")
        print()
        print("📄 使用方法：")
        print()
        print("1. 在電腦上閱讀：")
        print("   - macOS: 使用預覽程式或 Adobe Reader")
        print("   - Windows: 使用 Adobe Reader 或其他 PDF 閱讀器")
        print("   - Linux: 使用 Evince、Okular 等")
        print()
        print("2. 傳送到平板/手機：")
        print("   - 使用 AirDrop、郵件或雲端硬碟")
        print("   - iOS: 內建的 Books 應用可閱讀 PDF")
        print("   - Android: Google PDF Viewer 或其他 PDF 閱讀器")
        print()
        print("3. 傳送到 Kindle：")
        print(f"   - 發送 {PDF_FILE} 到你的 Kindle 郵箱")
        print("     (格式：username@kindle.com)")
        print("   - Kindle 支援 PDF，但建議使用 MOBI 格式以獲得更好體驗")
        print()
        print("4. 列印：")
        print("   - PDF 格式適合列印成紙本學習")
        print()

        return True

    except Exception as e:
        print(f"✗ PDF 生成失敗：{e}")
        print()
        print("可能的解決方案：")
        print("1. 確保已安裝所有必要的系統依賴")
        print("   macOS: brew install pango cairo gdk-pixbuf")
        print("   Linux: sudo apt-get install libpango-1.0-0 libcairo2")
        print()
        print("2. 確保已安裝 Python 套件")
        print("   pip install weasyprint markdown2")
        print()
        return False

def main():
    """主函數"""
    success = create_pdf()
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
