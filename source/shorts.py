"""Vertical 1080x1920 clips for Shorts / Reels / TikTok, re-laid-out from the landscape scenes."""
import os, subprocess, functools, sys
from PIL import Image
import config, render as R, count1000 as K, audio
from config import FPS, BAR, BUILD, OUT

VW, VH = 1080, 1920


@functools.lru_cache(None)
def vbg(theme):
    im = R.background(theme, None).resize((3413, 1920), Image.LANCZOS)
    return im.crop((1166, 0, 1166 + VW, VH))


@functools.lru_cache(None)
def rmask(w, h, r):
    from PIL import ImageDraw
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], r * 2, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def vertical(frame, theme, title):
    c = vbg(theme).copy()
    card = frame.crop((60, 90, 640, 990)).resize((380, 590), Image.LANCZOS)
    board = frame.crop((700, 90, 1860, 990)).resize((1040, 807), Image.LANCZOS)
    c.paste(card, ((VW - 380) // 2, 335), rmask(380, 590, 39))
    c.paste(board, (20, 945), rmask(1040, 807, 54))
    R.put(c, title, VW / 2, 235)
    import brand
    R.put(c, brand.lockup(100), VW / 2, 95)
    return c


def short(name, title, parts, out=None):
    """parts: list of (scene, max_seconds or None)"""
    tspr = R.text(title, 120, "#ffffff", R.rgb(R.PAL[8]), 12, max_w=1000)
    ev, t = [], 0.0
    plan = []
    for sc, lim in parts:
        d = min(sc.dur, lim) if lim else sc.dur
        ev += [(t + a, k, x) for a, k, x in sc.ev if a < d - .3]
        plan.append((sc, d))
        t += d
    wav = f"{BUILD}/short_{name}.wav"
    audio.mix(ev, t, wav)
    out = out or f"{OUT}/shorts/{name}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-movflags", "+faststart",
                          "-shortest", out], stdin=subprocess.PIPE)
    still = None
    for sc, d in plan:
        for i in range(int(round(d * FPS))):
            fr = vertical(sc.draw(i / FPS), sc.theme, tspr)
            p.stdin.write(fr.tobytes())
            if still is None and i == int(d * FPS) - 40:
                still = fr
    p.stdin.close(); p.wait()
    still.resize((540, 960)).save(f"{BUILD}/stills/short_{name}.png")
    print(name, f"{t:.1f}s", flush=True)


if __name__ == "__main__":
    K.HOP = 16
    os.makedirs(f"{OUT}/shorts", exist_ok=True); os.makedirs(f"{BUILD}/stills", exist_ok=True)
    P = config.programme()
    garden = [R.make(s) for s in config.count_round("garden", 1, "meadow")]
    if "--skip1" not in sys.argv:
        short("1-count-1-to-5", "Count 1 to 5!", [(s, None) for s in garden[:5]])
    short("2-how-many", "How many?", [(R.make(s), None) for s in [q for q in P if q["type"] == "count" and q["quiz"] and q["theme"] == "sunset" and q["n"] in (2, 4, 5)][:3]])
    short("3-count-by-tens", "Count by tens!", [(R.make(dict(type="tens", theme="ocean")), None)])
    short("4-count-to-10-rhythm", "Count to 10!", [(K.make(dict(type="hundred", h=0, theme="candy")), BAR + 10 * BAR + .9)])
