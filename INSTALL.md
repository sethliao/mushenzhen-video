# 安装清单

按顺序装。每条都给了**检查命令**——先查再装，别重复安装。

## 1 · 必需

| # | 东西 | 用途 | 检查 | 安装 |
|---|---|---|---|---|
| 1 | **ffmpeg / ffprobe** | 抽帧、转码、量画幅、合 mp4 | `ffmpeg -version` | `brew install ffmpeg` |
| 2 | **Python ≥ 3.8** | 跑 `scripts/edl.py`（仅标准库） | `python3 -V` | 系统自带即可；<3.8 就用 `/Users/seth/.workbuddy/binaries/python/envs/default/bin/python` 并 `export PYTHON=…` |
| 3 | **Google Chrome** | 把 HTML 片尾渲成帧序列 | `ls "/Applications/Google Chrome.app"` | https://www.google.com/chrome/ |
| 4 | **ChatCut Desktop** | 铺片、双语字幕、大字、导出（**主剪辑器**） | `ls /Applications/ChatCut.app` | `curl -fsSL https://chatcut.io/install.sh \| sh` |
| 5 | **ChatCut MCP** | agent 调剪辑器的通道 | 工具目录里有 `mcp__chatcut_desktop__*` | 安装器自动注册；断了跑 `npx --yes @chatcut/cli connect` |

## 2 · 强烈建议

| # | 东西 | 用途 | 检查 | 安装/配置 |
|---|---|---|---|---|
| 6 | **百炼 CLI `bl`** | 云 ASR（对稿）、TTS（旁白） | `bl --version` | `npm i -g bailian-cli` 或官方脚本；然后 `bl auth login` |
| 7 | **Palmier Pro**（可选） | 备用剪辑器 | App 能打开工程 | https://palmier.pro |
| 8 | **Palmier MCP**（可选） | 备用通道 | 工具目录里有 `mcp__palmier_pro__*` | App → Connect |
| 9 | **yt-dlp** | 下参考片（X/小红书/B站） | `yt-dlp --version` | `brew install yt-dlp` |
| 10 | **Chakra Petch / IBM Plex Sans** | 品牌字体 | `ls brand/fonts` | 仓库内置；**必须装进系统** ChatCut 才认：`cp brand/fonts/*.ttf ~/Library/Fonts/` |

## 3 · API key（真正会影响流程的两个）

### 3.1 百炼 / DashScope —— 转写与配音

```bash
bl auth login                    # 浏览器登录，或
bl config set api_key sk-xxxx    # 直接给 key
bl speech recognize --url ./a.m4a --model qwen-audio-3.0-asr-flash --language zh --out out.json   # 自检
```

- 拿 key：https://bailian.console.aliyun.com （API-KEY 页）
- 计费：`bl speech` / `bl omni` 走**按量计费**，扣现金余额，不占 Token Plan
- 不给 key 也能跑：Palmier 自带听写，只是文字准确度差一档

### 3.2 Groq —— 免费兜底的 whisper（可选）

```bash
export GROQ_API_KEY=gsk_xxx
curl -s https://api.groq.com/openai/v1/models -H "Authorization: Bearer $GROQ_API_KEY" | head -c 200
```

- 拿 key：https://console.groq.com/keys
- 模型名会变，先 `GET /v1/models` 再填

> 本地 key 台账：`~/AI/water-os/System/AI-API-清单.md`（真源，不在环境变量里）

## 4 · MCP 注册

```jsonc
// ~/.codex/config.toml 或宿主 MCP 配置
[mcp_servers.palmier_pro]   // 由 Palmier App 自带安装器写入
command = "..."             // 用 App 里的 "Connect agent" 生成，别手写
```

- Palmier：App 菜单 → Connect / MCP → 复制配置
- ChatCut：`~/Library/Application Support/ChatCut/chatcut-mcp`
- **装完必须重开会话**，工具目录才刷新

## 5 · 自检

```bash
scripts/doctor.sh
```

全绿再开工。
