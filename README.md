# mushenzhen-video

给一条素材路径，剪出一条 mushenzhen 竖屏品牌片：**双语字幕 + 大字关键词 + 3 秒 logo reveal**。

剪辑器固定 **ChatCut Desktop**，流程固定，agent 按 `SKILL.md` 走就能复现。
品牌真源：[superconcinnity/muShenzhen-Brand-Portal](https://github.com/superconcinnity/muShenzhen-Brand-Portal)

## 快速开始

```bash
cat INSTALL.md                 # 装什么、配什么 key
scripts/doctor.sh              # 环境自检

scripts/scaffold.sh ~/Volumes/Feng/_Inbox/1123-muShenzhen 2026-12-01-my-film
$EDITOR projects/2026-12-01-my-film/cut.json
python3 scripts/edl.py projects/2026-12-01-my-film/cut.json
# → .clips.json / .srt / .bilingual.srt，喂给 ChatCut
scripts/render_outro.sh out/outro_1080x1920.mp4 24 72
```

## 一条片子长什么样

| 层 | 规格 |
|---|---|
| 画面 | 1080×1920 / 24fps |
| 大字 | Chakra Petch 700，78–104px，绿 `#DFFF2F` / 白，上三分之一，一屏 1–3 词 |
| 字幕 | 英文 + 中文双行，40px 600，`y≈0.73` |
| 片尾 | 3s logo reveal（网格扫入） |

## 目录

```
SKILL.md                  agent 执行手册
INSTALL.md                安装清单 + API key
brand/                    颜色/规则 JSON、官方 logo SVG、字体（Chakra Petch / IBM Plex Sans）
references/ref-film/      参考片帧（大字、数字、纯色卡、片尾）
references/visual-language.md  大字怎么选、节奏怎么排
outro/outro.html          3s logo reveal
outro/card-programs.html  三条线字卡
outro/card-vendor.html    摊主卡（1.5–2.2s 默认开头）
outro/card-market.html    市集片尾卡
scripts/edl.py            cut.json → ChatCut 参数 + 单语/双语 SRT
scripts/alltuu_album.mjs  alltuu 相册 → 原图（匿名，落风盘）
scripts/vendor_batch.py   一份 vendors.json → 每个摊一条竖屏
scripts/render_outro.sh   HTML → mp4
scripts/render_card.sh    通用字卡渲染
examples/demo-vertical/   已交付示例：40.96s 竖屏品牌片
```

## 规则（硬）

- 主绿 `#DFFF2F`，深色 `#212121`；品牌名全小写 **mushenzhen**。
- logo 只用官方 SVG，3 行网格等比缩放，不重打字、不拉伸。
- 中文轨手写，不机翻。
- 发布署名：`视觉素材来源：mushenzhen`。

## 状态

- v1（Palmier，英文字幕）：已被 v2 取代
- v2（ChatCut，双语 + 大字）：`mushenzhen_vertical_brandfilm_v2_bilingual_1080x1920.mp4`
