"""Nursery Rhymes Vol. 2: wide thumbnail, tall cover and one cover per song (each song is also posted as its own video)."""
from PIL import Image
import render as R, show, brand, chars, tall
import nr2  # noqa: F401
from covers7 import song_wide

REPO = "/home/user/brainy-bubbs-videos"
# slug: (title, emoji, bg, plan segment index)
SONGS = {"baa-baa-black-sheep": ("Baa Baa Black Sheep", "1f411", "farm", 3),
         "are-you-sleeping": ("Are You Sleeping?", "1f634", "night", 8),
         "london-bridge": ("London Bridge", "1f9f1", "road", 12),
         "hot-cross-buns": ("Hot Cross Buns", "1f9c1", "picnic", 15),
         "rain-rain-go-away": ("Rain Rain Go Away", "2602", "pond", 19),
         "this-old-man": ("This Old Man", "1f44d", "playroom", 23)}


def ep_thumb(out):
    f = show.bg("farm").copy().convert("RGBA")
    for who, x, y, w in (("pip", 560, 760, 360), ("bubbs", 960, 700, 480), ("momo", 1360, 760, 380)):
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, 0)
    for code, x, y, a in (("1f411", 260, 470, -8), ("1f3b5", 1660, 470, 8), ("2602", 250, 880, 6), ("1f9c1", 1670, 880, -6)):
        R.put(f, R.emoji(code), x, y, 250, a)
    R.put(f, show.pill(1400, 190), 960, 110, 1400)
    t = show.rainbow_text("Nursery Rhymes!", 150)
    R.put(f, t, 960, 106, min(t.img.width, 1320))
    R.put(f, show.pill(300, 110, "#ff5d8f"), 960, 1000, 300)
    R.put(f, R.text("Vol. 2", 72, "#ffffff", max_w=260), 960, 996)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)


def tall_cover(out):
    f = tall.vbg("farm")
    R.put(f, brand.lockup(120), 540, 230, 520)
    R.put(f, chars.sprite("bubbs", mouth=2, blink=0, arms=1), 540, 860, 560, 0)
    for code, x, y, a in (("1f411", 190, 540, -10), ("1f3b5", 890, 540, 10), ("2602", 190, 1180, 8), ("1f9c1", 890, 1180, -8)):
        R.put(f, R.emoji(code), x, y, 220, a)
    R.put(f, show.pill(1000, 300), 540, 1560, 1000)
    R.put(f, R.text("Nursery Rhymes!", 100, "#ffffff", R.rgb("#f03e8c"), 16, max_w=920), 540, 1510)
    R.put(f, R.text("6 Classic Songs", 72, "#ffffff", R.rgb("#f03e8c"), 12, max_w=920), 540, 1620)
    f.convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    ep_thumb(f"{REPO}/covers/songs/bubbs-and-friends-nursery-rhymes-vol-2.jpg")
    tall_cover(f"{REPO}/covers/tall/nursery-rhymes-vol-2.jpg")
    for slug, (title, emo, bgn, _) in SONGS.items():
        song_wide(title, emo, bgn, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tall.song_tall(title, emo, bgn, f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")
