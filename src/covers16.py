"""Episode 16 (Bubbs on the Farm) cover tiles: wide YouTube thumbnail, tall IG/TikTok cover, and a wide and a tall
tile for every song clip. Every tile names the episode or song in big readable words and carries the series and
episode number (the user asked for this on every upload). Painted backgrounds, one big happy face, 1-2 props."""
import os
from PIL import Image
import render as R, show, brand, chars
import bfx4

REPO = "/home/user/brainy-bubbs-videos"
BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "bg4")
EP = 16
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
    "welcome-to-the-farm": ("Welcome to the Farm", "farmyard.png", "bubbs", "1f404"),
    "old-macdonald-had-a-farm-ep16": ("Old MacDonald Had a Farm", "barn.png", "bubbs", "1f416"),
    "who-says-moo": ("Who Says Moo?", "barn.png", "pip", "1f404"),
    "five-little-eggs": ("Five Little Eggs", "farmyard.png", "momo", "1f424"),
    "colours-on-the-farm": ("Colours on the Farm", "farmyard.png", "bubbs", "1f308"),
    "splash-goes-the-duck": ("Splash Goes the Duck", "pond.png", "bubbs", "1f986"),
    "hop-like-a-frog": ("Hop Like a Frog", "pond.png", "pip", "1f438"),
    "big-horse-little-mouse": ("Big Horse, Little Mouse", "farmyard.png", "tuck", "1f434"),
    "feeding-time": ("Feeding Time", "barn.png", "tuck", "1f33d"),
    "mummy-and-baby": ("Mummy and Baby", "farmyard.png", "momo", "1f411"),
    "wheres-little-lambs-mummy": ("Where's Little Lamb's Mummy?", "farmyard.png", "bubbs", "1f411"),
    "pick-pick-pick": ("Pick, Pick, Pick", "vegpatch.png", "tuck", "1f34e"),
    "the-tractor-goes-chug-chug": ("The Tractor Goes Chug Chug", "vegpatch.png", "bubbs", "1f69c"),
    "buzzy-bee": ("Buzzy Bee", "vegpatch.png", "momo", "1f41d"),
    "count-the-farm-animals": ("Count the Farm Animals", "farmyard.png", "bubbs", "1f411"),
    "farm-dance-party": ("Farm Dance Party", "farmyard.png", "pip", "1f414"),
    "silly-farm-sounds": ("Silly Farm Sounds", "barn.png", "tuck", "1f416"),
    "farm-abc": ("Farm ABC", "barn.png", "bubbs", "1f524"),
    "goodnight-farm": ("Goodnight, Farm", "farmdusk.png", "bubbs", "1f319"),
    "ten-sleepy-sheep": ("Ten Sleepy Sheep", "night.png", "momo", "1f411"),
    "bye-bye-farm-friends": ("Bye Bye, Farm Friends", "night.png", "bubbs", "1f44b"),
    "five-little-ducks-ep16": ("Five Little Ducks", "pond.png", "bubbs", "1f986"),
    "mary-had-a-little-lamb-ep16": ("Mary Had a Little Lamb", "farmyard.png", "momo", "1f411"),
    "baa-baa-black-sheep-ep16": ("Baa Baa Black Sheep", "farmyard.png", "bubbs", "1f411"),
    "where-does-our-food-come-from": ("Where Does Our Food Come From?", "barn.png", "bubbs", "1f95b"),
    "splish-splash-puddles": ("Splish Splash Puddles", "farmyard.png", "momo", "1f327"),
    "the-farmer-in-the-dell": ("The Farmer in the Dell", "farmyard.png", "pip", "1f33e"),
    "hey-diddle-diddle": ("Hey Diddle Diddle", "night.png", "bubbs", "1f319"),
}


def song_tiles(only=None):
    for slug, (title, bgf, who, emo) in SONGS.items():
        if only and slug not in only: continue
        props = [(emo, 1480, 560, 330, 8), ("2b50", 420, 420, 160, -12)]
        wide(bgf, title, who, props, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tallc(bgf, title, who, [(emo, 860, 1060, 260, 8), ("2b50", 200, 520, 150, -12)],
              f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")


if __name__ == "__main__":
    import ep16
    pals = (("pip", 260, 880, 300), ("momo", 1660, 880, 300))
    wide("farmyard.png", ep16.TITLE + "!", "bubbs", [("1f404", 1430, 560, 270, 10), ("1f416", 480, 540, 250, -8)],
         f"{REPO}/covers/songs/{ep16.SLUG}.jpg", length="48 Min", pals=pals)
    tallc("farmyard.png", ep16.TITLE + "!", "bubbs", [("1f404", 860, 1080, 240, 10), ("1f986", 210, 560, 220, -8)],
          f"{REPO}/covers/tall/ep16-bubbs-on-the-farm.jpg", sub="Animal Songs \u2022 Episode 16",
          pals=(("pip", 200, 1230, 260), ("tuck", 880, 1240, 240)))
    song_tiles()
