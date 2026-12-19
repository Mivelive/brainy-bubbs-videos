"""Brainy Bubbs topic lessons (alphabet, colours, shapes, animals, days).

  python3 lessons.py <topic>            render the hour-long video to out/final/
  python3 lessons.py <topic> --plan     print the scene plan
  python3 lessons.py <topic> --stills 3:2.5 10:-1 ...
  python3 lessons.py <topic> --shorts   vertical shorts to out/final/shorts/
  python3 lessons.py <topic> --thumb    thumbnail
"""
import math, os, sys, subprocess, functools, hashlib, random, shutil
import numpy as np
from PIL import Image, ImageDraw
import soundfile as sf
import config, render as R, topics
from config import W, H, FPS, BEAT, BAR, BUILD, OUT, ASSETS
from render import put, text, pop, pulse, background, confetti, rgb, darker, vdur, bars_for, PAL, NAVY, Spr

TARGET = 3600


# ------------------------------------------------------------------ heroes
def shape_pts(shape, n=96):
    if shape in ("circle", "oval", "blob"):
        out = []
        for i in range(n):
            a = 2 * math.pi * i / n
            r = 1 + (.07 * math.sin(5 * a + .6) + .04 * math.sin(3 * a) if shape == "blob" else 0)
            out.append((r * math.cos(a) * (.93 if shape != "oval" else .98), r * math.sin(a) * (.93 if shape != "oval" else .68)))
        return out
    if shape == "square":
        return [(-.82, -.82), (.82, -.82), (.82, .82), (-.82, .82)]
    if shape == "rectangle":
        return [(-.98, -.58), (.98, -.58), (.98, .58), (-.98, .58)]
    if shape == "triangle":
        return [(0, -.9), (.98, .78), (-.98, .78)]
    if shape == "diamond":
        return [(0, -.98), (.7, 0), (0, .98), (-.7, 0)]
    if shape in ("pentagon", "hexagon"):
        k = 5 if shape == "pentagon" else 6
        return [(.95 * math.sin(2 * math.pi * i / k), -.95 * math.cos(2 * math.pi * i / k) + (.06 if k == 5 else 0)) for i in range(k)]
    if shape == "star":
        out = []
        for i in range(10):
            r = .98 if i % 2 == 0 else .5
            a = math.pi * i / 5
            out.append((r * math.sin(a), -r * math.cos(a) + .06))
        return out
    if shape == "heart":
        out = []
        for i in range(n):
            a = 2 * math.pi * i / n
            x = 16 * math.sin(a) ** 3
            y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
            out.append((x / 17.5, -(y + 2.5) / 17.5))
        return out
    raise KeyError(shape)


FACE = {"triangle": (0, .28, .62), "star": (0, .1, .55), "heart": (0, -.12, .8), "diamond": (0, 0, .6),
        "rectangle": (0, 0, .78), "pentagon": (0, .08, .85), "hexagon": (0, 0, .9), "oval": (0, 0, .85)}


