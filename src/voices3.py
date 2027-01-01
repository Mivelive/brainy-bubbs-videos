"""Bubbs & Friends voices, v3: clear, natural, well-spoken English first; character second.

Why: the user heard the older voices as robotic, especially the singing (Itsy Bitsy episode). Kids learn words
from these voices, so every word has to be clear and natural, and parents have to be able to stand it.

Speech
- Each character is one of kokoro's top-graded voices (no style blends, which blur the words).
- Character pitch comes from a small formant-preserving pitch shift (Rubber Band), not from playing the audio
  faster, so vowels keep their real shape and stay clear. Calm, clear pace; a very light room.

Singing (the big change)
- Old: every word was synthesised on its own and forced onto its notes through a vocoder: choppy and buzzy.
- New: each sung line is spoken as one natural phrase (real flow between words). The model's own phoneme timings
  give every syllable's vowel; a Rubber Band time map puts each vowel on its note and holds only the vowel for
  long notes, so consonants stay crisp. Then a formant-preserving pitch shift moves each syllable onto its note,
  with short glides, a gentle late vibrato on long notes, and some of the voice's own natural lilt kept.
"""
import os, hashlib, functools, subprocess
import numpy as np, soundfile as sf
import pyworld as pw
import pylibrb as P
from scipy.signal import butter, lfilter, fftconvolve
from scipy.ndimage import uniform_filter1d
import config

SR0 = 24000
VDIR = f"{config.BUILD}/show/voice3"
os.makedirs(VDIR, exist_ok=True)

# who: (voice, lang, speed, pitch semitones, formant scale)
CAST = {
    "bubbs": ("af_heart", "en-us", .95, 2.0, 1.0),     # warm, friendly, the clearest voice
    "pip":   ("af_bella", "en-us", .99, 4.0, 1.05),    # bright and bouncy, youngest
    "momo":  ("bf_emma", "en-gb", .94, 2.0, 1.02),     # gentle British English, very clear
    "tuck":  ("am_michael", "en-us", .88, 3.0, 1.03),  # slow, calm, kind
}
SAY = {"E": "ee", "I": "eye", "O": "oh", "a": "uh", "A": "ay", "baa": "bah", "la": "lah", "Bubbs": "Bubs"}
FIX = {"Bubbs": "Bubs", "Momo": "Moe-moe", "Itsy": "It-see"}
VOWELS = set("aeiouæɑɒɐəɚɛɜɪʊʌɔøœɘɵʉɨyɯɤᵻ")
SKIP = set("ˈˌːˑ")
PMLAG = float(os.environ.get("PMLAG", ".0"))
PRE = .15                                   # sung clips start this long before their first note
_k = None


def _kokoro():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(f"{config.ASSETS}/kokoro_timed.onnx", f"{config.ASSETS}/voices.bin")
    return _k


def _text(text):
    for a, b in FIX.items():
        text = text.replace(a, b)
    return text


def _cached(tag, fn):
    p = f"{VDIR}/{hashlib.md5(tag.encode()).hexdigest()[:16]}.wav"
    if not os.path.exists(p):
        sf.write(p, fn(), SR0)
    return p


def dur(p):
    return sf.info(p).duration


def _norm(y, peak=.9):
    y = np.nan_to_num(np.asarray(y, np.float64))
    return (y / max(1e-6, np.abs(y).max()) * peak).astype(np.float32)


@functools.lru_cache(None)
def _room():
    n = int(.16 * SR0)
    rng = np.random.default_rng(5)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR0 * 34)
    b, a = butter(2, 3500 / (SR0 / 2))
    ir = lfilter(b, a, ir)
    ir[:int(.012 * SR0)] = 0
    ir = ir / np.abs(ir).sum() * 3
    ir[0] = 1.0
    return ir.astype(np.float32)


def _polish(x, wet=.16):
    b, a = butter(2, 80 / (SR0 / 2), "high")
    x = lfilter(b, a, x)
    b, a = butter(2, [2500 / (SR0 / 2), 6000 / (SR0 / 2)], "band")     # a little presence for clear consonants
    x = x + .12 * lfilter(b, a, x)
    tail = int(.06 * SR0)
    return fftconvolve(x, _room())[:len(x) + tail] * wet + np.pad(x, (0, tail)) * (1 - wet)


def _opts(realtime=False):
    o = P.Option.ENGINE_FINER | P.Option.FORMANT_PRESERVED | P.Option.WINDOW_STANDARD
    return o | (P.Option.PROCESS_REALTIME | P.Option.PitchHighConsistency if realtime else P.Option.PROCESS_OFFLINE)


