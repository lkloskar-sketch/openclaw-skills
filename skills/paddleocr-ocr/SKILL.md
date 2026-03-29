---
name: paddleocr-ocr
description: Use PaddleOCR to extract text from images or PDFs in Chinese or English. Trigger when the user asks to OCR an image, recognize text in a screenshot, extract text from a scanned PDF, or explicitly mentions PaddleOCR, 飞浆 OCR, or OCR.
metadata:
  {
    "openclaw":
      {
        "emoji": "🧾",
        "requires": { "bins": ["paddleocr"] }
      }
  }
---

# paddleocr-ocr

Use this skill whenever the user wants OCR from an image, screenshot, photo, or scanned PDF.

## Trigger cues

- "识别这张图"
- "OCR 一下"
- "提取图片里的文字"
- "用飞浆 OCR 识别"
- "识别这个 PDF/扫描件"
- "保留版面识别"
- "按原排版提取文字"
- "按表格形式提取"
- "识别账单/票据/清单"

## Modes

- Plain mode: best for clean copyable text.
- Layout mode: keeps approximate reading order and line breaks.
- Table mode: keeps row structure and tries to separate columns with tabs.

## Default workflow

1. Identify the attached file or explicit local path.
2. Prefer PaddleOCR for screenshots, photos, mixed Chinese/English, or scanned PDFs.
3. Use the bundled wrapper script for a stable command shape.
4. Choose mode based on user intent:
   - default -> plain text
   - mentions layout/order/pages -> `--layout`
   - mentions table/invoice/receipt/list -> `--table`
5. Return clean extracted text first.

## Commands

Default Chinese or mixed Chinese/English:

```bash
{baseDir}/scripts/paddleocr_extract.py /path/to/file
```

English-heavy content:

```bash
{baseDir}/scripts/paddleocr_extract.py /path/to/file --lang en
```

Preserving approximate layout and line breaks:

```bash
{baseDir}/scripts/paddleocr_extract.py /path/to/file --layout
```

Preserving likely rows and columns:

```bash
{baseDir}/scripts/paddleocr_extract.py /path/to/file --table
```

Save normalized OCR items for debugging or later processing:

```bash
{baseDir}/scripts/paddleocr_extract.py /path/to/file --json-out ./ocr.json
```

## Notes

- Default language is `ch`, which works well for Chinese and mixed Chinese/English text.
- Use `--lang en` for English-only material if recognition quality looks off.
- `--layout` is best for notes, screenshots, long images, and scanned PDFs.
- `--table` is best for invoices, receipts, statements, chat exports, and list-like layouts.
- Without `--layout` or `--table`, the skill prioritizes clean plain-text extraction.
- PaddleOCR may download models on first use; later runs should be faster.
- If the user says only "识别图片", prefer this skill over generic image description.
- If the input is a born-digital PDF with selectable text, native PDF extraction may be faster; use PaddleOCR for scanned PDFs or when text extraction is poor.