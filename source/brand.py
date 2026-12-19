"""Brainy Bubbs brand kit: bubble mascot, wordmark, logo, banners."""
import math, functools, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render as R, config

NAME = "Brainy Bubbs"
TAGLINE = "Fun learning for little ones"


@functools.lru_cache(None)
def mascot(size=1024):
    """Bubbs: a smiling soap-bubble wearing a little graduation cap."""
    S = size * 2
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    cx, cy, r = S * .5, S * .56, S * .40
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    # body: aqua bubble, lighter toward the upper-left, darker rim
    lx = np.sqrt((xx - (cx - r * .35)) ** 2 + (yy - (cy - r * .4)) ** 2) / (r * 1.5)
    base = np.stack([60 + 150 * (1 - lx), 200 + 45 * (1 - lx), 255 - 10 * lx], -1)
    rim = np.clip((d - .78) / .22, 0, 1)[..., None]
    col = base * (1 - rim * .35) + np.array([40, 120, 230]) * rim * .35
    alpha = np.clip((1 - d) * r / 2, 0, 1) * 255
    body = np.dstack([np.clip(col, 0, 255), alpha]).astype(np.uint8)
    im.alpha_composite(Image.fromarray(body, "RGBA"))
    dr = ImageDraw.Draw(im)
    # shine
    sh = Image.new("RGBA", (S, S), (255, 255, 255, 0))
    ds = ImageDraw.Draw(sh)
    ds.ellipse([cx - r * .68, cy - r * .72, cx - r * .28, cy - r * .40], fill=(255, 255, 255, 210))
    ds.ellipse([cx - r * .22, cy - r * .80, cx - r * .10, cy - r * .70], fill=(255, 255, 255, 190))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(S * .008)))
    # cheeks
    for sx in (-1, 1):
        dr.ellipse([cx + sx * r * .52 - r * .15, cy + r * .12, cx + sx * r * .52 + r * .15, cy + r * .32], fill=(255, 130, 170, 210))
    # eyes
    for sx in (-1, 1):
        ex, ey, er = cx + sx * r * .30, cy - r * .02, r * .135
        dr.ellipse([ex - er, ey - er * 1.15, ex + er, ey + er * 1.15], fill=(43, 45, 66, 255))
        dr.ellipse([ex - er * .1, ey - er * .85, ex + er * .55, ey - er * .2], fill=(255, 255, 255, 255))
        dr.ellipse([ex - er * .55, ey + er * .2, ex - er * .2, ey + er * .55], fill=(255, 255, 255, 230))
    # smile
    w = int(r * .06)
    dr.arc([cx - r * .22, cy + r * .02, cx + r * .22, cy + r * .38], 20, 160, fill=(43, 45, 66, 255), width=w)
    # graduation cap
    ty = cy - r * .93
    navy, gold = (58, 46, 140, 255), (255, 200, 40, 255)
    dr.polygon([(cx - r * .42, ty + r * .10), (cx + r * .42, ty + r * .10), (cx + r * .36, ty + r * .34), (cx - r * .36, ty + r * .34)], fill=(44, 34, 110, 255))
    dr.polygon([(cx, ty - r * .22), (cx + r * .78, ty + r * .04), (cx, ty + r * .30), (cx - r * .78, ty + r * .04)], fill=navy)
    dr.line([(cx, ty + r * .04), (cx + r * .60, ty + r * .12), (cx + r * .60, ty + r * .46)], fill=gold, width=int(r * .045), joint="curve")
    dr.ellipse([cx + r * .53, ty + r * .42, cx + r * .67, ty + r * .56], fill=gold)
    dr.ellipse([cx - r * .06, ty - r * .02, cx + r * .06, ty + r * .10], fill=gold)
    return R.Spr(im.resize((size, size), Image.LANCZOS))


