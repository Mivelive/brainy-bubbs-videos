"""Sunny Bay Rescue Crew: places (static painted backgrounds + living overlays) and vehicles."""
import math, random, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render as R

W, H = 1920, 1080
S = 2


def _grad(c0, c1, h=H, w=W, stops=None):
    cols = [np.array(R.rgb(c), float) for c in ([c0, c1] if stops is None else stops)]
    g = np.linspace(0, 1, h)
    seg = len(cols) - 1
    out = np.zeros((h, 3))
    for i in range(seg):
        m = (g >= i / seg) & (g <= (i + 1) / seg)
        k = ((g[m] - i / seg) * seg)[:, None]
        out[m] = cols[i] * (1 - k) + cols[i + 1] * k
    return Image.fromarray(np.broadcast_to(out[:, None, :].astype(np.uint8), (h, w, 3)).copy(), "RGB").convert("RGBA")


class Pen:
    def __init__(self, w=W, h=H):
        self.im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        self.size = (w, h)

    def E(self, x0, y0, x1, y1, f, o=None, w=0):
        self.d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], fill=f, outline=o, width=w * S)

    def RR(self, x0, y0, x1, y1, r, f, o=None, w=0):
        self.d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], r * S, fill=f, outline=o, width=w * S)

    def P(self, pts, f, o=None, w=0):
        self.d.polygon([(x * S, y * S) for x, y in pts], fill=f, outline=o, width=w * S)

    def L(self, pts, f, w):
        self.d.line([(x * S, y * S) for x, y in pts], fill=f, width=w * S, joint="curve")

    def R(self, x0, y0, x1, y1, f):
        self.d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=f)

    def arc(self, box, a0, a1, f, w):
        self.d.arc([v * S for v in box], a0, a1, fill=f, width=w * S)

    def out(self):
        return self.im.resize(self.size, Image.LANCZOS)


def C(h, a=255):
    return R.rgb(h) + (a,)


def cloud(p, cx, cy, sc=1.0, col=(255, 255, 255, 235)):
    for dx, dy, r in ((-90, 10, 55), (-35, -25, 70), (40, -15, 62), (95, 12, 48), (0, 22, 60)):
        p.E(cx + dx * sc - r * sc, cy + dy * sc - r * sc, cx + dx * sc + r * sc, cy + dy * sc + r * sc, col)


def flowers(p, rnd, n, y0, y1):
    for _ in range(n):
        x, y = rnd.randrange(30, W - 30), rnd.randrange(y0, y1)
        c = C(rnd.choice(["#ff7eb6", "#ffd23f", "#ffffff", "#ff8a5b", "#b28dff"]))
        for a in range(5):
            p.E(x + 11 * math.cos(a * 1.257) - 8, y + 11 * math.sin(a * 1.257) - 8, x + 11 * math.cos(a * 1.257) + 8, y + 11 * math.sin(a * 1.257) + 8, c)
        p.E(x - 6, y - 6, x + 6, y + 6, (255, 200, 40, 255))


