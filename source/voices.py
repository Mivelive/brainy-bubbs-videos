"""Character voices: spoken lines and sung words (TTS + WORLD vocoder), cached on disk."""
import os, hashlib, functools
import numpy as np, soundfile as sf
import pyworld as pw
import config

VDIR = f"{config.BUILD}/show/voice"
os.makedirs(VDIR, exist_ok=True)
SR0 = 24000

#           tts voice, speak speed, f0 ratio, formant warp, intonation (how bouncy the speaking melody is)
VOICE = {
    "bubbs": ("af_heart", 0.95, 1.03, 1.00, 1.25),   # warm, curious leader, smiles while talking
    "pip":   ("af_nova",  1.08, 1.36, 1.18, 1.40),   # tiny excitable chick, fast and squeaky
    "momo":  ("af_bella", 0.94, 1.24, 1.13, 1.30),   # sweet, giggly, kind bunny
    "tuck":  ("af_river", 0.80, 1.07, 1.07, 0.80),   # slow, sleepy, deadpan funny turtle
}
SAY = {"E": "ee", "I": "eye", "O": "oh", "a": "uh", "A": "ay", "the": "the", "moo": "moo", "baa": "bah",
       "woof": "woof", "oink": "oink", "quack": "quack", "Momo": "Mo mo", "Bubbs": "Bubs", "la": "lah"}
_k = None


def _tts(text, voice, speed):
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(f"{config.ASSETS}/kokoro.onnx", f"{config.ASSETS}/voices.bin")
    a, sr = _k.create(text, voice=voice, speed=speed, lang="en-us")
    idx = np.where(np.abs(a) > 0.012)[0]
    if len(idx) == 0:
        return np.zeros(2400, np.float32)
    a = a[max(0, idx[0] - int(0.015 * sr)): idx[-1] + int(0.06 * sr)]
    return (a / max(1e-6, np.abs(a).max()) * 0.9).astype(np.float32)


def _warp(sp, alpha):
    if abs(alpha - 1) < 1e-3:
        return sp
    K = sp.shape[1]
    pos = np.arange(K) / alpha
    lo = np.clip(np.floor(pos).astype(int), 0, K - 1)
    hi = np.clip(lo + 1, 0, K - 1)
    fr = (pos - lo)[None, :]
    return np.ascontiguousarray(sp[:, lo] * (1 - fr) + sp[:, hi] * fr)


def _analyse(x):
    x = x.astype(np.float64)
    f0, t = pw.harvest(x, SR0, f0_floor=90, f0_ceil=600, frame_period=5.0)
    sp = pw.cheaptrick(x, f0, t, SR0)
    ap = pw.d4c(x, f0, t, SR0)
    return f0, sp, ap


def _norm(y, peak=.9):
    return (y / max(1e-6, np.abs(y).max()) * peak).astype(np.float32)


def _cached(tag, fn):
    p = f"{VDIR}/{hashlib.md5(tag.encode()).hexdigest()[:16]}.wav"
    if not os.path.exists(p):
        sf.write(p, fn(), SR0)
    return p


def speak(who, text):
    """Path to a spoken line in the character's voice."""
    v, spd, fr, al, ex = VOICE[who]

    def make():
        x = _tts(text, v, spd)
        if fr == 1 and al == 1 and ex == 1:
            return x
        f0, sp, ap = _analyse(x)
        vo = f0 > 0
        if ex != 1 and vo.sum() > 4:
            lf = np.log(np.where(vo, f0, 1.0))
            med = np.median(lf[vo])
            f0 = np.where(vo, np.exp(med + np.clip((lf - med) * ex, -.9, .9)), 0.0)
        return _norm(pw.synthesize(f0 * fr, _warp(sp, al), ap, SR0, 5.0))
    return _cached(f"say|{who}|{text}|{VOICE[who]}", make)


def sing(who, word, hz, durs):
    """Path to `word` sung on notes `hz` (list) lasting `durs` seconds each."""
    v, spd, fr, al, _ = VOICE[who]

    def make():
        x = _tts(SAY.get(word, word), v, 1.0)
        f0, sp, ap = _analyse(x)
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
        target = np.array(hz, float)[note]
        tin = tt - np.concatenate([[0], bounds])[note]
        vib = 1 + .012 * np.sin(2 * np.pi * 5.4 * tin) * np.clip((tin - .28) / .25, 0, 1)
        scoop = 1 - .05 * np.exp(-tin / .035)
        f0o = np.where(voiced[src], target * vib * scoop, 0.0)
        y = pw.synthesize(f0o, _warp(sp[src], al), np.ascontiguousarray(ap[src]), SR0, 5.0)
        fade = int(.02 * SR0)
        y[-fade:] *= np.linspace(1, 0, fade)
        return _norm(y, .85)
    return _cached(f"sing|{who}|{word}|{[round(h, 1) for h in hz]}|{[round(d, 3) for d in durs]}|{VOICE[who]}", make)


@functools.lru_cache(None)
def dur(path):
    return sf.info(path).duration


if __name__ == "__main__":
    import time
    t = time.time()
    for who in VOICE:
        p = speak(who, "Hello! I am so happy to see you today.")
        print(who, round(dur(p), 2))
    p = sing("pip", "star", [392.0], [1.1])
    x, _ = sf.read(p)
    f0, _ = pw.harvest(x.astype(np.float64), SR0)
    print("sung f0 median", np.median(f0[f0 > 0]), "dur", dur(p), "time", round(time.time() - t, 1))
    p = sing("momo", "MacDonald", [392.0, 392.0, 294.0], [.5, .5, .5])
    print(dur(p))
