"""Episode 9 (Rainbow Rescue) wide thumbnail, tall cover and song covers.
Thumbnail follows the retention brief: one big happy face, 1-2 props, few words, honest (grey half / colour half)."""
from PIL import Image, ImageEnhance
import render as R, show, brand, chars, tall
import ep9  # noqa: F401
from covers3 import cast
from covers7 import song_wide

REPO = "/home/user/brainy-bubbs-videos"
SONGS = {  # slug: (title, emoji, bg, start s, length s)
    "the-rainbow-song": ("The Rainbow Song", "1f308", "meadow", 69.4, 34.8),
    "can-you-see-something-red": ("Can You See Something Red?", "1f34e", "farm", 136.6, 62.3),
    "colour-mixing-song": ("The Colour Mixing Song", "1f3a8", "playroom", 1436.0, 60.1),
    "rainbow-fruit-salad": ("Rainbow Fruit Salad", "1f353", "picnic", 1807.3, 40.0),
    "stop-and-go": ("Stop and Go (Traffic Light Song)", "1f6a6", "road", 2074.3, 58.1),
    "old-macdonalds-colour-farm": ("Old MacDonald's Colour Farm", "1f437", "farm", 2735.7, 105.9),
}


def half_grey(f):
    g = ImageEnhance.Color(f.crop((0, 0, f.width // 2, f.height))).enhance(.1)
    f.paste(g, (0, 0))
    return f


def ep_thumb(out):
    f = half_grey(show.bg("meadow").copy().convert("RGBA"))
    R.put(f, R.emoji("1f308"), 1300, 330, 760, 0)
    R.put(f, R.emoji("2601"), 330, 250, 300, -6)
    R.put(f, R.emoji("1f927"), 330, 430, 130, 0)
    R.put(f, chars.sprite("bubbs", mouth=2, blink=0, arms=1), 960, 720, 640, 0)
    R.put(f, chars.sprite("pip", mouth=2, blink=0, arms=1), 300, 880, 280, -8)
    R.put(f, chars.sprite("momo", mouth=2, blink=0, arms=1), 1620, 860, 300, 6)
    R.put(f, show.pill(1240, 190), 960, 110, 1240)
    t = show.rainbow_text("Rainbow Rescue!", 150)
    R.put(f, t, 960, 106, min(t.img.width, 1160))
    R.put(f, show.pill(380, 110, "#ff5d8f"), 1690, 1000, 380)
    R.put(f, R.text("1 Hour", 72, "#ffffff", max_w=340), 1690, 996)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)


def tall_cover(out):
    f = tall.vbg("meadow")
    g = ImageEnhance.Color(f.crop((0, 0, f.width, f.height // 2 - 100))).enhance(.1)
    f.paste(g, (0, 0))
    R.put(f, brand.lockup(120), 540, 230, 520)
    R.put(f, R.emoji("2601"), 270, 520, 260, -6)
    R.put(f, R.emoji("1f927"), 270, 680, 110, 0)
    R.put(f, R.emoji("1f308"), 700, 760, 560, 0)
    R.put(f, chars.sprite("bubbs", mouth=2, blink=0, arms=1), 540, 1130, 520, 0)
    R.put(f, chars.sprite("pip", mouth=2, blink=0, arms=1), 200, 1230, 240, -6)
    R.put(f, chars.sprite("tuck", mouth=2, blink=0, arms=1), 880, 1240, 240, 6)
    R.put(f, show.pill(1000, 300), 540, 1560, 1000)
    R.put(f, R.text("Rainbow Rescue!", 104, "#ffffff", R.rgb("#7048e8"), 16, max_w=920), 540, 1510)
    R.put(f, R.text("Learn Colours \u2022 1 Hour", 72, "#ffffff", R.rgb("#7048e8"), 12, max_w=920), 540, 1620)
    f.convert("RGB").save(out, quality=92)


def all_songs():
    for slug, (title, emo, bgn, _, _) in SONGS.items():
        song_wide(title, emo, bgn, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tall.song_tall(title, emo, bgn, f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")


if __name__ == "__main__":
    ep_thumb(f"{REPO}/covers/songs/bubbs-and-friends-ep9-rainbow-rescue.jpg")
    tall_cover(f"{REPO}/covers/tall/ep9-rainbow-rescue.jpg")
    all_songs()
