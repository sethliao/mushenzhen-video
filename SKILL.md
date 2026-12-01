---
name: mushenzhen-video-cut
description: >-
  Turn one footage path into a mushenzhen vertical brand film in ChatCut
  (1080x1920/24fps): cut list → timeline → bilingual subtitles → big kinetic
  keywords → 3s logo reveal → export. Use when Seth says 剪一条 mushenzhen 竖屏 /
  品牌片, or hands over a shoot folder.
metadata:
  version: "2.0.0"
  engine: chatcut-desktop
  repo: mushenzhen-video
---

# mushenzhen 竖屏品牌片（ChatCut 版）

**一条路径进，一条片子出。** 剪辑器固定用 **ChatCut Desktop**；不要换工具，不要手摆片尾。

## 输入（缺哪项就问）

| 项 | 例 | 说明 |
|---|---|---|
| 素材 | `/Volumes/Feng/_Inbox/1123-muShenzhen` | 只读 |
| 参考片 | X 链接 / mp4 | 只学结构与节奏 |
| 时长 | 40–60s | 竖屏默认 45s |
| 日期/地点/URL | `NOV 29 — DEC 18 · OCT LOFT C2 · mushenzhen.xyz` | 片尾用，不许从旧海报推断 |

## 0 · 自检

```bash
scripts/doctor.sh
```
缺 `mcp__chatcut_desktop__*` 就重开会话——MCP 装了不重开也是看不到的。

## 1 · 落库 → 2 · 读素材

```bash
scripts/scaffold.sh <素材目录> <slug>
```

- 看片：`inspect_media {overview:true}` 一张 storyboard 就够。
- 时码：`inspect_media {wordTimestamps:true, startSeconds, endSeconds}`。
- 文字：`bl omni --audio out.m4a --text-only`（先抽 64k m4a）。

## 1.5 · 相册素材

现场相册的人群、摊位、产品特写是最好的 b-roll。**匿名就能拿原图。**

```bash
node scripts/alltuu_album.mjs "<album-url>" "/Volumes/Feng/_Inbox/<project>/album1"
```

落风盘，不进 Mac；原理与改版修法见 `references/alltuu.md`。

## 1.6 · 开头（二选一）

默认用**摊主卡**，1.5–2.2s，任何片子都做得出来：

```bash
scripts/render_card.sh outro/card-vendor.html out/card_vendor_1080x1920.mp4 24 53
```

- 底图用同一条片子里的一帧（市集/摊位/产品）压暗 60%，不另找素材
- 文案三层：`UNDER THE BANYAN TREE · 榕树下市集` / `PAXINI` + `帕西尼` / `VENDOR STORY · HARDWARE STREET MARKET`
- 只有素材里真有强钩子才做「画面 + 数字」开头，不要硬凑

## 3 · 写 `cut.json`（唯一真源）

```json
{ "title": "...", "fps": 24, "canvas": [1080,1920],
  "clips": [ { "id":"c1", "mediaRef":"88f70eccb6", "in":6.66, "out":12.96,
               "lines": ["Okay, such a mess."],
               "lines_zh": ["这一团乱。"] } ] }
```

- `in/out` 是**源秒**；`lines` 英文，`lines_zh` 中文（手写语义稿，**不机翻**）。
- 切点落在**词尾之后**，一镜一句。
- 英文行和中文行**一一对应**，数量必须相同。

## 4 · 生成参数 + 双语 SRT

```bash
python3 scripts/edl.py projects/<slug>/cut.json
```
产出 `<slug>.clips.json`、`<slug>.srt`、`<slug>.bilingual.srt`。

## 5 · 铺片（ChatCut）

```
manage_timelines {action:"create", name:"V1 竖屏 <slug>",
                  compositionWidth:1080, compositionHeight:1920}
edit_track {action:"list"}                       # 拿 V1 的 trackId
edit_item {adds:[{type:"video", assetId, trackId:V1,
                  startFrame, durationFrames, sourceIn:<秒×1e6>}, …]}
```

- `sourceIn` 单位是**微秒**；`startFrame/durationFrames` 是帧。
- 一次 `edit_item` 全部铺完，ChatCut 会自动挂链接音频。
- 素材必须已在项目 assets 里（`browse_assets` 查）；没有就 `push_asset`。

## 6 · 双语字幕

