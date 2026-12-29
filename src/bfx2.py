"""Bubbs & Friends v2 upgrades (import from a new episode; older episodes are untouched).

Voices: natural speech with no vocoder (voices2), human touches on singing, and a warm shared room in the mix.
Motion: squash and stretch on hops, soft contact shadows, breathing, listeners look and lean toward whoever
is talking, the speaker steps forward, and the camera drifts gently toward the speaker.
"""
import math, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render as R, show, chars, bfx, voices2

show.V = voices2                     # all speech and singing in this process uses the v2 voices
W, H = show.W, show.H

# ------------------------------------------------------------------ sprites with squash and stretch
_SQ = {}


def _sq_img(who, mouth, blink, arms, look, w, h, angle):
    w, h, angle = max(8, int(round(w / 4)) * 4), max(8, int(round(h / 4)) * 4), int(round(angle / 2)) * 2
    k = (who, mouth, blink, arms, look, w, h, angle)
    im = _SQ.get(k)
    if im is None:
        if len(_SQ) > 3000:
            _SQ.clear()
        im = chars.sprite(who, mouth, blink, arms, look).img.resize((w, h), Image.LANCZOS)
        if angle:
            im = im.rotate(angle, Image.BICUBIC, expand=True)
        _SQ[k] = im
    return im


@functools.lru_cache(None)
def _shadow(w):
    w = int(w)
    h = max(6, int(w * .2))
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse([20, 20, 20 + w, 20 + h], fill=(40, 30, 70, 70))
    return im.filter(ImageFilter.GaussianBlur(7))


_STATE = {}
FEET = 645 / 660                      # where the feet sit on the sprite canvas


def actor(self, frame, who, t, dy=0, angle=0, arms=0, scale=1.0, x=None, blink=None):
    T = self.t0 + t
    if blink is None:
        blink = 1 if (T + show.ORDER.index(who) * .83) % 3.7 < .13 else 0
    x = x if x is not None else show.XS[who]
    look, lean = 0, 0.0
    spk = getattr(self, "_spk", None)
    if spk and spk != who and spk in show.XS:
        look = 1 if show.XS[spk] > x else -1
        lean = -3.0 * look
    # velocity -> stretch while moving fast, a quick squash on landing
    key = (id(self), who)
    pdy, pt, pv, sq = _STATE.get(key, (dy, t - 1 / 30, 0.0, 0.0))
    dt = t - pt if 0 < t - pt < .2 else 1 / 30
    v = (dy - pdy) / dt
    if pv > 350 and dy > -6 and v < 150:          # was falling fast, now on the ground
        sq = 1.0
    sq = max(0.0, sq - dt / .14)
    _STATE[key] = (dy, t, v, sq)
    st = 1 + min(.10, abs(v) / 2600)
    sy = st * (1 - .12 * sq) * (1 + .012 * math.sin(T * 2.2 + show.ORDER.index(who)))
    sx = (1 / st) * (1 + .10 * sq)
    w0 = show.CWID * scale
    h0 = w0 * chars.CH / chars.CW
    w, h = w0 * sx, h0 * sy
    ground = show.CY + h0 * (FEET - .5)
    up = max(0.0, -dy)
    sh = _shadow(int(w0 * .6 * (1 - min(.45, up / 260))))
    frame.paste(sh, (int(x - sh.width / 2), int(ground - sh.height / 2 + 4)), sh)
    im = _sq_img(who, self.mouth(who, t), blink, arms, look, w, h, angle + lean)
    cy = ground + dy - h * (FEET - .5)
    frame.paste(im, (int(x - im.width / 2), int(cy - im.height / 2)), im)


show.Seg.actor = actor


# ------------------------------------------------------------------ talk: focus on whoever is speaking
FOCUS = {"x": 960.0}
_cam0 = bfx.camera


def camera(f, t, dur, z0=1.0, z1=1.05):
    z = z0 + (z1 - z0) * bfx.ease(min(1.0, t / max(dur, 1)) * 1.0)
    z = max(z, 1.02)
    w, h = W / z, H / z
    px = (FOCUS["x"] - 960) * .07
    x0 = min(max(0, (W - w) / 2 + px), W - w)
    y0 = (H - h) * .62
    return f.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BILINEAR)


bfx.camera = camera


class MoveTalk(bfx.FastTalk):
    def draw(self, t):
        cur = next((l for l in self.lines if l[0] - .1 <= t < l[1] + .35), None)
        self._spk = cur[2] if cur else None
        past = [l for l in self.lines if l[0] <= t]
        if past:
            a = show.XS.get(past[-1][2], 960)
            b = show.XS.get(past[-2][2], 960) if len(past) > 1 else 960
            k = bfx.ease((t - past[-1][0]) / .7)
            FOCUS["x"] = b + (a - b) * k
        else:
            FOCUS["x"] = 960
        return super().draw(t)


class MoveGame(bfx.FastGame):
    def draw(self, t):
        self._spk = self.q[0] if t < self.think else (self.a[0] if t >= self.ta else None)
        return super().draw(t)


# ------------------------------------------------------------------ mix: a shared warm room for every voice
_mix0 = show.mix


def mix(segs, total, name):
    return _mix0(segs, total, name)


show.mix = mix
