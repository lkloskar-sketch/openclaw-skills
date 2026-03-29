---
name: yt-dlp-download
description: Download videos or audio from YouTube and other supported sites using yt-dlp. Use when the user pastes a video URL and asks to download it, save it, grab audio as mp3/m4a, or fetch media into the default Downloads folder.
---

When the user asks to download a video or audio from a supported URL, prefer yt-dlp.

Workflow:
1. Look for one or more media URLs in the request.
2. If the user did not specify format, default to downloading the best available video+audio.
3. If the user asks for audio only, use an audio-focused yt-dlp command.
4. Prefer the local helper script at `scripts/yt_dlp_download.sh`.
5. Save to the user's configured default directory unless the user explicitly asks for another path.
6. Report success with the expected output location, or explain the exact yt-dlp error if it fails.

Common intents:
- "下载这个视频"
- "用 yt-dlp 下载这个链接"
- "把这个 YouTube 链接下载下来"
- "只下载音频"
- "下载到默认目录"

Command patterns:
- Video: `scripts/yt_dlp_download.sh <url>`
- Audio only: `scripts/yt_dlp_download.sh --audio <url>`
- Custom path: `scripts/yt_dlp_download.sh --output-dir /path/to/dir <url>`