def lighthouse(p, x, base, top, night=False):
    """Crew HQ: a striped lighthouse with a big round crew door."""
    wb, wt = 170, 110
    n = 6
    for i in range(n):
        y0 = base - (base - top) * i / n
        y1 = base - (base - top) * (i + 1) / n
        k0, k1 = i / n, (i + 1) / n
        a0, a1 = wb + (wt - wb) * k0, wb + (wt - wb) * k1
        col = C("#e84a5f") if i % 2 == 0 else C("#fff8ef")
        if night:
            col = tuple(int(c * .55) for c in col[:3]) + (255,)
        p.P([(x - a0, y0), (x + a0, y0), (x + a1, y1), (x - a1, y1)], col)
    p.RR(x - wt - 30, top - 28, x + wt + 30, top + 4, 10, C("#3a2e5a"))                 # gallery
    for k in range(-4, 5):
        p.R(x + k * 30 - 3, top - 70, x + k * 30 + 3, top - 28, C("#3a2e5a"))
    p.R(x - wt - 30, top - 74, x + wt + 30, top - 64, C("#3a2e5a"))
    p.RR(x - 78, top - 190, x + 78, top - 28, 16, C("#bfefff") if not night else C("#ffe9a0"))  # lamp room
    for k in (-1, 0, 1):
        p.R(x + k * 40 - 3, top - 190, x + k * 40 + 3, top - 28, C("#3a2e5a"))
    p.E(x - 46, top - 150, x + 46, top - 60, C("#ffd23f"))
    p.P([(x - 100, top - 186), (x + 100, top - 186), (x, top - 290)], C("#e84a5f"))
    p.E(x - 18, top - 312, x + 18, top - 276, C("#ffd23f"))
    p.E(x - 118, base - 260, x + 118, base + 10, C("#1aa6b7"), C("#3a2e5a"), 8)           # crew door
    p.E(x - 88, base - 230, x + 88, base - 20, C("#40c4d6"))
    star(p, x, base - 125, 60, C("#ffd23f"), C("#d99a14"), 5)
    for yy in (top + 150,):
        p.RR(x - 34, yy, x + 34, yy + 70, 30, C("#bfefff") if not night else C("#ffe9a0"), C("#3a2e5a"), 6)


def star(p, cx, cy, r, f, o=None, w=0):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * .45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    p.P(pts, f, o, w)


def house(p, x, y, w, h, wall, roof, door="#7a4b2a"):
    p.RR(x, y, x + w, y + h, 12, C(wall))
    p.P([(x - 20, y + 8), (x + w / 2, y - h * .55), (x + w + 20, y + 8)], C(roof))
    p.RR(x + w / 2 - 30, y + h - 90, x + w / 2 + 30, y + h, 14, C(door))
    for wx in (x + 22, x + w - 72):
        p.RR(wx, y + 30, wx + 50, y + 80, 8, C("#fff7d6"))
        p.R(wx + 23, y + 30, wx + 27, y + 80, C(wall))
        p.RR(wx - 6, y + 80, wx + 56, y + 96, 6, C("#8fd96b"))
        for i in range(3):
            p.E(wx + i * 20, y + 74, wx + i * 20 + 14, y + 88, C(["#ff6fa5", "#ffd23f", "#ff8a5b"][i]))


