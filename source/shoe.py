"""How-to scenes for Bubbs & Friends: an animated shoe with a pink lace and a blue lace (bunny-ears method)."""
import math, functools
import numpy as np
from PIL import Image, ImageDraw
import render as R, chars, show
from show import Seg, pill, wrap, NAVY

PX, PY, PW, PH = 50, 40, 1240, 810          # panel position / size on the 1920x1080 frame
S = 2                                         # supersample
EL, ER = (520, 430), (720, 430)               # top eyelets (panel coords)
KN = (620, 370)                               # where the knot sits
PINK, BLUE = "#ff5d9e", "#3b9cff"

# lace keyframes: control points from the top eyelet out to the lace tip (panel coords)
K = {
    "loose": ([EL, (430, 390), (340, 420), (285, 500), (270, 560)],
              [ER, (810, 390), (900, 420), (955, 500), (970, 560)]),
    "x": ([EL, (590, 350), (690, 270), (790, 215), (850, 200)],
          [ER, (650, 350), (550, 270), (450, 215), (390, 200)]),
    "x_under": ([EL, (590, 350), (640, 340), (660, 378), (622, 400), (585, 372), (548, 320), (500, 280)],
                [ER, (650, 350), (550, 270), (450, 215), (390, 200)]),
    "knot": ([EL, (605, 372), (560, 330), (470, 295), (380, 300), (320, 330)],
             [ER, (635, 372), (690, 330), (780, 295), (870, 300), (920, 330)]),
    "ear1": ([EL, (605, 372), (560, 320), (500, 250), (480, 180), (530, 155), (575, 215), (600, 300), (612, 350), (560, 430), (500, 470)],
             [ER, (635, 372), (690, 330), (780, 295), (870, 300), (920, 330)]),
    "ears": ([EL, (605, 372), (560, 320), (500, 250), (480, 180), (530, 155), (575, 215), (600, 300), (612, 350), (560, 430), (500, 470)],
             [ER, (635, 372), (680, 320), (740, 250), (760, 180), (710, 155), (665, 215), (640, 300), (628, 350), (680, 430), (740, 470)]),
    "cross_ears": ([EL, (605, 372), (640, 310), (700, 250), (765, 215), (775, 268), (705, 302), (640, 335), (612, 355), (560, 430), (500, 470)],
                   [ER, (635, 372), (600, 310), (540, 250), (475, 215), (465, 268), (535, 302), (600, 335), (628, 355), (680, 430), (740, 470)]),
    "ear_under": ([EL, (605, 372), (645, 335), (695, 310), (705, 360), (662, 405), (612, 412), (590, 382), (612, 355), (560, 430), (500, 470)],
                  [ER, (635, 372), (600, 310), (540, 250), (475, 215), (465, 268), (535, 302), (600, 335), (628, 355), (680, 430), (740, 470)]),
    "bow": ([EL, (608, 368), (560, 332), (480, 300), (425, 330), (470, 382), (560, 386), (612, 372), (592, 420), (562, 500), (545, 565)],
            [ER, (632, 368), (680, 332), (760, 300), (815, 330), (770, 382), (680, 386), (628, 372), (650, 420), (680, 500), (697, 565)]),
    "tangle": ([EL, (580, 360), (500, 300), (560, 220), (650, 280), (560, 340), (480, 250), (600, 180), (700, 260), (590, 320), (520, 385), (450, 320)],
               [ER, (660, 360), (740, 300), (680, 220), (590, 280), (690, 340), (770, 250), (640, 180), (540, 260), (650, 320), (720, 385), (790, 320)]),
}
TOP = {"loose": "pink", "x": "pink", "x_under": "blue", "knot": "pink", "ear1": "pink", "ears": "blue", "cross_ears": "pink",
       "ear_under": "blue", "bow": "pink", "tangle": "blue"}
KNOTTED = {"knot", "ear1", "ears", "cross_ears", "ear_under", "bow"}
N = 90


def _catmull(pts, n=14):
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = map(np.array, (p[i - 1], p[i], p[i + 1], p[i + 2]))
        for k in range(n):
            u = k / n
            out.append(.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3))
    out.append(np.array(pts[-1], float))
    return np.array(out, float)


