"""How-to step scenes built from big emoji props (wash hands, brush teeth, get dressed...), same layout as the shoe lesson."""
import math, functools, random
from PIL import Image, ImageDraw
import render as R, show
from shoe import Lace, PW, PH


@functools.lru_cache(None)
def plain():
    S = 2
    im = Image.new("RGBA", (PW * S, PH * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, PW * S, PH * S], 60 * S, fill=(236, 250, 243, 255), outline=(170, 225, 200, 255), width=8 * S)
    for i in range(14):
        for j in range(9):
            if (i + j) % 2 == 0:
                x, y = (45 + i * 90) * S, (45 + j * 90) * S
                d.ellipse([x - 9 * S, y - 9 * S, x + 9 * S, y + 9 * S], fill=(214, 242, 228, 255))
    return im.reduce(S)


def I(code, x, y, size=260, anim="pop", delay=0.0):
    return (code, x, y, size, anim, delay)


class Steps(Lace):
    """steps: dict(items=[I(...)], label=str, lines=[(who, text[, fx])]). Items of the latest step stay on screen."""
    def __init__(self, bgname, steps, teacher="bubbs", col="#35b8f0"):
        super().__init__(bgname, steps, teacher=teacher, col=col)

    def panel(self, t):
        im = plain().copy()
        cur = None
        for ts, items, lab in self.step_items:
            if t >= ts and items:
                cur = (ts, items)
        if not cur:
            return im
        ts, items = cur
        d = ImageDraw.Draw(im)
        for code, x, y, size, anim, delay in items:
            t0 = ts + .25 + delay
            k = R.pop(t, t0, .45)
            if k <= 0:
                continue
            u = t - t0
            dx = dy = ang = 0.0
            sc = 1.0
            if anim == "wiggle":
                ang = 9 * math.sin(u * 5)
            elif anim == "scrub":
                dx, dy = 34 * math.cos(u * 9), 22 * math.sin(u * 9)
            elif anim == "updown":
                dy = 38 * math.sin(u * 8)
            elif anim == "side":
                dx = 45 * math.sin(u * 7)
            elif anim == "bob":
                dy = 12 * math.sin(u * 2.4)
            elif anim == "flip":
                ang = -360 * min(1.0, max(0.0, (u - .6) / 1.2))
            elif anim == "away":                       # germs and mess: wobble, then shrink away
                ang = 12 * math.sin(u * 7)
                sc = max(0.0, 1 - max(0.0, u - 1.6) / .8)
            elif anim == "in":                          # slides in from the left
                dx = -400 * (1 - min(1.0, u / .8)) ** 2
            if sc <= .02:
                continue
            if anim == "bubbles":
                rnd = random.Random(code)
                for i in range(14):
                    ph = (u * .45 + i / 14) % 1
                    bx = x + rnd.uniform(-size * .6, size * .6) + 14 * math.sin(u * 3 + i)
                    by = y + size * .3 - ph * size * 1.4
                    br = rnd.uniform(12, 30) * (1 - ph * .3)
                    d.ellipse([bx - br, by - br, bx + br, by + br], fill=(215, 240, 255, 150), outline=(120, 190, 255, 230), width=4)
                    d.ellipse([bx - br * .5, by - br * .6, bx - br * .1, by - br * .2], fill=(255, 255, 255, 220))
            if anim == "drops":
                rnd = random.Random(code + "d")
                for i in range(10):
                    ph = (u * 1.3 + i / 10) % 1
                    bx = x + rnd.uniform(-size * .25, size * .25)
                    by = y + size * .45 + ph * 260
                    d.ellipse([bx - 9, by - 14, bx + 9, by + 14], fill=(90, 170, 255, int(230 * (1 - ph))))
                continue
            if anim == "sparkle":
                for i in range(5):
                    a = i * 1.256 + u * .8
                    tw = .6 + .4 * math.sin(u * 6 + i * 2)
                    sx, sy = x + math.cos(a) * size * .7, y + math.sin(a) * size * .55
                    R.put(im, R.emoji("2728"), sx, sy, 70 * tw * k)
                continue
            if anim == "bubbles":
                continue
            show.put_fit(im, show.thing(code), x + dx, y + dy, size * k * sc, ang)
        return im