@functools.lru_cache(None)
def buddy(shape, col, face=True):
    S, N = 2, 620
    c = N * S / 2
    rad = N * S * .46
    im = Image.new("RGBA", (N * S, N * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = [(c + x * rad, c + y * rad) for x, y in shape_pts(shape)]
    fill = rgb(col)
    lum = sum(fill) / 3
    edge = (173, 181, 189) if lum > 235 else darker(col, .7) if lum > 60 else (90, 96, 104)
    d.polygon(pts, fill=fill + (255,))
    d.line(pts + pts[:2], fill=edge + (255,), width=int(15 * S), joint="curve")
    # soft highlight
    hl = Image.new("RGBA", im.size, (0, 0, 0, 0))
    hx, hy = c - rad * .38, c - rad * .45
    if shape in ("circle", "oval", "blob", "square", "rectangle", "hexagon", "pentagon"):
        ImageDraw.Draw(hl).ellipse([hx - rad * .16, hy - rad * .1, hx + rad * .16, hy + rad * .1], fill=(255, 255, 255, 110))
        im.alpha_composite(hl)
    if face:
        fx, fy, fs = FACE.get(shape, (0, 0, 1))
        ox, oy, u = c + fx * rad, c + fy * rad, rad * fs
        dark = lum < 60
        for sx in (-1, 1):
            ex, ey = ox + sx * u * .3, oy - u * .1
            if dark:
                d.ellipse([ex - u * .13, ey - u * .15, ex + u * .13, ey + u * .15], fill=(255, 255, 255, 255))
            d.ellipse([ex - u * .085, ey - u * .105, ex + u * .085, ey + u * .105], fill=(33, 37, 41, 255))
            d.ellipse([ex - u * .05, ey - u * .085, ex + u * .0, ey - u * .03], fill=(255, 255, 255, 255))
            cx_, cy_ = ox + sx * u * .47, oy + u * .12
            d.ellipse([cx_ - u * .1, cy_ - u * .065, cx_ + u * .1, cy_ + u * .065], fill=(255, 120, 150, 150))
        d.arc([ox - u * .2, oy - u * .08, ox + u * .2, oy + u * .26], 20, 160, fill=(255, 255, 255, 255) if dark else (33, 37, 41, 255), width=int(u * .055))
    return Spr(im.resize((N, N), Image.LANCZOS))


@functools.lru_cache(None)
def hero(h):
    if h[0] == "e":
        return R.emoji(h[1])
    if h[0] == "t":
        col = h[2]
        return text(h[1], 360, col, darker(col), 11)
    if h[0] == "b":
        return buddy(h[1], h[2])
    raise KeyError(h)


_old_emoji = R.emoji


def _emoji(code):
    return hero(code) if isinstance(code, tuple) else _old_emoji(code)


R.emoji = _emoji


@functools.lru_cache(None)
def faded(h):
    im = hero(h).img.copy()
    a = im.getchannel("A").point(lambda v: int(v * .3))
    im.putalpha(a)
    return Spr(im)


def place(frame, spr, cx, cy, bw, bh=None, scale=1.0, angle=0):
    bh = bh or bw
    s = min(bw / spr.img.width, bh / spr.img.height) * scale
    if s * spr.img.width >= 6:
        put(frame, spr, cx, cy, spr.img.width * s, angle)


def caption(frame, txt, t, t0, col=NAVY, y=888, size=84, cx=1280, max_w=1090):
    s = text(txt, size, col, None, 0, max_w) if col == NAVY else text(txt, size, col, darker(col), 3, max_w)
    put(frame, s, cx, y, s.img.width * pop(t, t0, .3))


def card_hero(frame, t, h, label, t0):
    sc = (.6 + .4 * pop(t, t0, .3)) if t - t0 < .3 else 1.0
    place(frame, hero(h), 350, 450 - abs(math.sin(math.pi * t / BEAT)) * 14, 440, 520, sc)
    if label:
        ws = text(label, 100, NAVY, max_w=500)
        put(frame, ws, 350, 850)


# ------------------------------------------------------------------ scenes
class Show(R.Scene):
    def build(self):
        sp = self.spec
        self.say(.15, sp["lead"])
        self.tc = bars_for(vdur(sp["lead"]) + .5) * BAR
        self.times, t = [], self.tc
        for i, (_, _, v) in enumerate(sp["examples"]):
            self.times.append(t)
            self.say(t + .05, v)
            self.ev.append((t, "pop", i * 2 + 1))
            t += bars_for(vdur(v) + 1.3) * BAR
        self.te = t
        self.say(self.te + .05, sp["end"])
        self.ev.append((self.te, "cheer", None))
        self.dur = self.te + bars_for(vdur(sp["end"]) + 1.5) * BAR

    def draw(self, t):
        sp = self.spec
        f = background(self.theme, "split").copy()
        ex = sp["examples"]
        k = sum(1 for tt in self.times if t >= tt)
        t0 = 0 if k == 0 else (self.te if t >= self.te else self.times[k - 1])
        card_hero(f, t, sp["hero"], sp["label"], t0 if (k == 0 or t >= self.te) else -9)
        if k == 0:
            s = text(sp["lead_text"], 190, PAL[4], darker(PAL[4]), 6, max_w=1000)
            put(f, s, 1280, 480 + 10 * math.sin(t * 2.4), s.img.width * pop(t, .1))
            for i, (x, y) in enumerate([(820, 200), (1740, 220), (800, 800), (1750, 790)]):
                put(f, R.emoji("2728"), x, y, 120 * pop(t, .2 + .1 * i) * (1 + .12 * math.sin(t * 5 + i)))
        elif t < self.te:
            for j in range(k - 1):
                place(f, hero(ex[j][0]), 790 + j * 140, 185, 118)
            h, cap, _ = ex[k - 1]
            tt = self.times[k - 1]
            place(f, hero(h), 1280, 520 - abs(math.sin(math.pi * (t - tt) / BEAT)) * 26, 470, 470, pop(t, tt),
                  5 * math.sin(math.pi * (t - tt) / BEAT))
            caption(f, cap, t, tt + .05)
        else:
            n = len(ex)
            bw = min(330, 1040 / n)
            for j, (h, _, _) in enumerate(ex):
                x = 1280 + (j - (n - 1) / 2) * (bw + 20)
                y = 470 - abs(math.sin(math.pi * (t - self.te) / BEAT + j * .7)) * 50
                place(f, hero(h), x, y, bw, bw, 1, 6 * math.sin(math.pi * (t - self.te) / BEAT + j))
            caption(f, sp["end_text"], t, self.te, PAL[(len(sp["label"]) * 3) % 10], size=96)
            confetti(f, t, self.te, 1280, 700, seed=len(sp["label"]))
        return f


class Quiz(R.Scene):
    think = 1

    def build(self):
        sp = self.spec
        self.say(.15, sp["q"])
        self.tq = bars_for(vdur(sp["q"]) + .3) * BAR
        for b in range(4 * self.think):
            self.ev.append((self.tq + b * BEAT, "tok", b % 2 == 1))
        self.tr = self.tq + self.think * BAR
        self.say(self.tr + .05, sp["a"])
        self.ev.append((self.tr, "cheer", None))
        self.dur = self.tr + bars_for(vdur(sp["a"]) + 1.4) * BAR

    def left(self, f, t):
        if t < self.tr:
            R.card(f, t, "?", 0)
        else:
            card_hero(f, t, self.spec["reveal"], self.spec["label"], self.tr)

    def board(self, f, t):
        sp = self.spec
        h = sp["subject"]
        if t >= self.tr and sp.get("after"):
            h = sp["after"]
            sc = pop(t, self.tr)
        else:
            sc = pop(t, .05) * (1 + .06 * abs(math.sin(math.pi * t / BEAT)) if t >= self.tq else 1)
        y = 470 - (abs(math.sin(math.pi * (t - self.tr) / BEAT)) * 40 if t >= self.tr else 0)
        place(f, hero(h), 1280, y, 980, 500, sc, 5 * math.sin(math.pi * t / BEAT) if t >= self.tr else 0)

    def draw(self, t):
        sp = self.spec
        f = background(self.theme, "split").copy()
        self.left(f, t)
        self.board(f, t)
        if t < self.tr:
            caption(f, sp["q"], t, .1)
        else:
            caption(f, sp["a_text"], t, self.tr, PAL[(len(sp["a_text"]) * 7) % 10], size=92)
            confetti(f, t, self.tr, 1280, 700, seed=len(sp["a_text"]))
        return f


class Mix(Quiz):
    def board(self, f, t):
        sp = self.spec
        a, b, r = ("b", "blob", sp["a_col"]), ("b", "blob", sp["b_col"]), ("b", "blob", sp["r_col"])
        if t < self.tr:
            sl = max(0, (t - (self.tr - BEAT)) / BEAT) ** 2
            dx = 290 * (1 - sl)
            wob = 10 * math.sin(math.pi * t / BEAT)
            place(f, hero(a), 1280 - dx, 470 + wob, 360, 360, pop(t, .05))
            place(f, hero(b), 1280 + dx, 470 - wob, 360, 360, pop(t, .2))
            if sl < .5:
                s = text("+", 200, NAVY)
                put(f, s, 1280, 470, s.img.width * pop(t, .3))
        else:
            place(f, hero(r), 1280, 470 - abs(math.sin(math.pi * (t - self.tr) / BEAT)) * 40, 500, 500, pop(t, self.tr))


class Pick(Quiz):
    think = 1

    def board(self, f, t):
        sp = self.spec
        for i, h in enumerate(sp["options"]):
            x = 1280 + (i - 1) * 355
            if t < self.tr:
                beat = int(max(0, t - self.tq) / BEAT) % 3 if t >= self.tq else -1
                sc = pop(t, .05 + .12 * i) * (1.12 if beat == i else 1)
                place(f, hero(h), x, 470 + 8 * math.sin(t * 2.5 + i * 2), 300, 300, sc)
            elif i == sp["correct"]:
                d = ImageDraw.Draw(f)
                rr = 190 * pop(t, self.tr)
                d.ellipse([x - rr, 470 - rr, x + rr, 470 + rr], outline=rgb(PAL[3]), width=14)
                place(f, hero(h), x, 470 - abs(math.sin(math.pi * (t - self.tr) / BEAT)) * 36, 300, 300, 1.08)
            else:
                place(f, faded(h), x, 470, 250, 250)

    def left(self, f, t):
        if t < self.tr:
            R.card(f, t, "?", 0)
        else:
            card_hero(f, t, self.spec["options"][self.spec["correct"]], self.spec["label"], self.tr)


class Sides(R.Scene):
    def build(self):
        sp = self.spec
        self.n = sp["n"]
        self.say(.15, sp["q"])
        self.tc = bars_for(vdur(sp["q"]) + .4) * BAR
        self.times = [self.tc + i * 2 * BEAT for i in range(self.n)]
        for i, tt in enumerate(self.times):
            self.say(tt, config.word(i + 1))
            self.ev.append((tt, "pop", i + 1))
        self.te = self.tc + math.ceil(self.n / 2) * BAR
        self.say(self.te + .05, sp["a"])
        self.ev.append((self.te, "cheer", None))
        self.dur = self.te + 2 * BAR
        pts = shape_pts(sp["shape"])
        self.R = 310
        self.pts = [(1280 + x * self.R, 470 + y * self.R) for x, y in pts]

    def draw(self, t):
        sp = self.spec
        f = background(self.theme, "split").copy()
        k = sum(1 for tt in self.times if t >= tt)
        if k == 0:
            R.card(f, t, "?", 0)
        else:
            R.card(f, t, k if t < self.te else self.n, self.times[k - 1] if t < self.te else self.te, config.word(k if t < self.te else self.n))
        base = buddy(sp["shape"], sp["col"], False)
        put(f, base, 1280, 470, self.R / .46)
        d = ImageDraw.Draw(f)
        star = sp["what"] == "points"
        P = self.pts
        for i in range(k):
            col = rgb(PAL[(i * 3 + 1) % 10])
            if star:
                bx, by = P[2 * i]
            else:
                a, b = P[i], P[(i + 1) % len(P)]
                d.line([a, b], fill=col, width=22)
                for q in (a, b):
                    d.ellipse([q[0] - 11, q[1] - 11, q[0] + 11, q[1] + 11], fill=col)
                bx, by = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            bs = 92 * pop(t, self.times[i], .3)
            if bs > 6:
                d.ellipse([bx - bs / 2, by - bs / 2, bx + bs / 2, by + bs / 2], fill=col, outline="white", width=5)
                ts = text(str(i + 1), 120, "#ffffff")
                put(f, ts, bx, by - 2, ts.img.width * bs * .6 / 120)
        if t < self.te:
            caption(f, sp["q"], t, .1, size=72)
        else:
            caption(f, f"{self.n} {sp['what']}!", t, self.te, PAL[(self.n - 1) % 10], size=100)
            confetti(f, t, self.te, 1280, 700, seed=self.n)
        return f


class Line(R.Scene):
    def build(self):
        sp = self.spec
        it = sp["items"]
        self.say(.2, sp["lead"])
        self.tc = bars_for(vdur(sp["lead"]) + .5) * BAR
        self.times, t = [], self.tc
        for i, (_, v, _) in enumerate(it):
            self.times.append(t)
            self.say(t, v)
            self.ev.append((t, "pop", (i % 10) + 1))
            t += max(2, math.ceil((vdur(v) + .12) / BEAT)) * BEAT
        self.te = bars_for(t - .01) * BAR
        self.say(self.te + .05, sp["end"])
        self.ev.append((self.te, "cheer", None))
        self.dur = self.te + bars_for(vdur(sp["end"]) + 1.6) * BAR
        n = len(it)
        self.cols = n if n <= 5 else math.ceil(n / 2) if n <= 14 else math.ceil(n / 3)
        words = all(h[0] == "t" and len(h[1]) > 2 for h, _, _ in it)
        if words and n > 5:
            self.cols = 4
        self.rows = math.ceil(n / self.cols)
        self.uni = None
        if words:
            cw, ch = 1680 / self.cols, 780 / self.rows
            self.uni = min(min(cw * .9 / hero(h).img.width, ch * .8 / hero(h).img.height) for h, _, _ in it)

    def draw(self, t):
        sp = self.spec
        f = background(self.theme, "full").copy()
        it = sp["items"]
        cw, ch = 1680 / self.cols, 780 / self.rows
        for i, (h, _, cap) in enumerate(it):
            tt = self.times[i]
            sc = pop(t, tt)
            if sc <= 0:
                continue
            r, c = divmod(i, self.cols)
            inrow = min(self.cols, len(it) - r * self.cols)
            cx = W / 2 + (c - (inrow - 1) / 2) * cw
            cy = 150 + ch * (r + .5)
            y = cy - (26 if cap else 0)
            if t >= self.te:
                y -= abs(math.sin(math.pi * (t - self.te) / BEAT + i * .5)) * min(40, ch * .12)
            else:
                sc *= pulse(t, tt + .3, .12, .45)
            if self.uni:
                put(f, hero(h), cx, y, hero(h).img.width * self.uni * sc)
            else:
                place(f, hero(h), cx, y, cw * .84, ch * (.62 if cap else .8), sc)
            if cap:
                s = text(cap, 54, NAVY, max_w=int(cw * .95))
                put(f, s, cx, cy + ch * .37)
        if t < self.tc:
            lab = text(sp["lead_text"], 140, PAL[4], darker(PAL[4]), 5, max_w=1600)
            put(f, lab, W / 2, 540, lab.img.width * pop(t, .1) * (1 + .03 * math.sin(math.pi * t / BEAT)))
        if t >= self.te:
            confetti(f, t, self.te, W / 2, 620, seed=3, n=80)
        return f


class LIntro(R.Scene):
    def build(self):
        self.tp = topics.TOPICS[self.spec["topic"]]
        a, b = self.spec["voices"]
        self.say(.6, a)
        self.tb = .6 + vdur(a) + .5
        self.say(self.tb, b)
        self.tcheer = self.tb + vdur(b) + .1
        self.ev.append((self.tcheer, "cheer", None))
        self.dur = bars_for(self.tcheer + 2.6) * BAR

    def draw(self, t):
        import brand
        f = background(self.theme, None).copy()
        title = self.tp["title"]
        size = 230
        while True:
            ws = [(text(c, size, PAL[i % 10], (255, 255, 255), int(size * .056)).img.width - size * .087) if c != " " else size * .3 for i, c in enumerate(title)]
            if sum(ws) <= 1560 or size < 100:
                break
            size = int(size * .94)
        x = (W - sum(ws)) / 2
        for i, ch in enumerate(title):
            if ch != " ":
                s = text(ch, size, PAL[i % 10], (255, 255, 255), int(size * .056))
                sc = pop(t, .1 + i * .07)
                if sc > 0:
                    put(f, s, x + ws[i] / 2, 410 - abs(math.sin(math.pi * t / BEAT + i * .6)) * 30, s.img.width * sc)
            x += ws[i]
        for i, h in enumerate(self.tp["row"]):
            place(f, hero(h), 480 + i * 240, 760 - abs(math.sin(math.pi * t / BEAT + i)) * 40, 215, 200, pop(t, .9 + i * .18))
        for i, (c, x, y) in enumerate(zip(self.tp["corners"], (130, 1790, 170, 1750), (170, 160, 800, 790))):
            put(f, R.emoji(c), x, y + 14 * math.sin(t * 2 + i), 180 * pop(t, .4 + .15 * i), 8 * math.sin(t * 1.7 + i))
        lk = brand.lockup(150)
        put(f, lk, W / 2, 125, lk.img.width * pop(t, .05, .5))
        confetti(f, t, self.tcheer, W / 2, 700, seed=1, n=80)
        return f


class LOutro(R.Scene):
    def build(self):
        self.tp = topics.TOPICS[self.spec["topic"]]
        a, b = self.spec["voices"]
        self.say(.5, a)
        self.tb = .5 + vdur(a) + .6
        self.say(self.tb, b)
        self.ev.append((.3, "cheer", None))
        self.dur = bars_for(self.tb + vdur(b) + 4.5) * BAR

    def draw(self, t):
        import brand
        f = background("night", None).copy()
        put(f, R.emoji("1f319"), 180, 170, 190, 6 * math.sin(t))
        s = text(self.tp["bye_text"], 180, "#ffd43b", rgb("#e8590c"), 9, max_w=1500)
        put(f, s, W / 2, 330, s.img.width * pop(t, .2) * (1 + .03 * math.sin(math.pi * t / BEAT)))
        if t >= self.tb:
            b = text("Bye bye!", 230, "#ffffff", rgb(PAL[6]), 10)
            put(f, b, W / 2 - 160, 700, b.img.width * pop(t, self.tb))
            put(f, R.emoji("1f44b"), 1400, 700, 300 * pop(t, self.tb + .2), 18 * math.sin(math.pi * t / BEAT))
        lk = brand.lockup(170)
        put(f, lk, W / 2, 950 + 6 * math.sin(t * 2), lk.img.width * pop(t, .6, .5))
        confetti(f, t, .3, W / 2, 700, seed=2, n=80)
        return f


KIND = dict(R.KIND, show=Show, quiz=Quiz, mix=Mix, pick=Pick, sides=Sides, line=Line, lintro=LIntro, loutro=LOutro)


def make(spec):
    return KIND[spec["type"]](spec)


# ------------------------------------------------------------------ assets
def fetch_emoji(codes):
    from concurrent.futures import ThreadPoolExecutor
    os.makedirs(f"{BUILD}/emoji", exist_ok=True)

    def get(c):
        png = f"{BUILD}/emoji/3D_{c}.png"
        if os.path.exists(png) and os.path.getsize(png) > 1000:
            return c, True
        for kind in ("3D", "2D"):
            url = f"https://raw.githubusercontent.com/googlefonts/noto-emoji/main/{kind}/png/512/emoji_u{c}.png"
            if subprocess.run(["curl", "-sfL", "--retry", "2", "-o", png, url]).returncode == 0 and os.path.getsize(png) > 1000:
                return c, True
        if os.path.exists(png):
            os.remove(png)
        return c, False

    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(get, sorted(set(codes))))
    return [c for c, ok in res if not ok]


def synth(keys):
    os.makedirs(f"{BUILD}/voice", exist_ok=True)
    todo = [k for k in dict.fromkeys(keys) if not os.path.exists(config.clip_file(k))]
    print(len(todo), "voice lines to synthesize", flush=True)
    if not todo:
        return
    from kokoro_onnx import Kokoro
    k = Kokoro(f"{ASSETS}/kokoro.onnx", f"{ASSETS}/voices.bin")
    for key in todo:
        a, sr = k.create(topics.speak(key), voice="af_heart", speed=0.88, lang="en-us")
        idx = np.where(np.abs(a) > 0.01)[0]
        a = a[max(0, idx[0] - int(0.02 * sr)): idx[-1] + int(0.12 * sr)]
        a = a / max(1e-6, np.abs(a).max()) * 0.9
        sf.write(config.clip_file(key), a, sr)


def prepare(topic, chapters=8):
    P = topics.programme(topic, chapters)
    out = topics.outro(topic)
    codes = ["2728", "1f319", "1f44b", "1f3b5", "1f31f"] + [th["deco"] for th in R.THEMES.values()]
    keys = []
    for s in P + [out]:
        codes += topics.heroes(s)
        keys += topics.voices(s)
    missing = fetch_emoji(codes)
    if missing:
        sys.exit(f"missing emoji: {missing}")
    synth(keys)
    specs, total = [], 0.0
    for s in P:
        if s.get("cut") and total >= TARGET - 35:
            break
        sc = make(s)
        specs.append(s)
        total += sc.dur
    specs.append(out)
    return specs


def seg_path(topic, spec):
    h = hashlib.md5(repr(sorted((k, repr(v)) for k, v in spec.items() if k != "cut")).encode()).hexdigest()[:12]
    return f"{BUILD}/seg_{topic}/{h}.mp4"


def render_scene(args):
    topic, spec = args
    out = seg_path(topic, spec)
    sc = make(spec)
    nf = int(round(sc.dur * FPS))
    if os.path.exists(out + ".ok"):
        return nf
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
                          "-pix_fmt", "yuv420p", "-g", "60", "-threads", "2", out], stdin=subprocess.PIPE)
    for i in range(nf):
        p.stdin.write(sc.draw(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f"ffmpeg failed on {spec['type']}")
    open(out + ".ok", "w").close()
    return nf


def describe(s):
    return (s.get("label") or s.get("text") or s.get("key") or s.get("lead") or s.get("q") or str(s.get("n", "")))[:50]


def main():
    import multiprocessing as mp, time, audio
    topic = sys.argv[1]
    tp = topics.TOPICS[topic]
    specs = prepare(topic)
    scenes = [make(s) for s in specs]
    total = sum(s.dur for s in scenes)
    print(f"{topic}: {len(scenes)} scenes, {total:.1f}s = {total / 60:.2f} min", flush=True)
    os.makedirs(f"{BUILD}/stills", exist_ok=True)
    os.makedirs(f"{OUT}/final", exist_ok=True)
    t = 0
    with open(f"{BUILD}/plan_{topic}.txt", "w") as fh:
        for i, s in enumerate(scenes):
            fh.write(f"{i:4d} {int(t // 60):3d}:{int(t % 60):02d} {s.dur:6.1f} {'*' if s.spec.get('cut') else ' '} {s.spec['type']:7s} {describe(s.spec)}\n")
            t += s.dur
    if "--plan" in sys.argv:
        print(open(f"{BUILD}/plan_{topic}.txt").read())
        return
    if "--stills" in sys.argv:
        for a in sys.argv[sys.argv.index("--stills") + 1:]:
            i, tt = a.split(":")
            sc = scenes[int(i)]
            tt = float(tt) if float(tt) >= 0 else sc.dur + float(tt)
            sc.draw(tt).resize((960, 540)).save(f"{BUILD}/stills/{topic}_{i}_{tt:.1f}.png")
        return
    if "--thumb" in sys.argv:
        thumb(topic, scenes[0])
        return
    if "--shorts" in sys.argv:
        make_shorts(topic, scenes)
        return
    ev, t = [], 0.0
    for s in scenes:
        ev += [(t + a, k, x) for a, k, x in s.ev]
        t += s.dur
    wav = f"{BUILD}/audio_{topic}.wav"
    audio.mix(ev, total, wav)
    print("audio mixed", flush=True)
    os.makedirs(f"{BUILD}/seg_{topic}", exist_ok=True)
    uniq = {}
    for s, sc in zip(specs, scenes):
        uniq.setdefault(seg_path(topic, s), (s, sc.dur))
    jobs = [(topic, s) for s, _ in sorted(uniq.values(), key=lambda x: -x[1])]
    t0, done, utotal = time.time(), 0, sum(d for _, d in uniq.values())
    with mp.Pool(4) as pool:
        for nf in pool.imap_unordered(render_scene, jobs):
            done += nf
            if int(done / FPS / utotal * 20) != int((done - nf) / FPS / utotal * 20):
                print(f"{done / FPS / utotal * 100:.0f}% in {time.time() - t0:.0f}s", flush=True)
    lst = f"{BUILD}/list_{topic}.txt"
    with open(lst, "w") as fh:
        for s in specs:
            fh.write(f"file '{seg_path(topic, s)}'\n")
    final = f"{OUT}/final/brainy-bubbs-{tp['slug']}.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                           "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2",
                           "-movflags", "+faststart", "-shortest", final])
    thumb(topic, scenes[0])
    print("DONE", final, f"{os.path.getsize(final) / 2 ** 20:.0f} MiB", flush=True)