@functools.lru_cache(None)
def wordmark(size=200, stroke=(255, 255, 255)):
    """'Brainy Bubbs' with each letter a different colour."""
    sw = max(4, int(size * .075))
    parts = []
    for i, ch in enumerate(NAME):
        if ch == " ":
            parts.append(None)
        else:
            parts.append(R.text(ch, size, R.PAL[[0, 1, 2, 3, 4, 5, 6, 7, 9, 0, 1, 3][i % 12]], stroke, sw).img)
    gap, lap = int(size * .28), int(size * .11)
    wtot = sum((p.width - lap) if p else gap for p in parts) + lap
    h = max(p.height for p in parts if p)
    out = Image.new("RGBA", (wtot, h), (0, 0, 0, 0))
    x = 0
    for p in parts:
        if p is None:
            x += gap
            continue
        out.alpha_composite(p, (x, h - p.height if False else (h - p.height) // 2 + 0))
        x += p.width - lap
    return R.Spr(out)


@functools.lru_cache(None)
def lockup(h=150):
    """Small horizontal mascot + wordmark, for video corners."""
    m = mascot(512).get(int(h * 1.05))
    w = wordmark(int(h * .62)).img
    out = Image.new("RGBA", (m.width + w.width + int(h * .1), max(m.height, w.height)), (0, 0, 0, 0))
    out.alpha_composite(m, (0, (out.height - m.height) // 2))
    out.alpha_composite(w, (m.width + int(h * .05), (out.height - w.height) // 2 + int(h * .04)))
    return R.Spr(out)


def sky(w, h, top="#6ec6ff", bot="#d6f1ff"):
    a, b = np.array(R.rgb(top), float), np.array(R.rgb(bot), float)
    g = np.linspace(0, 1, h)[:, None, None]
    return Image.fromarray(np.broadcast_to((a * (1 - g) + b * g).astype(np.uint8), (h, w, 3)).copy(), "RGB").convert("RGBA")


def bubbles(im, n, seed, labels=("1", "2", "3", "A", "B", "C"), rmin=.03, rmax=.07, avoid=None):
    rnd = random.Random(seed)
    W, H = im.size
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    placed, spots = 0, []
    for _ in range(n * 60):
        if placed >= n:
            break
        r = rnd.uniform(rmin, rmax) * min(W, H)
        x, y = rnd.uniform(r, W - r), rnd.uniform(r, H - r)
        if (avoid and avoid(x, y, r)) or any((x - a) ** 2 + (y - b) ** 2 < (r + c + 14) ** 2 for a, b, c in spots):
            continue
        spots.append((x, y, r))
        col = R.rgb(R.PAL[placed % 10])
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (235,), outline=(255, 255, 255, 255), width=max(3, int(r * .09)))
        d.ellipse([x - r * .55, y - r * .6, x - r * .2, y - r * .3], fill=(255, 255, 255, 170))
        t = R.text(labels[placed % len(labels)], 200, "#ffffff").img
        s = r * 1.05 / t.height
        t = t.resize((max(1, int(t.width * s)), max(1, int(t.height * s))), Image.LANCZOS)
        ov.alpha_composite(t, (int(x - t.width / 2), int(y - t.height / 2)))
        placed += 1
    im.alpha_composite(ov)


if __name__ == "__main__":
    O = f"{config.OUT}/brand"
    # 1. profile picture (works inside a circle crop)
    im = sky(1024, 1024, "#58bdff", "#c9f0ff")
    bubbles(im, 10, 2, rmin=.045, rmax=.07, avoid=lambda x, y, r: (x - 512) ** 2 + (y - 540) ** 2 < (400 + r) ** 2 or (x - 512) ** 2 + (y - 512) ** 2 > (500 - r) ** 2)
    m = mascot(1024).get(860)
    im.alpha_composite(m, (82, 60))
    im.convert("RGB").save(f"{O}/logo-profile-picture.png")
    # 2. icon only (transparent) and full logo (transparent)
    mascot(1024).img.save(f"{O}/mascot-bubbs-transparent.png")
    wm = wordmark(220).img
    full = Image.new("RGBA", (max(wm.width, 900) + 80, 900 + wm.height), (0, 0, 0, 0))
    full.alpha_composite(mascot(1024).get(880), ((full.width - 880) // 2, 0))
    full.alpha_composite(wm, ((full.width - wm.width) // 2, 860))
    full.save(f"{O}/logo-full-transparent.png")
    # 3. YouTube banner 2560x1440, everything important inside the 1546x423 safe area
    b = sky(2560, 1440)
    dr = ImageDraw.Draw(b)
    dr.ellipse([-500, 1050, 1700, 2000], fill=R.rgb("#8fd96b"))
    dr.ellipse([1100, 1130, 3200, 2100], fill=R.rgb("#5fbf4a"))
    mm = mascot(1024).get(400)
    wm = wordmark(190).img
    tg = R.text(TAGLINE, 76, "#ffffff", R.rgb("#2f7fd6"), 8).img
    tw = mm.width + 30 + max(wm.width, tg.width)
    safe = ((2560 - tw) // 2 - 30, 480, (2560 + tw) // 2 + 30, 960)
    bubbles(b, 24, 4, avoid=lambda x, y, r: safe[0] - r - 20 < x < safe[2] + r + 20 and safe[1] - r - 20 < y < safe[3] + r + 20)
    mm = mascot(1024).get(400)
    wm = wordmark(190).img
    tg = R.text(TAGLINE, 76, "#ffffff", R.rgb("#2f7fd6"), 8).img
    tw = mm.width + 30 + max(wm.width, tg.width)
    x0 = (2560 - tw) // 2
    b.alpha_composite(mm, (x0, 720 - 215))
    b.alpha_composite(wm, (x0 + mm.width + 30, 720 - 175))
    b.alpha_composite(tg, (x0 + mm.width + 30 + (wm.width - tg.width) // 2, 720 + 60))
    b.convert("RGB").save(f"{O}/youtube-banner-2560x1440.png")
    # 4. YouTube video watermark 150x150
    mascot(1024).get(148).save(f"{O}/youtube-watermark-150.png")
    print("brand kit written")
