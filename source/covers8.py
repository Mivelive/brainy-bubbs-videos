"""Episode 8 (The Silly Day) wide thumbnail, tall cover and song covers."""
from PIL import Image
import render as R, show, brand, chars, tall
import ep8  # noqa: F401
from covers3 import cast
from covers7 import song_wide

REPO = "/home/user/brainy-bubbs-videos"
SONGS = {  # slug: (title, emoji, bg, start s, length s)
    "if-youre-silly-and-you-know-it": ("If You're Silly and You Know It", "1f61c", "playroom", 90.5, 98.3),
    "old-macdonald-all-mixed-up": ("Old MacDonald, All Mixed Up!", "1f42e", "farm", 314.7, 245.3),
    "make-a-funny-face": ("Make a Funny Face", "1f602", "playroom", 1002.5, 99.8),
    "wheels-on-the-silly-bus": ("The Wheels on the Silly Bus", "1f68c", "road", 1109.9, 115.6),
    "ten-little-bunnies": ("Ten Little Bunnies", "1f430", "rainbow", 2669.0, 57.2),
    "the-silly-train": ("The Silly Train", "1f682", "road", 2915.2, 96.8),
}


def ep_thumb(out):
    f = show.bg("rainbow").copy().convert("RGBA")
    R.put(f, show.pill(1620, 250), 960, 170, 1640)
    t = show.rainbow_text("Bubbs & Friends", 170)
    R.put(f, t, 960, 166, min(t.img.width, 1500))
    R.put(f, show.pill(1300, 150), 960, 385, 1300)
    R.put(f, R.text("The Silly Day! \u2022 1 Hour", 84, "#ffffff", R.rgb("#f03e8c"), 10, max_w=1200), 960, 383)
    for code, x, y, w, a in [("1f927", 180, 560, 230, -12), ("1fae7", 1760, 540, 230, 10), ("1f35d", 1730, 830, 200, 8),
                             ("1f42e", 190, 830, 210, -8), ("1f61c", 1660, 300, 150, 10), ("1f45f", 260, 300, 150, -14)]:
        R.put(f, R.emoji(code), x, y, w, a)
    cast(f, (790, 730, 770, 820), 1.3)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)


def tall_cover(out):
    f = tall.vbg("rainbow")
    R.put(f, brand.lockup(120), 540, 330, 520)
    R.put(f, show.pill(760, 130), 540, 470, 760)
    R.put(f, R.text("Bubbs & Friends", 72, "#ffffff", R.rgb("#3d4bd8"), 10, max_w=680), 540, 468)
    for code, x, y, w, a in [("1f927", 200, 680, 210, -8), ("1fae7", 540, 650, 230, 0), ("1f61c", 880, 690, 200, 8)]:
        R.put(f, R.emoji(code), x, y, w, a)
    for who, x, y, w, a in [("pip", 250, 1020, 300, -6), ("bubbs", 540, 980, 400, 0), ("momo", 830, 1020, 320, 5)]:
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, a)
    R.put(f, chars.sprite("tuck", mouth=2, blink=0, arms=1), 540, 1190, 220, -4)
    R.put(f, show.pill(1040, 340), 540, 1490, 1040)
    R.put(f, R.text("The Silly Day!", 108, "#ffffff", R.rgb("#f03e8c"), 16, max_w=960), 540, 1430)
    R.put(f, R.text("1 Hour of Giggles", 96, "#ffffff", R.rgb("#f03e8c"), 16, max_w=960), 540, 1550)
    f.convert("RGB").save(out, quality=92)


def all_songs():
    for slug, (title, emo, bgn, _, _) in SONGS.items():
        song_wide(title, emo, bgn, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tall.song_tall(title, emo, bgn, f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")


if __name__ == "__main__":
    ep_thumb(f"{REPO}/covers/songs/bubbs-and-friends-ep8-silly-day.jpg")
    tall_cover(f"{REPO}/covers/tall/ep8-silly-day.jpg")
