"""Episode 14 (Bubbs' Birthday Party) wide thumbnail, tall cover and song-clip covers.
Brief: one big happy face, 1-2 props (cake, balloons), few words, honest about the content."""
from PIL import Image
import render as R, show, brand, chars, tall
import ep14  # noqa: F401  (party room)
from covers7 import song_wide

REPO = "/home/user/brainy-bubbs-videos"
SONGS = {"birthday-morning": ("Birthday Morning", "1f389", "bedroom"), "party-colours": ("Party Colours", "1f388", "party"),
         "ten-little-balloons": ("Ten Little Balloons", "1f388", "party"), "bake-a-cake": ("Bake a Cake", "1f382", "kitchen"),
         "the-balloon-song": ("The Balloon Song", "1f388", "party"), "pass-the-present": ("Pass the Present", "1f381", "party"),
         "itsy-bitsy-birthday": ("The Itsy Bitsy Spider", "1f577", "party"), "birthday-song": ("Birthday Song", "1f382", "party"),
         "ten-little-candles": ("Ten Little Candles", "1f56f", "party"), "stir-the-icing": ("Stir the Icing", "1f944", "kitchen")}


def ep_thumb(out):
    f = show.bg("party").copy().convert("RGBA")
    R.put(f, R.emoji("1f382"), 1400, 600, 380, 0)
    R.put(f, chars.sprite("bubbs", mouth=3, blink=0, arms=1), 860, 640, 560, 0)
    R.put(f, R.emoji("1f388"), 360, 470, 300, -10)
    for who, x, y, w in (("pip", 260, 880, 280), ("momo", 1700, 880, 300)):
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, 0)
    R.put(f, show.pill(1360, 190), 960, 110, 1360)
    t = show.rainbow_text("Bubbs' Birthday Party!", 140)
    R.put(f, t, 960, 106, min(t.img.width, 1280))
    R.put(f, show.pill(360, 110, "#ff5d8f"), 960, 1000, 360)
    R.put(f, R.text("48 Min", 72, "#ffffff", max_w=320), 960, 996)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)


def tall_cover(out):
    f = tall.vbg("party")
    R.put(f, brand.lockup(120), 540, 230, 520)
    R.put(f, chars.sprite("bubbs", mouth=3, blink=0, arms=1), 540, 760, 600, 0)
    R.put(f, R.emoji("1f382"), 850, 880, 280, 0)
    R.put(f, R.emoji("1f388"), 220, 520, 240, -10)
    for who, x, y, w in (("pip", 220, 1200, 280), ("momo", 540, 1210, 290), ("tuck", 860, 1220, 260)):
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, 0)
    R.put(f, show.pill(1000, 300), 540, 1560, 1000)
    R.put(f, R.text("Bubbs' Birthday Party!", 92, "#ffffff", R.rgb("#e64980"), 16, max_w=920), 540, 1510)
    R.put(f, R.text("Party Songs \u2022 48 Min", 68, "#ffffff", R.rgb("#e64980"), 12, max_w=920), 540, 1620)
    f.convert("RGB").save(out, quality=92)


def all_songs():
    for slug, (title, emo, bgn) in SONGS.items():
        song_wide(title, emo, bgn, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tall.song_tall(title, emo, bgn, f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")


if __name__ == "__main__":
    ep_thumb(f"{REPO}/covers/songs/{ep14.SLUG}.jpg")
    tall_cover(f"{REPO}/covers/tall/ep14-bubbs-birthday-party.jpg")
    all_songs()
