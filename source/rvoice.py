"""Sunny Bay Rescue Crew voices: natural speech with no vocoder resynthesis.

Each character is a blend of kokoro voice styles (a unique voice, no robotic WORLD pass).
Child-like pitch comes from the classic cartoon trick: synthesise a little slower, then play it
back faster (a clean resample), so pitch rises with no artifacts and timing comes back to normal.
A touch of EQ and a small warm room make the voices sit together like a real recording.
"""
import os, hashlib, functools
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, lfilter, fftconvolve
import config

VDIR = f"{config.BUILD}/show/rvoice"
os.makedirs(VDIR, exist_ok=True)
SR0 = 24000

#            style blend                                  speed  pitch
RVOICE = {
    "ollie":   ({"am_puck": .55, "af_heart": .45},             .97, 1.10),   # brave, warm otter captain
    "fizz":    ({"af_nova": .65, "af_sky": .35},               1.04, 1.20),  # zippy fox fixer, talks fast
    "juno":    ({"bf_lily": .75, "bf_emma": .25},              .95, 1.08),   # clever owl, gentle British
    "bramble": ({"am_michael": .55, "am_puck": .45},           .88, 1.00),   # big soft bear cub, slow
    "granny":  ({"bf_alice": .8, "bf_isabella": .2},           .90, .97),    # Granny Goose
    "lulu":    ({"af_sky": .6, "af_bella": .4},                .95, 1.26),   # little lamb
    "mama":    ({"af_kore": .6, "af_sarah": .4},               .95, 1.04),   # Mama Duck
    "teller":  ({"bm_fable": 1.0},                             .93, 1.00),   # storyteller
}
FIX = {"Juno": "Joo-no", "Ollie": "Olly", "Bramble": "Bram-bul", "Sunny Bay": "Sunny Bay", "Lulu": "Loo-loo"}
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
    blend, _, _ = RVOICE[who]
    return sum(k.get_voice_style(v) * w for v, w in blend.items()).astype(np.float32)


@functools.lru_cache(None)
def _room():
    n = int(.22 * SR0)
    rng = np.random.default_rng(5)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR0 * 26)
    b, a = butter(2, 3500 / (SR0 / 2))
    ir = lfilter(b, a, ir)
    ir[:int(.012 * SR0)] = 0
    ir = ir / np.abs(ir).sum() * 4
    ir[0] = 1.0
    return ir.astype(np.float32)


def _polish(x):
    b, a = butter(2, 85 / (SR0 / 2), "high")               # clear rumble
    x = lfilter(b, a, x)
    b, a = butter(2, [2500 / (SR0 / 2), 6000 / (SR0 / 2)], "band")
    x = x + .18 * lfilter(b, a, x)                          # a little presence / sparkle
    x = fftconvolve(x, _room())[:len(x) + int(.08 * SR0)] * .55 + np.pad(x, (0, int(.08 * SR0))) * .45
    return x


def _say_text(text):
    for a, b in FIX.items():
        text = text.replace(a, b)
    return text


def make(who, text):
    _, speed, pitch = RVOICE[who]
    k = _kokoro()
    a, sr = k.create(_say_text(text), voice=style(who), speed=speed / pitch, lang="en-us")
    idx = np.where(np.abs(a) > .01)[0]
    if len(idx) == 0:
        return np.zeros(2400, np.float32)
    a = a[max(0, idx[0] - int(.02 * sr)): idx[-1] + int(.08 * sr)].astype(np.float64)
    if abs(pitch - 1) > 1e-3:                               # play back faster -> higher, cartoon-clean
        up, down = int(round(1000 / pitch)), 1000
        g = np.gcd(up, down)
        a = resample_poly(a, up // g, down // g)
    a = _polish(a)
    fade = int(.03 * SR0)
    a[-fade:] *= np.linspace(1, 0, fade)
    return (a / max(1e-6, np.abs(a).max()) * .9).astype(np.float32)


def speak(who, text):
    tag = f"r2|{who}|{text}|{RVOICE[who]}"
    p = f"{VDIR}/{hashlib.md5(tag.encode()).hexdigest()[:16]}.wav"
    if not os.path.exists(p):
        sf.write(p, make(who, text), SR0)
    return p


if __name__ == "__main__":
    import sys, subprocess
    lines = {
        "ollie": "Rescue Crew, a friend needs our help! Are you ready? Let's go!",
        "fizz": "Ooh, I can fix that! Hammer, check. Screwdriver, check. Fizz-tastic!",
        "juno": "Hoo-ray! I can see it from up here. It's the red kite, stuck in the big oak tree!",
        "bramble": "Mmm... I'm not fast. But I'm really, really strong. I can hold the ladder.",
        "granny": "Oh my goodness, dearies, thank you so much. You're the best crew in Sunny Bay.",
        "lulu": "My kite! My kite is stuck! Can you help me, please?",
        "mama": "Has anyone seen my five little ducklings? Oh, where could they be?",
        "teller": "Meanwhile, down by the bay, the fog was rolling in.",
    }
    parts = []
    for w, t in lines.items():
        p = speak(w, t)
        parts.append(p)
        print(w, round(sf.info(p).duration, 2))
    out = sys.argv[1] if len(sys.argv) > 1 else f"{config.BUILD}/rvoice_demo.wav"
    ys = []
    for p in parts:
        y, _ = sf.read(p)
        ys += [y, np.zeros(int(.6 * SR0))]
    sf.write(out, np.concatenate(ys), SR0)
    print(out)
