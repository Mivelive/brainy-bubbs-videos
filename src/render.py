"""Scene timeline + frame renderer for the counting video."""
import math, os, random, subprocess, sys, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import config
from config import W, H, FPS, BEAT, BAR, word, PRAISE, RHYMES, BUILD, ASSETS
import soundfile as sf

PAL = ["#ff4d6d", "#ff8c1a", "#f2a900", "#2fbf71", "#1ea7fd", "#7a5cff", "#ff5ec4", "#00b8a9", "#e8590c", "#4263eb"]
NAVY = "#2b2d42"
THEMES = {
    "meadow": dict(sky=("#6ec6ff", "#d6f1ff"), hills=("#8fd96b", "#5fbf4a"), deco="1f31e"),
    "ocean": dict(sky=("#4fd1d9", "#d4fbff"), hills=("#ffe2a8", "#f6c66f"), deco="1f41a"),
    "sunset": dict(sky=("#ff9e7a", "#ffe3c2"), hills=("#c78bff", "#9a63e0"), deco="1f308"),
    "candy": dict(sky=("#ff9fcb", "#ffeaf4"), hills=("#9be7d8", "#5fd0bb"), deco="1f388"),
    "night": dict(sky=("#141a52", "#3d4bb0"), hills=("#2a3288", "#1c2268"), deco="1f319"),
    "disco": dict(sky=("#2a0a5e", "#8a1fb0"), hills=("#ff3fa4", "#c2188f"), deco="1f31f"),
}


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def darker(h, k=.62):
    return tuple(int(c * k) for c in rgb(h))


def vdur(key):
    return sf.info(config.clip_file(key)).duration


def bars_for(seconds):
    return max(1, math.ceil(seconds / BAR))


# ------------------------------------------------------------------ drawing helpers
@functools.lru_cache(None)
def font(size, wght=700):
    f = ImageFont.truetype(os.path.join(ASSETS, "Fredoka.ttf"), size)
    axes = f.get_variation_axes()
    vals = []
    for a in axes:
        nm = a["name"]
        nm = nm.decode() if isinstance(nm, bytes) else nm
        vals.append(wght if "eight" in nm else a["default"])
    f.set_variation_by_axes(vals)
    return f


class Spr:
    """An RGBA sprite with cached scaled / rotated versions."""
    def __init__(self, img):
        self.img = img
        self.cache = {}

    def get(self, w, angle=0):
        w = max(4, int(round(w / 4)) * 4)
        angle = int(round(angle / 3)) * 3
        k = (w, angle)
        if k not in self.cache:
            if len(self.cache) > getattr(self, 'limit', 400):
                self.cache.clear()
            h = max(4, round(self.img.height * w / self.img.width))
            im = self.img.resize((w, h), Image.LANCZOS)
            if angle:
                im = im.rotate(angle, Image.BICUBIC, expand=True)
            self.cache[k] = im
        return self.cache[k]


def put(frame, spr, cx, cy, w=None, angle=0):
    im = spr.get(w or spr.img.width, angle)
    frame.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)


