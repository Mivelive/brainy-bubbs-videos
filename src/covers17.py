"""Episode 17 (Bubbs at the Beach) cover tiles: wide YouTube thumbnail, tall IG/TikTok cover, and a wide and a tall
tile for every song clip. Every tile names the episode or song in big readable words and carries the series and
episode number (the user asked for this on every upload). Painted backgrounds, one big happy face, 1-2 props."""
import os
from PIL import Image
import render as R, show, brand, chars
import bfx4

REPO = "/home/user/brainy-bubbs-videos"
BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "bg4")
EP = 17
SERIES = "Bubbs & Friends"


def paint(name, w, h):
    im = Image.open(os.path.join(BG, name)).convert("RGB")
    iw, ih = im.size
    if iw / ih > w / h:
        nw = int(ih * w / h)
        x0 = (iw - nw) // 2
        im = im.crop((x0, 0, x0 + nw, ih))
    else:
        nh = int(iw * h / w)
        im = im.crop((0, (ih - nh) // 2, iw, (ih - nh) // 2 + nh))
    return im.resize((w, h), Image.LANCZOS).convert("RGBA")


def badge(f, text, x, y, col, size=64, w=None):
    t = R.text(text, size, "#ffffff", max_w=(w or 900) - 60)
    R.put(f, show.pill((w or t.img.width + 90), int(size * 1.55), col), x, y, (w or t.img.width + 90))
    R.put(f, t, x, y - 4)


def wide(bgfile, title, hero, props, out, sub=None, length=None, pals=()):
    f = paint(bgfile, 1920, 1080)
    for (code, x, y, w, a) in props:
        R.put(f, R.emoji(code), x, y, w, a)
    R.put(f, chars.sprite(hero, mouth=3, blink=0, arms=1), 960, 650, 560, 0)
    for who, x, y, w in pals:
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, 0)
    t = show.rainbow_text(title, 150)
    R.put(f, show.pill(min(1800, t.img.width + 160), 200), 960, 118, min(1800, t.img.width + 160))
    R.put(f, t, 960, 114, min(t.img.width, 1700))
    badge(f, sub or f"{SERIES} \u2022 Episode {EP}", 960, 1000, "#7048e8", 56)
    if length:
        badge(f, length, 1700, 330, "#ff5d8f", 64)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)


def tallc(bgfile, title, hero, props, out, sub=None, pals=()):
    f = paint(bgfile, 1080, 1920)
    R.put(f, brand.lockup(120), 540, 200, 500)
    for (code, x, y, w, a) in props:
        R.put(f, R.emoji(code), x, y, w, a)
    R.put(f, chars.sprite(hero, mouth=3, blink=0, arms=1), 540, 820, 620, 0)
    for who, x, y, w in pals:
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, 0)
    R.put(f, show.pill(1010, 330), 540, 1530, 1010)
    R.put(f, R.text(title, 100, "#ffffff", R.rgb("#e64980"), 16, max_w=930), 540, 1480)
    R.put(f, R.text(sub or f"{SERIES} \u2022 Episode {EP}", 58, "#ffffff", R.rgb("#7048e8"), 12, max_w=930), 540, 1610)
    f.convert("RGB").save(out, quality=92)


