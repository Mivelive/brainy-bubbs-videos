"""Covers for the compilation long videos (marathons and song mix)."""
from PIL import Image
import render as R, show, brand, chars, tall
import ep10  # noqa: F401

REPO = "/home/user/brainy-bubbs-videos"
ITEMS = {  # slug: (title, sub, bg, left emoji, right emoji, pill colour)
    "bubbs-and-friends-mix-best-songs-vol3": ("Sing-Along Songs!", "20+ Min Mix", "rainbow", "1f3b5", "1f3a4", "#7048e8"),
    "bubbs-and-friends-marathon-rainbow-peekaboo": ("Rainbow + Peekaboo", "2 Hours", "meadow", "1f308", "1f648", "#f03e8c"),
    "bubbs-and-friends-marathon-zoo-silly-day": ("Zoo + Silly Day", "2 Hours", "savanna", "1f981", "1f61c", "#e8590c"),
}


def wide(slug, title, sub, bgn, l, r, col):
    f = show.bg(bgn).copy().convert("RGBA")
    R.put(f, R.emoji(l), 270, 560, 330, -10)
    R.put(f, R.emoji(r), 1650, 560, 330, 10)
    R.put(f, chars.sprite("bubbs", mouth=2, blink=0, arms=1), 960, 640, 600, 0)
    R.put(f, chars.sprite("pip", mouth=2, blink=0, arms=1), 470, 880, 260, -8)
    R.put(f, chars.sprite("momo", mouth=2, blink=0, arms=1), 1450, 880, 270, 8)
    R.put(f, show.pill(1500, 190), 960, 110, 1500)
    t = show.rainbow_text(title, 140)
    R.put(f, t, 960, 106, min(t.img.width, 1420))
    R.put(f, show.pill(460, 110, col), 1640, 1000, 460)
    R.put(f, R.text(sub, 70, "#ffffff", max_w=420), 1640, 996)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{REPO}/covers/songs/{slug}.jpg", quality=92)


def vert(slug, title, sub, bgn, l, r, col):
    f = tall.vbg(bgn)
    R.put(f, brand.lockup(120), 540, 230, 520)
    R.put(f, R.emoji(l), 230, 560, 260, -10)
    R.put(f, R.emoji(r), 850, 560, 260, 10)
    R.put(f, chars.sprite("bubbs", mouth=2, blink=0, arms=1), 540, 900, 520, 0)
    R.put(f, chars.sprite("pip", mouth=2, blink=0, arms=1), 200, 1230, 240, -6)
    R.put(f, chars.sprite("tuck", mouth=2, blink=0, arms=1), 880, 1240, 240, 6)
    R.put(f, show.pill(1000, 300), 540, 1560, 1000)
    R.put(f, R.text(title, 96, "#ffffff", R.rgb(col), 16, max_w=920), 540, 1510)
    R.put(f, R.text(sub, 80, "#ffffff", R.rgb(col), 12, max_w=920), 540, 1620)
    f.convert("RGB").save(f"{REPO}/covers/tall/{slug}.jpg", quality=92)


if __name__ == "__main__":
    for slug, v in ITEMS.items():
        wide(slug, *v)
        vert(slug, *v)