@functools.lru_cache(None)
def emoji(code):
    im = Image.open(f"{BUILD}/emoji/3D_{code}.png").convert("RGBA")
    bb = im.getbbox()
    im = im.crop(bb)
    s = max(im.size)
    sq = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    sq.paste(im, ((s - im.width) // 2, (s - im.height) // 2))
    return Spr(sq)


@functools.lru_cache(None)
def text(txt, size, fill, stroke=None, sw=0, max_w=None, wght=700):
    while True:
        f = font(size, wght)
        l, t, r, b = f.getbbox(txt, stroke_width=sw)
        if not max_w or r - l <= max_w or size < 24:
            break
        size = int(size * .94)
        sw = int(sw * .94)
    pad = 6
    im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((pad - l, pad - t), txt, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
    return Spr(im)


def numspr(n, size, max_w=None, white=False):
    c = PAL[(int(n) - 1) % 10] if str(n).isdigit() else PAL[5]
    if white:
        return text(str(n), size, "#ffffff", rgb(c), int(size * .06), max_w)
    return text(str(n), size, c, darker(c), int(size * .035), max_w)


def ease_back(x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def pop(t, t0, d=.35):
    return ease_back((t - t0) / d)


def pulse(t, t0, amt=.25, d=.3):
    x = (t - t0) / d
    return 1 + amt * math.sin(math.pi * x) if 0 <= x <= 1 else 1.0


@functools.lru_cache(None)
def background(theme, panels):
    th = THEMES[theme]
    a, b = np.array(rgb(th["sky"][0]), float), np.array(rgb(th["sky"][1]), float)
    g = np.linspace(0, 1, H)[:, None, None]
    arr = (a * (1 - g) + b * g).astype(np.uint8)
    im = Image.fromarray(np.broadcast_to(arr, (H, W, 3)).copy(), "RGB").convert("RGBA")
    S = 2
    ov = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    rnd = random.Random(theme)
    if theme == "night":
        for _ in range(140):
            x, y, r = rnd.randrange(W * S), rnd.randrange(int(H * S * .8)), rnd.choice([2, 3, 3, 5])
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 230, rnd.randrange(120, 255)))
    elif theme == "disco":
        for i in range(16):  # coloured disco lights
            x, y, rr = rnd.randrange(W * S), rnd.randrange(int(H * S * .75)), rnd.randrange(120, 300)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=rgb(PAL[i % 10]) + (70,))
        for _ in range(90):
            x, y, rr = rnd.randrange(W * S), rnd.randrange(int(H * S * .8)), rnd.choice([3, 4, 6])
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, rnd.randrange(120, 255)))
    else:
        for _ in range(7):   # soft clouds
            x, y = rnd.randrange(W * S), rnd.randrange(int(H * S * .35))
            for k in range(4):
                r = rnd.randrange(60, 120)
                d.ellipse([x + k * 90 - r, y - r + rnd.randrange(-20, 20), x + k * 90 + r, y + r], fill=(255, 255, 255, 150))
    d.ellipse([-400 * S, 820 * S, 1300 * S, 1500 * S], fill=rgb(th["hills"][0]) + (255,))
    d.ellipse([800 * S, 880 * S, 2400 * S, 1600 * S], fill=rgb(th["hills"][1]) + (255,))
    im.alpha_composite(ov.resize((W, H), Image.LANCZOS))
    if panels:
        ov = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        boxes = {"split": [(60, 90, 640, 990), (700, 90, 1860, 990)], "full": [(60, 90, 1860, 990)]}[panels]
        for (x0, y0, x1, y1) in boxes:
            d.rounded_rectangle([x0 * S, (y0 + 10) * S, x1 * S, (y1 + 10) * S], 60 * S, fill=(0, 0, 40, 40))
            d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], 60 * S, fill=(255, 255, 255, 235))
        im.alpha_composite(ov.resize((W, H), Image.LANCZOS))
    return im.convert("RGB")


def confetti(frame, t, t0, cx, cy, seed=0, n=44):
    tt = t - t0
    if tt < 0 or tt > 2.2:
        return
    rnd = random.Random(seed)
    d = ImageDraw.Draw(frame)
    for i in range(n):
        ang = rnd.uniform(-math.pi, 0)
        sp = rnd.uniform(350, 950)
        col = rgb(PAL[i % 10])
        r = rnd.uniform(7, 15) * max(0, 1 - tt / 2.2) ** .5
        x = cx + rnd.uniform(-200, 200) + math.cos(ang) * sp * tt
        y = cy + math.sin(ang) * sp * tt + 700 * tt * tt
        if 0 < y < H and r > 1:
            if i % 3:
                d.ellipse([x - r, y - r, x + r, y + r], fill=col)
            else:
                d.rectangle([x - r, y - r * .6, x + r, y + r * .6], fill=col)


def card(frame, t, label, t_change, wordtxt=None):
    """Left card: big number + its word."""
    s = numspr(label, 440 if len(str(label)) == 1 else 340, max_w=500)
    sc = .6 + .4 * pop(t, t_change, .3) if t - t_change < .3 else 1.0
    if sc > 0:
        put(frame, s, 350, 470, s.img.width * sc)
    if wordtxt:
        ws = text(wordtxt, 100, NAVY, max_w=500)
        put(frame, ws, 350, 850)


