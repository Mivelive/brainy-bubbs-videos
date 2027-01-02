"""Episode 15 (Bubbs' Busy Day) cover tiles: wide YouTube thumbnail, tall IG/TikTok cover, and a wide and a tall
tile for every song clip. Every tile names the episode or song in big readable words and carries the series and
episode number (the user asked for this on every upload). Painted backgrounds, one big happy face, 1-2 props."""
import os
from PIL import Image
import render as R, show, brand, chars
import bfx4

REPO = "/home/user/brainy-bubbs-videos"
BG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "bg4")
EP = 15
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
    "good-morning-song-ep15": ("Good Morning Song", "bedroom.png", "bubbs", "2600"),
    "getting-dressed-ep15": ("Getting Dressed", "bedroom.png", "momo", "1f455"),
    "tidy-up-song-ep15": ("Tidy Up Song", "playroom.png", "pip", "1f9fa"),
    "how-do-you-feel": ("How Do You Feel?", "playroom.png", "bubbs", "2764"),
    "freeze-dance": ("Freeze Dance", "playroom.png", "pip", "1f3b5"),
    "wash-your-hands-ep15": ("Wash Your Hands", "bathroom.png", "bubbs", "1f9fc"),
    "rainbow-breakfast": ("Rainbow Breakfast", "kitchen.png", "momo", "1f353"),
    "brush-your-teeth": ("Brush Your Teeth", "bathroom.png", "pip", "1faa5"),
    "count-the-ducks": ("Count the Ducks", "park.png", "bubbs", "1f986"),
    "silly-animal-sounds": ("Silly Animal Sounds", "park.png", "tuck", "1f404"),
    "shapes-in-the-park": ("Shapes in the Park", "park.png", "bubbs", "1f7e2"),
    "little-seeds-grow": ("Little Seeds Grow", "garden.png", "bubbs", "1fab4"),
    "pitter-patter-rain": ("Pitter Patter Rain", "garden.png", "momo", "2614"),
    "sharing-is-caring": ("Sharing Is Caring", "kitchen.png", "tuck", "1f34e"),
    "potty-song": ("Potty Song", "bathroom.png", "tuck", "1f6bd"),
    "splashy-bath-time": ("Splashy Bath Time", "bathroom.png", "bubbs", "1f6c1"),
    "goodnight-friends-ep15": ("Goodnight, Friends", "night.png", "bubbs", "1f319"),
    "days-of-the-week": ("Days of the Week", "bedroom.png", "momo", "1f4c5"),
    "abc-blocks": ("ABC Blocks", "playroom.png", "pip", "1f524"),
    "please-and-thank-you": ("Please and Thank You", "kitchen.png", "tuck", "2764"),
    "stop-look-and-listen": ("Stop, Look and Listen", "park.png", "bubbs", "1f6a6"),
    "opposites": ("Opposites", "park.png", "tuck", "1f418"),
    "my-five-senses": ("My Five Senses", "garden.png", "bubbs", "1f440"),
    "busy-bees": ("Busy Bees", "garden.png", "pip", "1f41d"),
    "ten-twinkly-stars": ("Ten Twinkly Stars", "night.png", "momo", "2b50"),
}


def song_tiles(only=None):
    for slug, (title, bgf, who, emo) in SONGS.items():
        if only and slug not in only: continue
        props = [(emo, 1480, 560, 330, 8), ("2b50", 420, 420, 160, -12)]
        wide(bgf, title, who, props, f"{REPO}/covers/songs/bubbs-and-friends-{slug}.jpg")
        tallc(bgf, title, who, [(emo, 860, 1060, 260, 8), ("2b50", 200, 520, 150, -12)],
              f"{REPO}/covers/tall/bubbs-and-friends-{slug}.jpg")


if __name__ == "__main__":
    import ep15
    pals = (("pip", 260, 880, 300), ("momo", 1660, 880, 300))
    wide("bedroom.png", ep15.TITLE + "!", "bubbs", [("1faa5", 1430, 560, 250, 10), ("1f6c1", 480, 540, 260, -8)],
         f"{REPO}/covers/songs/{ep15.SLUG}.jpg", length="50 Min", pals=pals)
    tallc("bedroom.png", ep15.TITLE + "!", "bubbs", [("1faa5", 860, 1080, 240, 10), ("1f6c1", 210, 560, 220, -8)],
          f"{REPO}/covers/tall/ep15-bubbs-busy-day.jpg", sub="Routine Songs \u2022 Episode 15",
          pals=(("pip", 200, 1230, 260), ("tuck", 880, 1240, 240)))
    song_tiles()