```
edit_captions {action:"import_subtitles",
               subtitleContent:"@<slug>.bilingual.srt",
               json:{format:"srt", name:"<slug>-bilingual.srt"}}
edit_captions {action:"set_track_style", trackId,
               json:{trackId, style:{fontFamily:"Chakra Petch",
                     fontFallbacks:["PingFang SC","Noto Sans SC"],
                     fontSize:"40px", fontWeight:600, color:"#FFFFFF",
                     lineHeight:1.25, textShadow:"0 2px 12px rgba(0,0,0,.85)"}}}
```

- 一条轨，每个 cue 两行：英文在上、中文在下。
- 字幕箱落在 y≈0.73–0.78，不要更低（下面是平台 UI）。
- ChatCut 字体只能用**本机已装**的：`cp brand/fonts/*.ttf ~/Library/Fonts/`。

## 7 · 大字（kinetic keywords）

```
edit_item {adds:[{type:"text", text:"SHENZHEN\nSPEED", trackId:"V2",
                  startFrame:353, durationFrames:52,
                  fadeInDurationFrames:3, fadeOutDurationFrames:8,
                  align:"left", color:"#DFFF2F",
                  fontFamily:"Chakra Petch", fontSize:104,
                  fontStyle:{weight:700}, letterSpacing:-2, lineHeight:0.88,
                  transform:{left:76, top:250, width:920, height:240}}]}
```

**硬规则**

- 一屏 1–3 个词，只放关键词，不复述整句字幕。
- 位置：`left:76`，`top:250–300`（上三分之一），别压脸。
- **`width` 必须给够（≥920），否则字被裁成 `SHENZHE / N`。**
  两行文本 `height ≥ 230`。
- 颜色交替：绿 `#DFFF2F` / 白 `#FFFFFF`；一屏只用一个强调色。

## 8 · 片尾 + 音乐

```bash
scripts/render_card.sh outro/card-programs.html out/card_programs_1080x1920.mp4 24 60
scripts/render_outro.sh out/outro_1080x1920.mp4 24 72
```
`push_asset` 两个 mp4 → `edit_item` 接在末帧（`includeAudio` 不适用，文本/视频自带静音）。
音乐：`push_asset` mp3 → `edit_item {type:"audio", trackId:"A2", startFrame:0,
durationFrames:<总帧>, decibelAdjustment:-21, fadeInDurationFrames:36, fadeOutDurationFrames:84}`。

## 9 · 验收 + 导出

```
preview_timeline {views:["viewer"], viewerFrames:[40,380,700,800]}
export {format:"video", resolution:"1080p", fps:24,
        startFrame:0, endFrameExclusive:<总帧>, outputPath}
```
导出后 `ffprobe` 验宽高/帧数，再抽一帧确认不是黑片。

## 9.5 · 一个摊一条（批量）

```bash
python3 scripts/vendor_batch.py projects/<project>/vendors.json
```

卡片 2s → 2–3 段口播 → 片尾 2s，字幕用 Pillow 画（本机 ffmpeg 没有 drawtext/ass）。
字段与坑：`references/vendor-batch.md`。

## 铁律

- `#DFFF2F` / `#212121`；品牌名全小写 **mushenzhen**。
- 官方 logo SVG only，3 行网格等比缩放：不重打、不拉伸。
- 荧光绿不压白底。
- 媒体/工程/成片不进 vault。
- **原片不进 Mac 盘**：风盘 `/Volumes/Feng` 直读；转码/代理/抽帧放 `02_work/` 或 `/tmp`，交付后删。
- 导出只落 `06_export/`，不把 `00_raw` 建在 Studio。
- 相册原图落风盘 `_Inbox`，不落 Mac。
- 导出、发布、花钱、删源 —— 先问 Seth。

## 已知坑

| 现象 | 原因 | 做法 |
|---|---|---|
| 大字被裁成 `EMPT` | 文本框 width 太窄 | `width:920`，两行 `height:230` |
| 字幕看不到 | 轨道被隐藏 / CC 关了 | `read_captions` 查 `captions.visible` |
| 中文字变方框 | 字体没有 CJK | `fontFallbacks:["PingFang SC"]` |
| 1 帧黑闪 | 源取整 | `edl.py` 已 +0.4 帧 |
| 找不到 assetId | 换项目了 | `browse_assets` 重新查 |