# ------------------------------------------------------------------ scenes
class Scene:
    def __init__(self, spec):
        self.spec = spec
        self.ev = []           # (t, kind, arg)
        self.theme = spec["theme"]
        self.build()

    def say(self, t, key):
        self.ev.append((t, "voice", key))


class Count(Scene):
    def build(self):
        sp = self.spec
        self.n = n = sp["n"]
        code, s, p = sp["item"]
        self.code, self.name, self.plural = code, (s if n == 1 else p), p
        self.quiz = sp["quiz"]
        if self.quiz:
            self.say(.15, f"How many {p}?")
            self.say(2 * BAR + .1, "Let's count!")
            self.tc = 3 * BAR
        else:
            self.say(.15, word(n))
            self.tc = BAR
        self.times = [self.tc + i * 2 * BEAT for i in range(n)]
        for i, tt in enumerate(self.times):
            self.say(tt, word(i + 1))
            self.ev.append((tt, "pop", i + 1))
        self.te = self.tc + math.ceil(n / 2) * BAR
        self.phrase = f"{word(n).capitalize()} {self.name}!"
        self.say(self.te + .05, self.phrase)
        self.ev.append((self.te, "cheer", None))
        self.dur = self.te + 2 * BAR
        if n % 2 == 0 or self.quiz:
            self.say(self.te + BAR + .1, PRAISE[(n * 7 + len(self.name)) % len(PRAISE)])
        # layout
        x0, y0, w, h = 740, 125, 1080, 680
        best = None
        for rows in range(1, 5):
            cols = math.ceil(n / rows)
            cell = min(w / cols, h / rows, 460)
            if best is None or cell > best[0] * 1.15:
                best = (cell, rows, cols)
        cell, rows, cols = best
        self.size = cell * .76
        self.pos = []
        for i in range(n):
            r, c = divmod(i, cols)
            inrow = min(cols, n - r * cols)
            cx = x0 + w / 2 + (c - (inrow - 1) / 2) * cell
            cy = y0 + h / 2 + (r - (rows - 1) / 2) * cell
            self.pos.append((cx, cy))

    def draw(self, t):
        f = background(self.theme, "split").copy()
        n = self.n
        k = sum(1 for tt in self.times if t >= tt)      # how many counted so far
        if t < self.tc:
            if self.quiz:
                card(f, t, "?", 0)
            else:
                card(f, t, n, 0, word(n))
        elif t < self.te and k < n or (k >= 1 and t < self.te):
            card(f, t, k, self.times[k - 1], word(k))
        else:
            card(f, t, n, self.te, word(n))
        spr = emoji(self.code)
        for i, (cx, cy) in enumerate(self.pos):
            ta = (.1 + .05 * i) if self.quiz else self.times[i]
            sc = pop(t, ta)
            if sc <= 0:
                continue
            counted = t >= self.times[i]
            sc *= pulse(t, self.times[i], .28, .4) if self.quiz else 1
            y = cy + 5 * math.sin(t * 2.2 + i * 1.3)
            ang = 0
            if t >= self.te:
                ph = (t - self.te) / BEAT
                y -= abs(math.sin(math.pi * ph)) * self.size * .14
                ang = 7 * math.sin(math.pi * ph + i)
            put(f, spr, cx, y, self.size * sc, ang)
            if counted:
                bs = self.size * .40 * pop(t, self.times[i], .3)
                if bs > 6:
                    bx, by = cx + self.size * .36, y + self.size * .36
                    d = ImageDraw.Draw(f)
                    col = rgb(PAL[i % 10])
                    d.ellipse([bx - bs / 2, by - bs / 2, bx + bs / 2, by + bs / 2], fill=col, outline="white", width=max(2, int(bs * .07)))
                    ts = text(str(i + 1), 120, "#ffffff")
                    put(f, ts, bx, by - bs * .02, ts.img.width * bs * .6 / 120 * (1 if i < 9 else .85))
        if self.quiz and t < self.tc:
            q = text(f"How many {self.plural}?", 84, NAVY, max_w=1060)
            put(f, q, 1280, 905, q.img.width * pop(t, .1))
        if t >= self.te:
            cap = text(f"{n} {self.name}!", 92, PAL[(n - 1) % 10], darker(PAL[(n - 1) % 10]), 3, max_w=1060)
            put(f, cap, 1280, 905, cap.img.width * pop(t, self.te) * pulse(t, self.te + BEAT * 2, .08, BEAT))
            confetti(f, t, self.te, 1280, 700, seed=n)
        return f


