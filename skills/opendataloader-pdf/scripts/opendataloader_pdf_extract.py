#!/usr/bin/env python3
import argparse
import subprocess
import sys
from pathlib import Path

CLI = Path("/home/lkloskar/.openclaw/tools/opendataloader-pdf/.venv/bin/opendataloader-pdf")
EXT_BY_FORMAT = {
    "markdown": ".md",
    "markdown-with-html": ".md",
    "markdown-with-images": ".md",
    "text": ".txt",
    "html": ".html",
    "json": ".json",
    "pdf": ".pdf",
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--format", default="markdown")
    parser.add_argument("--pages", default=None)
    parser.add_argument("--output-dir", default=None)
    parser.add_argument("--to-stdout", action="store_true")
    args = parser.parse_args()

    input_path = Path(args.input).expanduser().resolve()
    if not input_path.exists():
        print(f"ERROR: input not found: {input_path}", file=sys.stderr)
        return 2
    if not CLI.exists():
        print(f"ERROR: opendataloader-pdf CLI not found: {CLI}", file=sys.stderr)
        return 3

    out_dir = Path(args.output_dir).expanduser().resolve() if args.output_dir else input_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [str(CLI), "--format", args.format]
    if args.pages:
        cmd.extend(["--pages", args.pages])
    if args.to_stdout:
        cmd.append("--to-stdout")
    else:
        cmd.extend(["--output-dir", str(out_dir)])
    cmd.append(str(input_path))

    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        sys.stderr.write(proc.stderr or proc.stdout)
        return proc.returncode

    if args.to_stdout:
        sys.stdout.write(proc.stdout)
        return 0

    ext = EXT_BY_FORMAT.get(args.format, ".out")
    output_file = out_dir / f"{input_path.stem}{ext}"
    if output_file.exists():
        print(output_file)
    else:
        print(proc.stdout.strip() or output_file)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