@functools.lru_cache(None)
def bg(name):
    rnd = random.Random(name)
    night = name in ("party",)
    if name in ("hq", "party"):
        im = _grad(None, None, stops=["#141a52", "#3d4bb0", "#6c5bd0"] if night else ["#5cc3ff", "#a8e2ff", "#e3f7ff"])
        p = Pen()
        if night:
            for _ in range(160):
                x, y, r = rnd.randrange(W), rnd.randrange(560), rnd.choice([2, 2, 3, 4])
                p.E(x - r, y - r, x + r, y + r, (255, 255, 230, rnd.randrange(120, 255)))
            p.E(250, 120, 400, 270, C("#fff4c2"))
            p.E(290, 105, 430, 245, C("#141a52"))
        if not night:
            for cx, cy, sc in ((330, 150, 1.2), (820, 260, .9), (1150, 120, 1.0)):
                cloud(p, cx, cy, sc)
        p.R(0, 540, W, 800, C("#2f8fd6") if not night else C("#24306e"))                        # sea
        p.R(0, 540, W, 566, C("#64b9f0") if not night else C("#33418a"))
        p.E(80, 470, 420, 600, C("#7fcf73") if not night else C("#2a5a4a"))                    # little island
        p.RR(230, 420, 250, 520, 6, C("#9a6a40"))
        p.E(160, 380, 330, 450, C("#4caf50") if not night else C("#215040"))
        p.E(1000, 470, 2300, 1200, C("#8fdc6a") if not night else C("#2c6a50"))               # cliff hill
        p.E(1080, 520, 2400, 1250, C("#77c955") if not night else C("#24584a"))
        for i in range(9):                                                                     # dock
            p.R(120 + i * 70, 740, 136 + i * 70, 820, C("#7a4b2a"))
        p.RR(90, 720, 760, 752, 8, C("#b07a48"))
        lighthouse(p, 1500, 790, 250, night)
        p.E(-300, 780, 2220, 1500, C("#9be07a") if not night else C("#2e7055"))                 # front lawn
        p.E(-100, 800, 2020, 1500, C("#86d466") if not night else C("#286248"))
        if not night:
            flowers(p, rnd, 26, 960, 1070)
        im.alpha_composite(p.out())
        return im.convert("RGB")
    if name == "hqin":
        im = _grad(None, None, stops=["#fff1d8", "#ffe2b8"])
        p = Pen()
        for i in range(-1, 14):                                                                # wall stripes
            p.R(i * 150, 0, i * 150 + 60, 720, (255, 255, 255, 60))
        for x in (170, 1750):                                                                  # portholes
            p.E(x - 120, 190, x + 120, 430, C("#3a2e5a"))
            p.E(x - 100, 210, x + 100, 410, C("#7fd3ff"))
            p.R(x - 100, 330, x + 100, 410, C("#2f8fd6"))
            p.E(x - 60, 230, x - 20, 270, (255, 255, 255, 160))
        p.RR(450, 70, 1470, 600, 40, C("#3a2e5a"))                                             # big screen
        p.RR(480, 100, 1440, 570, 26, C("#1d1b54"))
        for k, c in enumerate(["#1aa6b7", "#ff7a1a", "#8a63d2", "#c0782e"]):                    # crew lights
            p.E(560 + k * 70, 610, 600 + k * 70, 650, C(c))
        p.RR(1180, 612, 1400, 648, 18, C("#e84a5f"))
        p.R(0, 720, W, H, C("#5ab0d6"))
        p.R(0, 720, W, 736, C("#ffffff"))
        for i in range(0, W, 120):
            p.R(i, 736, i + 4, H, (255, 255, 255, 70))
        p.E(310, 860, 1610, 1120, C("#1aa6b7"))
        p.E(370, 885, 1550, 1095, C("#40c4d6"))
        star(p, 960, 990, 70, C("#ffd23f"))
        im.alpha_composite(p.out())
        return im.convert("RGB")
    if name == "town":
        im = _grad(None, None, stops=["#62c6ff", "#bfe9ff", "#eafaff"])
        p = Pen()
        for cx, cy, sc in ((220, 140, 1.1), (760, 230, .9), (1180, 120, .8)):
            cloud(p, cx, cy, sc)
        p.E(1620, 110, 1800, 290, (255, 236, 130, 110))
        p.E(1645, 135, 1775, 265, C("#ffe050"))
        p.E(-300, 520, 900, 1100, C("#b4e88a"))
        p.E(600, 480, 2300, 1100, C("#a6e070"))
        houses = [(40, 470, 220, 250, "#ff9aa2", "#d9534f"), (300, 430, 240, 290, "#ffd97a", "#5b8def"), (580, 480, 210, 240, "#b5ead7", "#e07a5f"),
                  (830, 450, 230, 270, "#c7ceea", "#ff8a5b"), (1100, 490, 200, 230, "#ffdac1", "#4caf50")]
        for x, y, w, h, wl, rf in houses:
            house(p, x, y, w, h, wl, rf)
        for i in range(5):                                                                     # bunting
            x0, x1 = 40 + i * 260, 300 + i * 260
            for k in range(6):
                fx = x0 + (x1 - x0) * (k + .5) / 6
                fy = 420 + 30 * math.sin(math.pi * (k + .5) / 6)
                p.P([(fx - 16, fy), (fx + 16, fy), (fx, fy + 34)], C(R.PAL[(i + k) % 10]))
            p.arc([x0, 380, x1, 460], 0, 180, C("#7a6a8a"), 3)
        tx = 1560                                                                              # the big oak
        p.P([(tx - 70, 800), (tx - 40, 420), (tx + 40, 420), (tx + 80, 800)], C("#8a5a34"))
        p.L([(tx - 20, 520), (tx - 170, 420)], C("#8a5a34"), 34)
        p.L([(tx + 20, 470), (tx + 190, 380)], C("#8a5a34"), 30)
        for ox, oy, r in ((0, 260, 230), (-200, 330, 160), (200, 300, 170), (-110, 150, 150), (130, 140, 150), (0, 90, 120)):
            p.E(tx + ox - r, oy - r, tx + ox + r, oy + r, C("#3f9e4a"))
        for ox, oy, r in ((-60, 230, 120), (90, 210, 110), (-170, 300, 80), (180, 330, 80)):
            p.E(tx + ox - r, oy - r, tx + ox + r, oy + r, C("#55b85a"))
        for _ in range(18):
            x, y = tx + rnd.randrange(-260, 260), rnd.randrange(90, 470)
            p.E(x - 12, y - 12, x + 12, y + 12, C("#ff6b6b"))
        p.E(-300, 760, 2220, 1500, C("#9be07a"))
        p.E(-100, 790, 2020, 1500, C("#86d466"))
        p.P([(820, 1080), (1100, 1080), (1010, 790), (930, 790)], C("#f3dcae"))
        flowers(p, rnd, 30, 940, 1070)
        im.alpha_composite(p.out())
        return im.convert("RGB")
    if name == "valley":
        im = _grad(None, None, stops=["#6ccbff", "#c4ecff", "#f1fbff"])
        p = Pen()
        for x, h, c in ((150, 330, "#b9c6e8"), (520, 420, "#a6b5e0"), (980, 360, "#b9c6e8"), (1400, 450, "#a6b5e0"), (1780, 340, "#b9c6e8")):
            p.P([(x - 330, 640), (x, 640 - h), (x + 330, 640)], C(c))
            p.P([(x - 70, 640 - h + 70), (x, 640 - h), (x + 70, 640 - h + 70), (x + 30, 640 - h + 90), (x - 30, 640 - h + 85)], C("#ffffff"))
        p.R(700, 560, 1220, H, C("#5aa7d8"))                                                  # gorge + river
        p.P([(920, 300), (1000, 300), (1030, 660), (890, 660)], C("#bfe8ff"))                  # waterfall
        p.E(840, 620, 1080, 700, (255, 255, 255, 220))
        p.R(720, 860, 1200, H, C("#3b8fd0"))
        for side in (0, 1):                                                                    # cliffs
            if side == 0:
                p.P([(0, 700), (720, 700), (760, 760), (700, 900), (740, 1080), (0, 1080)], C("#a8784a"))
                p.P([(0, 700), (720, 700), (740, 730), (0, 740)], C("#7fcf5a"))
            else:
                p.P([(1920, 700), (1200, 700), (1160, 760), (1220, 900), (1180, 1080), (1920, 1080)], C("#a8784a"))
                p.P([(1920, 700), (1200, 700), (1180, 730), (1920, 740)], C("#7fcf5a"))
        for i in range(12):
            y = 770 + i * 26
            p.R(0 if True else 0, y, 700 - (i % 3) * 20, y + 4, (140, 96, 60, 255))
        p.R(0, 740, 720, H, C("#8fd96b"))
        p.R(1200, 740, W, H, C("#8fd96b"))
        p.R(0, 740, 720, 760, C("#7fcf5a"))
        p.R(1200, 740, W, 760, C("#7fcf5a"))
        for x in (690, 1230):                                                                  # bridge posts
            p.RR(x - 18, 640, x + 18, 760, 8, C("#8a5a34"))
            p.E(x - 22, 628, x + 22, 660, C("#a8784a"))
        flowers(p, rnd, 10, 960, 1070)
        im.alpha_composite(p.out())
        return im.convert("RGB")
    if name == "bay":
        im = _grad(None, None, stops=["#5a4fb0", "#e86f9a", "#ffb36b", "#ffe2a8"])
        p = Pen()
        p.E(860, 360, 1060, 560, C("#fff0a0"))
        p.R(0, 500, W, 860, C("#e3809c"))
        p.R(0, 500, W, 520, C("#f7a7b4"))
        for i in range(10):
            p.R(800 + (i % 3) * 30, 530 + i * 30, 1120 - (i % 3) * 30, 540 + i * 30, (255, 236, 160, 150))
        p.E(1500, 450, 1900, 560, C("#6a4a8c"))
        p.R(1700, 330, 1740, 470, C("#6a4a8c"))
        p.P([(1690, 330), (1750, 330), (1720, 290)], C("#6a4a8c"))
        for i in range(7):                                                                     # little jetty
            p.R(60 + i * 60, 760, 74 + i * 60, 860, C("#6b3f2a"))
        p.RR(40, 740, 470, 770, 8, C("#9a6a44"))
        p.E(-300, 830, 2220, 1500, C("#6fae5a"))
        p.E(-100, 860, 2020, 1500, C("#5e9e4e"))
        for _ in range(60):                                                                    # reeds
            x = rnd.choice([rnd.randrange(0, 600), rnd.randrange(1350, W)])
            h = rnd.randrange(90, 220)
            p.L([(x, 900), (x + rnd.randrange(-12, 12), 900 - h)], C("#3f7a3a"), 7)
            if rnd.random() < .4:
                p.RR(x - 8, 900 - h - 10, x + 8, 900 - h + 40, 8, C("#7a4b2a"))
        im.alpha_composite(p.out())
        return im.convert("RGB")
    if name == "road":
        return _grad(None, None, stops=["#62c6ff", "#bfe9ff", "#eafaff"]).convert("RGB")
    if name == "sky":
        return _grad(None, None, stops=["#3eaaf5", "#8fd3ff", "#d6f1ff"]).convert("RGB")
    raise KeyError(name)


