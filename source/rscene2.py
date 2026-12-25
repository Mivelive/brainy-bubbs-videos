"""Sunny Bay Rescue Crew: new places for Episode 2 (farm, snowy mountain, forest, beach, rainy town)
plus livelier backgrounds everywhere: drifting butterflies, falling snow and leaves, rolling surf, rain."""
import math, random, functools
from PIL import Image, ImageDraw
import rscene as SC, render as R

W, H = SC.W, SC.H
C, Pen, cloud, flowers, house = SC.C, SC.Pen, SC.cloud, SC.flowers, SC.house
_orig_bg, _orig_living = SC.bg, SC.living


def _pine(p, x, base, h, col="#2f8a57", snow=False):
    p.RR(x - 14, base - 40, x + 14, base, 4, C("#7a4b2a"))
    for k in range(3):
        y1 = base - 30 - k * h * .26
        w = h * (.42 - k * .1)
        p.P([(x - w, y1), (x + w, y1), (x, y1 - h * .42)], C(col))
        if snow:
            p.P([(x - w * .45, y1 - h * .42 * .55), (x + w * .45, y1 - h * .42 * .55), (x, y1 - h * .42)], C("#ffffff"))


def _tree(p, x, base, r, leaf="#3f9e4a", leaf2="#55b85a"):
    p.P([(x - 34, base), (x - 20, base - r * 1.6), (x + 20, base - r * 1.6), (x + 38, base)], C("#8a5a34"))
    for ox, oy, rr in ((0, -2.0, 1.0), (-.8, -1.6, .75), (.8, -1.65, .75), (0, -2.6, .7)):
        p.E(x + ox * r - rr * r, base + oy * r - rr * r, x + ox * r + rr * r, base + oy * r + rr * r, C(leaf))
    for ox, oy, rr in ((-.3, -2.2, .45), (.4, -1.9, .4)):
        p.E(x + ox * r - rr * r, base + oy * r - rr * r, x + ox * r + rr * r, base + oy * r + rr * r, C(leaf2))


