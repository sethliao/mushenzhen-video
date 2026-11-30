#!/usr/bin/env bash
# 环境自检：缺什么直接说缺什么。
ok(){ printf "  \033[32m✓\033[0m %s\n" "$1"; }
no(){ printf "  \033[31m✗\033[0m %s\n" "$1"; }
echo "mushenzhen-video · doctor"
command -v ffmpeg  >/dev/null && ok "ffmpeg $(ffmpeg -version | head -1 | cut -d' ' -f3)" || no "ffmpeg"
command -v ffprobe >/dev/null && ok "ffprobe" || no "ffprobe"
PYBIN="${PYTHON:-python3}"; "$PYBIN" -c 'import sys;exit(0 if sys.version_info>=(3,8) else 1)' 2>/dev/null && ok "python $("$PYBIN" -V 2>&1 | cut -d' ' -f2) ($PYBIN)" || no "python >=3.8"
[ -d "/Applications/Google Chrome.app" ] && ok "Chrome" || no "Google Chrome (片尾渲染需要)"
command -v bl >/dev/null && ok "bl $(bl --version 2>/dev/null | head -1)" || no "bl (百炼 CLI，转写/配音)"
[ -d "/Applications/ChatCut.app" ] && ok "ChatCut Desktop" || no "ChatCut Desktop (可选)"
command -v yt-dlp >/dev/null && ok "yt-dlp" || no "yt-dlp (下参考片)"
[ -f "$(dirname "$0")/../brand/logos/logo-green.svg" ] && ok "brand assets" || no "brand/logos 缺文件"
[ -f "$(dirname "$0")/../brand/fonts/ChakraPetch-Bold.ttf" ] && ok "brand fonts" || no "brand/fonts 缺文件"
echo "MCP: palmier_pro 与 chatcut_desktop 要在 agent 工具目录里能查到，否则重开会话。"
