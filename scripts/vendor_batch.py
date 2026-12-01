#!/usr/bin/env python3
"""One vendor, one vertical cut.

  python3 scripts/vendor_batch.py vendors.json [slug ...]

Each vendor: card 2s -> spoken cuts -> generic end card 2s,
burned subtitles (ass), BGM bed, 1080x1920 / 24fps / H.264.

vendor = {
  "slug": "mutebox", "name": "MUTEBOX", "cn": "静音舱",
  "desc": "A personal voice booth you can hold or wear",
  "asset": "/Volumes/Feng/.../A004_11301247_C096.mov",
  "bg_time": 46,
  "cuts": [{"in": 8.06, "out": 16.49, "subs": [[8.06, 16.49, "text"]]}]
}
"""
import json, os, subprocess, sys, shutil, tempfile, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BGM = "/Users/seth/000-Studio/20-Assets/Sound/BGM-FMA-CC/05_Electronic-Ambient/Night Owl - Broke For Free [BY].mp3"
W, H, FPS = 1080, 1920, 24
CARD = 2.0
END = 2.0
NOCARD = "--nocover" in sys.argv


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, **kw)
    if r.returncode != 0:
        raise SystemExit("FAILED: " + " ".join(cmd[:6]) + "\n" + r.stderr.decode()[-3000:])
    return r


def ts(t):
    cs = int(round(t * 100)); h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000); s, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def _font(size, cjk=False):
    from PIL import ImageFont
    if cjk:
        return ImageFont.truetype("/System/Library/Fonts/Hiragino Sans GB.ttc", size, index=0)
    return ImageFont.truetype(os.path.join(ROOT, "brand/fonts/ChakraPetch-Bold.ttf"), size)


def sub_png(text, out, cjk=False, size=52, second=None, second_cjk=None):
    """One subtitle block: line 1 (original) + optional line 2 (translation)."""
    from PIL import Image, ImageDraw
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = _font(size, cjk)
    f2 = _font(int(size * 0.9), bool(second_cjk))

    def wrap(t, font, maxw=900):
        if not t:
            return []
        words, lines, cur = t.split(" "), [], ""
        for w in words:
            nxt = (cur + " " + w).strip()
            if d.textlength(nxt, font=font) > maxw and cur:
                lines.append(cur); cur = w
            else:
                cur = nxt
        lines.append(cur)
        return lines

    l1 = wrap(text, f)
    l2 = wrap(second, f2) if second else []
    lh1, lh2 = int(size * 1.3), int(size * 1.25)
    total = len(l1) * lh1 + len(l2) * lh2 + (10 if l2 else 0)
    y = 1500 - total // 2
    gap = 10 if l2 else 0
    for ln in l1:
        tw = d.textlength(ln, font=f)
        d.text(((W - tw) / 2, y), ln, font=f, fill=(255, 255, 255, 255),
               stroke_width=7, stroke_fill=(0, 0, 0, 235))
        y += lh1
    y += gap
    for ln in l2:
        tw = d.textlength(ln, font=f2)
        d.text(((W - tw) / 2, y), ln, font=f2, fill=(233, 233, 224, 255),
               stroke_width=6, stroke_fill=(0, 0, 0, 235))
        y += lh2
    img.save(out)


def big_png(word, out, cjk=False, size=104):
    from PIL import Image, ImageDraw
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = _font(size, cjk)
    while d.textlength(word, font=f) > 900 and size > 48:
        size -= 6; f = _font(size, cjk)
    d.text((76, 300), word, font=f, fill=(223, 255, 47, 255),
           stroke_width=8, stroke_fill=(0, 0, 0, 245))
    img.save(out)


def subs_movie(vendor, work, total):
    from PIL import Image
    blank = os.path.join(work, "blank.png")
    Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(blank)
    cjk = vendor.get("font") == "PingFang SC"
    segs, t = [], 0.0
    cues = []
    off = CARD
    for c in vendor["cuts"]:
        for cue in c.get("subs", []):
            sb, eb, txt = cue[0], cue[1], cue[2]
            tr = cue[3] if len(cue) > 3 else None
            cues.append((off + sb - c["in"], off + eb - c["in"], txt, tr))
        off += c["out"] - c["in"]
    cues.sort()
    for i, (a, b, txt, tr) in enumerate(cues):
        if a > t + 0.02:
            segs.append((blank, a - t, f"gap{i}"))
        png = os.path.join(work, f"sub{i}.png")
        sub_png(txt, png, cjk, second=tr, second_cjk=not cjk)
        segs.append((png, max(0.5, b - a), f"cue{i}"))
        t = max(t, b)
    if total > t + 0.02:
        segs.append((blank, total - t, "tail"))
    files = []
    for i, (png, dur, _) in enumerate(segs):
        o = os.path.join(work, f"sq{i}.mov")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-t", f"{dur:.3f}",
             "-r", str(FPS), "-c:v", "qtrle", "-pix_fmt", "argb", o])
        files.append(o)
    lst = os.path.join(work, "subs_list.txt")
    open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    out = os.path.join(work, "subs.mov")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    return out


