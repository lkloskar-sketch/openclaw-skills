#!/usr/bin/env python3
import argparse
import ast
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from statistics import median


def extract_payload(stdout: str):
    lines = [line.strip() for line in stdout.splitlines() if line.strip()]
    for line in reversed(lines):
        if line.startswith('{') and line.endswith('}'):
            try:
                return json.loads(line)
            except Exception:
                pass
        if line.startswith('[') and line.endswith(']'):
            try:
                return ast.literal_eval(line)
            except Exception:
                pass
    return None


def iter_items(node):
    if isinstance(node, dict):
        poly = node.get('dt_polys') or node.get('text_region') or node.get('poly')
        text = node.get('rec_text') or node.get('text')
        score = node.get('rec_score') or node.get('score')
        page = node.get('page_index') or node.get('page') or 0
        if poly and text:
            try:
                xs = [pt[0] for pt in poly]
                ys = [pt[1] for pt in poly]
                yield {
                    'text': str(text).strip(),
                    'score': score,
                    'left': min(xs),
                    'right': max(xs),
                    'top': sum(ys) / len(ys),
                    'bottom': max(ys),
                    'page': int(page) if str(page).isdigit() else 0,
                }
            except Exception:
                pass
        for value in node.values():
            yield from iter_items(value)
    elif isinstance(node, list):
        for item in node:
            yield from iter_items(item)


def flatten_plain(payload):
    parts = []
    if isinstance(payload, dict):
        for value in payload.values():
            parts.extend(flatten_plain(value))
    elif isinstance(payload, list):
        for item in payload:
            parts.extend(flatten_plain(item))
    elif isinstance(payload, str):
        text = payload.strip()
        if text:
            parts.append(text)
    return parts


def group_rows(items, threshold=18):
    items = sorted(items, key=lambda r: (r['page'], r['top'], r['left']))
    if not items:
        return []
    groups = []
    current = [items[0]]
    for item in items[1:]:
        last = current[-1]
        if item['page'] == last['page'] and abs(item['top'] - last['top']) <= threshold:
            current.append(item)
        else:
            groups.append(current)
            current = [item]
    groups.append(current)
    return groups


def render_layout(items):
    groups = group_rows(items)
    out = []
    current_page = None
    for group in groups:
        group.sort(key=lambda r: r['left'])
        page = group[0]['page']
        if current_page is None:
            current_page = page
        elif page != current_page:
            out.append('')
            out.append(f'--- page {page + 1} ---')
            current_page = page
        out.append(' '.join(x['text'] for x in group if x['text']).strip())
    return [line for line in out if line is not None]


def render_table(items):
    groups = group_rows(items)
    out = []
    current_page = None
    for group in groups:
        group.sort(key=lambda r: r['left'])
        page = group[0]['page']
        if current_page is None:
            current_page = page
        elif page != current_page:
            out.append('')
            out.append(f'--- page {page + 1} ---')
            current_page = page

        gaps = []
        for a, b in zip(group, group[1:]):
            gaps.append(max(0, b['left'] - a['right']))
        split_threshold = max(28, int(median(gaps) * 1.5)) if gaps else 999999

        cells = []
        current = group[0]['text']
        for idx, item in enumerate(group[1:], start=1):
            gap = max(0, item['left'] - group[idx - 1]['right'])
            if gap >= split_threshold:
                cells.append(current.strip())
                current = item['text']
            else:
                current += ' ' + item['text']
        cells.append(current.strip())
        out.append('\t'.join(cells))
    return out


def dedupe_plain(parts):
    seen = set()
    cleaned = []
    for part in parts:
        part = part.strip()
        if not part or re.fullmatch(r'[0-9.]+', part):
            continue
        if part not in seen:
            seen.add(part)
            cleaned.append(part)
    return cleaned


def main() -> int:
    parser = argparse.ArgumentParser(description='Run PaddleOCR on an image or PDF.')
    parser.add_argument('input', help='Path to an image or PDF')
    parser.add_argument('--lang', default='ch', help='PaddleOCR language, e.g. ch or en')
    parser.add_argument('--raw-out', help='Optional file to save raw CLI output')
    parser.add_argument('--layout', action='store_true', help='Preserve approximate reading order and line breaks')
    parser.add_argument('--table', action='store_true', help='Preserve row structure and separate likely columns with tabs')
    parser.add_argument('--json-out', help='Optional file to save normalized OCR items as JSON')
    args = parser.parse_args()

    input_path = Path(args.input).expanduser()
    if not input_path.exists():
        print(f'Input not found: {input_path}', file=sys.stderr)
        return 2

    env = os.environ.copy()
    env.setdefault('PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK', 'True')

    cmd = [
        'paddleocr',
        'ocr',
        '-i',
        str(input_path),
        '--lang',
        args.lang,
    ]

    proc = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        env=env,
        encoding='utf-8',
        errors='replace',
    )

    output = proc.stdout or ''
    if args.raw_out:
        Path(args.raw_out).expanduser().write_text(output, encoding='utf-8')

    payload = extract_payload(output)
    if payload is None:
        print(output.rstrip())
        return proc.returncode

    items = [x for x in iter_items(payload) if x.get('text')]
    if args.json_out:
        Path(args.json_out).expanduser().write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding='utf-8')

    if args.table and items:
        lines = render_table(items)
        if lines:
            print('\n'.join(lines))
            return proc.returncode

    if args.layout and items:
        lines = render_layout(items)
        if lines:
            print('\n'.join(lines))
            return proc.returncode

    plain = dedupe_plain(flatten_plain(payload))
    if plain:
        print('\n'.join(plain))
    else:
        print(output.rstrip())
    return proc.returncode


if __name__ == '__main__':
    raise SystemExit(main())