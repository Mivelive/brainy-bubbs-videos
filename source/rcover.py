"""Covers for Sunny Bay Rescue Crew: wide (YouTube) and tall (Instagram / TikTok)."""
import sys, math
from PIL import Image, ImageDraw, ImageFilter
import render as R, rscene as SC, rchars, show


def glow_text(img, spr, cx, cy, w=None):
    R.put(img, spr, cx, cy, w)


def wide(out, line1, line2, badge, scene="hq", extra=None):
    f = SC.bg(scene).copy().convert("RGBA")
    d = ImageDraw.Draw(f)
    sh = Image.new("RGBA", f.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([0, 0, 1920, 1080], fill=(20, 20, 60, 40))
    f.alpha_composite(sh)
    pos = [("ollie", 300, 1080, 1.35, 1), ("fizz", 760, 1100, 1.25, 1), ("juno", 1180, 1080, 1.25, 1), ("bramble", 1620, 1090, 1.4, 1)]
    for who, x, feet, sc, arms in pos:
        sp = rchars.sprite(who, 2, 0, arms)
        R.put(f, sp, x, feet - 220 * sc, 400 * sc, {"ollie": -4, "fizz": 6, "juno": -3, "bramble": 4}[who])
    if extra:
        extra(f)
    ts = show.rainbow_text(line1, 150)
    R.put(f, show.pill(1700, 260), 960, 200, 1724)
    R.put(f, ts, 960, 160, min(1600, ts.img.width))
    sub = R.text(line2, 92, "#ffffff", "#e84a5f", 12, max_w=1500)
    R.put(f, sub, 960, 285)
    if badge:
        b = R.text(badge, 64, "#3a2e5a", "#ffd23f", 10)
        R.put(f, show.pill(b.img.width + 60, 100, "#ffd23f"), 1700, 470, b.img.width + 84, -8)
        R.put(f, b, 1700, 466, None, -8)
    f.convert("RGB").save(out, quality=92)


def tall(out, line1, line2, badge, scene="hq"):
    f = Image.new("RGBA", (1080, 1920))
    bgi = SC.bg(scene).copy().convert("RGBA")
    k = 1920 / 1080
    bgi = bgi.resize((int(1920 * k), 1920), Image.LANCZOS)
    f.paste(bgi, (-(bgi.width - 1080) // 2 - 200, 0))
    pos = [("ollie", 250, 1380, 1.1), ("bramble", 830, 1400, 1.15), ("fizz", 380, 1700, 1.15), ("juno", 720, 1700, 1.15)]
    for who, x, feet, sc in pos:
        R.put(f, rchars.sprite(who, 2, 0, 1), x, feet - 220 * sc, 400 * sc)
    ts = show.rainbow_text(line1, 120)
    R.put(f, show.pill(1000, 380), 540, 470, 1024)
    R.put(f, ts, 540, 400, min(920, ts.img.width))
    R.put(f, R.text("RESCUE CREW", 110, "#ffffff", "#e84a5f", 12), 540, 540)
    sub = R.text(line2, 84, "#3a2e5a", "#ffffff", 10, max_w=980)
    R.put(f, sub, 540, 740)
    if badge:
        b = R.text(badge, 58, "#3a2e5a", "#ffd23f", 8)
        R.put(f, show.pill(b.img.width + 60, 96, "#ffd23f"), 540, 860, b.img.width + 84)
        R.put(f, b, 540, 856)
    f.convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    wide(sys.argv[1], "Sunny Bay Rescue Crew", "The Big Rescue Day!", "NEW SHOW!")
    tall(sys.argv[2], "Sunny Bay", "The Big Rescue Day!", "NEW SHOW!")
