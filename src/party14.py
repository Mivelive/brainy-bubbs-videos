"""Party room for Bubbs' Birthday Party: pastel walls, rainbow bunting, balloon bunches and a cake table."""
import functools, math
from PIL import Image, ImageDraw
import render as R, show
import home13  # noqa: F401  (wrap whatever show.bg is after the home places)

_prev = show.bg
W, H = show.W, show.H
RAINBOW = [(255, 107, 107), (255, 169, 77), (255, 212, 59), (105, 219, 124), (77, 171, 247), (151, 117, 250), (247, 131, 172)]


def _emoji(im, code, cx, cy, w, ang=0):
    e = R.emoji(code).img.resize((w, w), Image.LANCZOS)
    if ang:
        e = e.rotate(ang, Image.BICUBIC, expand=True)
    im.paste(e, (int(cx - e.width / 2), int(cy - e.height / 2)), e)


@functools.lru_cache(None)
def party_bg(name):
    if name != "party":
        return _prev(name)
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(720):                                   # soft pink-to-lilac wall
        k = y / 720
        d.line([(0, y), (W, y)], fill=(int(255 - 12 * k), int(232 - 6 * k), int(243 + 8 * k)))
    for i in range(0, W + 120, 120):                       # faint polka dots
        for j in range(0, 700, 120):
            x = i + (60 if (j // 120) % 2 else 0)
            d.ellipse([x - 9, j + 40 - 9, x + 9, j + 40 + 9], fill=(255, 244, 250))
    d.rectangle([0, 720, W, H], fill=(246, 214, 170))         # warm wooden floor
    d.rectangle([0, 720, W, 738], fill=(255, 255, 255))
    for k in range(11):
        d.line([(k * 190, 738), (k * 190 - 110, H)], fill=(232, 196, 150), width=4)
    d.ellipse([260, 880, 1660, 1120], fill=(255, 190, 210))   # round party rug
    d.ellipse([340, 910, 1580, 1090], fill=(255, 206, 222))
    for row, (y0, sag) in enumerate(((205, 85), (300, 70))):  # two swags of rainbow bunting
        pts = [(x, y0 + sag * math.sin(math.pi * x / W)) for x in range(0, W + 1, 8)]
        d.line(pts, fill=(255, 255, 255), width=5)
        for n, x in enumerate(range(40 + row * 45, W, 90)):
            y = y0 + sag * math.sin(math.pi * x / W)
            c = RAINBOW[(n + row * 3) % len(RAINBOW)]
            d.polygon([(x - 30, y), (x + 30, y), (x, y + 54)], fill=c)
    # balloon bunches in the corners, a present pile and a cake table on the sides (centre stays clear)
    for (x, y, w, a) in ((120, 470, 190, -8), (230, 420, 170, 6), (90, 330, 150, -14), (1800, 470, 190, 8), (1690, 420, 170, -6), (1830, 330, 150, 14)):
        _emoji(im, "1f388", x, y, w, a)
    d.rounded_rectangle([1460, 560, 1780, 600], 16, fill=(255, 255, 255))
    d.rectangle([1490, 600, 1520, 725], fill=(230, 230, 240))
    d.rectangle([1720, 600, 1750, 725], fill=(230, 230, 240))
    _emoji(im, "1f382", 1620, 500, 150)
    _emoji(im, "1f381", 210, 650, 140, -4)
    _emoji(im, "1f381", 330, 670, 110, 6)
    return im


show.bg = party_bg