# ------------------------------------------------------------------ scrolling strips for travel scenes
@functools.lru_cache(None)
def strip(kind):
    w = W * 2
    p = Pen(w, H)
    rnd = random.Random(kind)
    if kind == "far":
        for i in range(9):
            x = i * w / 8
            p.E(x - 420, 520, x + 420, 900, C("#b4e88a" if i % 2 else "#a6e070"))
        for i in range(8):
            x = i * w / 8 + 200
            house(p, x, 560, 140, 150, R.PAL[i % 10], ["#d9534f", "#5b8def", "#e07a5f"][i % 3])
    elif kind == "near":
        for i in range(10):
            x = i * w / 10 + 90
            p.RR(x - 18, 560, x + 18, 760, 10, C("#8a5a34"))
            for ox, oy, r in ((0, 520, 90), (-60, 570, 65), (60, 570, 65)):
                p.E(x + ox - r, oy - r, x + ox + r, oy + r, C("#4caf50" if i % 2 else "#3f9e4a"))
        p.R(0, 740, w, H, C("#86d466"))
        p.R(0, 800, w, 940, C("#8c8fa8"))
        p.R(0, 800, w, 812, C("#ffffff"))
        p.R(0, 928, w, 940, C("#ffffff"))
        for x in range(40, w, 240):
            p.RR(x, 864, x + 120, 878, 6, C("#ffe066"))
        flowers(p, rnd, 0, 960, 1070)
        for _ in range(50):
            x, y = rnd.randrange(30, w - 30), rnd.randrange(960, 1070)
            c = C(rnd.choice(["#ff7eb6", "#ffd23f", "#ffffff", "#ff8a5b", "#b28dff"]))
            p.E(x - 9, y - 9, x + 9, y + 9, c)
    elif kind == "clouds":
        for i in range(7):
            cloud(p, i * w / 7 + rnd.randrange(0, 200), rnd.randrange(120, 760), rnd.uniform(.8, 1.6))
    return p.out()


