"""Cute Instagram Reel covers (1080x1920) -> out/final/covers/"""
import random
from PIL import Image, ImageDraw, ImageFilter
import topics as T, brand, render as R, lessons

W, H = 1080, 1920
SKIES = {"abc": ("#7cc8ff", "#e3f6ff"), "colours": ("#ffb3d1", "#fff1c9"), "shapes": ("#b9a4ff", "#d9f7ff")}


def paste(im, spr, cx, cy, w, angle=0):
    s = spr.get(w, angle) if hasattr(spr, "get") else spr
    im.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def cover(name, series, ep, hero, extras, label):
    kind = name.split("-")[0]
    random.seed(name)
    im = Image.new("RGBA", (W, H))
    top, bot = [R.rgb(c) for c in SKIES[kind]]
    px = im.load()
    d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * k) for i in range(3)) + (255,))
    # soft bubbles
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for _ in range(26):
        r = random.randint(30, 110); x = random.randint(0, W); y = random.randint(0, H)
        od.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, random.randint(40, 90)))
    im.alpha_composite(ov)
    # grass hill
    d.ellipse([-300, H - 330, W + 300, H + 500], fill=(126, 211, 106, 255))
    # card with shadow
    cx, cy, cw, ch = W // 2, 930, 860, 860
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([cx - cw // 2, cy - ch // 2 + 18, cx + cw // 2, cy + ch // 2 + 18], 90, fill=(40, 60, 120, 90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([cx - cw // 2, cy - ch // 2, cx + cw // 2, cy + ch // 2], 90, fill=(255, 255, 255, 255))
    paste(im, hero, cx, cy - 120, 560 if kind != "abc" else 620)
    n = len(extras)
    for i, e in enumerate(extras):
        paste(im, R.emoji(e), cx + (i - (n - 1) / 2) * 250, cy + 270, 200, angle=(i - 1) * 6)
    # header
    paste(im, brand.lockup(120), cx, 150, 640)
    paste(im, R.text(series, 110, "#ffffff", R.rgb("#ff7a1a"), 12, max_w=980), cx, 330, None) if False else None
    t = R.text(series, 110, "#ffffff", R.rgb("#ff7a1a"), 12, max_w=980)
    im.alpha_composite(t.img, (int(cx - t.img.width / 2), 270))
    # episode pill + label
    e = R.text(f"Episode {ep}", 84, "#ffffff", max_w=600)
    pw, ph = e.img.width + 110, 140
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([cx - pw // 2, 1420, cx + pw // 2, 1420 + ph], 70, fill=R.rgb("#ff4d8d") + (255,), outline=(255, 255, 255, 255), width=8)
    im.alpha_composite(e.img, (int(cx - e.img.width / 2), int(1420 + (ph - e.img.height) / 2 - 6)))
    l = R.text(label, 120, "#3d4bd8", R.rgb("#ffffff"), 12, max_w=760)
    im.alpha_composite(l.img, (int(cx - l.img.width / 2), 1585))
    paste(im, brand.mascot(512), 150, 1760, 230, angle=10)
    im.convert("RGB").save(f"out/final/covers/{name}.png", optimize=True)


if __name__ == "__main__":
    for i, L in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ", 1):
        cover(f"abc-{L.lower()}", "ABC with Bubbs", i, lessons.hero(T.lhero(L)), [c for c, _ in T.ABC[L][:3]], f"The letter {L}!")
    cols = ["red", "orange", "yellow", "green", "blue", "purple", "pink", "brown", "black", "white"]
    for i, c in enumerate(cols, 1):
        v = T.COL[c]; hx = v[0] if isinstance(v, (tuple, list)) else v
        objs = v[1] if isinstance(v, (tuple, list)) else []
        ex = [o[0] for o in objs[:3]]
        cover(f"colours-{c}", "Colours with Bubbs", i, lessons.buddy("circle", hx), ex, f"{c.capitalize()}!")
    shp = dict(T.SHP)
    for i, s in enumerate(["circle", "square", "triangle", "rectangle", "star", "heart", "oval", "diamond", "pentagon", "hexagon"], 1):
        ex = [o[0] for o in shp[s][1][:3]]
        col = T.SCOL[s] if isinstance(T.SCOL, dict) else T.SCOL[(i - 1) % len(T.SCOL)]
        cover(f"shapes-{s}", "Shapes with Bubbs", i, lessons.buddy(s, col), ex, f"{s.capitalize()}!")
    print("ok")
