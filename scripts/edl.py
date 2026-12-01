#!/usr/bin/env python3
"""cut.json -> ChatCut / Palmier clip params + SRT (mono & bilingual).

Usage:
  python3 scripts/edl.py examples/demo-vertical/cut.json [outdir]

Emits:
  <slug>.clips.json       ChatCut entries (assetId/sourceIn/durationFrames) + Palmier entries
  <slug>.srt              English captions
  <slug>.bilingual.srt    English line + Chinese line per cue
"""
import json, os, re, sys

EPS_FRAMES = 0.4   # source rounding compensation (Palmier)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def ts(frames, fps):
    ms = round(frames / fps * 1000)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main(path, outdir=None):
    spec = json.load(open(path, encoding="utf-8"))
    fps = spec.get("fps", 24)
    outdir = outdir or os.path.dirname(os.path.abspath(path))
    base = slug(spec.get("title", "cut"))

    cw, pw, cues_en, cues_bi = [], [], [], []
    cursor = 0
    clips = list(spec["clips"])
    if spec.get("hook"):
        h = dict(spec["hook"]); h.setdefault("lines", []); h.setdefault("lines_zh", [])
        clips = [h] + clips
    for c in clips:
        tin, tout = float(c["in"]), float(c["out"])
        frames = max(1, round((tout - tin) * fps))
        cw.append({"assetId": c["assetId"], "startFrame": cursor,
                   "durationFrames": frames, "sourceIn": int(round(tin * 1e6))})
        pw.append({"mediaRef": c.get("mediaRef", c.get("assetId")), "startFrame": cursor,
                   "source": [round(tin, 4),
                              round(tin + (round((tout - tin) * fps) + EPS_FRAMES) / fps, 4)]})

        en, zh = c.get("lines") or [], c.get("lines_zh") or []
        if en:
            w = [max(len(l), 8) for l in en]
            tot = sum(w)
            f = cursor
            for i, (line, ww) in enumerate(zip(en, w)):
                dur = frames * ww / tot
                s = f + (2 if i else 0)
                e = cursor + frames if i == len(en) - 1 else f + dur
                cues_en.append((s, e, line))
                cues_bi.append((s, e, line, zh[i] if i < len(zh) else ""))
                f += dur
        cursor += frames

    json.dump({"fps": fps, "totalFrames": cursor,
               "chatcut": cw, "palmier": pw},
              open(os.path.join(outdir, base + ".clips.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)

    with open(os.path.join(outdir, base + ".srt"), "w", encoding="utf-8") as fh:
        for i, (s, e, t) in enumerate(cues_en, 1):
            fh.write(f"{i}\n{ts(s, fps)} --> {ts(e, fps)}\n{t}\n\n")

    with open(os.path.join(outdir, base + ".bilingual.srt"), "w", encoding="utf-8") as fh:
        for i, (s, e, en, zh) in enumerate(cues_bi, 1):
            fh.write(f"{i}\n{ts(s, fps)} --> {ts(e, fps)}\n{en}\n{zh}\n\n")

    print(f"{base}: {cursor}f ({cursor/fps:.2f}s)  "
          f"chatcut={len(cw)} palmier={len(pw)} cues={len(cues_en)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