def _shift(x, semis, formant=1.0):
    """Constant formant-preserving pitch shift."""
    if abs(semis) < 1e-3 and abs(formant - 1) < 1e-3:
        return x
    rb = P.RubberBandStretcher(SR0, 1, _opts(), 1.0, 2 ** (semis / 12))
    if abs(formant - 1) > 1e-3:
        rb.formant_scale = formant
    a = np.ascontiguousarray(x[None, :].astype(np.float32))
    rb.set_expected_input_duration(a.shape[1])
    rb.set_max_process_size(a.shape[1])
    rb.study(a, final=True)
    rb.process(a, final=True)
    return rb.retrieve(rb.available())[0].astype(np.float64)


def _tts(who, text, speed):
    voice, lang = CAST[who][:2]
    a, sr, tm = _kokoro().create_timed(_text(text), voice=voice, speed=speed, lang=lang)
    return np.asarray(a, np.float64), tm


def _trim(a):
    idx = np.where(np.abs(a) > .01)[0]
    if len(idx) == 0:
        return np.zeros(2400)
    return a[max(0, idx[0] - int(.02 * SR0)): idx[-1] + int(.09 * SR0)]


def _trim_keep(a):
    """Trim only trailing silence so the phoneme timings stay valid."""
    idx = np.where(np.abs(a) > .01)[0]
    return a[:idx[-1] + int(.09 * SR0)] if len(idx) else a


def speak(who, text):
    voice, lang, speed, semis, fm = CAST[who]
    h = int(hashlib.md5(text.encode()).hexdigest()[:4], 16) / 65535
    speed *= .98 + .04 * h

    def make():
        a, _ = _tts(who, text, speed)
        a = _shift(_trim(a), semis, fm)
        a = _polish(a)
        fade = int(.03 * SR0)
        a[-fade:] *= np.linspace(1, 0, fade)
        return _norm(a)
    return _cached(f"v3say|{who}|{text}|{CAST[who]}", make)


# ------------------------------------------------------------------ singing
def _word_groups(tm):
    """Phoneme timings -> one list of (phoneme, start, end) per spoken word."""
    groups, cur = [], []
    for t in tm:
        ph = t.phoneme
        if ph.strip() == "" or ph in ",.!?;:—-":
            if cur:
                groups.append(cur)
                cur = []
            continue
        if ph in SKIP:
            continue
        cur.append((ph, t.start, t.end))
    if cur:
        groups.append(cur)
    return groups