def thumb(topic, intro):
    tp = topics.TOPICS[topic]
    im = intro.draw(intro.dur - .1)
    os.makedirs(f"{OUT}/final/thumbnails", exist_ok=True)
    im.resize((1280, 720), Image.LANCZOS).save(f"{OUT}/final/thumbnails/{tp['slug']}.png")


def make_shorts(topic, scenes):
    import shorts
    tp = topics.TOPICS[topic]
    os.makedirs(f"{OUT}/final/shorts", exist_ok=True)

    def take(kinds, skip=0, limit=57.0, step=1):
        out, tot = [], 0.0
        pool = [s for s in scenes if s.spec["type"] in kinds][skip::step]
        for s in pool:
            if tot + s.dur > limit:
                break
            out.append((s, None))
            tot += s.dur
        return out

    if "--reels" in sys.argv:
        pre = tp["slug"].split("-")[0]
        os.makedirs(f"{OUT}/final/reels", exist_ok=True)
        seen = set()
        for s in scenes:
            lab = str(s.spec.get("label", ""))
            if s.spec["type"] != "show" or not lab or lab in seen or s.dur > 30:
                continue
            seen.add(lab)
            short_lab = lab.split()[0] if topic == "alphabet" else lab
            name = f"{pre}-{short_lab.lower().replace(' ', '-')}"
            dst = f"{OUT}/final/reels/{name}.mp4"
            if not os.path.exists(dst):
                shorts.short("reel_" + name, (f"The letter {short_lab}!" if topic == "alphabet" else f"{short_lab}!"), [(s, None)], out=dst)
        return

    if "--more" in sys.argv:
        pre = tp["slug"].split("-")[0]
        def key(s):
            sp = s.spec
            return sp.get("label") or sp.get("q", "") + sp.get("a", "")
        for kind, n, word in (("show", 6, None), ("quiz", 3, "Can you guess?"), ("pick", 3, "Which one?"),
                              ("mix", 2, "Mix the colours!"), ("sides", 2, "Count the sides!")):
            seen, pool = set(), []
            for s in scenes:
                if s.spec["type"] == kind and key(s) not in seen:
                    seen.add(key(s)); pool.append(s)
            wins, cur, tot = [], [], 0.0
            for s in pool:
                if cur and tot + s.dur > 57.0:
                    wins.append(cur); cur, tot = [], 0.0
                if s.dur <= 57.0:
                    cur.append(s); tot += s.dur
            if cur:
                wins.append(cur)
            first = 2 if (topic == "alphabet" and kind == "show") else 1
            for wi, w in enumerate(wins[first:first + n], first + 1):
                name = f"{pre}-{kind}-{wi:02d}"
                dst = f"{OUT}/final/shorts/{name}.mp4"
                if os.path.exists(dst):
                    continue
                if word is None:
                    labs = [str(s.spec.get("label", "")).split()[0] if topic == "alphabet" else str(s.spec.get("label", "")) for s in w]
                    title = " and ".join(l for l in labs[:2] if l) + "!"
                else:
                    title = word
                shorts.short(name, title, [(s, None) for s in w], out=dst)
        return

    plan = {
        "alphabet": [("abc-a-b", "A and B!", take(("show",), 0)), ("abc-what-letter", "What letter?", take(("quiz",), 0)),
                     ("abc-starts-with", "Starts with...?", take(("pick",), 0)), ("abc-c-d", "C and D!", take(("show",), 2))],
        "colours": [("colours-red-orange", "Red and orange!", take(("show",), 0)), ("colours-what-colour", "What colour?", take(("quiz",), 0)),
                    ("colours-mixing", "Mix the colours!", take(("mix",), 0)), ("colours-find-it", "Find the colour!", take(("pick",), 0))],
        "shapes": [("shapes-circle-square", "Circle and square!", take(("show",), 0)), ("shapes-what-shape", "What shape?", take(("quiz",), 0)),
                   ("shapes-count-sides", "Count the sides!", take(("sides",), 0)), ("shapes-find-it", "Find the shape!", take(("pick",), 0))],
        "animals": [("animals-cow-pig", "On the farm!", take(("show",), 0)), ("animals-who-is-it", "Who is it?", take(("quiz",), 0)),
                    ("animals-find-it", "Find the animal!", take(("pick",), 0)), ("animals-lion-elephant", "In the wild!", take(("show",), 10))],
        "days": [("days-monday-tuesday", "Days of the week!", take(("show",), 0)), ("days-what-comes-next", "What day is next?", take(("quiz",), 0)),
                 ("days-months", "Months of the year!", take(("show",), 7)), ("days-weekend", "The weekend!", take(("show",), 5))],
    }[topic]
    for name, title, parts in plan:
        shorts.short(name, title, parts, out=f"{OUT}/final/shorts/{name}.mp4")


if __name__ == "__main__":
    main()