@functools.lru_cache(None)
def bg(name):
    rnd = random.Random(name)
    if name == "farm":
        im = SC._grad(None, None, stops=["#5fc4ff", "#b8e8ff", "#f2fbff"])
        p = Pen()
        for cx, cy, sc in ((260, 150, 1.0), (900, 110, .8), (1500, 180, 1.1)):
            cloud(p, cx, cy, sc)
        p.E(1700, 70, 1860, 230, C("#ffe050"))
        p.E(-400, 470, 1100, 900, C("#a9df78"))
        p.E(700, 440, 2400, 900, C("#9bd66a"))
        for i in range(9):                                                                     # crop rows
            y = 560 + i * 22
            p.L([(1180, y), (1920, y + 40)], C("#7fbf4f"), 6)
        bx = 380                                                                               # red barn
        p.R(bx - 230, 380, bx + 230, 760, C("#d9433f"))
        p.P([(bx - 260, 390), (bx, 230), (bx + 260, 390)], C("#a8322f"))
        p.P([(bx - 230, 392), (bx, 262), (bx + 230, 392)], C("#d9433f"))
        p.RR(bx - 90, 560, bx + 90, 760, 6, C("#fff4e6"))
        p.R(bx - 75, 575, bx + 75, 760, C("#8a2a28"))
        p.L([(bx - 75, 575), (bx + 75, 760)], C("#fff4e6"), 10)
        p.L([(bx + 75, 575), (bx - 75, 760)], C("#fff4e6"), 10)
        p.RR(bx - 50, 300, bx + 50, 380, 8, C("#fff4e6"))
        p.R(bx - 38, 312, bx + 38, 370, C("#8a2a28"))
        wx = 960                                                                               # windmill
        p.P([(wx - 50, 760), (wx - 22, 380), (wx + 22, 380), (wx + 50, 760)], C("#e8e2d6"))
        p.E(wx - 26, 360, wx + 26, 412, C("#b9b1a2"))
        for i in range(8):                                                                     # fence
            x = 640 + i * 150
            p.RR(x - 10, 740, x + 10, 860, 4, C("#f3e8d6"))
        p.R(600, 765, 1820, 782, C("#f3e8d6"))
        p.R(600, 815, 1820, 832, C("#f3e8d6"))
        p.E(1300, 840, 1700, 930, C("#8a6440"))                                               # mud puddle
        p.E(1340, 855, 1660, 915, C("#a07a50"))
        for i in range(3):                                                                     # hay bales
            x = 1540 + i * 120
            p.RR(x - 60, 640 - (i % 2) * 20, x + 60, 740 - (i % 2) * 20, 18, C("#f0c860"))
            p.L([(x - 50, 670 - (i % 2) * 20), (x + 50, 670 - (i % 2) * 20)], C("#d8a83c"), 5)
        p.E(-300, 860, 2220, 1500, C("#9be07a"))
        p.E(-100, 890, 2020, 1500, C("#86d466"))
        flowers(p, rnd, 22, 960, 1070)
        im.alpha_composite(p.out())
        return im.convert("RGB")
    if name == "snow":
        im = SC._grad(None, None, stops=["#7ec8ff", "#cdeaff", "#f4fbff"])
        p = Pen()
        for x, h, c in ((200, 520, "#c9d8f2"), (700, 640, "#b7c8ee"), (1250, 560, "#c9d8f2"), (1750, 680, "#b7c8ee")):
            p.P([(x - 420, 760), (x, 760 - h), (x + 420, 760)], C(c))
            p.P([(x - 120, 760 - h + 140), (x, 760 - h), (x + 120, 760 - h + 140), (x + 60, 760 - h + 170), (x, 760 - h + 140), (x - 60, 760 - h + 175)], C("#ffffff"))
        p.E(-200, 600, 1200, 1000, C("#eef6ff"))
        p.E(800, 560, 2300, 1000, C("#e6f1ff"))
        ledge = (1360, 470)                                                                    # rocky ledge (a kid goat gets stuck here)
        p.P([(1180, 1080), (1260, 560), (1340, 470), (1560, 470), (1620, 560), (1700, 1080)], C("#9aa4c0"))
        p.P([(1330, 470), (1570, 470), (1560, 500), (1340, 500)], C("#ffffff"))
        for x, b, h in ((120, 900, 300), (300, 880, 240), (900, 860, 260), (1060, 900, 300), (1820, 900, 280)):
            _pine(p, x, b, h, "#2f8a57", snow=True)
        p.E(-300, 860, 2220, 1500, C("#ffffff"))
        p.E(-100, 900, 2020, 1500, C("#f1f7ff"))
        for _ in range(26):
            x, y = rnd.randrange(W), rnd.randrange(930, 1070)
            p.E(x - 30, y - 8, x + 30, y + 8, (210, 228, 255, 160))
        im.alpha_composite(p.out())
        return im.convert("RGB")
    if name == "forest":
        im = SC._grad(None, None, stops=["#8fd6ff", "#cdeedf", "#e9f8e6"])
        p = Pen()
        for i in range(9):                                                                     # far trees
            _pine(p, 60 + i * 230, 700, 300 + (i % 3) * 60, "#7fbf8a")
        p.E(-300, 600, 2220, 1100, C("#8ed06a"))
        p.P([(1000, 1080), (1150, 620), (1260, 620), (1500, 1080)], C("#6cc0ec"))              # stream
        p.P([(1180, 640), (1240, 640), (1290, 1080), (1150, 1080)], C("#a6dcf7"))
        tx = 560                                                                               # the nest tree
        p.P([(tx - 80, 900), (tx - 50, 240), (tx + 50, 240), (tx + 90, 900)], C("#8a5a34"))
        p.L([(tx + 20, 360), (tx + 260, 260)], C("#8a5a34"), 32)
        p.L([(tx - 20, 450), (tx - 230, 360)], C("#8a5a34"), 28)
        for ox, oy, r in ((0, 160, 240), (-220, 240, 170), (230, 200, 170), (-100, 70, 150), (130, 60, 150)):
            p.E(tx + ox - r, oy - r, tx + ox + r, oy + r, C("#3f9e4a"))
        for ox, oy, r in ((-70, 150, 110), (100, 130, 100)):
            p.E(tx + ox - r, oy - r, tx + ox + r, oy + r, C("#55b85a"))
        _tree(p, 1700, 880, 150)
        _tree(p, 140, 900, 120, "#4aa556", "#63c06a")
        for _ in range(9):                                                                     # mushrooms
            x, y = rnd.randrange(80, 1000), rnd.randrange(920, 1040)
            p.RR(x - 8, y - 30, x + 8, y, 4, C("#fff4e6"))
            p.P([(x - 30, y - 26), (x + 30, y - 26), (x, y - 56)], C("#e8504a"))
        p.E(-300, 880, 2220, 1500, C("#8fd96b"))
        p.E(-100, 905, 2020, 1500, C("#7fcf5a"))
        flowers(p, rnd, 18, 960, 1070)
        im.alpha_composite(p.out())
        return im.convert("RGB")
    if name == "beach":
        im = SC._grad(None, None, stops=["#3fb6ff", "#9fdcff", "#e9f8ff"])
        p = Pen()
        for cx, cy, sc in ((300, 140, 1.0), (1000, 210, .8), (1600, 120, 1.0)):
            cloud(p, cx, cy, sc)
        p.E(1650, 60, 1810, 220, C("#ffe050"))
        p.R(0, 470, W, 720, C("#1f9fe0"))
        p.R(0, 470, W, 490, C("#6cc9f5"))
        p.E(-400, 640, 2320, 1500, C("#f6dca0"))
        p.E(-200, 680, 2120, 1500, C("#f9e6b6"))
        for x in (180, 1780):                                                                  # palm trees
            p.L([(x, 900), (x + 30, 650), (x + 10, 420)], C("#a8784a"), 34)
            for a in range(6):
                aa = -math.pi / 2 + (a - 2.5) * .55
                p.L([(x + 10, 420), (x + 10 + 230 * math.cos(aa + .5), 420 + 120 * math.sin(aa + .5) + 60)], C("#2f9e4a"), 30)
            for k in range(3):
                p.E(x - 10 + k * 24, 420, x + 20 + k * 24, 450, C("#8a5a34"))
        p.RR(1180, 760, 1440, 880, 12, C("#e6c478"))                                         # sandcastle
        for k in range(3):
            p.R(1180 + k * 100, 700, 1240 + k * 100, 770, C("#e6c478"))
        p.P([(1295, 620), (1325, 620), (1325, 680), (1295, 680)], C("#e6c478"))
        p.P([(1325, 620), (1380, 640), (1325, 660)], C("#ff6b6b"))
        for _ in range(24):                                                                    # shells + stones
            x, y = rnd.randrange(W), rnd.randrange(900, 1070)
            p.E(x - 14, y - 9, x + 14, y + 9, C(rnd.choice(["#ffb3c6", "#fff4e6", "#ffd6a5", "#cdb4db"])))
        im.alpha_composite(p.out())
        return im.convert("RGB")
    if name == "townrain":
        im = Image.blend(_orig_bg("town").convert("RGB"), Image.new("RGB", (W, H), (96, 110, 150)), .38)
        return im
    return _orig_bg(name)


