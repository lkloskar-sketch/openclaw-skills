---
name: image-to-pdf-print
description: Convert one or multiple image files (jpg, jpeg, png, webp) into a print-ready PDF using img2pdf, then proceed with LAN printer workflows that require PDF input.
metadata:
  {
    "openclaw":
      {
        "emoji": "📄",
        "requires": { "bins": ["img2pdf"] },
        "install":
          [
            {
              "id": "uv",
              "kind": "uv",
              "package": "img2pdf",
              "bins": ["img2pdf"],
              "label": "Install img2pdf (uv)",
            },
          ],
      },
  }
---

# image-to-pdf-print

Use this skill whenever a user sends image files but the print path only accepts PDF.

## Quick commands

Single image:

```bash
img2pdf input.jpg -o output.pdf
```

Multiple images in order:

```bash
img2pdf page1.jpg page2.jpg page3.png -o output.pdf
```

From a folder (sorted by filename):

```bash
img2pdf $(ls -1 *.jpg *.jpeg *.png *.webp 2>/dev/null | sort) -o output.pdf
```

## Workflow

1. Detect attached image files and decide output PDF name.
2. Convert with `img2pdf` without lossy recompression.
3. Confirm the output file exists and is non-empty.
4. Continue with the existing printer flow using the new PDF.

## Notes

- Keep output in the same working directory unless the user requests another path.
- If there are no supported image files, ask for a JPG/PNG/WebP file or file path.
- If image order matters, use explicit file arguments in the requested order.
