"""Bubbs & Friends voices, v2: less robotic.

Speech: no vocoder at all. Each character is a blend of natural kokoro voice styles; child-like pitch
comes from synthesising a little slower and playing back faster (a clean resample, the classic cartoon trick),
then gentle EQ and a small warm room so the cast sounds recorded together. Each line gets a tiny, repeatable
change in pace so the same character never sounds stamped out.

Singing: still placed on the notes with the WORLD vocoder (it has to hit exact pitches), but now with
human touches: glides between notes, a delayed and slightly uneven vibrato, the speaker's own small pitch
wobbles kept in, a lighter formant shift and the same warm room.
"""
import os, hashlib, functools
import numpy as np, soundfile as sf
import pyworld as pw
from scipy.signal import resample_poly, butter, lfilter, fftconvolve
from scipy.ndimage import uniform_filter1d
import config

VDIR = f"{config.BUILD}/show/voice2"
os.makedirs(VDIR, exist_ok=True)
SR0 = 24000

#           style blend                              speed  pitch  (sung: f0 ratio, formant warp)
CAST = {
    "bubbs": ({"af_heart": .70, "af_bella": .30},      .97, 1.07, 1.03, 1.04),   # warm, curious leader
    "pip":   ({"af_nova": .55, "af_sky": .45},         1.02, 1.24, 1.30, 1.12),  # tiny excitable chick
    "momo":  ({"af_bella": .60, "af_kore": .40},       .96, 1.16, 1.22, 1.09),   # sweet, giggly bunny
    "tuck":  ({"af_river": .60, "am_puck": .40},       .86, 1.05, 1.06, 1.03),   # slow, sleepy, funny turtle
}
SAY = {"E": "ee", "I": "eye", "O": "oh", "a": "uh", "A": "ay", "moo": "moo", "baa": "bah", "woof": "woof",
       "oink": "oink", "quack": "quack", "Momo": "Mo mo", "Bubbs": "Bubs", "la": "lah"}
FIX = {"Bubbs": "Bubs", "Momo": "Mo-mo", "Itsy": "It-see"}
_k = None


def _kokoro():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(f"{config.ASSETS}/kokoro.onnx", f"{config.ASSETS}/voices.bin")
    return _k


@functools.lru_cache(None)
def style(who):
    k = _kokoro()
    return sum(k.get_voice_style(v) * w for v, w in CAST[who][0].items()).astype(np.float32)


@functools.lru_cache(None)
def _room():
    n = int(.2 * SR0)
    rng = np.random.default_rng(5)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR0 * 28)
    b, a = butter(2, 3800 / (SR0 / 2))
    ir = lfilter(b, a, ir)
    ir[:int(.011 * SR0)] = 0
    ir = ir / np.abs(ir).sum() * 4
    ir[0] = 1.0
    return ir.astype(np.float32)


def _polish(x, wet=.45):
    b, a = butter(2, 90 / (SR0 / 2), "high")
    x = lfilter(b, a, x)
    b, a = butter(2, [2400 / (SR0 / 2), 6500 / (SR0 / 2)], "band")
    x = x + .16 * lfilter(b, a, x)
    tail = int(.07 * SR0)
    return fftconvolve(x, _room())[:len(x) + tail] * wet + np.pad(x, (0, tail)) * (1 - wet)


def _trim(a, sr):
    idx = np.where(np.abs(a) > .01)[0]
    if len(idx) == 0:
        return np.zeros(2400)
    return a[max(0, idx[0] - int(.02 * sr)): idx[-1] + int(.08 * sr)].astype(np.float64)


def _text(text):
    for a, b in FIX.items():
        text = text.replace(a, b)
    return text


def _norm(y, peak=.9):
    return (y / max(1e-6, np.abs(y).max()) * peak).astype(np.float32)


def _tts(who, text, speed):
    a, sr = _kokoro().create(_text(text), voice=style(who), speed=speed, lang="en-us")
    return _trim(a, sr)


def _cached(tag, fn):
    p = f"{VDIR}/{hashlib.md5(tag.encode()).hexdigest()[:16]}.wav"
    if not os.path.exists(p):
        sf.write(p, fn(), SR0)
    return p


