# 每个摊一条（批量出片）

现场一天会拍到十几个摊。不要一条条手动建时间线——写一份 `vendors.json`，跑脚本。

```bash
python3 scripts/vendor_batch.py projects/<project>/vendors.json            # 全部
python3 scripts/vendor_batch.py projects/<project>/vendors.json mutebox    # 单条
python3 scripts/vendor_batch.py projects/<project>/vendors.json --nocover  # 不要摊主卡
```

> 脚本用 Pillow 画字幕，必须用带 Pillow 的解释器：
> `/Users/seth/.workbuddy/binaries/python/envs/default/bin/python`

## 每条片的结构

`摊主卡 2s` → `2–3 段口播` → `通用片尾 2s`，全片 1080×1920 / 24fps。

## vendor 字段

| 字段 | 说明 |
|---|---|
| `slug` | 输出文件名 |
| `name` / `cn` | 卡片上的主名 + 中文名 |
| `desc` | 卡片上的一句话（可 `<br>`） |
| `asset` | 原片绝对路径（风盘） |
| `bg_time` | 卡片底图取哪一秒 |
| `font` | 中文片设 `PingFang SC` 会切到 Hiragino |
| `cuts[]` | `{in, out, subs:[[start,end,text]]}`，秒为单位，`subs` 用源时间 |

## 字幕怎么来的

1. `ffmpeg -i x.mov -ar 16000 -ac 1 x.wav`（先抽 16k 单声道）
2. `whisper-cli -m ggml-large-v3-turbo -f x.wav -l zh|en -oj -ml 1` → 词级时间
3. 按标点/停顿合成句子，挑 2–3 句当 `cuts`

⚠️ 这台机器上的 `ffmpeg` 没编 `drawtext/ass`，所以字幕是 **Pillow 画 PNG → qtrle 透明轨 → overlay**，不要再写 `ass=` 滤镜。

## 无卡版本

`--nocover` 跳过摊主卡，直接从口播开始（平台自己抽封面、或你另外配封面时用）。
输出多一个 `_nocover` 后缀。PaXini 那条用 ffmpeg 直接切掉前 53 帧得到 `..._v5_nocover_46s`。

## 已出

`vendor_mutebox` · `vendor_longevity` · `vendor_shenopoly` · `vendor_kinetic-harmony`
（PaXini 单独做了 49s 版，见 README）