def _syllables(g, n):
    """Split one word's phonemes into n syllables: (start, vowel_on, vowel_off, end) each."""
    nuc = []
    for i, (ph, s, e) in enumerate(g):
        if ph in VOWELS:
            if nuc and nuc[-1][1] == i - 1:
                nuc[-1] = (nuc[-1][0], i)
            else:
                nuc.append((i, i))
    w0, w1 = g[0][1], g[-1][2]
    if len(nuc) != n or n == 0:                  # count mismatch: split evenly, vowel in the middle of each part
        out = []
        for k in range(n):
            a, b = w0 + (w1 - w0) * k / n, w0 + (w1 - w0) * (k + 1) / n
            out.append((a, a + (b - a) * .25, a + (b - a) * .8, b))
        return out
    out = []
    for k, (i0, i1) in enumerate(nuc):
        von, voff = g[i0][1], g[i1][2]
        start = w0 if k == 0 else out[-1][3]
        if k + 1 < len(nuc):
            j0 = nuc[k + 1][0]
            cons = list(range(i1 + 1, j0))
            split = g[cons[len(cons) // 2]][1] if cons else g[j0][1]
            end = split
        else:
            end = w1
        out.append((start, von, voff, end))
    return out


def sing_line(who, words):
    """words: ((t_rel, word, hz, durs), ...) with times relative to the first note. Returns a wav path whose
    time zero is PRE seconds before the first note."""
    voice, lang, speed, semis, fm = CAST[who]

    def make():
        text = " ".join(SAY.get(w, w) for _, w, _, _ in words)
        a, tm = _tts(who, text, .9)
        groups = _word_groups(tm)
        if len(groups) != len(words):           # fall back: share the phrase out by letters
            tot = sum(len(w) for _, w, _, _ in words)
            t0, t1 = (tm[0].start, tm[-1].end) if tm else (0, len(a) / SR0)
            groups, acc = [], 0
            for _, w, _, _ in words:
                s = t0 + (t1 - t0) * acc / tot
                acc += len(w)
                e = t0 + (t1 - t0) * acc / tot
                groups.append([("a", s, e)])
        # key points: src time -> dst time
        src, dst, notes = [0.0], [0.0], []
        for (tw, _, hz, ds), g in zip(words, groups):
            syl = _syllables(g, len(hz))
            tn = tw
            for (s, von, voff, e), f, d in zip(syl, hz, ds):
                notes.append((PRE + tn, d, f))
                onset = max(.0, von - s)
                coda = max(.0, e - voff)
                T0 = PRE + tn
                T1 = PRE + tn + d
                vd = max(.06, T1 - T0 - coda)              # hold the vowel, keep the consonants natural
                for sv, dv in ((s, T0 - min(onset, .16)), (von, T0), (voff, T0 + vd), (e, T1)):
                    if sv > src[-1] + .004 and dv > dst[-1] + .004:
                        src.append(sv)
                        dst.append(dv)
                tn += d
        x = _trim_keep(a)
        total_src = len(x) / SR0
        src.append(max(src[-1] + .01, total_src))
        dst.append(dst[-1] + max(.05, total_src - src[-2]))
        src, dst = np.array(src), np.array(dst)

        tmp = f"{VDIR}/tmp_{os.getpid()}"
        sf.write(tmp + "_a.wav", x.astype(np.float32), SR0)
        with open(tmp + "_tm.txt", "w") as fh:
            for sv, dv in zip(src[1:-1], dst[1:-1]):
                fh.write(f"{int(sv * SR0)} {int(dv * SR0)}\n")
        subprocess.run(["rubberband", "-q", "-3", "-F", "-M", tmp + "_tm.txt", "-D", f"{dst[-1]:.4f}",
                        tmp + "_a.wav", tmp + "_b.wav"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        y, _ = sf.read(tmp + "_b.wav")

        # pitch: target curve from the notes (octave nearest this voice) against the voice's own pitch
        fp = 5.0
        f0, t = pw.harvest(y, SR0, f0_floor=80, f0_ceil=700, frame_period=fp)
        voiced = f0 > 0
        nat = np.median(f0[voiced]) * 2 ** (semis / 12) if voiced.any() else 220.0
        med_note = np.median([f for _, _, f in notes])
        octv = 2.0 ** round(np.log2(nat / med_note))
        tgt = np.zeros(len(t))
        for ts, d, f in notes:
            m = (t >= ts - .03) & (t < ts + d)
            tt = t[m] - ts
            lt = np.log2(f * octv) * 12 + np.zeros(m.sum())
            if d > .42:                                             # gentle late vibrato on long notes
                lt += np.clip((tt - .22) / .25, 0, 1) * .22 * np.sin(2 * np.pi * 5.3 * tt)
            tgt[m] = lt
        have = tgt != 0
        idx = np.arange(len(t))
        tgt = np.interp(idx, idx[have], tgt[have]) if have.any() else np.full(len(t), np.log2(nat) * 12)
        tgt = uniform_filter1d(tgt, 7)                              # ~35 ms glides between notes
        lf = np.interp(idx, idx[voiced], np.log2(f0[voiced]) * 12) if voiced.sum() > 2 else np.full(len(t), np.log2(nat) * 12)
        own = .8 * lf + .2 * uniform_filter1d(lf, 41)               # keep a little of the natural wobble
        sh = uniform_filter1d(np.clip(tgt - own, -13, 13), 3)
        with open(tmp + "_pm.txt", "w") as fh:
            for i in range(0, len(t), 2):
                fh.write(f"{max(0, int((t[i] - PMLAG) * SR0))} {sh[i]:.3f}\n")
        cmd = ["rubberband", "-q", "-3", "-F", "--pitchmap", tmp + "_pm.txt"]
        if abs(fm - 1) > 1e-3:
            cmd[-2:-2] = []
        subprocess.run(cmd + [tmp + "_b.wav", tmp + "_c.wav"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        z, _ = sf.read(tmp + "_c.wav")
        for e in ("_a.wav", "_b.wav", "_c.wav", "_tm.txt", "_pm.txt"):
            os.remove(tmp + e)
        z = z[:len(y)]
        z = _polish(z, .22)
        fade = int(.04 * SR0)
        z[-fade:] *= np.linspace(1, 0, fade)
        return _norm(z)
    return _cached(f"v3line|{who}|{words}|{CAST[who]}", make)


def sing(who, word, hz, durs):
    """Single word (kept for older callers): a one-word line."""
    return sing_line(who, ((0.0, word, tuple(hz), tuple(durs)),))
