#!/usr/bin/env python3
"""cut.json -> Palmier add_clips entries + SRT captions.

Usage:
  python3 scripts/edl.py examples/demo-vertical/cut.json [outdir]

Emits <slug>.clips.json (startFrame/source pairs, epsilon-compensated)
and <slug>.srt (cues distributed across each clip, anchored to clip bounds).
"""
import json, math, os, re, sys

EPS_FRAMES = 0.4   # Palmier rounds source in/out; +0.4f avoids a 1-frame black flash


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def main(path, outdir=None):
    spec = json.load(open(path, encoding="utf-8"))
    fps = spec.get("fps", 24)
    clips = spec["clips"]
    outdir = outdir or os.path.dirname(os.path.abspath(path))
    base = slug(spec.get("title", "cut"))

    entries, cues = [], []
    cursor = 0  # timeline frames
    for c in clips:
        tin, tout = float(c["in"]), float(c["out"])
        frames = max(1, round((tout - tin) * fps))
        src_out = tin + (round((tout - tin) * fps) + EPS_FRAMES) / fps
        entries.append({"mediaRef": c["mediaRef"], "startFrame": cursor,
                        "source": [round(tin, 4), round(src_out, 4)]})

        lines = c.get("lines") or []
        if lines:
            weights = [max(len(l), 8) for l in lines]
            total = sum(weights)
            f = cursor
            for i, (line, w) in enumerate(zip(lines, weights)):
                dur = frames * w / total
                start = f + (2 if i else 0)          # 2-frame lead-in
                if i == len(lines) - 1:
                    end = cursor + frames            # last cue holds to clip end
                else:
                    end = f + dur
                cues.append((start, end, line))
                f += dur
        cursor += frames

    out_clips = os.path.join(outdir, base + ".clips.json")
    json.dump({"fps": fps, "totalFrames": cursor, "entries": entries},
              open(out_clips, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    out_srt = os.path.join(outdir, base + ".srt")
    with open(out_srt, "w", encoding="utf-8") as fh:
        for i, (s, e, text) in enumerate(cues, 1):
            fh.write(f"{i}\n{ts(s, fps)} --> {ts(e, fps)}\n{text}\n\n")

    print(f"{out_clips}\n{out_srt}\ntotalFrames={cursor} ({cursor/fps:.2f}s)")


def ts(frames, fps):
    ms = round(frames / fps * 1000)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
