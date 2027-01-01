"""Bubbs & Friends v3 upgrades (import from a new episode; older episodes are untouched).

On top of bfx2 (natural voices, squash and stretch, shadows, look at the speaker):
- Livelier characters: arms move smoothly instead of snapping, wave one at a time, and swing on the beat while
  singing; everyone sways and side-steps to the music; a jelly wobble after each landing (extra for Bubbs the
  bubble); a push-off squash as a hop starts; irregular and double blinks; idle glances around the room;
  small head tilts while listening.
- A colour grade on every frame: a touch more contrast and saturation, warm highlights, a soft vignette and a
  light sharpen, applied by ffmpeg as each segment is encoded.
"""
import math, os, subprocess, zlib
import show, bfx, bfx2, chars
from bfx2 import _sq_img, _shadow, FEET, MoveTalk, MoveGame  # noqa: F401  (re-exported for episodes)

import numpy as np


def _lut():
    x = np.arange(256) / 255.0
    m = 4 * x * (1 - x)                                   # weight on mid-tones only, so whites stay clean white
    s = x + .09 * (x - .5) * (1 - abs(2 * x - 1))           # gentle S-curve for a touch more contrast
    r = np.clip(s + .012 * m, 0, 1)                        # warm mid-tones
    g = np.clip(s + .002 * m, 0, 1)
    b = np.clip(s - .014 * m, 0, 1)
    return [np.round(c * 255).astype(np.uint8) for c in (r, g, b)]


LUT = _lut()
SAT = 1.12
_VIG = {}


def _cube():
    """LUT + saturation folded into one 256^3 colour cube (50 MB, built once before the render workers fork)."""
    cube = np.empty((256, 256, 256, 3), np.uint8)
    g, b = np.mgrid[0:256, 0:256]
    wts = np.array([.299, .587, .114], np.float32)
    for r in range(256):
        c = np.stack([np.full_like(g, r), g, b], -1)
        c = np.stack([LUT[i][c[..., i]] for i in range(3)], -1).astype(np.float32)
        y = c @ wts
        cube[r] = np.clip(y[..., None] + (c - y[..., None]) * SAT, 0, 255).astype(np.uint8)
    return cube.reshape(-1, 3)


CUBE = _cube()


def grade(img):
    """Colour grade one RGB frame: S-curve contrast, warm highlights, +12% saturation, soft vignette."""
    a = np.asarray(img.convert("RGB"))
    h, w, _ = a.shape
    vg = _VIG.get((w, h))
    if vg is None:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = ((xx - w / 2) / (w / 2)) ** 2 + ((yy - h * .45) / (h / 2)) ** 2
        vg = _VIG[(w, h)] = np.round(256 * (1 - .06 * np.clip(d - .55, 0, None) / 1.45))[..., None].astype(np.uint16)
    idx = (a[..., 0].astype(np.uint32) << 16) | (a[..., 1].astype(np.uint32) << 8) | a[..., 2]
    c = CUBE[idx]
    return ((c.astype(np.uint16) * vg) >> 8).astype(np.uint8)


def _h(*a):
    return (zlib.crc32(repr(a).encode()) & 0xffffffff) / 2 ** 32


def _q(a):
    return round(max(0.0, min(1.0, a)) * 6) / 6


_ST = {}


