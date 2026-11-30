# 品牌速查

真源：https://github.com/superconcinnity/muShenzhen-Brand-Portal
本地副本：`brand/{brand,colors,rules}.json` + `brand/logos/*.svg`

## 颜色

| 角色 | Hex | 用法 |
|---|---|---|
| brand-green | `#DFFF2F` | 主色。关键词、CTA、片尾条 |
| ink | `#212121` | 深底 |
| white | `#FFFFFF` | 正文/字幕 |
| logo-black | `#000000` | 亮底上的 logo |
| shared-offwhite | `#FAFAED` | 浅色正文 |
| main-purple | `#5456BE` | 辅助块 |
| main-gray | `#ACC0BF` | 次级信息 |

## 字体

- 英文/数字：**Chakra Petch**（标题 600，正文 400/500）
- 中文：**Noto Sans SC** 700 / **IBM Plex Sans SC** 500
- 字距：大写标题 `.18–.24em`

## logo

- 官方矢量：`assets/logos/full/mushenzhen-full-{black,white,green}.svg`（400×150）
- 结构：3 行 × 8 列网格，格 50 单位 → 缩放只乘一个系数
- 清空区：全 logo 上下左右留 `0.25 × 高度`
- 动效：按列扫入（本仓库 `outro/outro.html`），不要拆字重排

## 文案

- 名称 `mushenzhen`（全小写）；slogan `a city for makers`
- 三条线：`Garage` / `Human Flourishing` / `Frontier Fusion`
- 署名：`视觉素材来源：mushenzhen`
