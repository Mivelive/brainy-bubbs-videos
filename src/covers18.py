"""Episode 18 (Bubbs' Fruit Market Day) cover tiles: wide YouTube thumbnail, tall IG/TikTok cover, and a wide and a tall
tile for every song clip. Every tile names the episode or song in big readable words and carries the series and
episode number (the user asked for this on every upload). Painted backgrounds, one big happy face, 1-2 props."""
import os
from PIL import Image
import render as R, show, brand, chars
import bfx4

REPO = "/home/user/brainy-bubbs-videos"
BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "bg4")
EP = 18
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
    "rise-and-shine": ("Rise and Shine", "kitchen.png", "bubbs", "2600"),
    "whats-on-our-list": ("What's on Our List?", "kitchen.png", "bubbs", "1f4dd"),
    "off-to-the-market": ("Off to the Market", "market.png", "bubbs", "1f9fa"),
    "please-and-thank-you-at-the-shop": ("Please and Thank You at the Shop", "market.png", "momo", "2764"),
    "apples-and-bananas": ("Apples and Bananas", "market.png", "bubbs", "1f34c"),
    "fruity-colours": ("Fruity Colours", "market.png", "pip", "1f353"),
    "one-potato-two-potato": ("One Potato, Two Potato", "market.png", "tuck", "1f954"),
    "veggie-friends": ("Veggie Friends", "market.png", "bubbs", "1f955"),
    "rolling-apples": ("Rolling Apples", "market.png", "tuck", "1f34e"),
    "fruit-shapes": ("Fruit Shapes", "market.png", "momo", "1f34a"),
    "crunchy-juicy-sweet-and-sour": ("Crunchy, Juicy, Sweet and Sour", "market.png", "tuck", "1f34b"),
    "peel-the-banana": ("Peel the Banana", "market.png", "pip", "1f34c"),
    "hot-cross-buns": ("Hot Cross Buns", "market.png", "bubbs", "1f35e"),
    "pat-a-cake": ("Pat-a-Cake", "market.png", "momo", "1f370"),
    "up-in-the-tree-down-in-the-ground": ("Up in the Tree, Down in the Ground", "orchard.png", "bubbs", "1f333"),
    "pick-an-apple": ("Pick an Apple", "orchard.png", "tuck", "1f34e"),
    "five-fat-peas": ("Five Fat Peas", "vegpatch.png", "bubbs", "1fadb"),
    "wash-our-hands-before-we-eat": ("Wash Our Hands Before We Eat", "kitchen.png", "bubbs", "1f9fc"),
    "try-a-little-bite": ("Try a Little Bite", "kitchen.png", "pip", "1f966"),
    "rainbow-fruit-salad": ("Rainbow Fruit Salad", "kitchen.png", "momo", "1f963"),
    "big-watermelon-little-grape": ("Big Watermelon, Little Grape", "kitchen.png", "bubbs", "1f349"),
    "share-with-a-friend": ("Share With a Friend", "picnic.png", "momo", "1f91d"),
    "healthy-food-makes-me-strong": ("Healthy Food Makes Me Strong", "picnic.png", "bubbs", "1f4aa"),
    "fruit-and-veggie-abc": ("Fruit and Veggie ABC", "picnic.png", "bubbs", "1f524"),
    "fruit-salad-dance": ("Fruit Salad Dance", "picnic.png", "pip", "1f34d"),
    "goodnight-garden": ("Goodnight, Garden", "night.png", "bubbs", "1f319"),
    "bye-bye-fruity-friends": ("Bye Bye, Fruity Friends", "night.png", "bubbs", "1f44b"),
    "ten-juicy-oranges": ("Ten Juicy Oranges", "market.png", "pip", "1f34a"),
    "plant-a-little-seed": ("Plant a Little Seed", "orchard.png", "bubbs", "1f331"),
    "guess-the-fruit": ("Guess the Fruit", "kitchen.png", "tuck", "1f9fa"),
    "tidy-up-the-picnic": ("Tidy Up the Picnic", "picnic.png", "bubbs", "1f91d"),
}


def song_tiles(only=None):
    for slug, (title, bgf, who, emo) in SONGS.items():
        if only and slug not in only: continue
        props = [(emo, 1480, 560, 330, 8), ("2b50", 420, 420, 160, -12)]
        wide(bgf, title, who, props, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tallc(bgf, title, who, [(emo, 860, 1060, 260, 8), ("2b50", 200, 520, 150, -12)],
              f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")


if __name__ == "__main__":
    import ep18
    pals = (("pip", 260, 880, 300), ("momo", 1660, 880, 300))
    wide("market.png", ep18.TITLE + "!", "bubbs", [("1f34e", 1430, 560, 250, 8), ("1f34c", 480, 560, 250, -8)],
         f"{REPO}/covers/songs/{ep18.SLUG}.jpg", length="47 Min", pals=pals)
    tallc("market.png", ep18.TITLE + "!", "bubbs", [("1f34e", 850, 760, 230, 8), ("1f966", 210, 560, 220, -8)],
          f"{REPO}/covers/tall/ep18-bubbs-fruit-market-day.jpg", sub="Fruit & Veg Songs \u2022 Episode 18",
          pals=(("pip", 200, 1230, 260), ("tuck", 880, 1240, 240)))
    song_tiles()
