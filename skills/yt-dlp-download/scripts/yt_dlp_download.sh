#!/bin/sh
set -e
AUDIO=0
OUTDIR=
while [ $# -gt 0 ]; do
  case "$1" in
    --audio)
      AUDIO=1
      shift
      ;;
    --output-dir)
      OUTDIR="$2"
      shift 2
      ;;
    --)
      shift
      break
      ;;
    -*)
      echo "Unknown option: $1" >&2
      exit 2
      ;;
    *)
      break
      ;;
  esac
done
URL="$1"
if [ -z "$URL" ]; then
  echo "Usage: yt_dlp_download.sh [--audio] [--output-dir DIR] <url>" >&2
  exit 2
fi
if [ -n "$OUTDIR" ]; then
  mkdir -p "$OUTDIR"
  if [ "$AUDIO" -eq 1 ]; then
    exec yt-dlp -x --audio-format mp3 --output "$OUTDIR/%(title)s [%(id)s].%(ext)s" "$URL"
  fi
  exec yt-dlp --output "$OUTDIR/%(title)s [%(id)s].%(ext)s" "$URL"
fi
if [ "$AUDIO" -eq 1 ]; then
  exec yt-dlp -x --audio-format mp3 "$URL"
fi
exec yt-dlp "$URL"