def speak(who, text):
    _, speed, pitch = CAST[who][:3]
    h = int(hashlib.md5(text.encode()).hexdigest()[:4], 16) / 65535
    speed *= .97 + .06 * h                                  # tiny, repeatable change of pace per line
    if text.rstrip().endswith("!"):
        speed *= 1.02                                       # excited lines a touch livelier

    def make():
        a = _tts(who, text, speed / pitch)
        if abs(pitch - 1) > 1e-3:
            up, down = int(round(1000 / pitch)), 1000
            g = np.gcd(up, down)
            a = resample_poly(a, up // g, down // g)
        a = _polish(a)
        fade = int(.03 * SR0)
        a[-fade:] *= np.linspace(1, 0, fade)
        return _norm(a)
    return _cached(f"v2say|{who}|{text}|{CAST[who]}", make)


def _warp(sp, alpha):
    if abs(alpha - 1) < 1e-3:
        return sp
    K = sp.shape[1]
    pos = np.arange(K) / alpha
    lo = np.clip(np.floor(pos).astype(int), 0, K - 1)
    hi = np.clip(lo + 1, 0, K - 1)
    fr = (pos - lo)[None, :]
    return np.ascontiguousarray(sp[:, lo] * (1 - fr) + sp[:, hi] * fr)


def sing(who, word, hz, durs):
    """Path to `word` sung on notes `hz` lasting `durs` seconds each."""
    _, _, _, fr, al = CAST[who]

    def make():
        x = _tts(who, SAY.get(word, word), .95)
        f0, t = pw.harvest(x, SR0, f0_floor=90, f0_ceil=650, frame_period=5.0)
        sp = pw.cheaptrick(x, f0, t, SR0)
        ap = pw.d4c(x, f0, t, SR0)
        n = len(f0)
        total = sum(durs)
        N = max(8, int((total - .03) / .005))
        voiced = f0 > 0
        nv, nu = int(voiced.sum()), int((~voiced).sum())
        if nv < 4:
            w = np.full(n, N / n)
        else:
            s = (N - nu) / nv
            w = np.where(voiced, s, 1.0) if s >= .35 else np.full(n, N / n)
        edges = np.concatenate([[0], np.cumsum(w)])
        src = np.clip(np.searchsorted(edges, np.arange(N) + .5) - 1, 0, n - 1)
        tt = np.arange(N) * .005
        bounds = np.cumsum(durs)
        note = np.clip(np.searchsorted(bounds, tt, side="right"), 0, len(hz) - 1)
        lt = np.log(np.array(hz, float)[note])
        lt = uniform_filter1d(lt, 9, mode="nearest")                        # ~45 ms glide between notes
        tin = tt - np.concatenate([[0], bounds])[note]
        rng = np.random.default_rng(int(hashlib.md5(f"{who}{word}{hz}".encode()).hexdigest()[:6], 16))
        rate = 5.0 + .8 * rng.random()
        depth = .010 + .006 * rng.random()
        vib = depth * np.sin(2 * np.pi * rate * tt + rng.random() * 6) * np.clip((tin - .22) / .3, 0, 1)
        drift = uniform_filter1d(rng.standard_normal(N), 40, mode="nearest") * .02  # slow, small wander
        lf = np.log(np.where(voiced, f0, 1.0))
        vo = voiced.astype(float)
        sm = uniform_filter1d(lf * vo, 31) / np.maximum(uniform_filter1d(vo, 31), 1e-3)
        human = np.clip(np.where(voiced, lf - sm, 0.0), -.08, .08)[src] * .35  # keep the speaker's own wobbles
        scoop = -.04 * np.exp(-tin / .04)
        f0o = np.where(voiced[src], np.exp(lt + vib + drift + human + scoop) * fr, 0.0)
        y = pw.synthesize(f0o, _warp(sp[src], al), np.ascontiguousarray(ap[src]), SR0, 5.0)
        fade = int(.02 * SR0)
        y[-fade:] *= np.linspace(1, 0, fade)
        y = _polish(y, .35)[:len(y) + int(.03 * SR0)]
        return _norm(y, .85)
    return _cached(f"v2sing|{who}|{word}|{[round(h, 1) for h in hz]}|{[round(d, 3) for d in durs]}|{CAST[who]}", make)


@functools.lru_cache(None)
def dur(path):
    return sf.info(path).duration


if __name__ == "__main__":
    import sys, time
    import voices as V1
    t0 = time.time()
    lines = {"bubbs": "Hello, friends! Are you ready for a big, bubbly day?",
             "pip": "Ooh! Ooh! Me first! Can I go first? Please?",
             "momo": "Hee hee! Look, a little ladybug. Hello, little ladybug!",
             "tuck": "Mmm... is it snack time yet? I think it's snack time."}
    old, new = [], []
    for w, t in lines.items():
        old.append(V1.speak(w, t))
        new.append(speak(w, t))
    old.append(V1.sing("momo", "twinkle", [392.0, 392.0], [.4, .4]))
    new.append(sing("momo", "twinkle", [392.0, 392.0], [.4, .4]))
    for tag, ps in (("old", old), ("new", new)):
        ys = []
        for p in ps:
            y, sr = sf.read(p)
            ys += [y, np.zeros(int(.5 * sr))]
        sf.write(sys.argv[1] + f"_{tag}.wav", np.concatenate(ys), SR0)
    print("done", round(time.time() - t0, 1))