def scroll(frame, kind, x):
    s = strip(kind)
    w = s.width
    x = int(x) % w
    frame.paste(s, (-x, 0), s)
    frame.paste(s, (w - x, 0), s)


# ------------------------------------------------------------------ living overlays
@functools.lru_cache(None)
def _cloudspr(i):
    p = Pen(420, 220)
    cloud(p, 210, 120, 1.25)
    return R.Spr(p.out())


@functools.lru_cache(None)
def _fog(level):
    rnd = random.Random(3)
    im = Image.new("RGBA", (W * 2 // 4, H // 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for _ in range(70):
        x, y, r = rnd.randrange(0, W * 2 // 4), rnd.randrange(60, H // 4), rnd.randrange(40, 110)
        d.ellipse([x - r * 1.6, y - r * .6, x + r * 1.6, y + r * .6], fill=(255, 250, 255, int(150 * level)))
    im = im.filter(ImageFilter.GaussianBlur(14)).resize((W * 2, H), Image.BILINEAR)
    return im


def fog(frame, t, level):
    if level <= .02:
        return
    lv = round(min(1, level) * 10) / 10
    f = _fog(lv)
    x = int(t * 30) % W
    frame.paste(f, (-x, 0), f)


def living(frame, name, t, alarm=False):
    d = ImageDraw.Draw(frame)
    if name in ("valley",):
        for i in range(3):
            x = (i * 760 + t * (14 + i * 5)) % (W + 500) - 250
            R.put(frame, _cloudspr(0), x, 110 + i * 95, 360 - i * 50)
    if name in ("hq", "party"):
        for i in range(12):                                                    # wave glints
            x = (i * 167 + t * 22 * (1 if i % 2 else -1)) % 900
            y = 600 + (i % 4) * 45 + 5 * math.sin(t * 2 + i)
            d.line([(x, y), (x + 50, y)], fill=(220, 244, 255) if name == "hq" else (110, 130, 210), width=5)
        g = .5 + .5 * math.sin(t * 2.4)
        lx, ly = 1500, 145
        rad = 60 + 14 * g
        glow = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
        ImageDraw.Draw(glow).ellipse([150 - rad, 150 - rad, 150 + rad, 150 + rad], fill=(255, 240, 140, int(70 + 60 * g)))
        frame.paste(glow, (lx - 150, ly - 150), glow)
        if name == "hq":
            for i in range(3):                                                 # gulls
                gx = (i * 520 + t * 60) % (W + 300) - 150
                gy = 260 + i * 50 + 18 * math.sin(t * 1.3 + i)
                fl = 14 * math.sin(t * 7 + i)
                d.line([(gx - 26, gy - fl), (gx, gy), (gx + 26, gy - fl)], fill=(90, 90, 120), width=5, joint="curve")
    if alarm:
        a = (t * 4) % (2 * math.pi)
        beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(beam)
        cx, cy = (1500, 145) if name == "hq" else (960, 40)
        for k in (0, math.pi):
            aa = a + k
            bd.polygon([(cx, cy), (cx + 2400 * math.cos(aa - .12), cy + 2400 * math.sin(aa - .12)), (cx + 2400 * math.cos(aa + .12), cy + 2400 * math.sin(aa + .12))],
                       fill=(255, 60, 60, 46))
        frame.paste(beam, (0, 0), beam)
        if name == "hqin":
            on = int(t * 4) % 2
            d.ellipse([920, 6, 1000, 70], fill=(255, 60, 60) if on else (160, 40, 40))


def fireworks(frame, t, seed=0):
    d = ImageDraw.Draw(frame)
    rnd = random.Random(seed)
    for i in range(6):
        per = rnd.uniform(2.2, 3.4)
        ph = (t + rnd.uniform(0, per)) % per
        cx, cy = rnd.randrange(200, 1720), rnd.randrange(120, 420)
        col = R.rgb(R.PAL[i % 10])
        if ph < 1.4:
            r = 40 + 220 * (ph / 1.4) ** .5
            a = max(0, 1 - ph / 1.4)
            for k in range(16):
                ang = k / 16 * 2 * math.pi
                x, y = cx + r * math.cos(ang), cy + r * math.sin(ang) + 40 * ph * ph
                rr = 7 * a + 2
                d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=tuple(int(c * (.4 + .6 * a)) for c in col))


def lanterns(frame, t):
    d = ImageDraw.Draw(frame)
    for row in range(2):
        y0 = 200 + row * 160
        pts = [(x, y0 + 50 * math.sin(math.pi * ((x % 960) / 960))) for x in range(0, W + 1, 40)]
        d.line(pts, fill=(60, 50, 90), width=4)
        for i in range(12):
            x = i * 165 + 60 + row * 80
            y = y0 + 50 * math.sin(math.pi * ((x % 960) / 960)) + 30
            c = R.rgb(R.PAL[(i + row * 3) % 10])
            g = .75 + .25 * math.sin(t * 3 + i)
            d.ellipse([x - 26, y - 30, x + 26, y + 30], fill=tuple(int(cc * g) for cc in c))
            d.ellipse([x - 12, y - 16, x + 4, y], fill=(255, 255, 255))


# ------------------------------------------------------------------ vehicles
@functools.lru_cache(None)
def vehicle(kind, lights=0):
    p = Pen(760, 420)
    if kind in ("boat", "boatcar"):          # Ollie's Wave Runner (wheels pop out on land)
        p.P([(30, 210), (730, 210), (650, 380), (110, 380)], C("#1aa6b7"), C("#0c6e82"), 8)
        p.R(40, 250, 720, 278, C("#ffffff"))
        star(p, 380, 320, 42, C("#ffd23f"), C("#d99a14"), 4)
        for x in (180, 580):
            p.E(x - 34, 296, x + 34, 344, C("#ff7a1a"), C("#ffffff"), 8)
        p.RR(250, 70, 520, 214, 26, C("#ffffff"), C("#9fb8c8"), 6)
        p.RR(280, 92, 490, 160, 16, C("#9fe3ff"))
        p.R(500, 20, 508, 80, C("#3a2e5a"))
        p.P([(508, 22), (580, 40), (508, 58)], C("#e84a5f"))
        p.E(520, 40, 560, 76, C("#ff4040") if lights else C("#a03030"))
        if kind == "boatcar":
            for x in (190, 570):
                p.E(x - 62, 320, x + 62, 416, C("#2b2b3a"))
                p.E(x - 30, 344, x + 30, 392, C("#1aa6b7"))
    elif kind == "buggy":                    # Fizz's Fix-It Buggy
        p.RR(70, 170, 690, 320, 50, C("#ff7a1a"), C("#c85410"), 8)
        p.RR(110, 190, 300, 260, 20, C("#9fe3ff"))
        p.RR(420, 110, 650, 200, 16, C("#8a63d2"), C("#5a3aa0"), 6)        # toolbox
        p.RR(500, 92, 570, 120, 10, C("#ffd23f"))
        p.L([(440, 100), (640, 30)], C("#bfc6d6"), 14)                     # ladder rails
        p.L([(460, 120), (660, 50)], C("#bfc6d6"), 14)
        for k in range(5):
            x = 460 + k * 40
            p.L([(x - 10, 106 - k * 14), (x + 6, 124 - k * 14)], C("#bfc6d6"), 8)
        p.E(640, 200, 690, 250, C("#fff3a0") if not lights else C("#ffffff"))
        for x in (190, 570):
            p.E(x - 85, 260, x + 85, 410, C("#2b2b3a"))
            p.E(x - 45, 300, x + 45, 370, C("#8a63d2"))
            p.E(x - 15, 320, x + 15, 350, C("#ffd23f"))
    elif kind == "digger":                   # Bramble's Big Scoop
        p.RR(40, 300, 560, 410, 50, C("#3a3a4a"))
        for x in range(90, 540, 70):
            p.E(x - 28, 330, x + 28, 386, C("#6a6a7a"))
        p.RR(60, 170, 540, 310, 30, C("#ffcd32"), C("#d29a14"), 8)
        p.RR(130, 60, 340, 190, 24, C("#46aa5a"), C("#2c7a40"), 6)
        p.RR(160, 84, 310, 150, 14, C("#9fe3ff"))
        p.L([(520, 220), (640, 120), (720, 220)], C("#ffcd32"), 34)
        p.P([(660, 220), (750, 210), (740, 300), (650, 290)], C("#9aa0b0"), C("#5a5f70"), 6)
        p.E(150, 30, 190, 70, C("#ff4040") if lights else C("#a03030"))
    return R.Spr(p.out())


