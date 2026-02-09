# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Japanese N3 (JLPT) learning textbook repository containing:
- Markdown-based lesson content organized by learning stages
- Multi-format conversion tools (EPUB, MOBI, PDF)
- Complete vocabulary and grammar reference materials

**Target Audience**: Learners who have basic Japanese knowledge (hiragana/katakana) aiming to reach N3 level in 6-12 months.

**Content Status**: Currently includes lessons 1-3 of stage 1 (basic), with framework for 30 lessons total across 4 stages.

## Repository Structure

```
nihongo-n3-textbook/          # Main textbook directory
├── stage1-basic/             # Stage 1: Basic review (lessons 1-8)
├── stage2-intermediate/      # Stage 2: Intermediate (lessons 9-16)
├── stage3-upper-intermediate/# Stage 3: Upper intermediate (lessons 17-24)
├── stage4-n3-prep/          # Stage 4: N3 preparation (lessons 25-30)
├── appendix/                # Vocabulary lists and grammar references
├── convert_to_epub.py       # EPUB conversion script
├── convert_to_mobi.py       # MOBI conversion script (requires Calibre)
├── convert_to_pdf.py        # PDF conversion script
└── setup_and_convert*.sh    # Setup + conversion wrapper scripts
```

## Common Commands

### Converting to E-book Formats

**Interactive menu (recommended)**:
```bash
./quick-convert.sh
```
This presents a menu to choose EPUB, MOBI, PDF, or convert all formats.

**Individual format conversion**:
```bash
cd nihongo-n3-textbook

# EPUB (universal e-reader format)
./setup_and_convert.sh

# MOBI (Kindle format - requires Calibre)
./setup_and_convert_mobi.sh

# PDF (printable format)
./setup_and_convert_pdf.sh
```

### Python Environment

The conversion scripts use a Python virtual environment (`nihongo-n3-textbook/venv/`):
- **EPUB**: Requires `ebooklib`, `markdown2`
- **MOBI**: Requires `ebooklib`, `markdown2`, and external Calibre tool (`ebook-convert`)
- **PDF**: Requires `weasyprint`, `markdown2`, and system dependencies (pango, cairo, gdk-pixbuf on macOS)

Setup scripts handle venv creation and dependency installation automatically.

## Architecture

### Conversion Pipeline

All three converters follow the same pattern:

1. **Read**: Parse Markdown files from `00-introduction.md`, `stage*/lesson*.md`, and `appendix/*.md`
2. **Transform**: Convert Markdown → HTML using `markdown2` with extras (`tables`, `fenced-code-blocks`, `break-on-newline`)
3. **Package**:
   - EPUB: Use `ebooklib` to create EPUB with chapters, TOC, and CSS styling
   - MOBI: Generate EPUB first, then convert to MOBI via Calibre's `ebook-convert`
   - PDF: Use `weasyprint` to render HTML+CSS → PDF with page headers/footers
4. **Output**: Generate `nihongo-n3-textbook.{epub,mobi,pdf}` in the textbook directory

### Content Organization

- **Lessons**: Named `lessonXX.md`, processed in sorted order by stage
- **Metadata**: Title extracted from first `# ` heading in each Markdown file
- **Styling**: Each converter has format-specific CSS optimized for its target platform
  - EPUB: Rich styling with colors and borders
  - MOBI: Simplified styling for Kindle compatibility
  - PDF: Print-optimized with page breaks, headers, and cover pages

### Key Design Decisions

1. **Markdown as Source**: All content is authored in Markdown for easy editing and version control
2. **Stage-based Organization**: Content is grouped by learning stages, not as a flat lesson list
3. **Format-specific Styling**: CSS is tailored to each output format's capabilities and conventions
4. **Setup Scripts**: Bash wrappers handle environment setup so users don't need to understand Python packaging

## Language and Localization

- Primary language: Traditional Chinese (zh-TW)
- All documentation, comments, and UI text are in Traditional Chinese
- Target content: Japanese language learning materials
- Book metadata uses `zh-TW` language code for proper e-reader rendering

## Adding New Lessons

To add a new lesson:

1. Create `nihongo-n3-textbook/stageN-xxx/lessonXX.md`
2. Start with a `# ` heading (this becomes the chapter title)
3. Use Markdown with tables, code blocks, and standard formatting
4. Run conversion scripts - they automatically detect and include new lessons in sorted order

No code changes are needed; the converters dynamically discover lesson files.
