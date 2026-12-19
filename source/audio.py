"""Original synthesized nursery-style backing track + sound effects + final mix."""
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, lfilter
import config
from config import SR, BEAT, BAR

NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def hz(name):
    return 440.0 * 2 ** ((NOTE[name[:-1]] + 12 * (int(name[-1]) + 1) - 69) / 12)


def tone(f, dur, kind="box"):
    t = np.arange(int(dur * SR)) / SR
    if kind == "box":       # music box / glockenspiel
        y = np.sin(2*np.pi*f*t) + .35*np.sin(2*np.pi*2*f*t) + .12*np.sin(2*np.pi*4.02*f*t)
        env = np.exp(-t * 3.2)
    elif kind == "mar":     # marimba
        y = np.sin(2*np.pi*f*t) + .25*np.sin(2*np.pi*4*f*t) * np.exp(-t*18)
        env = np.exp(-t * 6.5)
    elif kind == "bass":
        y = np.sin(2*np.pi*f*t) + .2*np.sin(2*np.pi*2*f*t)
        env = np.exp(-t * 2.2)
    elif kind == "pad":
        y = np.sin(2*np.pi*f*t) + .3*np.sin(2*np.pi*2*f*t*1.002)
        env = np.minimum(1, t / .25) * np.minimum(1, (dur - t) / .4)
    atk = np.minimum(1, t / 0.004)
    return (y * env * atk).astype(np.float32)


def add(buf, y, t, g=1.0):
    i = int(round(t * SR))
    if i >= len(buf) or i < 0:
        return
    y = y[: len(buf) - i]
    buf[i:i + len(y)] += y * g


# melody: list of bars, each a list of (note or None, beats)
MEL_A = [
    [("E5", 1), ("G5", 1), ("G5", .5), ("A5", .5), ("G5", 1)],
    [("E5", 1), ("C5", 1), ("D5", 1), (None, 1)],
    [("F5", 1), ("A5", 1), ("A5", .5), ("B5", .5), ("A5", 1)],
    [("G5", 1), ("E5", 1), ("C5", 1), (None, 1)],
    [("A5", 1), ("A5", 1), ("G5", 1), ("E5", 1)],
    [("F5", 1), ("F5", 1), ("E5", 1), ("C5", 1)],
    [("D5", 1), ("E5", 1), ("F5", 1), ("D5", 1)],
    [("C5", 2), ("C6", 1), (None, 1)],
]
CH_A = ["C", "C", "F", "C", "F", "C", "G", "C"]
MEL_B = [
    [("A5", 1.5), ("C6", .5), ("A5", 1), ("E5", 1)],
    [("F5", 1), ("A5", 1), ("F5", 2)],
    [("G5", 1.5), ("E5", .5), ("G5", 1), ("C6", 1)],
    [("B5", 1), ("G5", 1), ("D5", 2)],
    [("A5", 1), ("C6", 1), ("A5", 1), ("E5", 1)],
    [("F5", .5), ("G5", .5), ("A5", 1), ("F5", 2)],
    [("E5", 1), ("G5", 1), ("D5", 1), ("F5", 1)],
    [("C5", 2), ("E5", 1), ("G5", 1)],
]
CH_B = ["Am", "F", "C", "G", "Am", "F", "G", "C"]
CHORD = {"C": ["C3", "E4", "G4", "C4"], "F": ["F2", "F4", "A4", "C4"], "G": ["G2", "G4", "B3", "D4"],
         "Am": ["A2", "A3", "C4", "E4"]}


