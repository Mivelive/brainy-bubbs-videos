"""Episode 4 thumbnail (1280x720), TikTok/IG vertical cover, and song-clip covers for Bubbs & Friends Ep 4."""
from PIL import Image
import render as R, brand, chars, show
import covers2
from covers3 import cast

REPO = covers2.REPO
EP4_SONGS = {
    "ready-for-adventure": ("If You're Ready for Adventure", "1f5fa", "meadow"), "colour-hunt": ("The Colour Hunt Song", "1f308", "meadow"),
    "are-we-there-yet": ("Are We There Yet?", "1f697", "road"), "on-the-hunt": ("On the Hunt We Found a Cow", "1f42e", "farm"),
    "opposites-song": ("The Opposites Song", "1f333", "forest"), "tucky": ("Tucky Was His Name-O", "1f422", "pond"),
    "shape-song": ("The Shape Song", "2b50", "road"), "at-the-beach": ("At the Beach", "1f980", "beach"),
    "rainbow-song": ("The Rainbow Song", "1f308", "rainbow"), "treasure-chest": ("Round the Treasure Chest", "1f48e", "rainbow"),
    "animal-freeze-dance": ("The Animal Freeze Dance", "1f430", "playroom"),
}


def ep_thumb():
    f = show.bg("beach").copy().convert("RGBA")
    R.put(f, show.pill(1620, 250), 960, 170, 1640)
    t = show.rainbow_text("Bubbs & Friends", 170)
    R.put(f, t, 960, 166, min(t.img.width, 1500))
    R.put(f, show.pill(1500, 150), 960, 385, 1500)
    s = R.text("The Great Treasure Hunt \u2022 1 Hour", 80, "#ffffff", R.rgb("#e8590c"), 10, max_w=1400)
    R.put(f, s, 960, 383)
    for code, x, y, w, a in [("1f5fa", 170, 520, 230, -12), ("1f48e", 1770, 520, 200, 10), ("1f451", 1760, 300, 170, 8), ("1f381", 160, 300, 160, -8)]:
        R.put(f, R.emoji(code), x, y, w, a)
    cast(f, (790, 730, 770, 820), 1.3)
    f = f.convert("RGB")
    f.resize((1280, 720), Image.LANCZOS).save(f"{REPO}/thumbnails/bubbs-and-friends-ep4.jpg", quality=92)


def song_cover(key):
    title, emo, bgn = EP4_SONGS[key]
    f = show.bg(bgn).copy().convert("RGBA")
    cast(f)
    R.put(f, R.emoji(emo), 1690, 300, 300, 10)
    R.put(f, R.text(title, 170, "#ffffff", R.rgb("#ff4d8d"), 20, max_w=1600), 960, 950)
    R.put(f, brand.lockup(120), 300, 110, 480)
    R.put(f, R.text("Bubbs & Friends", 90, "#ffffff", R.rgb("#3d4bd8"), 12, max_w=900), 1460, 110)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{REPO}/covers/songs/bubbs-and-friends-{key}.jpg", quality=92)


if __name__ == "__main__":
    ep_thumb()
    for k in EP4_SONGS:
        song_cover(k)
