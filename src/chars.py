"""Bubbs & Friends: original cartoon cast drawn procedurally (mouth / blink / arm poses)."""
import math, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import render as R

CW, CH, SS = 600, 660, 2          # sprite canvas, supersample
INK = (58, 46, 90, 255)

CAST = {
    "bubbs": dict(name="Bubbs", col="#35b8f0"),
    "pip":   dict(name="Pip",   col="#f5a800"),
    "momo":  dict(name="Momo",  col="#ff6fa5"),
    "tuck":  dict(name="Tuck",  col="#3fae4a"),
}


def _rot_ellipse(dr, cx, cy, rx, ry, ang, fill, outline=None, w=0):
    a = math.radians(ang)
    pts = []
    for i in range(48):
        th = 2 * math.pi * i / 48
        x, y = rx * math.cos(th), ry * math.sin(th)
        pts.append((cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
    dr.polygon(pts, fill=fill)
    if outline:
        dr.line(pts + pts[:2], fill=outline, width=w, joint="curve")


def _face(dr, cx, cy, s, mouth, blink, dx=.34, beak=False, my=.30, look=0):
    """Kawaii face. s = face radius."""
    for sx in (-1, 1):
        ex, ey, er = cx + sx * s * dx + look * s * .06, cy, s * .15
        if blink:
            dr.arc([ex - er, ey - er * .5, ex + er, ey + er * .9], 200, 340, fill=INK, width=int(s * .05))
        else:
            dr.ellipse([ex - er, ey - er * 1.2, ex + er, ey + er * 1.2], fill=INK)
            dr.ellipse([ex - er * .15, ey - er * .95, ex + er * .6, ey - er * .2], fill=(255, 255, 255, 255))
            dr.ellipse([ex - er * .6, ey + er * .25, ex - er * .2, ey + er * .65], fill=(255, 255, 255, 235))
        chx = cx + sx * s * (dx + .24)
        dr.ellipse([chx - s * .14, cy + s * .16, chx + s * .14, cy + s * .36], fill=(255, 120, 160, 190))
    y = cy + s * my
    if beak:
        op = [0, .05, .11, .18][mouth] * s
        bw, bh = s * .20, s * .13
        if mouth:
            dr.ellipse([cx - bw * .7, y - op * .2, cx + bw * .7, y + op * 1.6], fill=(170, 50, 60, 255))
        dr.polygon([(cx - bw, y - op * .3), (cx + bw, y - op * .3), (cx, y - bh - op * .3)], fill=(255, 150, 40, 255))
        dr.polygon([(cx - bw * .8, y + op), (cx + bw * .8, y + op), (cx, y + bh * .8 + op)], fill=(240, 120, 30, 255))
        return
    if mouth == 0:
        dr.arc([cx - s * .2, y - s * .22, cx + s * .2, y + s * .10], 20, 160, fill=INK, width=int(s * .055))
    else:
        mw, mh = s * [0, .13, .17, .21][mouth], s * [0, .07, .14, .21][mouth]
        dr.ellipse([cx - mw, y - mh * .6, cx + mw, y + mh * 1.4], fill=(150, 40, 60, 255), outline=INK, width=int(s * .03))
        if mouth > 1:
            dr.ellipse([cx - mw * .6, y + mh * .5, cx + mw * .6, y + mh * 1.5], fill=(255, 130, 150, 255))


def _bubble(S, cx, cy, r):
    yy, xx = np.mgrid[0:CH * SS, 0:CW * SS].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    lx = np.sqrt((xx - (cx - r * .35)) ** 2 + (yy - (cy - r * .4)) ** 2) / (r * 1.5)
    base = np.stack([60 + 150 * (1 - lx), 200 + 45 * (1 - lx), 255 - 10 * lx], -1)
    rim = np.clip((d - .78) / .22, 0, 1)[..., None]
    col = base * (1 - rim * .35) + np.array([40, 120, 230]) * rim * .35
    alpha = np.clip((1 - d) * r / 2, 0, 1) * 255
    return Image.fromarray(np.dstack([np.clip(col, 0, 255), alpha]).astype(np.uint8), "RGBA")


@functools.lru_cache(None)
def _bubble_cached():
    return _bubble(SS, 300 * SS, 400 * SS, 205 * SS)


def _draw(who, mouth, blink, arms, look=0):
    im = Image.new("RGBA", (CW * SS, CH * SS), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    u = SS
    ow = 7 * u
    E = lambda x0, y0, x1, y1, fill, out=None: dr.ellipse([x0 * u, y0 * u, x1 * u, y1 * u], fill=fill, outline=out, width=ow if out else 0)
    # arms: 0/1 (both down/up), a float in between, or a (left, right) pair for waving
    al, ar = (arms if isinstance(arms, tuple) else (arms, arms))

    def arms_draw(y, dxo, rx, ry, fill, out):
        for sx, a in ((-1, float(al)), (1, float(ar))):
            arm_a = 25 - 80 * a
            ay = y - 70 * a
            _rot_ellipse(dr, (300 + sx * (dxo + 25 * a)) * u, ay * u, rx * u, ry * u, sx * arm_a + 90, fill, out, ow)

    if who == "bubbs":
        arms_draw(440, 205, 52, 30, (120, 215, 250, 255), (40, 120, 230, 255))
        im.alpha_composite(_bubble_cached())
        sh = Image.new("RGBA", im.size, (255, 255, 255, 0))
        ds = ImageDraw.Draw(sh)
        ds.ellipse([165 * u, 255 * u, 245 * u, 320 * u], fill=(255, 255, 255, 210))
        ds.ellipse([255 * u, 240 * u, 280 * u, 262 * u], fill=(255, 255, 255, 190))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4 * u)))
        dr = ImageDraw.Draw(im)
        _face(dr, 300 * u, 400 * u, 190 * u, mouth, blink, dx=.30, my=.28, look=look)
        ty, r, cx = 205 * u, 205 * u, 300 * u
        navy, gold = (58, 46, 140, 255), (255, 200, 40, 255)
        dr.polygon([(cx - r * .42, ty + r * .10), (cx + r * .42, ty + r * .10), (cx + r * .36, ty + r * .34), (cx - r * .36, ty + r * .34)], fill=(44, 34, 110, 255))
        dr.polygon([(cx, ty - r * .22), (cx + r * .78, ty + r * .04), (cx, ty + r * .30), (cx - r * .78, ty + r * .04)], fill=navy)
        dr.line([(cx, ty + r * .04), (cx + r * .60, ty + r * .12), (cx + r * .60, ty + r * .46)], fill=gold, width=int(r * .045), joint="curve")
        dr.ellipse([cx + r * .53, ty + r * .42, cx + r * .67, ty + r * .56], fill=gold)
    elif who == "pip":
        Y, YO, OR = (255, 214, 64, 255), (226, 160, 20, 255), (255, 150, 40, 255)
        for sx in (-1, 1):   # feet
            E(300 + sx * 70 - 50, 600, 300 + sx * 70 + 50, 645, OR, (200, 100, 20, 255))
        for dx, h in ((-28, 150), (0, 125), (28, 150)):   # tuft
            _rot_ellipse(dr, (300 + dx) * u, (h + 40) * u, 20 * u, 46 * u, dx * .8, Y, YO, ow)
        arms_draw(440, 185, 62, 34, (255, 196, 40, 255), YO)
        E(110, 180, 490, 625, Y, YO)
        E(205, 430, 395, 610, (255, 238, 150, 255))
        _face(dr, 300 * u, 345 * u, 180 * u, mouth, blink, dx=.36, beak=True, my=.30, look=look)
    elif who == "momo":
        P, PO, PI = (255, 182, 208, 255), (226, 110, 160, 255), (255, 225, 236, 255)
        for sx in (-1, 1):   # ears
            _rot_ellipse(dr, (300 + sx * 85) * u, 130 * u, 48 * u, 125 * u, sx * 10, P, PO, ow)
            _rot_ellipse(dr, (300 + sx * 85) * u, 138 * u, 24 * u, 88 * u, sx * 10, PI)
        for sx in (-1, 1):   # feet
            E(300 + sx * 72 - 58, 598, 300 + sx * 72 + 58, 648, P, PO)
        arms_draw(500, 135, 52, 30, P, PO)
        E(185, 420, 415, 630, P, PO)
        E(235, 470, 365, 615, PI)
        E(125, 165, 475, 495, P, PO)
        _face(dr, 300 * u, 335 * u, 170 * u, mouth, blink, dx=.36, my=.34, look=look)
        dr.polygon([(285 * u, 362 * u), (315 * u, 362 * u), (300 * u, 380 * u)], fill=(230, 90, 140, 255))
        # bow
        bx, by = 395 * u, 190 * u
        dr.polygon([(bx, by), (bx - 55 * u, by - 34 * u), (bx - 55 * u, by + 34 * u)], fill=(255, 210, 60, 255))
        dr.polygon([(bx, by), (bx + 55 * u, by - 34 * u), (bx + 55 * u, by + 34 * u)], fill=(255, 210, 60, 255))
        dr.ellipse([bx - 16 * u, by - 16 * u, bx + 16 * u, by + 16 * u], fill=(255, 170, 30, 255))
    elif who == "tuck":
        G, GO, SH, SO = (158, 226, 120, 255), (70, 150, 60, 255), (62, 150, 86, 255), (36, 100, 60, 255)
        for sx in (-1, 1):   # legs
            E(300 + sx * 85 - 52, 590, 300 + sx * 85 + 52, 648, G, GO)
        arms_draw(470, 170, 56, 32, G, GO)
        E(140, 370, 460, 635, SH, SO)
        E(205, 430, 395, 620, (255, 236, 170, 255), (210, 180, 100, 255))
        for sx, sy in ((-1, 0), (1, 0)):
            E(300 + sx * 125 - 26, 470, 300 + sx * 125 + 26, 540, (110, 190, 110, 255))
        E(140, 130, 460, 440, G, GO)
        _face(dr, 300 * u, 295 * u, 160 * u, mouth, blink, dx=.36, my=.33, look=look)
        # little red cap
        dr.pieslice([190 * u, 85 * u, 410 * u, 285 * u], 180, 360, fill=(240, 80, 80, 255), outline=(170, 40, 50, 255), width=ow)
        dr.rounded_rectangle([170 * u, 172 * u, 350 * u, 200 * u], 14 * u, fill=(210, 50, 60, 255))
        dr.ellipse([285 * u, 72 * u, 315 * u, 102 * u], fill=(255, 230, 90, 255))
    return im.resize((CW, CH), Image.LANCZOS)


@functools.lru_cache(None)
def sprite(who, mouth=0, blink=0, arms=0, look=0):
    return R.Spr(_draw(who, mouth, blink, arms, look))


if __name__ == "__main__":
    sheet = Image.new("RGB", (CW * 4, CH * 3), "#bfe9ff")
    for i, who in enumerate(CAST):
        for j, (m, b, a) in enumerate([(0, 0, 0), (3, 0, 1), (1, 1, 0)]):
            s = sprite(who, m, b, a).img
            sheet.paste(s, (i * CW, j * CH), s)
    sheet.resize((CW * 2, CH * 3 // 2)).save("build/cast_sheet.png")
