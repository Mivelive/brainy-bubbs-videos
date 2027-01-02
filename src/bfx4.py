"""Bubbs & Friends v4 upgrades (import from a new episode; older episodes are untouched).

On top of bfx3 (lively motion, colour grade):
- Voices: every spoken line uses premium studio voices (voices4), one consistent voice per character, recorded a
  whole scene at a time so the back-and-forth sounds like real conversation.
- Songs: MusicSong plays a fully produced song with real sung vocals (made from our lyrics). Karaoke words,
  mouths and the verse visuals follow the singing, using word timings found by speech recognition (hf4.py).
- Backgrounds: painted scenes (assets/bg4/<name>.png) for the names in BG4, instead of the flat drawn ones.
"""
import hashlib, json, math, os, functools
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from PIL import Image
import config, show, bfx3, voices4
from bfx3 import MoveTalk, MoveGame  # noqa: F401  (re-exported for episodes)

assert bfx3
show.V = voices4


def _job4(j):
    if j[0] == "speak":
        voices4.speak(j[1], j[2])          # raises Missing if a line wasn't generated
    elif j[0] == "music":
        if not voices4.song_ready(j[1]):
            raise voices4.Missing(f"song {j[2]}")


show._job = _job4


# ------------------------------------------------------------------ painted backgrounds
BGDIR = f"{config.ROOT}/assets/bg4" if hasattr(config, "ROOT") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "bg4")
BG4 = {}                 # name -> file name in BGDIR; episodes register theirs
_prev_bg = show.bg


@functools.lru_cache(None)
def bg4(name):
    f = BG4.get(name)
    if not f:
        return _prev_bg(name)
    im = Image.open(os.path.join(BGDIR, f)).convert("RGB")
    w, h = im.size
    if w / h > 16 / 9:                                     # centre-crop to 16:9, then scale
        nw = int(h * 16 / 9)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    elif w / h < 16 / 9:
        nh = int(w * 9 / 16)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize((show.W, show.H), Image.LANCZOS)


show.bg = bg4


# ------------------------------------------------------------------ produced songs
SONG_GAIN = 1.25


def song_key(title, style, lyrics, dur):
    return hashlib.md5(f"song4|{title}|{style}|{lyrics}|{dur}".encode()).hexdigest()[:16]


def lyrics_text(sections):
    out = []
    n = 0
    for s in sections:
        tag = s.get("tag")
        if not tag:
            n += 1
            tag = f"Verse {n}"
        out.append(f"[{tag}]")
        out += s["lines"]
        out.append("")
    return "\n".join(out).strip()


def _mouth_wav(path, spans, sr=16000):
    """A silent-in-the-mix track whose loudness follows the sung words, so the singers' mouths move."""
    if os.path.exists(path):
        return path
    end = max(b for _, b in spans) + .2
    x = np.zeros(int(end * sr), np.float32)
    for a, b in spans:
        i0, i1 = int(a * sr), int(b * sr)
        if i1 > i0:
            x[i0:i1] = .28 * np.sin(np.linspace(0, math.pi, i1 - i0)) ** .5
    sf.write(path, x, sr)
    return path


class MusicSong(show.Song):
    """sections: [{"who": singer(s), "lines": [..], optional tag/mode/feat/many/move/feat2}]; style: music prompt."""

    def __init__(self, title, bgname, sections, style, dur=None, bpm=108, lead_col="#ff5d8f"):
        show.Seg.__init__(self)
        self.title, self.bgname, self.verses, self.col = title, bgname, sections, lead_col
        self.lyrics = lyrics_text(sections)
        nlines = sum(len(s["lines"]) for s in sections)
        self.req_dur = dur or int(min(180, max(45, 8 + nlines * 3.4)))
        self.style = style
        self.key = song_key(title, style, self.lyrics, self.req_dur)
        self.hits, self.words, self.lines, self.vstart = [], [], [], []
        self.beat = 60.0 / bpm
        if show.JOBS is not None or not voices4.song_ready(self.key):
            if show.JOBS is not None:
                show.JOBS.append(("music", self.key, title, style, self.lyrics, self.req_dur))
            self.dur, self.end, self.tcard = float(self.req_dur), self.req_dur - 4.0, 4.0
            self.vstart = [5.0 + i for i in range(len(sections))]
            return
        apath, meta = voices4.song_load(self.key)
        a, sr = sf.read(apath, dtype="float32")
        if a.ndim > 1:
            a = a.mean(1)
        a = resample_poly(a, show.SR, sr).astype(np.float32) if sr != show.SR else a
        self.beat = 60.0 / meta.get("bpm", bpm)
        lid = {}
        for t0, t1, disp, si, li in meta["words"]:
            k = (si, li)
            if k not in lid:
                lid[k] = len(self.lines)
                self.lines.append((t0, si, sections[si]["who"], []))
            self.lines[lid[k]][3].append(len(self.words))
            self.words.append((t0, t1, disp, lid[k]))
        for si in range(len(sections)):
            self.vstart.append(min((w[0] for w, l in ((w, self.lines[w[3]]) for w in self.words) if l[1] == si), default=0.0))
        self.end = max(w[1] for w in self.words)
        self.tcard = max(2.5, min(6.0, self.words[0][0] - .2))
        self.dur = min(len(a) / show.SR, self.end + 6.0)
        n = int(self.dur * show.SR)
        a = a[:n]
        fade = int(1.5 * show.SR)
        a[-fade:] *= np.linspace(1, 0, fade)
        self.music = a / max(1e-6, np.abs(a).max()) * .9 * SONG_GAIN
        self.sfx.append((min(self.dur - .8, self.end + self.beat), "cheer"))
        for li, (t0, si, who, ids) in enumerate(self.lines):       # mouths follow the words
            spans = [(self.words[i][0] - t0, self.words[i][1] - t0) for i in ids]
            p = _mouth_wav(f"{voices4.MDIR}/{self.key}_m{li}.wav", spans)
            for s in (show.ALL if who == "all" else who.split("+")):
                self.clips.append((t0, p, s, 0.0))


# ------------------------------------------------------------------ helpers for episode scripts
def sec(who, *lines, **k):
    d = {"who": who, "lines": list(lines)}
    d.update(k)
    return d