GX, GY, GC, GG = 843, 103, 82, 6


@functools.lru_cache(None)
def cell(n, filled):
    S = 2
    im = Image.new("RGBA", (GC * S, GC * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = rgb(PAL[((n - 1) // 10) % 10]) if filled else rgb("#e6eaf5")
    d.rounded_rectangle([0, 0, GC * S - 1, GC * S - 1], 18 * S, fill=col)
    fnt = font(int((40 if n < 100 else 32 if n < 1000 else 25) * S), 700)
    l, t, r, b = fnt.getbbox(str(n))
    d.text(((GC * S - (r - l)) / 2 - l, (GC * S - (b - t)) / 2 - t), str(n), font=fnt, fill="#ffffff" if filled else "#aeb6d1")
    return Spr(im.resize((GC, GC), Image.LANCZOS))


def cell_xy(n):
    r, c = divmod(n - 1, 10)
    return GX + c * (GC + GG) + GC / 2, GY + r * (GC + GG) + GC / 2


class Grid(Scene):
    step = 2 * BEAT

    def numbers(self):
        return list(range(self.spec["lo"], self.spec["hi"] + 1))

    def lead_end(self):
        return self.spec["lead"], self.spec["end"]

    def build(self):
        lead, end = self.lead_end()
        self.nums = self.numbers()
        self.say(.2, lead)
        self.tc = bars_for(vdur(lead) + .6) * BAR
        self.times = [self.tc + i * self.step for i in range(len(self.nums))]
        for i, (n, tt) in enumerate(zip(self.nums, self.times)):
            self.say(tt, word(n))
            self.ev.append((tt, "pop", (i % 10) + 1))
        self.te = self.tc + bars_for(len(self.nums) * self.step - .01) * BAR
        self.say(self.te + .05, end)
        self.ev.append((self.te, "cheer", None))
        self.dur = self.te + bars_for(vdur(end) + 1.4) * BAR
        self.state = None
        self.done = 0

    def prefilled(self, n):
        return n < self.nums[0]

    def fill(self, n):
        put(self.state, cell(n, True), *cell_xy(n))

    def draw(self, t):
        if self.state is None:
            self.state = background(self.theme, "split").copy()
            for n in range(1, 101):
                put(self.state, cell(n, self.prefilled(n)), *cell_xy(n))
        while self.done < len(self.nums) and t >= self.times[self.done] + .3:
            self.fill(self.nums[self.done])
            self.done += 1
        f = self.state.copy()
        k = sum(1 for tt in self.times if t >= tt)
        if k == 0:
            st = emoji("1f31f")
            put(f, st, 350, 480 - abs(math.sin(math.pi * t / BEAT)) * 40, 300)
            lab = text("Ready?", 110, NAVY)
            put(f, lab, 350, 850)
        else:
            n = self.nums[k - 1]
            card(f, t, n, self.times[k - 1] if t < self.te else self.te, word(n))
            if k > self.done:
                x, y = cell_xy(n)
                sc = 1 + 1.1 * max(0, 1 - (t - self.times[k - 1]) / .3)
                put(f, cell(n, True), x, y, GC * sc)
        if t >= self.te:
            confetti(f, t, self.te, 1280, 600, seed=7, n=70)
            confetti(f, t, self.te + BAR, 350, 600, seed=9, n=40)
        return f


class Tens(Grid):
    step = BAR

    def numbers(self):
        return list(range(10, 101, 10))

    def lead_end(self):
        return "Now let's count by tens!", "Counting by tens is fun!"

    def prefilled(self, n):
        return False

    def fill(self, n):
        for m in range(n - 9, n + 1):
            put(self.state, cell(m, True), *cell_xy(m))


class Parade(Scene):
    def build(self):
        lo, hi = self.spec["lo"], self.spec["hi"]
        self.nums = list(range(lo, hi + 1))
        lead = f"Let's count from {word(lo)} to {word(hi)}!"
        self.say(.2, lead)
        self.tc = bars_for(vdur(lead) + .6) * BAR
        self.times = [self.tc + i * 2 * BEAT for i in range(len(self.nums))]
        for i, (n, tt) in enumerate(zip(self.nums, self.times)):
            self.say(tt, word(n))
            self.ev.append((tt, "pop", i + 1))
        self.te = self.tc + 5 * BAR
        self.say(self.te + .05, "Hooray!")
        self.ev.append((self.te, "cheer", None))
        self.dur = self.te + 2 * BAR

    def draw(self, t):
        f = background(self.theme, "full").copy()
        for i, (n, tt) in enumerate(zip(self.nums, self.times)):
            sc = pop(t, tt)
            if sc <= 0:
                continue
            r, c = divmod(i, 5)
            cx, cy = 60 + 180 + c * 360, 330 + r * 400
            s = numspr(n, 250, max_w=320)
            y = cy
            if t >= self.te:
                y -= abs(math.sin(math.pi * (t - self.te) / BEAT + i * .5)) * 50
            else:
                sc *= pulse(t, tt + .35, .12, .5)
            put(f, s, cx, y, s.img.width * sc)
        if t < self.tc:
            lab = text("Count with me!", 150, PAL[4], darker(PAL[4]), 5)
            put(f, lab, W / 2, 540, lab.img.width * pop(t, .1) * (1 + .03 * math.sin(math.pi * t / BEAT)))
        if t >= self.te:
            confetti(f, t, self.te, W / 2, 620, seed=3, n=80)
        return f


class Rocket(Scene):
    def build(self):
        lead = "Let's count backwards! Ready?"
        self.say(.2, lead)
        self.tc = bars_for(vdur(lead) + .6) * BAR
        self.nums = list(range(10, 0, -1))
        self.times = [self.tc + i * 2 * BEAT for i in range(10)]
        for n, tt in zip(self.nums, self.times):
            self.say(tt, word(n))
            self.ev.append((tt, "pop", n))
        self.te = self.tc + 5 * BAR
        self.say(self.te + .05, "Blast off!")
        self.ev.append((self.te, "whoosh", None))
        self.ev.append((self.te + .3, "cheer", None))
        self.dur = self.te + 2 * BAR

    def draw(self, t):
        f = background("night", None).copy()
        k = sum(1 for tt in self.times if t >= tt)
        rk = emoji("1f680")
        shake = (k / 10) * 9
        x = 1420 + math.sin(t * 47) * shake
        y = 600 + math.cos(t * 53) * shake
        if t >= self.te:
            tt = t - self.te
            y -= 900 * tt * tt + 60 * tt
        if y > -400:
            put(f, rk, x, y, 520, 45)
        if t < self.tc:
            lab = text("Ready?", 220, "#ffffff", rgb(PAL[4]), 10)
            put(f, lab, 620, 540, lab.img.width * pop(t, .1))
        elif t < self.te:
            n = self.nums[k - 1]
            s = numspr(n, 560, white=True)
            put(f, s, 620, 520, s.img.width * pop(t, self.times[k - 1], .3))
        else:
            lab = text("Blast off!", 230, "#ffd43b", rgb("#e8590c"), 10)
            put(f, lab, 760, 540, lab.img.width * pop(t, self.te) * (1 + .04 * math.sin(math.pi * t / BEAT * 2)))
            confetti(f, t, self.te + .2, 760, 700, seed=5, n=70)
        return f


class Chant(Scene):
    def build(self):
        self.lines = RHYMES[self.spec["key"]]
        t = BEAT
        self.times = []
        for ln in self.lines:
            self.times.append(t)
            self.say(t, ln)
            t += math.ceil((vdur(ln) + .25) / BEAT) * BEAT
        self.dur = bars_for(t + BEAT) * BAR

    def draw(self, t):
        f = background(self.theme, "full").copy()
        k = sum(1 for tt in self.times if t >= tt)
        note = emoji("1f3b5")
        for i, x in enumerate((230, 1690)):
            put(f, note, x, 240 - abs(math.sin(math.pi * t / BEAT + i)) * 40, 190, 10 * math.sin(math.pi * t / BEAT))
        deco = emoji(THEMES[self.theme]["deco"])
        put(f, deco, W / 2, 245 + 10 * math.sin(t * 2), 230)
        if k:
            pair = (k - 1) // 2
            for j in range(2):
                i = pair * 2 + j
                if i < len(self.lines) and t >= self.times[i]:
                    col = PAL[(i * 3 + 4) % 10]
                    s = text(self.lines[i], 112, col, darker(col), 3, max_w=1640)
                    put(f, s, W / 2, 520 + j * 190, s.img.width * pop(t, self.times[i]) * pulse(t, self.times[i] + .35, .04, BEAT))
        return f


class Say(Scene):
    def build(self):
        self.say(.25, self.spec["text"])
        self.dur = bars_for(vdur(self.spec["text"]) + .9) * BAR

    def draw(self, t):
        f = background(self.theme, "full").copy()
        e = emoji(self.spec["emoji"])
        put(f, e, W / 2, 360 - abs(math.sin(math.pi * t / BEAT)) * 45, 330 * pop(t, 0))
        s = text(self.spec["text"], 120, PAL[5], darker(PAL[5]), 3, max_w=1640)
        put(f, s, W / 2, 720, s.img.width * pop(t, .2))
        return f


class Intro(Scene):
    def build(self):
        a, b = "Hello, little friends!", "Let's count together!"
        self.say(.6, a)
        self.tb = .6 + vdur(a) + .5
        self.say(self.tb, b)
        self.ev.append((self.tb + vdur(b) + .1, "cheer", None))
        self.tcheer = self.tb + vdur(b) + .1
        self.dur = bars_for(self.tcheer + 2.6) * BAR

    def draw(self, t):
        f = background(self.theme, None).copy()
        title = "Let's Count!"
        x = (W - sum((text(c, 230, PAL[i % 10], (255, 255, 255), 13).img.width - 20) if c != " " else 70 for i, c in enumerate(title))) / 2
        for i, ch in enumerate(title):
            if ch == " ":
                x += 70
                continue
            col = PAL[i % 10]
            s = text(ch, 230, col, (255, 255, 255), 13)
            sc = pop(t, .1 + i * .07)
            if sc > 0:
                y = 400 - abs(math.sin(math.pi * t / BEAT + i * .6)) * 30
                put(f, s, x + s.img.width / 2, y, s.img.width * sc)
            x += s.img.width - 20
        for i, n in enumerate([1, 2, 3, 4, 5]):
            s = numspr(n, 210, white=True)
            sc = pop(t, .9 + i * .18)
            if sc > 0:
                put(f, s, 480 + i * 240, 760 - abs(math.sin(math.pi * t / BEAT + i)) * 40, s.img.width * sc)
        for i, (c, x, y) in enumerate([("1f388", 130, 170), ("2b50", 1790, 160), ("1f986", 190, 800), ("1f9f8", 1730, 790)]):
            put(f, emoji(c), x, y + 14 * math.sin(t * 2 + i), (170 if i < 2 else 220) * pop(t, .4 + .15 * i), 8 * math.sin(t * 1.7 + i))
        import brand
        lk = brand.lockup(150)
        put(f, lk, W / 2, 125, lk.img.width * pop(t, .05, .5))
        confetti(f, t, self.tcheer, W / 2, 700, seed=1, n=80)
        return f


class Outro(Scene):
    def build(self):
        a, b = "Great counting, everyone!", "See you next time! Bye bye!"
        self.say(.5, a)
        self.tb = .5 + vdur(a) + .6
        self.say(self.tb, b)
        self.ev.append((.3, "cheer", None))
        self.dur = bars_for(self.tb + vdur(b) + 4.5) * BAR

    def draw(self, t):
        f = background("night", None).copy()
        put(f, emoji("1f319"), 180, 170, 190, 6 * math.sin(t))
        s = text("Great counting!", 180, "#ffd43b", rgb("#e8590c"), 9)
        put(f, s, W / 2, 330, s.img.width * pop(t, .2) * (1 + .03 * math.sin(math.pi * t / BEAT)))
        if t >= self.tb:
            b = text("Bye bye!", 230, "#ffffff", rgb(PAL[6]), 10)
            put(f, b, W / 2 - 160, 700, b.img.width * pop(t, self.tb))
            put(f, emoji("1f44b"), 1400, 700, 300 * pop(t, self.tb + .2), 18 * math.sin(math.pi * t / BEAT))
        import brand
        lk = brand.lockup(170)
        put(f, lk, W / 2, 950 + 6 * math.sin(t * 2), lk.img.width * pop(t, .6, .5))
        confetti(f, t, .3, W / 2, 700, seed=2, n=80)
        return f


KIND = dict(count=Count, grid=Grid, tens=Tens, parade=Parade, rocket=Rocket, chant=Chant, say=Say, intro=Intro, outro=Outro)


def make(spec):
    return KIND[spec["type"]](spec)


def render_scene(args):
    idx, spec = args
    out = f"{BUILD}/seg/{idx:04d}.mp4"
    sc = make(spec)
    nf = int(round(sc.dur * FPS))
    if os.path.exists(out + ".ok"):
        return idx, nf
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                          "-pix_fmt", "yuv420p", "-g", "60", "-threads", "2", out], stdin=subprocess.PIPE)
    for i in range(nf):
        p.stdin.write(sc.draw(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f"ffmpeg failed on {idx}")
    open(out + ".ok", "w").close()
    return idx, nf


if __name__ == "__main__":
    import multiprocessing as mp, time, audio
    specs = config.programme()
    scenes = [make(s) for s in specs]
    total = sum(s.dur for s in scenes)
    print(f"{len(scenes)} scenes, {total:.1f}s = {total / 60:.2f} min", flush=True)
    if "--plan" in sys.argv:
        t = 0
        for s in scenes:
            print(f"{t / 60:6.2f}  {s.dur:6.1f}  {s.spec['type']:7s} {s.spec.get('n', '')} {s.spec.get('item', ('', ''))[1]}")
            t += s.dur
        sys.exit()
    if "--stills" in sys.argv:
        os.makedirs(f"{BUILD}/stills", exist_ok=True)
        for a in sys.argv[sys.argv.index("--stills") + 1:]:
            i, tt = a.split(":")
            sc = scenes[int(i)]
            tt = float(tt) if float(tt) >= 0 else sc.dur + float(tt)
            for k in range(int(tt * FPS) + 1):      # advance stateful scenes
                im = sc.draw(k / FPS) if (sc.spec["type"] in ("grid", "tens") or k == int(tt * FPS)) else None
            im.resize((960, 540)).save(f"{BUILD}/stills/{i}_{tt:.1f}.png")
        sys.exit()
    ev, t = [], 0.0
    for s in scenes:
        ev += [(t + a, k, x) for a, k, x in s.ev]
        t += s.dur
    audio.mix(ev, total, f"{BUILD}/audio.wav")
    print("audio mixed", flush=True)
    if "--audio-only" in sys.argv:
        sys.exit()
    order = sorted(range(len(specs)), key=lambda i: -scenes[i].dur)
    t0, done = time.time(), 0
    with mp.Pool(4) as pool:
        for idx, nf in pool.imap_unordered(render_scene, [(i, specs[i]) for i in order]):
            done += nf
            print(f"scene {idx} done; {done / FPS / total * 100:.1f}% in {time.time() - t0:.0f}s", flush=True)
    with open(f"{BUILD}/list.txt", "w") as fh:
        for i in range(len(specs)):
            fh.write(f"file 'seg/{i:04d}.mp4'\n")
    os.makedirs(config.OUT, exist_ok=True)
    final = f"{config.OUT}/counting-1-to-100.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{BUILD}/list.txt",
                           "-i", f"{BUILD}/audio.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2",
                           "-movflags", "+faststart", "-shortest", final])
    print("DONE", final, flush=True)
