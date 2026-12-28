"""Episode 11 (The Big Feelings Picnic) wide thumbnail, tall cover and clip covers.
Brief: one big emotional face, 1-2 props, few words, honest (Bubbs at the picnic surrounded by feeling faces)."""
from PIL import Image
import render as R, show, brand, chars, tall
import ep11  # noqa: F401
from covers7 import song_wide

REPO = "/home/user/brainy-bubbs-videos"
SONGS = {"when-im-sad": ("When I'm Sad", "1f917", "picnic", 0, 0), "when-im-mad": ("When I'm Mad", "1f60c", "meadow", 0, 0), "when-im-scared": ("When I'm Scared", "1f56f", "night", 0, 0), "make-a-silly-face": ("Make a Silly Face", "1f61c", "playroom", 0, 0), "the-feelings-train": ("The Feelings Train", "1f682", "road", 0, 0), "be-kind-to-your-friends": ("Be Kind to Friends", "1f496", "meadow", 0, 0)}


def ep_thumb(out):
    f = show.bg("picnic").copy().convert("RGBA")
    R.put(f, chars.sprite("bubbs", mouth=2, blink=0, arms=1), 960, 620, 640, 0)
    for code, x, y, a in (("1f600", 330, 420, -10), ("1f970", 1590, 420, 10), ("1f61c", 380, 860, 8), ("1f62e", 1540, 860, -8)):
        R.put(f, R.emoji(code), x, y, 250, a)
    R.put(f, show.pill(1300, 190), 960, 110, 1300)
    t = show.rainbow_text("Big Feelings!", 150)
    R.put(f, t, 960, 106, min(t.img.width, 1220))
    R.put(f, show.pill(380, 110, "#ff5d8f"), 1690, 1000, 380)
    R.put(f, R.text("50+ Min", 72, "#ffffff", max_w=340), 1690, 996)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)


def tall_cover(out):
    f = tall.vbg("picnic")
    R.put(f, brand.lockup(120), 540, 230, 520)
    R.put(f, chars.sprite("bubbs", mouth=2, blink=0, arms=1), 540, 860, 560, 0)
    for code, x, y, a in (("1f600", 190, 540, -10), ("1f970", 890, 540, 10), ("1f61c", 190, 1180, 8), ("1f62e", 890, 1180, -8)):
        R.put(f, R.emoji(code), x, y, 220, a)
    R.put(f, show.pill(1000, 300), 540, 1560, 1000)
    R.put(f, R.text("Big Feelings!", 104, "#ffffff", R.rgb("#f03e8c"), 16, max_w=920), 540, 1510)
    R.put(f, R.text("Feelings Songs \u2022 50+ Min", 72, "#ffffff", R.rgb("#f03e8c"), 12, max_w=920), 540, 1620)
    f.convert("RGB").save(out, quality=92)


def all_songs():
    for slug, (title, emo, bgn, _, _) in SONGS.items():
        song_wide(title, emo, bgn, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tall.song_tall(title, emo, bgn, f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")


if __name__ == "__main__":
    ep_thumb(f"{REPO}/covers/songs/bubbs-and-friends-ep11-big-feelings-picnic.jpg")
    tall_cover(f"{REPO}/covers/tall/ep11-big-feelings-picnic.jpg")
    all_songs()
