---
name: markdown-to-pdf
description: Convert Markdown files into printable PDFs using the local md2pdf tool. Trigger when the user asks to turn markdown into PDF, export markdown as PDF, or generate a printable PDF from a .md file.
metadata:
  {
    "openclaw":
      {
        "emoji": "📄",
        "requires": { "bins": ["md2pdf"] }
      }
  }
---

# markdown-to-pdf

Use this skill whenever the user asks to convert a Markdown file into PDF.

## Default command

```bash
md2pdf /path/to/input.md -o /path/to/output.pdf
```

## Notes

- This tool is local and does not require pandoc, Chromium, or LibreOffice.
- It is suitable for report-style Markdown, notes, and printable drafts.
- It uses Windows Chinese fonts when available, so Chinese text should render correctly on this machine.