def actor(self, frame, who, t, dy=0, angle=0, arms=0, scale=1.0, x=None, blink=None):
    T = self.t0 + t
    j = show.ORDER.index(who)
    x = x if x is not None else show.XS[who]
    song = isinstance(self, show.Song)
    key = (id(self), who)
    st = _ST.get(key)
    if st is None or not (0 < t - st["t"] < .2):
        st = _ST[key] = dict(t=t - 1 / 30, dy=dy, v=0.0, sq=0.0, land=9.0, al=0.0, ar=0.0)
    dt = t - st["t"]

    # blinks: irregular rhythm per character, sometimes a double blink
    if blink is None:
        per = 3.0 + .45 * j
        n = int((T + j * .83) // per)
        ph = (T + j * .83) % per
        blink = 1 if ph < .12 or (_h(who, n) < .3 and .22 < ph < .33) else 0

    # eyes: look at whoever talks; otherwise glance around now and then
    look, lean = 0, 0.0
    spk = getattr(self, "_spk", None)
    if spk and spk != who and spk in show.XS:
        look = 1 if show.XS[spk] > x else -1
        lean = -3.0 * look
        angle += 2.5 * math.sin(T * .8 + j * 2.1)              # little listening head tilts
    elif not spk:
        r = _h(who, "look", int((T + j * 1.7) / 2.4))
        look = -1 if r < .22 else (1 if r > .78 else 0)

    # arms: target pose, then ease toward it so they swing instead of snapping
    if isinstance(arms, tuple):
        tl, tr = arms
    else:
        tl = tr = float(arms)
    if song:
        ph = t / self.beat
        x += 13 * math.sin(math.pi * ph / 2 + j * 1.3)          # side-step to the music
        angle += 2.5 * math.sin(math.pi * ph / 2 + j * 1.3)
        if arms == 1:                                          # reaching / starring: one arm waves
            w = .72 + .28 * math.sin(ph * math.pi * 2 + j)
            tl, tr = (1.0, w) if j % 2 else (w, 1.0)
        elif arms == 0:                                        # arms swing on the beat
            s = math.sin(ph * math.pi + j)
            tl, tr = max(0.0, .34 * s), max(0.0, -.34 * s)
    elif arms == 1 and spk == who:                             # talking: a friendly wave with one arm
        w = .7 + .3 * math.sin(T * 11)
        tl, tr = (1.0, w * .4) if j % 2 else (w * .4, 1.0)
    k = min(1.0, dt / .09)
    st["al"] += (tl - st["al"]) * k
    st["ar"] += (tr - st["ar"]) * k
    arms_q = (_q(st["al"]), _q(st["ar"]))
    if arms_q[0] == arms_q[1]:
        arms_q = arms_q[0]

    # squash and stretch: push-off squash, stretch in the air, landing squash and a jelly wobble after
    v = (dy - st["dy"]) / dt
    if st["v"] > 350 and dy > -6 and v < 150:
        st["sq"], st["land"] = 1.0, 0.0
    elif st["v"] > -120 and v < -420 and dy > -25:
        st["sq"] = max(st["sq"], .55)
    st["sq"] = max(0.0, st["sq"] - dt / .14)
    st["land"] += dt
    st["t"], st["dy"], st["v"] = t, dy, v
    wob = (.11 if who == "bubbs" else .065) * math.exp(-st["land"] / .24) * math.sin(st["land"] * 30)
    stch = 1 + min(.10, abs(v) / 2600)
    sy = stch * (1 - .12 * st["sq"]) * (1 + .012 * math.sin(T * 2.2 + j)) * (1 + wob)
    sx = (1 / stch) * (1 + .10 * st["sq"]) * (1 - wob)
    w0 = show.CWID * scale
    h0 = w0 * chars.CH / chars.CW
    w, h = w0 * sx, h0 * sy
    ground = show.CY + h0 * (FEET - .5)
    up = max(0.0, -dy)
    sh = _shadow(int(w0 * .6 * (1 - min(.45, up / 260))))
    frame.paste(sh, (int(x - sh.width / 2), int(ground - sh.height / 2 + 4)), sh)
    im = _sq_img(who, self.mouth(who, t), blink, arms_q, look, w, h, angle + lean)
    cy = ground + dy - h * (FEET - .5)
    frame.paste(im, (int(x - im.width / 2), int(cy - im.height / 2)), im)


show.Seg.actor = actor


def render_seg(args):
    """show.render_seg with the colour grade added to the encode."""
    ep, i = args
    segs, _ = show.build(ep)
    show.ENV.update(show.np.load(f"{show.BUILD}/{ep}_env.npz"))
    s = segs[i]
    out = f"{show.BUILD}/seg_{ep}/{i:03d}.mp4"
    FPS, W, H = show.FPS, show.W, show.H
    nf = int(round((s.t0 + s.dur) * FPS)) - int(round(s.t0 * FPS))
    if os.path.exists(out + ".ok"):
        return nf
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                          "-pix_fmt", "yuv420p", "-g", "60", "-threads", "2", out], stdin=subprocess.PIPE)
    for k in range(nf):
        p.stdin.write(grade(s.draw(k / FPS)).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f"ffmpeg failed on {i}")
    open(out + ".ok", "w").close()
    return nf


show.render_seg = render_seg


# ------------------------------------------------------------------ v3 voices: clear speech, phrase-level singing
import voices3  # noqa: E402

show.V = voices3
_song_init = show.Song.__init__


def _song_init3(self, *a, **k):
    """Build the song as before, then replace the word-by-word vocals with one natural phrase per sung line."""
    real = show.v_sing
    show.v_sing = lambda who, word, hz, durs: ("W", who, word, tuple(hz), tuple(durs))
    try:
        _song_init(self, *a, **k)
    finally:
        show.v_sing = real
    line_of = {}
    for w in self.words:
        line_of.setdefault(round(w[0], 4), w[3])
    groups, order, keep = {}, [], []
    for t, p, s, g in self.clips:
        if isinstance(p, tuple) and p and p[0] == "W":
            key = (line_of[round(t, 4)], s)
            if key not in groups:
                groups[key] = []
                order.append((key, g))
            groups[key].append((t, p[2], p[3], p[4]))
        else:
            keep.append((t, p, s, g))
    for (lid, s), g in order:
        ws = groups[(lid, s)]
        t0 = ws[0][0]
        words = tuple((round(t - t0, 4), w, tuple(round(h, 3) for h in hz), tuple(round(d, 4) for d in ds)) for t, w, hz, ds in ws)
        if show.JOBS is not None:
            show.JOBS.append(("line", s, words))
            p = None
        else:
            p = voices3.sing_line(s, words)
        keep.append((t0 - voices3.PRE, p, s, g))
    self.clips = keep


show.Song.__init__ = _song_init3


def _job3(j):
    if j[0] == "line":
        voices3.sing_line(j[1], j[2])
    elif j[0] == "speak":
        voices3.speak(j[1], j[2])
    else:
        voices3.sing(j[1], j[2], j[3], j[4])


show._job = _job3


# ------------------------------------------------------------------ memory: smooth arms make many poses, so cap the pose cache
import functools as _ft  # noqa: E402
import chars as _chars  # noqa: E402

_raw_sprite = _chars.sprite.__wrapped__


@_ft.lru_cache(maxsize=240)
def _sprite_capped(who, mouth=0, blink=0, arms=0, look=0):
    s = _raw_sprite(who, mouth, blink, arms, look)
    s.limit = 12
    return s


_chars.sprite = _sprite_capped