def big_movie(vendor, work, total):
    from PIL import Image
    blank = os.path.join(work, "blank2.png")
    Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(blank)
    cjk = vendor.get("font") == "PingFang SC"
    segs, t, i = [], 0.0, 0
    off = CARD
    for c in vendor["cuts"]:
        dur = c["out"] - c["in"]
        w = c.get("big")
        if w:
            if off > t + 0.02:
                segs.append((blank, off - t))
            png = os.path.join(work, f"big{i}.png")
            big_png(w, png, cjk)
            segs.append((png, dur)); i += 1
        t = off + dur
        off += dur
    if total > t + 0.02:
        segs.append((blank, total - t))
    files = []
    for j, (png, dur) in enumerate(segs):
        o = os.path.join(work, f"bq{j}.mov")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-t", f"{dur:.3f}",
             "-r", str(FPS), "-c:v", "qtrle", "-pix_fmt", "argb", o])
        files.append(o)
    lst = os.path.join(work, "big_list.txt")
    open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    out = os.path.join(work, "big.mov")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    return out


def card_png(vendor, work):
    bg = os.path.join(work, "bg.jpg")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(vendor["bg_time"]), "-i", vendor["asset"],
         "-frames:v", "1", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", bg])
    q = urllib.parse.urlencode({
        "bg": "file://" + bg, "name": vendor["name"], "cn": vendor.get("cn", ""),
        "desc": vendor.get("desc", "")})
    out = os.path.join(work, "card.png")
    run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
         "--force-device-scale-factor=1", f"--window-size={W},{H}",
         "--virtual-time-budget=1200", f"--screenshot={out}",
         f"file://{ROOT}/outro/vendor-card.html?{q}"])
    return out


def still_clip(png, out, dur):
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-f", "lavfi",
         "-i", "anullsrc=r=48000:cl=stereo", "-t", str(dur), "-r", str(FPS),
         "-vf", f"scale={W}:{H},format=yuv420p", "-c:v", "libx264", "-crf", "16",
         "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k", "-shortest", out])


def cut_clip(src, a, b, out):
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", src,
         "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS},format=yuv420p",
         "-c:v", "libx264", "-crf", "16", "-preset", "veryfast",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", out])


def build(vendor, outdir):
    work = tempfile.mkdtemp(prefix=f"vb-{vendor['slug']}-")
    parts = []
    try:
        end_png = os.path.join(work, "end.png")
        run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
             "--force-device-scale-factor=1", f"--window-size={W},{H}",
             "--virtual-time-budget=1200", f"--screenshot={end_png}",
             f"file://{ROOT}/outro/vendor-end.html"])
        global CARD
        if NOCARD:
            CARD = 0.0
        else:
            c = os.path.join(work, "p_card.mp4"); still_clip(card_png(vendor, work), c, CARD); parts.append(c)
        for i, cut in enumerate(vendor["cuts"]):
            p = os.path.join(work, f"p_{i}.mp4"); cut_clip(vendor["asset"], cut["in"], cut["out"], p); parts.append(p)
        e = os.path.join(work, "p_end.mp4"); still_clip(end_png, e, END); parts.append(e)

        lst = os.path.join(work, "list.txt")
        open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
        base = os.path.join(work, "base.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", base])

        total = CARD + sum(c["out"] - c["in"] for c in vendor["cuts"]) + END
        subs = subs_movie(vendor, work, total)
        big = big_movie(vendor, work, total)
        os.makedirs(outdir, exist_ok=True)
        suffix = "_nocover" if NOCARD else ""
        out = os.path.join(outdir, f"vendor_{vendor['slug']}{suffix}_1080x1920.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", subs, "-i", big, "-stream_loop", "-1", "-i", BGM,
             "-filter_complex",
             f"[0:v][1:v]overlay=0:0:format=auto[v1];[v1][2:v]overlay=0:0:format=auto[vbase];[vbase]format=yuv420p[v];"
             f"[3:a]volume=-22dB,atrim=0:{total:.2f},afade=t=in:st=0:d=1.0,"
             f"afade=t=out:st={max(0,total-1.2):.2f}:d=1.2[bg];[0:a][bg]amix=inputs=2:duration=first:dropout_transition=0[a]",
             "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
             "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
        return out
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    only = {a for a in sys.argv[2:] if not a.startswith("--")}
    outdir = spec.get("outdir") or os.path.join(ROOT, "out")
    for v in spec["vendors"]:
        if only and v["slug"] not in only:
            continue
        print("·", v["slug"], flush=True)
        print("  →", build(v, outdir), flush=True)
