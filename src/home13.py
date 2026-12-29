"""Home places for Bubbs' Busy Day: bedroom, bathroom and kitchen (drawn on top of the stock backgrounds)."""
import functools, random
from PIL import Image, ImageDraw
import render as R, show
import ep7  # noqa: F401  (registers the zoo places; we wrap whatever show.bg is now)

_prev = show.bg
W, H = show.W, show.H


def _paste_emoji(im, code, cx, cy, w):
    e = R.emoji(code).img.resize((w, w), Image.LANCZOS)
    im.paste(e, (int(cx - w / 2), int(cy - w / 2)), e)


def _window(d, x0, y0, x1, y1, sky=(150, 215, 255)):
    d.rounded_rectangle([x0, y0, x1, y1], 26, fill=(255, 255, 255))
    d.rounded_rectangle([x0 + 18, y0 + 18, x1 - 18, y1 - 18], 16, fill=sky)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.line([(cx, y0 + 18), (cx, y1 - 18)], fill=(255, 255, 255), width=12)
    d.line([(x0 + 18, cy), (x1 - 18, cy)], fill=(255, 255, 255), width=12)


@functools.lru_cache(None)
def home_bg(name):
    if name not in ("bedroom", "bathroom", "kitchen"):
        return _prev(name)
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    rnd = random.Random(name)
    if name == "bedroom":
        d.rectangle([0, 0, W, 720], fill=(214, 224, 255))
        for i in range(14):                                       # star wallpaper
            for j in range(4):
                x, y = 70 + i * 140 + (j % 2) * 70, 90 + j * 150
                d.regular_polygon((x, y, 12), 5, fill=(240, 244, 255))
        d.rectangle([0, 720, W, H], fill=(190, 150, 120))
        d.rectangle([0, 720, W, 736], fill=(255, 255, 255))
        for k in range(10):
            d.line([(k * 200, 736), (k * 200 - 120, H)], fill=(175, 135, 105), width=4)
        _window(d, 1380, 150, 1760, 520)
        d.ellipse([1580, 200, 1680, 300], fill=(255, 224, 80))     # morning sun in the window
        for x in (1360, 1780):                                      # curtains
            d.rounded_rectangle([x - 40, 120, x + 40, 560], 30, fill=(255, 150, 190))
        d.rounded_rectangle([110, 330, 190, 720], 30, fill=(150, 100, 200))      # bed: headboard, mattress, blanket, pillow
        d.rounded_rectangle([150, 520, 700, 700], 30, fill=(255, 255, 255))
        d.rounded_rectangle([160, 560, 700, 720], 30, fill=(120, 190, 255))
        for k in range(6):
            d.ellipse([200 + k * 85, 600, 240 + k * 85, 640], fill=(255, 255, 255))
        d.rounded_rectangle([190, 470, 380, 560], 40, fill=(255, 240, 200))
        d.rounded_rectangle([830, 420, 1120, 450], 10, fill=(200, 150, 110))      # shelf with a teddy and books
        _paste_emoji(im, "1f9f8", 900, 360, 110)
        for k, c in enumerate([(255, 107, 107), (77, 171, 247), (81, 207, 102)]):
            d.rounded_rectangle([980 + k * 40, 330, 1012 + k * 40, 420], 6, fill=c)
        d.rounded_rectangle([1110, 260, 1140, 420], 10, fill=(255, 212, 59))     # lamp
        d.polygon([(1060, 270), (1190, 270), (1160, 200), (1090, 200)], fill=(255, 180, 60))
    elif name == "bathroom":
        d.rectangle([0, 0, W, 720], fill=(200, 240, 240))
        for x in range(0, W, 80):                                   # tiles
            d.line([(x, 300), (x, 720)], fill=(230, 252, 252), width=4)
        for y in range(300, 720, 80):
            d.line([(0, y), (W, y)], fill=(230, 252, 252), width=4)
        d.rectangle([0, 290, W, 306], fill=(120, 200, 210))
        d.rectangle([0, 720, W, H], fill=(235, 245, 255))
        for x in range(0, W, 120):
            for y in range(736, H, 120):
                if (x // 120 + y // 120) % 2:
                    d.rectangle([x, y, x + 120, y + 120], fill=(215, 232, 250))
        d.rectangle([0, 720, W, 736], fill=(255, 255, 255))
        d.rounded_rectangle([200, 90, 520, 380], 150, fill=(255, 255, 255))      # mirror and sink
        d.rounded_rectangle([222, 112, 498, 358], 130, fill=(185, 225, 250))
        d.line([(300, 170), (360, 130)], fill=(240, 250, 255), width=14)
        d.rounded_rectangle([210, 440, 510, 500], 30, fill=(255, 255, 255))
        d.rounded_rectangle([340, 400, 380, 445], 10, fill=(190, 200, 210))
        _paste_emoji(im, "1faa5", 600, 470, 80)
        _paste_emoji(im, "1f9fc", 690, 480, 70)
        d.rounded_rectangle([1200, 450, 1860, 700], 80, fill=(255, 255, 255))   # bath full of bubbles
        d.rounded_rectangle([1230, 470, 1830, 560], 50, fill=(150, 215, 245))
        for k in range(16):
            x, y, r = 1240 + rnd.randrange(0, 580), 430 + rnd.randrange(0, 80), rnd.randrange(28, 52)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 253, 255), outline=(200, 230, 250), width=4)
        d.rounded_rectangle([1250, 690, 1290, 740], 10, fill=(190, 200, 210))
        d.rounded_rectangle([1770, 690, 1810, 740], 10, fill=(190, 200, 210))
        _paste_emoji(im, "1f986", 1700, 400, 100)
    else:  # kitchen
        d.rectangle([0, 0, W, 720], fill=(255, 240, 200))
        d.rectangle([0, 720, W, H], fill=(240, 190, 120))
        for x in range(0, W, 140):
            for y in range(736, H, 140):
                if (x // 140 + y // 140) % 2:
                    d.rectangle([x, y, x + 140, y + 140], fill=(225, 170, 100))
        d.rectangle([0, 720, W, 736], fill=(255, 255, 255))
        for k in range(4):                                         # cupboards
            x = 120 + k * 230
            d.rounded_rectangle([x, 60, x + 210, 260], 18, fill=(130, 200, 170), outline=(90, 160, 130), width=6)
            d.ellipse([x + 170, 150, x + 186, 166], fill=(255, 255, 255))
        d.rounded_rectangle([60, 480, 1100, 520], 12, fill=(255, 255, 255))     # counter
        d.rectangle([80, 520, 1080, 720], fill=(130, 200, 170))
        for k in range(4):
            d.rounded_rectangle([110 + k * 245, 545, 330 + k * 245, 700], 14, outline=(90, 160, 130), width=6)
        for k, c in enumerate(("1f34e", "1f34c", "1f95b", "1f95e")):
            _paste_emoji(im, c, 220 + k * 230, 430, 90)
        _window(d, 1220, 100, 1600, 420)
        d.rounded_rectangle([1650, 140, 1880, 720], 30, fill=(250, 250, 252), outline=(200, 205, 215), width=6)   # fridge
        d.line([(1650, 360), (1880, 360)], fill=(200, 205, 215), width=6)
        d.rounded_rectangle([1680, 240, 1696, 330], 8, fill=(200, 205, 215))
        d.rounded_rectangle([1680, 400, 1696, 520], 8, fill=(200, 205, 215))
        _paste_emoji(im, "1f9c1", 1760, 470, 70)
    return im


show.bg = home_bg
