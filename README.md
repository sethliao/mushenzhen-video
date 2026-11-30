# mushenzhen-video

给一条素材路径，剪出一条 mushenzhen 竖屏品牌片。

仓库里是**流程**，不是一条片子：素材清单 → 切点 → 字幕 → 品牌卡 → logo reveal → 导出，
每一步都由固定脚本或固定 MCP 调用完成，agent 按 `SKILL.md` 走就能复现。

- 品牌真源：[superconcinnity/muShenzhen-Brand-Portal](https://github.com/superconcinnity/muShenzhen-Brand-Portal)
- 画幅默认：1080×1920 / 24fps
- 片尾：3 秒 logo reveal（HTML 渲染，非手摆）

## 快速开始

```bash
# 0) 依赖（一次性）
cat INSTALL.md

# 1) 素材落库
scripts/scaffold.sh ~/Volumes/Feng/_Inbox/1123-muShenzhen 2026-11-30-my-film

# 2) 写切点表（这一份是唯一真源）
$EDITOR projects/2026-11-30-my-film/cut.json

# 3) 生成 add_clips 参数 + SRT
python3 scripts/edl.py projects/2026-11-30-my-film/cut.json

# 4) 在 Palmier 里铺片（把第 3 步的输出喂给 add_clips）
# 5) 片尾卡
scripts/render_outro.sh out/outro_1080x1920.mp4 24 72
```

## 目录

```
SKILL.md               agent 执行手册（给模型看的）
INSTALL.md             要装什么、要配什么 key
brand/                 颜色/规则 JSON + 官方 logo SVG + 字体
outro/outro.html       3s logo reveal（可改文案与日期）
outro/card-programs.html  三条线字卡
scripts/edl.py         cut.json → clips.json + srt
scripts/render_outro.sh  HTML 帧序列 → mp4
scripts/render_card.sh   通用字卡渲染
examples/demo-vertical/  已交付示例：40.96s 竖屏品牌片
```

## 规则（硬）

- 主绿 `#DFFF2F`，深色 `#212121`；品牌名全小写 **mushenzhen**。
- logo 只用官方 SVG，按 3 行网格等比缩放，不重打字、不拉伸。
- 字幕贴底但避开平台 UI：`y ≤ 0.86`。
- 发布署名：`视觉素材来源：mushenzhen`。

## 状态

- 示例片：`examples/demo-vertical/`（切点表 + SRT 已入库；成片在 Studio）
- 片尾 reveal：v2，3.0s / 72 帧
