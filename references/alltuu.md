# alltuu 相册 → 原图

活动现场的相册通常挂在 `m.alltuu.com/album/<id>`。**匿名就能拿**，不需要登录。

## 一键

```bash
node scripts/alltuu_album.mjs "https://m.alltuu.com/album/<id>/?from=qrCode" \
  "/Volumes/Feng/_Inbox/<project>/album1"
```

- 输出：原图（示例 3997×2662，无码，Sony ILCE-7CM2）+ 原始文件名 `DSCxxxxx.JPG`
- 已存在的文件会跳过，可以反复跑

## 原理（页面改版时按这个修）

1. 无头 Chrome 打开相册页（移动端 UA）
2. 点 `All`，滚到底，触发分页
3. 拦 `/rest/v4c/fplN/` 的响应 JSON
4. 每条 media 里：
   - `ol` = 原图直链（`uio.alltuu.com/...`，带 `response-content-disposition=attachment`）
   - `ssl` = 大图预览（带水印）
   - `sl` = 缩略图
   - `n` = 原始文件名，`w`/`h` 尺寸，`t` = 类型（0 图片；视频另有字段）
5. 用 `fetch(ol, {Referer: m.alltuu.com})` 直接下载

## 坑

| 现象 | 原因 | 做法 |
|---|---|---|
| 只拿到 7 张 | 没点 `All` / 没滚动 | 脚本已内置点击 + 滚动 |
| `fetch` 403 | 缺 Referer | 带 `Referer: https://m.alltuu.com/` |
| 抓不到 fplN | 相册加了密码或改版 | 打开页面看 DOM，找新的列表接口 |
| 一次只有 ~100 条 | 分页 | 多次滚动；或按日期 tab 分开抓 |

## 规矩

原图落 **风盘**，不落 Mac；进了 `000-Studio` 就是违规（见 `System/File-System-SSOT.md` §4.5）。