def section(mel, chords, inst, octave=0, perc=True):
    buf = np.zeros(int(len(mel) * BAR * SR) + SR * 3, np.float32)
    rng = np.random.default_rng(7)
    for b, (bar, ch) in enumerate(zip(mel, chords)):
        t0 = b * BAR
        t = t0
        for n, beats in bar:
            if n:
                f = hz(n) * 2 ** octave
                add(buf, tone(f, 1.6, inst), t, .5)
            t += beats * BEAT
        root, *tri = CHORD[ch]
        add(buf, tone(hz(root), 1.4, "bass"), t0, .55)
        add(buf, tone(hz(root) * 1.5, 1.0, "bass"), t0 + 2 * BEAT, .4)
        for n in tri:
            add(buf, tone(hz(n), BAR, "pad"), t0, .07)
            add(buf, tone(hz(n), .5, "mar"), t0 + 1 * BEAT, .12)   # gentle off-beat chord plucks
            add(buf, tone(hz(n), .5, "mar"), t0 + 3 * BEAT, .12)
        if perc:
            for k in range(8):   # soft shaker on eighths
                nz = rng.standard_normal(int(.05 * SR)).astype(np.float32) * np.exp(-np.arange(int(.05 * SR)) / (.012 * SR))
                add(buf, nz, t0 + k * BEAT / 2, .05 if k % 2 else .025)
            for k in (0, 2):     # soft thump
                tt = np.arange(int(.18 * SR)) / SR
                add(buf, (np.sin(2*np.pi*(55 + 60*np.exp(-tt*30))*tt) * np.exp(-tt*22)).astype(np.float32), t0 + k * BEAT, .35)
    return buf


def _harm(f, dur, ks):
    t = np.arange(int(dur * SR)) / SR
    y = sum(np.sin(2 * np.pi * k * f * t) / k for k in ks if k * f < 9000)
    return t, y