def _butterflies(frame, t, n=3, seed=0, y0=380):
    d = ImageDraw.Draw(frame)
    for i in range(n):
        ph = t * .35 + i * 2.1 + seed
        x = (i * 640 + t * (40 + i * 9)) % (W + 200) - 100
        y = y0 + 120 * math.sin(ph) + 30 * math.sin(t * 3 + i)
        fl = abs(math.sin(t * 11 + i)) * 18 + 4
        col = [(255, 120, 170), (255, 200, 60), (140, 120, 255)][i % 3]
        for sx in (-1, 1):
            d.ellipse([x + sx * 4 - (fl if sx < 0 else 0), y - 16, x + sx * 4 + (fl if sx > 0 else 0), y + 4], fill=col)
            d.ellipse([x + sx * 3 - (fl * .7 if sx < 0 else 0), y, x + sx * 3 + (fl * .7 if sx > 0 else 0), y + 14], fill=col)
        d.line([(x, y - 12), (x, y + 10)], fill=(70, 50, 70), width=3)


def _fall(frame, t, kind, n=60, seed=1):
    d = ImageDraw.Draw(frame)
    rnd = random.Random(seed)
    for i in range(n):
        x0, sp, ph = rnd.uniform(0, W), rnd.uniform(.6, 1.4), rnd.uniform(0, 10)
        if kind == "snow":
            y = (rnd.uniform(0, H) + t * 90 * sp) % (H + 40) - 20
            x = x0 + 30 * math.sin(t * .8 * sp + ph)
            r = 3 + 4 * sp
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
        elif kind == "leaf":
            if i % 3:
                continue
            y = (rnd.uniform(0, H) + t * 55 * sp) % (H + 60) - 30
            x = x0 + 60 * math.sin(t * 1.1 * sp + ph)
            a = t * 2 * sp + ph
            col = [(240, 150, 40), (220, 90, 50), (120, 180, 60)][i % 3]
            pts = [(x + 14 * math.cos(a), y + 14 * math.sin(a)), (x + 6 * math.cos(a + 1.6), y + 6 * math.sin(a + 1.6)),
                   (x - 14 * math.cos(a), y - 14 * math.sin(a)), (x - 6 * math.cos(a + 1.6), y - 6 * math.sin(a + 1.6))]
            d.polygon(pts, fill=col)
        elif kind == "rain":
            y = (rnd.uniform(0, H) + t * 900 * sp) % (H + 80) - 40
            x = x0 - (y * .12)
            d.line([(x, y), (x - 6, y + 34)], fill=(210, 225, 255), width=3)


