---
name: mushenzhen-video-cut
description: >-
  Turn one footage path into a mushenzhen vertical brand film (1080x1920/24fps):
  transcript-driven cut list → Palmier timeline → captions → brand cards →
  3s logo reveal → export. Use when Seth says 剪一条 mushenzhen 竖屏 / 品牌片,
  or hands over a shoot folder and a reference film.
metadata:
  version: "1.0.0"
  repo: mushenzhen-video
---

# mushenzhen 竖屏品牌片

**一句路径进，一条片子出。** 不要每次重新设计流程；只重写 `cut.json`。

## 输入（缺哪项就问，不要猜）

| 项 | 例 | 说明 |
|---|---|---|
| 素材 | `/Volumes/Feng/_Inbox/1123-muShenzhen` | 目录或单文件；只读，不动原片 |
| 参考片 | X 链接 / 本地 mp4 | 只学结构和节奏，不学画幅 |
| 时长 | 40–60s | 竖屏默认 45s；超过 90s 是 recap 不是 teaser |
| 日期/地点/URL | `NOV 29 — DEC 18 · OCT LOFT C2 · mushenzhen.xyz` | 片尾用；**不许从旧海报推断** |

## 0 · 开工前

```bash
scripts/doctor.sh              # 缺什么直接说缺什么
ffprobe -show_entries stream=width,height:stream_side_data=rotation <一个文件>
```
`rotation=-90` + 1920×1080 = 实际竖屏 1080×1920。**一个文件量一次就够。**

## 1 · 落库

```bash
scripts/scaffold.sh <素材目录> <slug>
```
建 `projects/<slug>/`（`cut.json` / `srt` / `export.log`）。原片留在原地，不复制进 vault。

## 2 · 读素材

- 先 `inspect_media {overview:true}` 看一张 storyboard，别逐帧截图。
- 再 `inspect_media {wordTimestamps:true, startSeconds, endSeconds}` 拿词级时码。
- 要更准的文字：`bl omni --audio x.m4a --text-only`（先抽 64k m4a，别丢原 MOV）。

## 3 · 写 `cut.json`（唯一真源）

```json
{ "title": "...", "fps": 24, "canvas": [1080,1920],
  "clips": [ { "id":"c1", "mediaRef":"0309971F", "in":6.66, "out":12.96,
               "lines": ["Okay, such a mess.", "But it'll be fine"] } ] }
```

- `in/out` 是**源秒**，`lines` 是字幕（自己断句，≤6 词/行）。
- 切点落在**词尾之后**：`out ≥ last.start + 0.6`，但别越过下一句起音。
- 一镜一句，不要一句跨两镜。

## 4 · 生成参数

```bash
python3 scripts/edl.py projects/<slug>/cut.json
```
产出 `<slug>.clips.json`（已做 +0.4 帧 epsilon）和 `<slug>.srt`。

## 5 · 铺片（Palmier）

```
create_timeline {name:"V1-竖屏-<slug>"}
add_clips {entries: <clips.json 里的 entries>}
import_media {source:{path:"<slug>.srt"}}
add_captions {subtitleMediaRef:"<ref>"}
update_text {captionGroupId, style:{fontSize:30,bold:true,color:"#FFFFFF",
             outline:{enabled:true,color:"#000000",width:1.5},
             shadow:{enabled:true,color:"#000000",opacity:.55,blur:10,offset:{x:0,y:3}}},
             transform:{y:0.82}}
```
字幕 `y` 不要超过 0.86 —— 下面全是平台 UI。

## 6 · 音乐

`add_clips {mediaRef:<BGM>}` → `set_clip_properties {durationFrames:<总帧>, volumeDb:-22,
fadeInFrames:36, fadeOutFrames:84}`。
CC BY 曲目发布时署名。

## 7 · 字卡 + 片尾

```bash
scripts/render_card.sh outro/card-programs.html out/card_programs_1080x1920.mp4 24 60
scripts/render_outro.sh out/outro_1080x1920.mp4 24 72      # 3.0s logo reveal
```
再 `import_media` → `add_clips {includeAudio:false, trackIndex:0, startFrame:<末帧>}`。
片尾接在最后一帧，**不留黑尾**。

## 8 · 验收 + 导出

- `capture_frame` 抽 4 帧：开头、中间、字卡、片尾。
- 查：人物没切头 / 字幕没压脸 / 字卡没断词 / 片尾读得清 / 末帧后无黑场。
- `export_project {resolution:"1080p", codec:"H.264", timelineId, outputPath}`。
- 导出后 `ffprobe` 验宽高与时长；再抽一帧确认不是黑片。

## 铁律

- `#DFFF2F` / `#212121`；品牌名全小写 **mushenzhen**。
- logo 只用官方 SVG，3 行网格等比缩放：不重打、不拉伸、不加特效。
- 荧光绿不压白底。
- 不把媒体/工程/构建产物放进 vault。
- 导出、发布、花钱、删源文件 —— 先问 Seth。

## 已知坑

| 现象 | 原因 | 做法 |
|---|---|---|
| 1 帧黑闪 | `source` 被取整 | `edl.py` 已 +0.4 帧 |
| 字幕一大段 | 直接用了自动听写 | 自建 SRT，≤6 词 |
| 字幕压到平台 UI | `y` 太大 | ≤0.86 |
| 字卡断词 | 字号过大 | 降字号，不改文案 |
| 片尾后面全黑 | 时间线带空尾 | 导出限帧 |
| 找不到 mediaRef | 换工程了 | 先 `get_media`，ref 只在本工程有效 |