# slug: (title, background, singer, prop emoji)
SONGS = {
    "good-morning-sunshine": ("Good Morning, Sunshine", "bedroom.png", "bubbs", "2600"),
    "pack-our-beach-bag": ("Pack Our Beach Bag", "bedroom.png", "momo", "1f9fa"),
    "are-we-there-yet": ("Are We There Yet?", "beach.png", "pip", "1f697"),
    "hello-beach": ("Hello, Beach!", "beach.png", "bubbs", "1f30a"),
    "sun-safe-song": ("Sun Safe Song", "beach.png", "bubbs", "1f452"),
    "row-row-row-your-boat-ep17": ("Row, Row, Row Your Boat", "beach.png", "bubbs", "26f5"),
    "who-lives-in-the-sea": ("Who Lives in the Sea?", "beach.png", "bubbs", "1f420"),
    "the-whale-goes-whoosh": ("The Whale Goes Whoosh", "beach.png", "tuck", "1f433"),
    "brave-little-me": ("Brave Little Me", "rockpool.png", "momo", "1f980"),
    "crab-walk": ("Crab Walk", "rockpool.png", "pip", "1f980"),
    "one-two-three-four-five-fish": ("One, Two, Three, Four, Five", "rockpool.png", "bubbs", "1f41f"),
    "eight-arms-octopus": ("Eight Arms Octopus", "rockpool.png", "bubbs", "1f419"),
    "count-the-shells": ("Count the Shells", "beach.png", "bubbs", "1f41a"),
    "shapes-in-the-sand": ("Shapes in the Sand", "beach.png", "momo", "1f53a"),
    "build-a-sandcastle": ("Build a Sandcastle", "beach.png", "pip", "1f3f0"),
    "colours-at-the-beach": ("Colours at the Beach", "beach.png", "tuck", "1f308"),
    "its-okay-to-feel-sad": ("It's Okay to Feel Sad", "beach.png", "bubbs", "1f917"),
    "lets-try-again": ("Let's Try Again", "beach.png", "pip", "1f4aa"),
    "sink-or-float": ("Sink or Float?", "beach.png", "tuck", "1f986"),
    "big-waves-little-waves": ("Big Waves, Little Waves", "beach.png", "momo", "1f30a"),
    "ice-cream-colours": ("Ice Cream Colours", "beach.png", "tuck", "1f366"),
    "seagull-says": ("Seagull Says", "beach.png", "bubbs", "1f426"),
    "sea-animal-abc": ("Sea Animal ABC", "beach.png", "bubbs", "1f524"),
    "a-sailor-went-to-sea": ("A Sailor Went to Sea", "beach.png", "pip", "26f5"),
    "beach-dance-party": ("Beach Dance Party", "beach.png", "pip", "1f42c"),
    "sunset-colours": ("Sunset Colours", "beachdusk.png", "bubbs", "1f305"),
    "twinkle-twinkle-little-star-ep17": ("Twinkle, Twinkle, Little Star", "night.png", "bubbs", "2b50"),
    "bye-bye-beach-friends": ("Bye Bye, Beach Friends", "night.png", "bubbs", "1f44b"),
    "five-little-fish": ("Five Little Fish", "rockpool.png", "bubbs", "1f41f"),
    "the-tide-goes-in-and-out": ("The Tide Goes In and Out", "beach.png", "bubbs", "1f30a"),
    "rinse-the-sand-away": ("Rinse the Sand Away", "beach.png", "pip", "1f4a7"),
}


def song_tiles(only=None):
    for slug, (title, bgf, who, emo) in SONGS.items():
        if only and slug not in only: continue
        props = [(emo, 1480, 560, 330, 8), ("2b50", 420, 420, 160, -12)]
        wide(bgf, title, who, props, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tallc(bgf, title, who, [(emo, 860, 1060, 260, 8), ("2b50", 200, 520, 150, -12)],
              f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")


if __name__ == "__main__":
    import ep17
    pals = (("pip", 260, 880, 300), ("momo", 1660, 880, 300))
    wide("beach.png", ep17.TITLE + "!", "bubbs", [("1f3f0", 1430, 560, 270, 8), ("1f980", 480, 560, 230, -8)],
         f"{REPO}/covers/songs/{ep17.SLUG}.jpg", length="47 Min", pals=pals)
    tallc("beach.png", ep17.TITLE + "!", "bubbs", [("1f3f0", 850, 760, 230, 8), ("1f980", 210, 560, 220, -8)],
          f"{REPO}/covers/tall/ep17-bubbs-at-the-beach.jpg", sub="Sea Songs \u2022 Episode 17",
          pals=(("pip", 200, 1230, 260), ("tuck", 880, 1240, 240)))
    song_tiles()
