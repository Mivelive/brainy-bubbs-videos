"""Episode 7 (A Day at the Zoo) wide thumbnail and tall cover."""
from PIL import Image
import render as R, show, brand, chars, tall
import ep7  # noqa: F401  (zoo backgrounds)
from covers3 import cast

REPO = "/home/user/brainy-bubbs-videos"


def ep_thumb(out):
    f = show.bg("zoo").copy().convert("RGBA")
    R.put(f, show.pill(1620, 250), 960, 170, 1640)
    t = show.rainbow_text("Bubbs & Friends", 170)
    R.put(f, t, 960, 166, min(t.img.width, 1500))
    R.put(f, show.pill(1360, 150), 960, 385, 1360)
    R.put(f, R.text("A Day at the Zoo \u2022 1 Hour", 82, "#ffffff", R.rgb("#e8590c"), 10, max_w=1260), 960, 383)
    for code, x, y, w, a in [("1f981", 170, 540, 250, -10), ("1f992", 1760, 520, 260, 8), ("1f418", 1730, 820, 230, 6),
                             ("1f427", 180, 820, 200, -8), ("1f412", 1660, 300, 150, 10), ("1f993", 250, 300, 150, -8)]:
        R.put(f, R.emoji(code), x, y, w, a)
    cast(f, (790, 730, 770, 820), 1.3)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)


def tall_cover(out):
    f = tall.vbg("savanna")
    R.put(f, brand.lockup(120), 540, 330, 520)
    R.put(f, show.pill(760, 130), 540, 470, 760)
    R.put(f, R.text("Bubbs & Friends", 72, "#ffffff", R.rgb("#3d4bd8"), 10, max_w=680), 540, 468)
    for code, x, y, w, a in [("1f981", 200, 680, 220, -8), ("1f992", 540, 650, 240, 0), ("1f427", 880, 690, 200, 8)]:
        R.put(f, R.emoji(code), x, y, w, a)
    for who, x, y, w, a in [("pip", 250, 1020, 300, -6), ("bubbs", 540, 980, 400, 0), ("momo", 830, 1020, 320, 5)]:
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, a)
    R.put(f, chars.sprite("tuck", mouth=2, blink=0, arms=1), 540, 1190, 220, -4)
    R.put(f, show.pill(1040, 340), 540, 1490, 1040)
    R.put(f, R.text("A Day at", 108, "#ffffff", R.rgb("#ff4d8d"), 16, max_w=960), 540, 1430)
    R.put(f, R.text("the Zoo! \u2022 1 Hour", 108, "#ffffff", R.rgb("#ff4d8d"), 16, max_w=960), 540, 1550)
    f.convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    ep_thumb(f"{REPO}/covers/songs/bubbs-and-friends-ep7-zoo.jpg")
    tall_cover(f"{REPO}/covers/tall/ep7-zoo.jpg")


SONGS = {  # slug: (title, emoji, background, start s, length s)
    "three-little-monkeys": ("Three Little Monkeys", "1f412", "jungle", 573, 94),
    "ten-little-penguins": ("Ten Little Penguins", "1f427", "ice", 765, 58),
    "zebra-song": ("Z-E-B-R-A Song", "1f993", "savanna", 1090, 124),
    "animals-on-the-zoo-train": ("The Animals on the Zoo Train", "1f682", "road", 1796, 98),
    "fish-in-the-sea": ("The Fish in the Sea", "1f420", "aquarium", 1952, 101),
    "animal-counting-parade": ("The Animal Counting Parade", "1f981", "zoo", 3037, 58),
}


def song_wide(title, emo, bgn, out):
    f = show.bg(bgn).copy().convert("RGBA")
    cast(f)
    R.put(f, R.emoji(emo), 1690, 300, 300, 10)
    R.put(f, R.text(title, 150, "#ffffff", R.rgb("#ff4d8d"), 20, max_w=1700), 960, 950)
    R.put(f, brand.lockup(120), 300, 110, 480)
    R.put(f, R.text("Bubbs & Friends", 90, "#ffffff", R.rgb("#3d4bd8"), 12, max_w=900), 1460, 110)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)


def all_songs():
    for slug, (title, emo, bgn, _, _) in SONGS.items():
        song_wide(title, emo, bgn, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tall.song_tall(title, emo, bgn, f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")
