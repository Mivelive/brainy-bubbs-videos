"""Video 2: count straight from 1 to 1000 in a 'number, tok-tok' rhythm."""
import math, os, subprocess, sys, time, functools
from PIL import Image
import config, render as R
from config import W, H, FPS, BEAT, BAR, BUILD, word, MASCOTS, K_THEMES
from render import put, text, emoji, numspr, pop, pulse, confetti, background, cell, PAL, NAVY, vdur

DANCE = config.DANCE
SEG = f"{BUILD}/seg1000" + ("d" if DANCE else "")
HOP = 55


@functools.lru_cache(None)
def grey_star():
    im = emoji("2b50").img
    g = Image.new("RGBA", im.size, (255, 255, 255, 0))
    g.putalpha(im.getchannel("A").point(lambda a: a * 110 // 255))
    return R.Spr(g)


def stars(frame, done, t=None, t_new=None):
    for i in range(10):
        x = 770 + i * 113
        if i < done:
            sc = 1.0
            if t is not None and i == done - 1 and t_new is not None:
                sc = pop(t, t_new, .5)
            put(frame, grey_star(), x, 47, 66)
            if sc > 0:
                put(frame, emoji("2b50"), x, 47, 70 * sc)
        else:
            put(frame, grey_star(), x, 47, 66)


def eq_bars(frame, t):
    """Beat bars along the bottom edge (dance version)."""
    from PIL import ImageDraw
    d = ImageDraw.Draw(frame)
    b = int(t / BEAT)
    e = max(0.0, 1 - (t / BEAT - b)) ** 1.5
    n = 48
    for i in range(n):
        hgt = 10 + 62 * e * (.35 + .65 * abs(math.sin(i * 1.7 + b * 2.3)))
        x = 24 + i * (W - 48) / n
        d.rounded_rectangle([x + 4, H - 6 - hgt, x + (W - 48) / n - 4, H - 6], 8, fill=R.rgb(PAL[(i + b) % 10]))


def cxy(n):
    r, c = divmod((n - 1) % 100, 10)
    return R.GX + c * (R.GC + R.GG) + R.GC / 2, R.GY + r * (R.GC + R.GG) + R.GC / 2


class Hundred(R.Scene):
    def build(self):
        h = self.h = self.spec["h"]
        self.nums = list(range(h * 100 + 1, h * 100 + 101))
        self.beats = 4 if h == 0 else (8 if DANCE else 6)
        step = self.beats * BEAT
        self.times = [BAR + i * step for i in range(100)]
        for i, (n, tt) in enumerate(zip(self.nums, self.times)):
            self.say(tt, word(n))
            self.ev.append((tt, "pop", (i % 10) + 1))
            self.ev.append((tt + (self.beats - 2) * BEAT, "tok", 0))
            self.ev.append((tt + (self.beats - 1) * BEAT, "tok", 1))
        self.dur = R.bars_for(BAR + 100 * step - .01) * BAR
        self.state, self.done, self.step = None, 0, step

    def draw(self, t):
        if self.state is None:
            self.state = background(self.theme, "split").copy()
            stars(self.state, self.h)
            for n in self.nums:
                put(self.state, cell(n, False), *cxy(n))
        while self.done < 100 and t >= self.times[self.done] + .3:
            put(self.state, cell(self.nums[self.done], True), *cxy(self.nums[self.done]))
            self.done += 1
        f = self.state.copy()
        k = sum(1 for tt in self.times if t >= tt)
        m = emoji(MASCOTS[self.h])
        hop = 0
        if k:
            lt = t - self.times[k - 1]
            for b in (self.beats - 2, self.beats - 1):      # hop on each tok
                x = (lt - b * BEAT) / (BEAT * .8)
                if 0 <= x <= 1:
                    hop = math.sin(math.pi * x)
        if DANCE:
            bt = t / BEAT
            sway = 26 * math.sin(math.pi * bt / 2)
            for j, (code, mx) in enumerate([(MASCOTS[self.h], 215), (MASCOTS[(self.h + 5) % 10], 485)]):
                bob = abs(math.sin(math.pi * bt + j * math.pi / 2)) * 26
                put(f, emoji(code), mx + sway * (1 if j == 0 else -1), 205 - bob - hop * 30, 185 * (1 + .06 * hop),
                    14 * math.sin(math.pi * bt + j * math.pi))
            eq_bars(f, t)
        else:
            put(f, m, 350, 215 - hop * HOP, 210 * (1 + .06 * hop), 8 * math.sin(math.pi * t / BEAT / 2))
        if k == 0:
            lab = text("Ready?", 110, NAVY)
            put(f, lab, 350, 560, lab.img.width * pop(t, .1))
        else:
            n, tc = self.nums[k - 1], self.times[k - 1]
            s = numspr(n, 340 if n < 100 else 300, max_w=510)
            sc = (.6 + .4 * pop(t, tc, .3)) if t - tc < .3 else 1 + .07 * hop + (.035 * max(0, 1 - (t / BEAT) % 1 * 2) if DANCE else 0)
            put(f, s, 350, 520, s.img.width * sc)
            w = word(n)
            if " and " in w:
                a, b = w.split(" and ")
                put(f, text(a + " and", 74, NAVY, max_w=530), 350, 790)
                put(f, text(b, 74, NAVY, max_w=530), 350, 880)
            else:
                put(f, text(w, 92, NAVY, max_w=530), 350, 835)
            if k > self.done:
                x, y = cxy(n)
                put(f, cell(n, True), x, y, R.GC * (1 + 1.1 * max(0, 1 - (t - tc) / .3)))
        return f


class Cheer(R.Scene):
    """Celebration after each hundred."""
    def build(self):
        self.n = self.spec["n"]
        last = self.n == 1000
        a = "One thousand! We did it!" if last else word(self.n).capitalize() + "!"
        self.say(.15, a)
        self.ev.append((0, "cheer", None))
        B = self.B = 2 * BAR if DANCE else BAR
        self.say(B + .1, "You are a counting superstar!" if last else ("Dance break!" if DANCE else "Great counting!"))
        if not last:
            self.say(3 * B + .1, "Let's keep counting!")
        self.ev.append((2 * B, "cheer", None))
        for b in range(int(2 * B / BEAT), int(5 * B / BEAT)):   # little tok groove
            if b % 4 in (2, 3):
                self.ev.append((b * BEAT, "tok", b % 4 == 3))
        self.dur = 5 * B

    def draw(self, t):
        f = background(self.theme, "full").copy()
        stars(f, self.n // 100, t, 0.2)
        s = numspr(self.n, 430, max_w=1100)
        put(f, s, W / 2, 440 - abs(math.sin(math.pi * t / BEAT)) * 30, s.img.width * pop(t, 0) * (1 + .03 * math.sin(2 * math.pi * t / BEAT)))
        BAR = self.B
        cap = "We did it!" if self.n == 1000 else (("Dance break!" if DANCE else "Great counting!") if t < 3 * BAR else "Let's keep counting!")
        c = text(cap, 120, PAL[5], R.darker(PAL[5]), 3)
        put(f, c, W / 2, 800, c.img.width * pop(t, BAR if t < 3 * BAR else 3 * BAR))
        h = self.n // 100
        for i, (code, x) in enumerate([(MASCOTS[h - 1], 290), (MASCOTS[h % 10], 1630)]):
            y = 470 - abs(math.sin(math.pi * t / BEAT + i * math.pi / 2)) * 70
            put(f, emoji(code), x, y, 300 * pop(t, .2 + .2 * i), 12 * math.sin(math.pi * t / BEAT + i))
        if DANCE:
            eq_bars(f, t)
        confetti(f, t, 0, W / 2, 650, seed=self.n, n=90)
        confetti(f, t, 2 * BAR, W / 2, 650, seed=self.n + 1, n=90)
        return f


SUF = "d" if DANCE else ""
AUD = f"{BUILD}/audio1000{SUF}.wav"


def programme():
    P = [dict(type="intro", theme="meadow"),
         dict(type="say", text="Let's dance and count to one thousand!" if DANCE else "Let's count all the way to one thousand!", theme="meadow", emoji="1f31f")]
    for h in range(10):
        P.append(dict(type="hundred", h=h, theme=K_THEMES[h]))
        P.append(dict(type="cheer", n=(h + 1) * 100, theme=K_THEMES[(h + 1) % 10] if h < 9 else "night"))
    P.append(dict(type="outro", theme="night"))
    return P


KIND = dict(R.KIND, hundred=Hundred, cheer=Cheer)
make = lambda spec: KIND[spec["type"]](spec)


def render_scene(args):
    idx, spec = args
    out = f"{SEG}/{idx:04d}.mp4"
    sc = make(spec)
    nf = int(round(sc.dur * FPS))
    if os.path.exists(out + ".ok"):
        return idx, nf
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23" if DANCE else "19",
                          "-pix_fmt", "yuv420p", "-g", "60", "-threads", "2", out], stdin=subprocess.PIPE)
    for i in range(nf):
        p.stdin.write(sc.draw(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f"ffmpeg failed on {idx}")
    open(out + ".ok", "w").close()
    return idx, nf


if __name__ == "__main__":
    import multiprocessing as mp, audio
    os.makedirs(SEG, exist_ok=True)
    specs = programme()
    scenes = [make(s) for s in specs]
    total = sum(s.dur for s in scenes)
    print(f"{len(scenes)} scenes, {total:.1f}s = {total / 60:.2f} min", flush=True)
    if "--stills" in sys.argv:
        os.makedirs(f"{BUILD}/stills", exist_ok=True)
        for a in sys.argv[sys.argv.index("--stills") + 1:]:
            i, tt = a.split(":")
            sc, tt = scenes[int(i)], float(tt)
            for k in range(int(tt * FPS) + 1):
                im = sc.draw(k / FPS) if (sc.spec["type"] == "hundred" or k == int(tt * FPS)) else None
            im.resize((960, 540)).save(f"{BUILD}/stills/k{i}_{tt:.1f}.png")
        sys.exit()
    ev, t = [], 0.0
    for s in scenes:
        ev += [(t + a, k, x) for a, k, x in s.ev]
        t += s.dur
    audio.mix(ev, total, AUD)
    print("audio mixed", flush=True)
    order = sorted(range(len(specs)), key=lambda i: -scenes[i].dur)
    t0, done = time.time(), 0
    with mp.Pool(4) as pool:
        for idx, nf in pool.imap_unordered(render_scene, [(i, specs[i]) for i in order]):
            done += nf
            print(f"scene {idx} done; {done / FPS / total * 100:.1f}% in {time.time() - t0:.0f}s", flush=True)
    with open(f"{BUILD}/list1000{SUF}.txt", "w") as fh:
        for i in range(len(specs)):
            fh.write(f"file 'seg1000{SUF}/{i:04d}.mp4'\n")
    final = f"{config.OUT}/counting-1-to-1000{'-dance' if DANCE else ''}.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{BUILD}/list1000{SUF}.txt",
                           "-i", AUD, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2",
                           "-movflags", "+faststart", "-shortest", final])
    print("DONE", final, flush=True)
