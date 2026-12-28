"""Episode 12 (Itsy Bitsy Garden Day) wide thumbnail, tall cover and song-clip covers.
Brief: big friendly Itsy, happy faces, sun and rainbow, few words."""
from PIL import Image
import render as R, show, brand, chars, tall
import ep12  # noqa: F401
from covers7 import song_wide

REPO = "/home/user/brainy-bubbs-videos"
SONGS = {}  # slug: (title, emoji, bg), filled in after the render


def ep_thumb(out):
    f = show.bg("meadow").copy().convert("RGBA")
    R.put(f, R.emoji("1f308"), 1640, 330, 380, 8)
    R.put(f, R.emoji("2600"), 270, 330, 260, -6)
    for who, x, y, w in (("pip", 330, 800, 330), ("momo", 1590, 800, 350)):
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, 0)
    R.put(f, chars.sprite("bubbs", mouth=2, blink=0, arms=1), 700, 820, 360, -4)
    R.put(f, chars.sprite("tuck", mouth=2, blink=0, arms=1), 1240, 850, 300, 4)
    R.put(f, R.emoji("1f577"), 960, 560, 520, 0)
    R.put(f, show.pill(1500, 190), 960, 110, 1500)
    t = show.rainbow_text("Itsy Bitsy Spider!", 150)
    R.put(f, t, 960, 106, min(t.img.width, 1420))
    R.put(f, show.pill(330, 110, "#ff5d8f"), 960, 1000, 330)
    R.put(f, R.text("1 Hour", 72, "#ffffff", max_w=290), 960, 996)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)


def tall_cover(out):
    f = tall.vbg("meadow")
    R.put(f, brand.lockup(120), 540, 230, 520)
    R.put(f, R.emoji("1f577"), 540, 700, 560, 0)
    R.put(f, R.emoji("1f308"), 860, 420, 260, 8)
    for who, x, y, w in (("pip", 190, 1180, 260), ("bubbs", 430, 1200, 280), ("momo", 680, 1180, 270), ("tuck", 900, 1210, 230)):
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, 0)
    R.put(f, show.pill(1000, 300), 540, 1560, 1000)
    R.put(f, R.text("Itsy Bitsy Spider!", 100, "#ffffff", R.rgb("#7048e8"), 16, max_w=920), 540, 1510)
    R.put(f, R.text("Sing-Along \u2022 1 Hour", 72, "#ffffff", R.rgb("#7048e8"), 12, max_w=920), 540, 1620)
    f.convert("RGB").save(out, quality=92)


def all_songs():
    for slug, (title, emo, bgn) in SONGS.items():
        song_wide(title, emo, bgn, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tall.song_tall(title, emo, bgn, f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")


if __name__ == "__main__":
    ep_thumb(f"{REPO}/covers/songs/bubbs-and-friends-ep12-itsy-bitsy-garden-day.jpg")
    tall_cover(f"{REPO}/covers/tall/ep12-itsy-bitsy-garden-day.jpg")
    all_songs()
