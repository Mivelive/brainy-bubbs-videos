"""Covers for Sunny Bay Rescue Crew Episode 2 (crew + animal friends)."""
import sys
from PIL import Image
import render as R, rscene as SC, show
import rescue, rguests, rscene2, rchars   # noqa: F401
import rcover


def wide2(out, line2, badge="NEW EPISODE!", scene="farm"):
    f = SC.bg(scene).copy().convert("RGBA")
    for who, x, feet, sc, ang in [("ollie", 260, 1090, 1.2, -4), ("fizz", 640, 1100, 1.12, 6), ("juno", 1010, 1080, 1.1, -3), ("bramble", 1380, 1090, 1.22, 4)]:
        R.put(f, rchars.sprite(who, 2, 0, 1), x, feet - 220 * sc, 400 * sc, ang)
    for who, x, feet, sc in [("piglet", 1640, 1070, .55), ("gigi", 1790, 980, .55), ("shelly", 1700, 820, .45), ("biscuit", 1830, 1080, .55)]:
        R.put(f, rchars.sprite(who, 2, 0, 1), x, feet - 220 * sc, 400 * sc)
    ts = show.rainbow_text("Sunny Bay Rescue Crew", 150)
    R.put(f, show.pill(1700, 260), 960, 200, 1724)
    R.put(f, ts, 960, 160, min(1600, ts.img.width))
    R.put(f, R.text(line2, 92, "#ffffff", "#e84a5f", 12, max_w=1500), 960, 285)
    if badge:
        b = R.text(badge, 60, "#3a2e5a", "#ffd23f", 10)
        R.put(f, show.pill(b.img.width + 60, 100, "#ffd23f"), 1640, 470, b.img.width + 84, -8)
        R.put(f, b, 1640, 466, None, -8)
    f.convert("RGB").save(out, quality=92)


def tall2(out, line2, badge="NEW EPISODE!", scene="farm"):
    f = Image.new("RGBA", (1080, 1920))
    bgi = SC.bg(scene).copy().convert("RGBA").resize((3413, 1920), Image.LANCZOS)
    f.paste(bgi, (-(3413 - 1080) // 2 - 350, 0))
    for who, x, feet, sc in [("ollie", 250, 1380, 1.1), ("bramble", 830, 1400, 1.15), ("fizz", 330, 1720, 1.1), ("juno", 760, 1720, 1.1)]:
        R.put(f, rchars.sprite(who, 2, 0, 1), x, feet - 220 * sc, 400 * sc)
    for who, x, feet, sc in [("piglet", 120, 1900, .5), ("gigi", 960, 1900, .5), ("shelly", 540, 1910, .45)]:
        R.put(f, rchars.sprite(who, 2, 0, 1), x, feet - 220 * sc, 400 * sc)
    ts = show.rainbow_text("Sunny Bay", 120)
    R.put(f, show.pill(1000, 380), 540, 470, 1024)
    R.put(f, ts, 540, 400, min(920, ts.img.width))
    R.put(f, R.text("RESCUE CREW", 110, "#ffffff", "#e84a5f", 12), 540, 540)
    R.put(f, R.text(line2, 80, "#3a2e5a", "#ffffff", 10, max_w=980), 540, 740)
    if badge:
        b = R.text(badge, 58, "#3a2e5a", "#ffd23f", 8)
        R.put(f, show.pill(b.img.width + 60, 96, "#ffd23f"), 540, 860, b.img.width + 84)
        R.put(f, b, 540, 856)
    f.convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    wide2(sys.argv[1], "The Great Animal Rescue!")
    tall2(sys.argv[2], "The Great Animal Rescue!")
