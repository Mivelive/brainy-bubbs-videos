"""Episode 10 (Peekaboo Hunt) wide thumbnail, tall cover and clip covers.
Brief: one big emotional face, 1-2 props, few words, honest (Bubbs peeking out of a box)."""
from PIL import Image
import render as R, show, brand, chars, tall
import ep10  # noqa: F401
from covers7 import song_wide

REPO = "/home/user/brainy-bubbs-videos"
SONGS = {  # slug: (title, emoji, bg, start s, length s)
    "wheres-bubbs-peekaboo": ("Where's Bubbs? Peekaboo!", "1f648", "playroom", 0.0, 96.1),
    "piglet-peekaboo-old-macdonald": ("Peekaboo Piglet! Old MacDonald", "1f437", "farm", 107.4, 145.9),
    "crab-peekaboo-down-in-the-sea": ("Peekaboo Crab! Down in the Sea", "1f980", "beach", 444.0, 99.6),
    "monkey-peekaboo-five-little-monkeys": ("Peekaboo Monkey! Five Little Monkeys", "1f412", "jungle", 780.1, 91.1),
    "where-is-momo": ("Where Is Momo? Hide and Seek", "1f430", "meadow", 1088.6, 92.4),
    "where-is-pip": ("Where Is Pip? Hide and Seek", "1f425", "playroom", 1257.3, 75.3),
}


def ep_thumb(out):
    f = show.bg("playroom").copy().convert("RGBA")
    R.put(f, chars.sprite("bubbs", mouth=2, blink=0, arms=1), 900, 430, 600, -8)
    R.put(f, R.emoji("1f4e6"), 900, 960, 680)
    R.put(f, R.emoji("1f648"), 300, 620, 300, -10)
    R.put(f, chars.sprite("pip", mouth=2, blink=0, arms=1), 1580, 820, 330, 6)
    R.put(f, show.pill(1300, 190), 960, 110, 1300)
    t = show.rainbow_text("Peekaboo Hunt!", 150)
    R.put(f, t, 960, 106, min(t.img.width, 1220))
    R.put(f, show.pill(380, 110, "#ff5d8f"), 1690, 1000, 380)
    R.put(f, R.text("1 Hour", 72, "#ffffff", max_w=340), 1690, 996)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)


def tall_cover(out):
    f = tall.vbg("playroom")
    R.put(f, brand.lockup(120), 540, 230, 520)
    R.put(f, R.emoji("1f648"), 230, 560, 260, -10)
    R.put(f, chars.sprite("bubbs", mouth=2, blink=0, arms=1), 540, 720, 500, -6)
    R.put(f, R.emoji("1f4e6"), 540, 1170, 580)
    R.put(f, chars.sprite("pip", mouth=2, blink=0, arms=1), 860, 580, 240, 8)
    R.put(f, show.pill(1000, 300), 540, 1560, 1000)
    R.put(f, R.text("Peekaboo Hunt!", 104, "#ffffff", R.rgb("#f03e8c"), 16, max_w=920), 540, 1510)
    R.put(f, R.text("Hide & Seek \u2022 1 Hour", 72, "#ffffff", R.rgb("#f03e8c"), 12, max_w=920), 540, 1620)
    f.convert("RGB").save(out, quality=92)


def all_songs():
    for slug, (title, emo, bgn, _, _) in SONGS.items():
        song_wide(title, emo, bgn, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tall.song_tall(title, emo, bgn, f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")


if __name__ == "__main__":
    ep_thumb(f"{REPO}/covers/songs/bubbs-and-friends-ep10-peekaboo-hunt.jpg")
    tall_cover(f"{REPO}/covers/tall/ep10-peekaboo-hunt.jpg")
    all_songs()
