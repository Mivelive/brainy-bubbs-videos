"""Episode 13 (Bubbs' Busy Day) wide thumbnail, tall cover and song-clip covers.
Brief: one big happy face, 1-2 props (toothbrush, sun), few words, honest about the content."""
from PIL import Image
import render as R, show, brand, chars, tall
import ep13  # noqa: F401  (home places)
from covers7 import song_wide

REPO = "/home/user/brainy-bubbs-videos"
SONGS = {"good-morning-song": ("Good Morning Song", "2600", "bedroom"), "brush-our-teeth": ("Brush Our Teeth", "1faa5", "bathroom"),
         "getting-dressed": ("Getting Dressed", "1f9e6", "bedroom"), "wash-your-hands": ("Wash Your Hands", "1f9fc", "bathroom"),
         "tidy-up-song": ("Tidy Up Song", "1f9f8", "playroom"), "bath-time-song": ("Bath Time Song", "1f6c1", "bathroom"),
         "goodnight-friends": ("Goodnight, Friends", "1f319", "night")}


def ep_thumb(out):
    f = show.bg("bedroom").copy().convert("RGBA")
    R.put(f, R.emoji("2600"), 1650, 330, 300, 8)
    R.put(f, chars.sprite("bubbs", mouth=3, blink=0, arms=1), 960, 640, 560, 0)
    R.put(f, R.emoji("1faa5"), 1300, 560, 280, -20)
    for who, x, y, w in (("pip", 300, 860, 300), ("momo", 1640, 860, 320)):
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, 0)
    R.put(f, show.pill(1300, 190), 960, 110, 1300)
    t = show.rainbow_text("Bubbs' Busy Day!", 150)
    R.put(f, t, 960, 106, min(t.img.width, 1220))
    R.put(f, show.pill(360, 110, "#ff5d8f"), 960, 1000, 360)
    R.put(f, R.text("55 Min", 72, "#ffffff", max_w=320), 960, 996)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)


def tall_cover(out):
    f = tall.vbg("bedroom")
    R.put(f, brand.lockup(120), 540, 230, 520)
    R.put(f, chars.sprite("bubbs", mouth=3, blink=0, arms=1), 540, 760, 600, 0)
    R.put(f, R.emoji("1faa5"), 860, 640, 260, -20)
    R.put(f, R.emoji("2600"), 220, 470, 220, 8)
    for who, x, y, w in (("pip", 220, 1200, 280), ("momo", 540, 1210, 290), ("tuck", 860, 1220, 260)):
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, 0)
    R.put(f, show.pill(1000, 300), 540, 1560, 1000)
    R.put(f, R.text("Bubbs' Busy Day!", 100, "#ffffff", R.rgb("#f59f00"), 16, max_w=920), 540, 1510)
    R.put(f, R.text("Routine Songs \u2022 55 Min", 68, "#ffffff", R.rgb("#f59f00"), 12, max_w=920), 540, 1620)
    f.convert("RGB").save(out, quality=92)


def all_songs():
    for slug, (title, emo, bgn) in SONGS.items():
        song_wide(title, emo, bgn, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tall.song_tall(title, emo, bgn, f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")


if __name__ == "__main__":
    ep_thumb(f"{REPO}/covers/songs/{ep13.SLUG}.jpg")
    tall_cover(f"{REPO}/covers/tall/ep13-bubbs-busy-day.jpg")
    all_songs()