def dance_music(total_s):
    """Original 4-on-the-floor kids' dance loop: kick, clap, hats, pumping bass, chord stabs, synth lead. 32 bars."""
    rng = np.random.default_rng(11)
    A = [[("E5", .5), ("G5", .5), ("C6", 1), ("G5", .5), ("E5", .5), ("G5", 1)],
         [("D5", .5), ("G5", .5), ("B5", 1), ("G5", .5), ("D5", .5), ("G5", 1)],
         [("C5", .5), ("E5", .5), ("A5", 1), ("E5", .5), ("C5", .5), ("E5", 1)],
         [("F5", .5), ("A5", .5), ("C6", 1), ("A5", 1), ("G5", 1)]]
    A = A + A[:3] + [[("C6", 1), ("A5", 1), ("G5", 1), ("E5", 1)]]
    B = [[("A5", 1), ("A5", .5), ("C6", .5), ("A5", 2)], [("B5", 1), ("B5", .5), ("D6", .5), ("B5", 2)],
         [("C6", 1), ("B5", 1), ("A5", 1), ("E5", 1)], [("A5", 2), (None, 2)],
         [("A5", 1), ("A5", .5), ("C6", .5), ("A5", 2)], [("B5", 1), ("B5", .5), ("D6", .5), ("B5", 2)],
         [("C6", 1.5), ("G5", .5), ("E5", 1), ("G5", 1)], [("C6", 2), (None, 2)]]
    CA = ["C", "G", "Am", "F"] * 2
    CB = ["F", "G", "Am", "Am", "F", "G", "C", "C"]
    parts = [(A, CA, 0, True), (A, CA, -1, True), (B, CB, 0, False), (A, CA, 0, True)]
    L = int(round(32 * BAR * SR))
    loop = np.zeros(L + SR * 3, np.float32)
    nk = int(.3 * SR); tk = np.arange(nk) / SR
    kick = (np.sin(2 * np.pi * (48 * tk + (140 / 28) * (1 - np.exp(-tk * 28)))) * np.exp(-tk * 11)).astype(np.float32)
    b, a2 = butter(2, [900 / (SR / 2), 3500 / (SR / 2)], "band")
    nc = int(.22 * SR); tc = np.arange(nc) / SR
    cenv = sum(np.exp(-np.maximum(0, tc - d) * 45) * (tc >= d) for d in (0, .011, .023))
    clap = (lfilter(b, a2, rng.standard_normal(nc)) * cenv).astype(np.float32)
    bh, ah = butter(2, 7000 / (SR / 2), "high")
    nh = int(.09 * SR)
    hat = (lfilter(bh, ah, rng.standard_normal(nh)) * np.exp(-np.arange(nh) / (.018 * SR))).astype(np.float32)
    pump = lambda t: (.25 + .75 * np.minimum(1, ((t % BEAT) / BEAT) * 1.8)).astype(np.float32)
    for pi, (mel, chords, octv, full) in enumerate(parts):
        for bi, (bar, ch) in enumerate(zip(mel, chords)):
            t0 = (pi * 8 + bi) * BAR
            kick_on = full or bi >= 4
            for k in range(4):
                if kick_on:
                    add(loop, kick, t0 + k * BEAT, .9)
                add(loop, hat, t0 + (k + .5) * BEAT, .16)
                if not kick_on:                      # light build: hats on the beat too
                    add(loop, hat, t0 + k * BEAT, .08)
            for k in (1, 3):
                add(loop, clap, t0 + k * BEAT, .5)
            if not full and bi == 3:                 # clap roll into the drop
                for k in range(8):
                    add(loop, clap, t0 + 2 * BEAT + k * BEAT / 4, .2 + .04 * k)
            root, *tri = CHORD[ch]
            for k in range(4):                       # off-beat bass
                t, y = _harm(hz(root), BEAT * .45, (1, 2, 3))
                add(loop, (y * np.exp(-t * 5) * np.minimum(1, t / .005)).astype(np.float32), t0 + (k + .5) * BEAT, .36)
            for st in (0, 1.5, 3):                   # chord stabs
                for n in tri:
                    t, y = _harm(hz(n) * 2, BEAT * .5, range(1, 9))
                    add(loop, (y * np.exp(-t * 9) * np.minimum(1, t / .004)).astype(np.float32), t0 + st * BEAT, .055)
            tt = t0
            for n, beats in bar:                     # lead
                if n:
                    t, y = _harm(hz(n) * 2 ** octv, min(beats * BEAT * 1.1, .7), (1, 3, 5, 7))
                    y = y * (np.exp(-t * 5) * np.minimum(1, t / .004)) * (1 + .15 * np.sin(2 * np.pi * 6 * t))
                    add(loop, y.astype(np.float32), tt, .2)
                tt += beats * BEAT
    loop[: len(loop) - L] += loop[L:]
    loop = loop[:L]
    loop *= .27 / np.sqrt((loop ** 2).mean())        # same loudness family as the music-box track
    n = int(total_s * SR)
    return np.tile(loop, n // L + 1)[:n]


def sfx_clap():
    rng = np.random.default_rng(5)
    b, a2 = butter(2, [1000 / (SR / 2), 4000 / (SR / 2)], "band")
    nc = int(.25 * SR); tc = np.arange(nc) / SR
    cenv = sum(np.exp(-np.maximum(0, tc - d) * 40) * (tc >= d) for d in (0, .012, .025))
    return (lfilter(b, a2, rng.standard_normal(nc)) * cenv * 1.6).astype(np.float32)


def music(total_s):
    """Loop: A A B A (music box) / A A B A (marimba, lower) -> 64 bars."""
    if config.DANCE:
        return dance_music(total_s)
    parts = [(MEL_A, CH_A, "box", 0), (MEL_A, CH_A, "box", 0), (MEL_B, CH_B, "box", 0), (MEL_A, CH_A, "box", 0),
             (MEL_A, CH_A, "mar", -1), (MEL_A, CH_A, "mar", 0), (MEL_B, CH_B, "mar", 0), (MEL_A, CH_A, "box", 0)]
    L = int(8 * BAR * SR)
    loop = np.zeros(L * len(parts), np.float32)
    cache = {}
    for i, p in enumerate(parts):
        key = (id(p[0]), p[2], p[3])
        if key not in cache:
            cache[key] = section(p[0], p[1], p[2], p[3])
        s = cache[key]
        # wrap tail around so the loop is seamless
        loop[i * L:(i + 1) * L] += s[:L]
        tail = s[L:]
        j = ((i + 1) * L) % len(loop)
        loop[j:j + len(tail)] += tail
    n = int(total_s * SR)
    out = np.tile(loop, n // len(loop) + 1)[:n]
    return out


PENTA = ["C5", "D5", "E5", "G5", "A5", "C6", "D6", "E6", "G6", "A6"]


def sfx_pop(i):
    """Count blip; climbs the scale as the count goes up."""
    f = hz(PENTA[(i - 1) % 10])
    y = tone(f, .5, "mar") * .8
    tt = np.arange(int(.06 * SR)) / SR
    y[: len(tt)] += (np.sin(2*np.pi*(300 + 900 * tt / .06) * tt) * np.exp(-tt * 50)).astype(np.float32) * .5
    return y


def sfx_tok(hi):
    """Cute woodblock 'tok' for the rhythm after each number."""
    f = 1320.0 if hi else 990.0
    t = np.arange(int(.16 * SR)) / SR
    y = (np.sin(2*np.pi*f*t) + .4*np.sin(2*np.pi*2.7*f*t)) * np.exp(-t * 42)
    return (y * np.minimum(1, t / .002)).astype(np.float32)


def sfx_cheer():
    buf = np.zeros(int(2.0 * SR), np.float32)
    for k, n in enumerate(["C5", "E5", "G5", "C6", "E6", "G6", "C7"]):
        add(buf, tone(hz(n), 1.2, "box"), k * .075, .5)
    return buf


def sfx_whoosh(dur=2.4):
    rng = np.random.default_rng(3)
    n = int(dur * SR)
    nz = rng.standard_normal(n).astype(np.float32)
    b, a = butter(2, [300 / (SR / 2), 2500 / (SR / 2)], "band")
    y = lfilter(b, a, nz).astype(np.float32)
    t = np.linspace(0, 1, n)
    return y * (np.sin(np.pi * t) ** 1.5).astype(np.float32) * 1.2


_voice = {}


def voice(key):
    if key not in _voice:
        a, sr = sf.read(config.clip_file(key), dtype="float32")
        _voice[key] = resample_poly(a, SR, sr).astype(np.float32)
    return _voice[key]


def voice_dur(key):
    return sf.info(config.clip_file(key)).duration


def mix(events, total_s, path, stems=None):
    """events: list of (t, kind, arg) with kind in voice|pop|cheer|whoosh."""
    n = int(total_s * SR)
    v = np.zeros(n + SR * 4, np.float32)
    fx = np.zeros(n + SR * 4, np.float32)
    cheer, whoosh = sfx_cheer(), sfx_whoosh()
    for t, kind, arg in events:
        if kind == "voice":
            add(v, voice(arg), t, 1.0)
        elif kind == "pop":
            add(fx, sfx_pop(arg), t, .30)
        elif kind == "tok":
            add(fx, sfx_clap() if config.DANCE else sfx_tok(arg), t, .3 if config.DANCE else .26)
        elif kind == "cheer":
            add(fx, cheer, t, .22)
        elif kind == "whoosh":
            add(fx, whoosh, t, .30)
    m = music(total_s)
    if stems:
        fade = int(3 * SR)
        for name, y in (("voice", v[:n] * .85), ("sound-effects", fx[:n].copy()), ("music", m * .17)):
            y[-fade:] *= np.linspace(1, 0, fade)
            sf.write(f"{stems}/{name}.wav", np.clip(y, -1, 1), SR, subtype="PCM_16")
        sf.write(f"{stems}/music-loop-seamless.wav", np.clip(music(64 * BAR) * .5, -1, 1), SR, subtype="PCM_16")
        return
    out = v[:n] * .85 + fx[:n] + m * .17
    fade = int(3 * SR)
    out[-fade:] *= np.linspace(1, 0, fade)
    out[:SR // 2] *= np.linspace(0, 1, SR // 2)
    out = np.tanh(out * 1.1) * .95
    sf.write(path, out, SR, subtype="PCM_16")