@functools.lru_cache(None)
def path(key, side):
    d = _catmull(K[key][side])
    seg = np.linalg.norm(np.diff(d, axis=0), axis=1)
    s = np.concatenate([[0], np.cumsum(seg)])
    u = np.linspace(0, s[-1], N)
    return np.stack([np.interp(u, s, d[:, 0]), np.interp(u, s, d[:, 1])], 1)


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def _lace(d, pts, col, w=26, tip=True):
    q = [(float(x) * S, float(y) * S) for x, y in pts]
    dark, lite = tuple(R.darker(col)) + (255,), tuple(min(255, c + 70) for c in R.rgb(col)) + (255,)
    d.line(q, fill=dark, width=(w + 9) * S, joint="curve")
    for x, y in (q[0], q[-1]):
        r = (w + 9) / 2 * S
        d.ellipse([x - r, y - r, x + r, y + r], fill=dark)
    d.line(q, fill=R.rgb(col) + (255,), width=w * S, joint="curve")
    r = w / 2 * S
    d.ellipse([q[0][0] - r, q[0][1] - r, q[0][0] + r, q[0][1] + r], fill=R.rgb(col) + (255,))
    hl = q[:-6] if tip else q
    if len(hl) > 1:
        d.line([(x - 4 * S, y - 4 * S) for x, y in hl], fill=lite, width=6 * S, joint="curve")
    if not tip:
        return
    # aglet (plastic tip) pointing along the last segment
    (x0, y0), (x1, y1) = q[-6], q[-1]
    a = math.atan2(y1 - y0, x1 - x0)
    tx, ty = x1 + math.cos(a) * 26 * S, y1 + math.sin(a) * 26 * S
    d.line([(x1, y1), (tx, ty)], fill=(120, 130, 150, 255), width=(w + 4) * S)
    d.line([(x1, y1), (tx, ty)], fill=(205, 212, 225, 255), width=(w - 6) * S)


