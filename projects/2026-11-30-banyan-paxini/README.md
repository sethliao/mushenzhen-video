# Under the Banyan Tree · Hardware Street Market — PaXini feature

- 素材：`/Volumes/Feng/_Inbox/muShenzhen/1130/1130_Shiji_Seth/A004_11301402_C134.mov`
  （1920×1080 · rotation -90 → 实际 1080×1920 · 24fps · 3:18）
- 转码件：`/tmp/c134/C134_v.mp4`（1080×1920 H.264，ChatCut asset `a462ef2342`）
- 工程：ChatCut `muShenzhen 预热 · 正经 + 整活` → Timeline `V1 榕树下市集 · 帕西尼`
- 成片：`/Users/seth/000-Studio/10-ContentCreation/2026-11-30-榕树下市集-Paxini/06_export/mushenzhen_banyan_market_paxini_v1_1080x1920.mp4`
- 规格：1566 帧 / 65.25s / 1080×1920 / 24fps

## 结构

| 帧 | 源秒 | 说什么 | 大字 |
|---|---|---|---|
| 0–96 | 5.12–9.10 | Hi everyone / we are PaXini AI | PAXINI |
| 96–256 | 9.54–16.20 | tactile sensors, full-stack | TACTILE / SENSORS |
| 256–385 | 17.24–22.60 | humanoid companies are clients | EVERY / HUMANOID |
| 385–529 | 41.61–47.60 | our dexterous hands | DEXTEROUS / HANDS |
| 529–651 | 48.21–53.30 | our humanoid robot, wheeled | DOUBLE-ARM |
| 651–710 | 53.66–56.10 | why wheeled not bipedal | WHY NOT / BIPEDAL |
| 710–863 | 56.22–62.60 | stable in industry and real life | BUILT FOR / REAL LIFE |
| 863–1001 | 92.84–98.60 | put your hand on it | FEEL THE / FORCE |
| 1001–1131 | 102.60–108.00 | 16 types of force info | 0.005 N |
| 1131–1202 | 111.76–114.72 | this is our data glove | 16 CHANNELS |
| 1202–1359 | 167.98–174.54 | four factories in China | DATA GLOVE |
| 1359–1494 | 176.98–182.60 | sell standardized data worldwide | 4 FACTORIES |
| 1494–1566 | — | endcard | HARDWARE STREET MARKET |

## 字幕

`*.bilingual.srt`：24 条 cue，英文 + 中文（手写）。

## 没做进去的

alltuu 两个相册（`2aab35cc…` / `57eca55a…`）是登录型 Live Photo 相册：
匿名访问只能拿到 7 张带水印缩略图，媒体接口要鉴权。
要插相册图片，需要先导出原图（或给我一次登录态）。

## v4 · 49s（含相册 b-roll）— **已弃用**

> 2026-12-01 Seth：相册挑错（album1 是 MACHINES WEEK 工作坊，album2 是 T恤周边），
> 这次先不加照片。素材留着，等 Seth 指定用哪几张再插。

### 原记录

- 时间线：ChatCut `V3 榕树下市集 · 帕西尼 45s`
- 切点表：`cut-45s.json`（11 段口播，43.8s）+ 摊主卡 2.2s + 片尾 3s = 49.0s
- b-roll 6 条，来自 `album1`（MACHINES WEEK 工作坊）：
  `DSC03965`（入口拱门）`DSC04192`（工坊全景）`DSC04358`（剪纸板手部特写）
  `DSC04359`（涂胶手部特写）`DSC04366`（切割垫上操作）`DSC04514`（Garage 合影）
- 每条 b-roll 2s，切成 1080×1920 静态帧序列，叠在口播上（V2），大字在其上（V3）
- 相册原图在 `/Volumes/Feng/_Inbox/muShenzhen/1130/album1|album2`

## 封面

- 模板：`outro/cover.html`（改底图 `outro/cover-bg.jpg` + 文案即可）
- 输出：`06_export/cover_paxini_1080x1920.png`（9:16）+ `cover_paxini_1080x1350.jpg`（4:5，IG 主页）
- 版式：顶部 `0.005 N` 大数字（绿 + 黑描边）→ 一行英文 + 一行中文 → 中段留人脸和海报 → 底部 PAXINI 帕西尼 + 栏目标签

## 无封面版

- 每个摊：`vendors/vendor_<slug>_nocover_1080x1920.mp4`（`--nocover` 生成）
- PaXini：`06_export/mushenzhen_banyan_market_paxini_v5_nocover_46s_1080x1920.mp4`（v5 切掉前 53 帧）
