"""Episode 3 thumbnail (1280x720) and song-clip covers for Bubbs & Friends Ep 3."""
import os, sys
from PIL import Image
import render as R, brand, chars, show
import covers2

REPO = covers2.REPO
EP3_SONGS = {
    "if-youre-happy": ("If You're Happy!", "1f44f", "playroom"), "five-little-monkeys": ("Five Little Monkeys", "1f412", "playroom"),
    "head-shoulders": ("Head Shoulders Knees & Toes", "1f9b6", "meadow"), "bingo": ("Bingo!", "1f436", "farm"),
    "row-your-boat": ("Row Row Row Your Boat", "26f5", "pond"), "hickory-dickory-dock": ("Hickory Dickory Dock", "1f570", "playroom"),
    "pop-goes-the-weasel": ("Pop Goes the Weasel", "1f388", "rainbow"), "silly-noodle-dance": ("The Silly Noodle Dance", "1f35c", "meadow"), "silly-sound-song": ("The Silly Sound Song", "1f973", "rainbow"),
}


def cast(f, ys=(690, 640, 680, 730), k=1.0):
    for i, (who, x, w) in enumerate([("pip", 330, 330), ("bubbs", 760, 470), ("momo", 1180, 360), ("tuck", 1600, 330)]):
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, ys[i], w * k, [-6, 0, 5, -4][i])


def ep_thumb():
    f = show.bg("playroom").copy().convert("RGBA")
    R.put(f, show.pill(1620, 250), 960, 190, 1640)
    t = show.rainbow_text("Bubbs & Friends", 170)
    R.put(f, t, 960, 186, min(t.img.width, 1500))
    R.put(f, show.pill(1440, 150), 960, 410, 1440)
    s = R.text("The Silly Party \u2022 30 Minutes", 82, "#ffffff", R.rgb("#e8590c"), 10, max_w=1320)
    R.put(f, s, 960, 408)
    for code, x, y, w, a in [("1f389", 160, 520, 220, -12), ("1f412", 1770, 520, 220, 10), ("1f388", 1750, 300, 170, 8), ("1f382", 170, 300, 150, -8)]:
        R.put(f, R.emoji(code), x, y, w, a)
    cast(f, (790, 730, 770, 820), 1.3)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{REPO}/thumbnails/bubbs-and-friends-ep3.jpg", quality=92)


def song_cover(key):
    title, emo, bgn = EP3_SONGS[key]
    f = show.bg(bgn).copy().convert("RGBA")
    cast(f)
    R.put(f, R.emoji(emo), 1690, 300, 300, 10)
    t = R.text(title, 170, "#ffffff", R.rgb("#ff4d8d"), 20, max_w=1600)
    R.put(f, t, 960, 950)
    R.put(f, brand.lockup(120), 300, 110, 480)
    s = R.text("Bubbs & Friends", 90, "#ffffff", R.rgb("#3d4bd8"), 12, max_w=900)
    R.put(f, s, 1460, 110)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{REPO}/covers/songs/bubbs-and-friends-{key}.jpg", quality=92)


if __name__ == "__main__":
    ep_thumb()
    for k in EP3_SONGS:
        song_cover(k)
        print(k)