@functools.lru_cache(None)
def panel_base():
    im = Image.new("RGBA", (PW * S, PH * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = lambda *v: [c * S for c in v]
    d.rounded_rectangle(s(0, 0, PW, PH), 60 * S, fill=(236, 250, 243, 255), outline=(170, 225, 200, 255), width=8 * S)
    for i in range(14):                                         # soft polka dots
        for j in range(9):
            if (i + j) % 2 == 0:
                x, y = 45 + i * 90, 45 + j * 90
                d.ellipse(s(x - 9, y - 9, x + 9, y + 9), fill=(214, 242, 228, 255))
    sole, up, edge = (248, 249, 250, 255), (255, 212, 59, 255), (240, 140, 0, 255)

    def shoe(grow, fill, out=None, ow=0):
        g = grow
        d.ellipse(s(620 - 255 - g, 330 - 150 - g, 620 + 255 + g, 330 + 150 + g), fill=fill)
        d.rectangle(s(365 - g, 330, 875 + g, 640), fill=fill)
        d.ellipse(s(620 - 255 - g, 640 - 165 - g, 620 + 255 + g, 640 + 165 + g), fill=fill)
    shoe(30, (173, 181, 189, 255))
    shoe(22, sole)
    shoe(6, edge)
    shoe(0, up)
    d.ellipse(s(620 - 190, 300 - 95, 620 + 190, 300 + 95), fill=edge)          # ankle opening with a sock inside
    d.ellipse(s(620 - 178, 300 - 84, 620 + 178, 300 + 84), fill=(255, 227, 236, 255))
    for x, y in ((540, 270), (620, 250), (700, 275), (580, 330), (670, 330)):
        d.ellipse(s(x - 11, y - 11, x + 11, y + 11), fill=(255, 255, 255, 255))
    d.rounded_rectangle(s(548, 360, 692, 690), 50 * S, fill=(255, 243, 191, 255), outline=edge, width=6 * S)   # tongue
    d.ellipse(s(620 - 200, 640 - 115, 620 + 200, 640 + 150), fill=(255, 236, 153, 255))                       # toe cap with a face
    for ex in (560, 680):
        d.ellipse(s(ex - 17, 700 - 22, ex + 17, 700 + 22), fill=chars.INK)
        d.ellipse(s(ex - 6, 700 - 16, ex + 6, 700 - 4), fill=(255, 255, 255, 255))
        cx = ex + (-38 if ex < 620 else 38)
        d.ellipse(s(cx - 20, 735 - 11, cx + 20, 735 + 11), fill=(255, 150, 170, 200))
    d.arc(s(590, 705, 650, 755), 20, 160, fill=chars.INK, width=7 * S)
    for side in (-1, 1):                                                         # little stars on the sides
        x, y = 620 + side * 205, 560
        pts = [(x + (26 if k % 2 == 0 else 11) * math.cos(math.pi / 2 + k * math.pi / 5), y - (26 if k % 2 == 0 else 11) * math.sin(math.pi / 2 + k * math.pi / 5)) for k in range(10)]
        d.polygon([(a * S, b * S) for a, b in pts], fill=(255, 255, 255, 255))
    L = [(520 - 6 * i, 430 + 90 * i) for i in range(3)]
    Rr = [(720 + 6 * i, 430 + 90 * i) for i in range(3)]
    mid = ((L[2][0] + Rr[2][0]) / 2, L[2][1])
    # lacing underneath: the pink half ends at the top-left eyelet, the blue half at the top-right
    _lace(d, [Rr[2], mid], PINK, 22, tip=False)
    _lace(d, [mid, L[2]], BLUE, 22, tip=False)
    _lace(d, [L[2], Rr[1]], BLUE, 22, tip=False)
    _lace(d, [Rr[2], L[1]], PINK, 22, tip=False)
    _lace(d, [L[1], Rr[0]], BLUE, 22, tip=False)
    _lace(d, [Rr[1], L[0]], PINK, 22, tip=False)
    for x, y in L + Rr:
        d.ellipse(s(x - 19, y - 19, x + 19, y + 19), outline=(134, 142, 150, 255), width=7 * S)
    return im


def lace_layer(a, b, k):
    """Panel image (1x) with laces between keyframes a and b at fraction k."""
    im = panel_base().copy()
    d = ImageDraw.Draw(im)
    e = ease(k)
    pk = path(a, 0) * (1 - e) + path(b, 0) * e
    bl = path(a, 1) * (1 - e) + path(b, 1) * e
    top = TOP[b] if e > .5 else TOP[a]
    order = [(bl, BLUE), (pk, PINK)] if top == "pink" else [(pk, PINK), (bl, BLUE)]
    for pts, col in order:
        _lace(d, pts, col)
    kn = (1.0 if a in KNOTTED else 0.0) * (1 - e) + (1.0 if b in KNOTTED else 0.0) * e
    if kn > .05:
        r = 24 * kn
        x, y = KN
        d.rounded_rectangle([(x - r * 1.1) * S, (y - r) * S, (x + r * 1.1) * S, (y + r) * S], int(r * S * .8),
                            fill=R.rgb(PINK) + (255,), outline=tuple(R.darker(PINK)) + (255,), width=6 * S)
        d.line([((x - r * .5) * S, (y - r * .6) * S), ((x + r * .3) * S, (y + r * .6) * S)], fill=tuple(R.darker(PINK)) + (255,), width=4 * S)
    return im.reduce(S)


@functools.lru_cache(None)
def shadow():
    im = Image.new("RGBA", (PW + 40, PH + 40), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([20, 34, PW + 20, PH + 34], 60, fill=(30, 20, 80, 55))
    return im


@functools.lru_cache(None)
def still(key):
    """A square-ish thumbnail of the shoe at one step, for find-it games."""
    im = lace_layer(key, key, 1.0)
    return R.Spr(im.crop((300, 110, 940, 720)))


_thing = show.thing


def thing(code):
    if code.startswith("lace:"):
        return still(code[5:])
    return _thing(code)


show.thing = thing          # games and props can show a shoe at any step: "lace:<key>"


class Lace(Seg):
    """Step-by-step demo. steps: dict(key=<keyframe or list>, label=str or None, lines=[(who, text[, fx])], speed=1)."""
    def __init__(self, bgname, steps, start="loose", teacher="momo", col="#ff6fa5"):
        super().__init__()
        self.bgname, self.teacher, self.col = bgname, teacher, col
        self.anims, self.labels, self.lines, self.sparks = [], [], [], []
        self.start = start
        cur, t = start, .6
        self.step_items = []
        for st in steps:
            self.step_items.append((t, st.get("items"), st.get("label")))
            keys = st.get("key") or []
            keys = [keys] if isinstance(keys, str) else list(keys)
            if st.get("label"):
                self.labels.append((t, st["label"]))
                self.sfx.append((t, "whoosh"))
            first = True
            for ln in st["lines"]:
                who, text = ln[0], ln[1]
                if who == "all":
                    dd = max(self.say(t, w, text, .55) for w in show.ALL)
                else:
                    dd = self.say(t, who, text)
                fx = ln[2] if len(ln) > 2 else None
                if fx and fx not in ("laugh", "jump"):
                    self.sfx.append((t + .05, "hit:" + fx))
                self.lines.append((t, t + dd, who, text, fx))
                if first and keys:
                    span = max(1.6, min(4.0, dd * st.get("speed", 1.0)))
                    part = span / len(keys)
                    for i, kk in enumerate(keys):
                        self.anims.append((t + .3 + i * part, t + .3 + (i + 1) * part, cur, kk))
                        cur = kk
                    self.sparks.append(t + .3 + span)
                    self.sfx.append((t + .3 + span, "pop"))
                    first = False
                t += dd + .45
            t += st.get("pause", .4)
        self.end_key = cur
        self.dur = t + .6

    def state(self, t):
        a = b = self.start
        k = 1.0
        for t0, t1, x, y in self.anims:
            if t >= t0:
                a, b, k = x, y, min(1.0, (t - t0) / (t1 - t0))
        return a, b, k

    def panel(self, t):
        a, b, k = self.state(t)
        return lace_layer(a, b, k)

    def draw(self, t):
        f = self.base()
        f.paste(shadow(), (PX - 20, PY - 20), shadow())
        pan = self.panel(t)
        f.paste(pan, (PX, PY), pan)
        for ts in self.sparks:
            if ts <= t < ts + 1.4:
                R.confetti(f, t, ts, PX + KN[0], PY + KN[1] - 40, seed=int(ts * 10), n=26)
        lab = None
        for tl, s in self.labels:
            if t >= tl:
                lab = (tl, s)
        if lab:
            kk = R.pop(t, lab[0], .4)
            if kk > 0:
                sp = R.text(lab[1], 54, "#ffffff", max_w=760)
                w = sp.img.width + 70
                R.put(f, pill(w, 96, self.col), PX + 40 + w / 2, PY + 70, (w + 24) * kk)
                R.put(f, sp, PX + 40 + w / 2, PY + 64, sp.img.width * kk)
        cur = next((l for l in self.lines if l[0] - .1 <= t < l[1] + .35), None)
        who = cur[2] if cur else self.teacher
        everyone = who == "all"
        if everyone:
            who = self.teacher
        T = self.t0 + t
        if cur:
            ts = t - cur[0]
            rate, amp = show.PERS[who]
            dy = -abs(math.sin(ts * rate)) * amp * (2.4 if cur[4] == "jump" else 1)
            ang = 4 * math.sin(ts * 3)
        else:
            dy, ang = 8 * math.sin(T * 1.4), 0
        if cur and cur[4] == "laugh":
            dy = -abs(math.sin(ts * 9)) * 20
        self.actor(f, who, t, dy - 180, ang, arms=1 if cur and t - cur[0] < .8 else 0, scale=1.12, x=1605)
        R.put(f, R.text("Everyone" if everyone else chars.CAST[who]["name"], 50, "#ffffff", chars.CAST[who]["col"], 10), 1605, 345 + dy)
        if cur:
            lines = wrap(cur[3], 52)
            hh = 120 if len(lines) == 1 else 180
            R.put(f, pill(1800, hh, "#ffffff", chars.CAST[who]["col"]), 960, 1068 - hh / 2 - 26)
            for i, s in enumerate(lines):
                R.put(f, R.text(s, 58, NAVY, max_w=1700), 960, 1068 - hh / 2 - 26 + (i - (len(lines) - 1) / 2) * 70)
        return f


# the whole bunny-ears method, one keyframe per step
STEPS = [("x", "Step 1: Make an X"), (["x_under", "knot"], "Step 2: Tuck and pull"), ("ear1", "Step 3: One bunny ear"),
         ("ears", "Step 4: Two bunny ears"), ("cross_ears", "Step 5: Cross the ears"), (["ear_under"], "Step 6: Tuck one through"),
         ("bow", "Step 7: Pull tight!")]
