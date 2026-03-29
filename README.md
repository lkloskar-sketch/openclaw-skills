# openclaw-skills

My custom OpenClaw workspace skills.

## Included skills

- `everything-to-pdf`
  Convert markdown, html, text, images, and web pages into PDF.
- `image-to-pdf-print`
  Convert images to PDF before printing.
- `markdown-to-pdf`
  Convert markdown into PDF.
- `opendataloader-pdf`
  Extract PDF content into markdown, html, text, or json using OpenDataLoader PDF.
- `paddleocr-ocr`
  OCR images and scanned PDFs with PaddleOCR.
- `yt-dlp-download`
  Download video or audio links with `yt-dlp`.

## Structure

Each skill lives under:

```text
skills/<skill-name>/
```

and usually contains:

- `SKILL.md`
- optional `scripts/`

## Install into OpenClaw

Copy any skill folder into your OpenClaw workspace skills directory:

```bash
~/.openclaw/workspace/skills/
```

Example:

```bash
cp -r skills/opendataloader-pdf ~/.openclaw/workspace/skills/
```

## Notes

Some skills depend on local tools already installed on the host system, such as:

- `yt-dlp`
- `ffmpeg`
- `paddleocr`
- `opendataloader-pdf`

Those binaries are not bundled in this repository.
