---
name: opendataloader-pdf
description: Use OpenDataLoader PDF to extract structured content from PDFs into markdown, html, text, or json. Prefer this for complex PDFs, document-to-markdown conversion, structural extraction, page-limited extraction, and AI-friendly PDF parsing.
---

Use this skill when the user wants to:
- extract text from a PDF with better structure than plain pdftotext
- convert a PDF into markdown, html, text, or json
- parse a complex PDF for AI/RAG ingestion
- keep reading order, tables, or embedded image references
- extract only selected pages from a PDF

Workflow:
1. Prefer OpenDataLoader PDF over simpler tools when structure matters.
2. Ask for or infer the target output format: markdown, text, html, or json.
3. Use json when downstream structure or coordinates matter.
4. Use markdown for notes, Obsidian, LLM ingestion, and readable exports.
5. Use html when richer rendering matters.
6. Use text when the user only wants plain extracted text.
7. For partial extraction, pass `--pages`.
8. For scanned or especially complex PDFs, mention that hybrid mode exists but requires a separate backend.
9. Output the generated file path and a short summary of what was produced.

Command patterns:
- markdown:
  `python /home/lkloskar/.openclaw/workspace/skills/opendataloader-pdf/scripts/opendataloader_pdf_extract.py --input <pdf> --format markdown`
- text:
  `python /home/lkloskar/.openclaw/workspace/skills/opendataloader-pdf/scripts/opendataloader_pdf_extract.py --input <pdf> --format text`
- html:
  `python /home/lkloskar/.openclaw/workspace/skills/opendataloader-pdf/scripts/opendataloader_pdf_extract.py --input <pdf> --format html`
- json:
  `python /home/lkloskar/.openclaw/workspace/skills/opendataloader-pdf/scripts/opendataloader_pdf_extract.py --input <pdf> --format json`
- selected pages:
  `python /home/lkloskar/.openclaw/workspace/skills/opendataloader-pdf/scripts/opendataloader_pdf_extract.py --input <pdf> --format markdown --pages 1,3,5-7`

Notes:
- The local CLI is installed in `/home/lkloskar/.openclaw/tools/opendataloader-pdf/.venv/bin/opendataloader-pdf`.
- This skill currently uses local mode only.
- If the user asks for scanned-PDF quality beyond local mode, explain that hybrid mode can be added later.
