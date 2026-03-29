---
name: everything-to-pdf
description: Convert markdown, html, text, images, or a public web page URL into a printable PDF using local tools. Trigger when the user asks to turn a file or webpage into PDF, export HTML to PDF, convert a URL into PDF, or says everything-to-pdf.
metadata:
  {
    "openclaw":
      {
        "emoji": "📄",
        "requires": { "bins": ["everything-to-pdf"] }
      }
  }
---

# everything-to-pdf

Use this skill whenever the user wants a local printable PDF from:
- Markdown
- HTML
- TXT/log files
- Images
- A public URL

## Default command

```bash
everything-to-pdf INPUT -o OUTPUT.pdf
```

## Examples

Markdown:

```bash
everything-to-pdf /path/to/file.md -o /path/to/file.pdf
```

HTML:

```bash
everything-to-pdf /path/to/file.html -o /path/to/file.pdf
```

URL:

```bash
everything-to-pdf https://example.com/article -o /path/to/article.pdf
```

Image:

```bash
everything-to-pdf /path/to/screenshot.png -o /path/to/screenshot.pdf
```

## Notes

- This is a practical local converter, not a pixel-perfect browser print engine.
- For URLs and HTML it prioritizes readable text and headings over exact styling.
- It uses Windows Chinese fonts when available, so Chinese text should render correctly on this machine.
- For scanned PDFs or image-heavy pages, OCR plus PDF output may still be a separate workflow.