def living(frame, name, t, alarm=False):
    _orig_living(frame, name, t, alarm)
    d = ImageDraw.Draw(frame)
    if name in ("town", "farm", "valley", "forest"):
        _butterflies(frame, t, 3, seed={"town": 0, "farm": 1, "valley": 2, "forest": 3}[name])
    if name == "farm":
        a = t * 1.6                                                                            # windmill sails turn
        for k in range(4):
            aa = a + k * math.pi / 2
            x1, y1 = 960 + 230 * math.cos(aa), 386 + 230 * math.sin(aa)
            d.line([(960, 386), (x1, y1)], fill=(150, 110, 80), width=12)
            px, py = -math.sin(aa) * 34, math.cos(aa) * 34
            mx, my = 960 + 70 * math.cos(aa), 386 + 70 * math.sin(aa)
            d.polygon([(mx, my), (x1, y1), (x1 + px, y1 + py), (mx + px, my + py)], fill=(250, 246, 236))
        d.ellipse([940, 366, 980, 406], fill=(120, 90, 70))
    if name == "snow":
        _fall(frame, t, "snow", 70, 3)
    if name == "forest":
        _fall(frame, t, "leaf", 60, 4)
        for i in range(10):                                                                    # stream sparkle
            y = (i * 47 + t * 120) % 440 + 640
            x = 1180 + (y - 640) * .12 + 40 * math.sin(i * 2.3)
            d.line([(x, y), (x + 26, y)], fill=(235, 250, 255), width=4)
    if name == "beach":
        for i in range(14):
            x = (i * 151 + t * 26 * (1 if i % 2 else -1)) % W
            y = 520 + (i % 4) * 46 + 5 * math.sin(t * 2 + i)
            d.line([(x, y), (x + 60, y)], fill=(225, 246, 255), width=5)
        k = .5 + .5 * math.sin(t * 1.1)                                                        # surf rolling in
        yy = 700 + 22 * k
        pts = [(x, yy + 10 * math.sin(x / 90 + t * 2)) for x in range(0, W + 40, 40)]
        d.line(pts, fill=(255, 255, 255), width=14)
        for i in range(3):
            gx = (i * 600 + t * 70) % (W + 300) - 150
            gy = 230 + i * 60 + 16 * math.sin(t * 1.4 + i)
            fl = 14 * math.sin(t * 7 + i)
            d.line([(gx - 26, gy - fl), (gx, gy), (gx + 26, gy - fl)], fill=(90, 90, 120), width=5, joint="curve")
    if name == "townrain":
        _fall(frame, t, "rain", 120, 6)


SC.bg, SC.living = bg, living

if __name__ == "__main__":
    s = Image.new("RGB", (960 * 2, 540 * 3))
    for i, n in enumerate(["farm", "snow", "forest", "beach", "townrain"]):
        f = bg(n).copy()
        living(f, n, 3.0)
        s.paste(f.resize((960, 540)), ((i % 2) * 960, (i // 2) * 540))
    s.save("/tmp/claude-0/s/931036213999/scratchpad/bgs2.png")
