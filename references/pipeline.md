# 流程细节与坑

## 为什么这么切

参考片（the mu 横屏品牌片，232s）的结构：
**钩子 → 硬实力数字 → 一个具体故事 → 历史解释 → 态度 → 我们租下这里 → CTA**。
竖屏 45s 压成四拍：

1. **乱 → 重建**：现场狼藉 / 从零开始 / 空间是空的 / 房间有了 / Shenzhen speed
2. **实力**：欢迎来工厂 / 卖到全世界
3. **场地**：三条线都在这个 hall
4. **品牌**：三线字卡 → 3s logo reveal

## 转写的分工

| 用途 | 工具 | 注意 |
|---|---|---|
| 词级时码 | `inspect_media {wordTimestamps:true}` | 剪点、字幕都按它 |
| 文字准确度 | `bl omni --audio out.m4a --text-only` | 先抽 64k m4a，原 MOV 会超时 |
| 兜底 | Groq whisper | 模型名先 `GET /v1/models` |

## 字幕时间

`edl.py` 按每行字符数在镜头内分配，末尾 cue 撑到镜头尾。
ASR 时间戳普遍偏早 ~0.08s，所以每镜第一条 cue 延后 2 帧。

## Palmier 的坑

- `add_clips` 的 `source:[in,out]` 会被取整 → 用 `edl.py` 的 epsilon。
- 同一批 entries 里不要有的写 `trackIndex`、有的不写。
- 链接音频可能被分到 A1/A2 两条轨，不影响播放，别手动合并。
- `update_text` 的 `transform.y` 与画幅比例相关，视觉验收以 `capture_frame` 为准。
- `capture_frame` 出来的图带坐标网格（只是 overlay），不是画面内容。

## 片尾怎么渲染的

`outro/outro.html` 用 `?f=<frame>` 做**无状态**渲染：给定帧号直接算出所有属性。
Chrome headless 逐帧截图 → ffmpeg 合成。好处是任意帧可重渲、可 diff。
72 帧 = 3.0s。改文案只动 HTML 里的 `<div class="url">` / `.dates`。

## 素材来源与授权

- 原片在 `/Volumes/Feng`，工程在 Palmier，成片在 Studio `06_export/`。
- BGM 用 CC BY 的曲目，发布时在文案里署名。
