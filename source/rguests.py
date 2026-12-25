"""Sunny Bay Rescue Crew: guest friends for Episode 2 (drawn the same way as the crew),
their natural voices, and the wiring into the engine. Import after rescue."""
import math
from PIL import Image, ImageDraw
import rchars, rvoice, show, chars, rescue as RC
from chars import _rot_ellipse, _face, INK

CW, CH, SS = rchars.CW, rchars.CH, rchars.SS

NEW = {
    "daisy":  dict(name="Farmer Daisy", col="#e0457b"),
    "piglet": dict(name="Piglet",       col="#ff8fb1"),
    "gigi":   dict(name="Gigi",         col="#c08a3e"),
    "robin":  dict(name="Mama Robin",   col="#d9622b"),
    "chirp":  dict(name="Chirp",        col="#3aa7e8"),
    "shelly": dict(name="Shelly",       col="#2fae7a"),
    "biscuit": dict(name="Biscuit",     col="#d99a3c"),
}

_orig_draw = rchars._draw


def _draw(who, mouth, blink, arms):
    if who not in NEW:
        return _orig_draw(who, mouth, blink, arms)
    im = Image.new("RGBA", (CW * SS, CH * SS), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    u = SS
    ow = 7 * u
    E = lambda x0, y0, x1, y1, fill, out=None: dr.ellipse([x0 * u, y0 * u, x1 * u, y1 * u], fill=fill, outline=out, width=ow if out else 0)
    P = lambda pts, fill, out=None: dr.polygon([(x * u, y * u) for x, y in pts], fill=fill, outline=out, width=ow if out else 0)
    arm_a = -55 if arms else 25

    def arms_draw(y, dxo, rx, ry, fill, out):
        for sx in (-1, 1):
            ay = y - (70 if arms else 0)
            _rot_ellipse(dr, (300 + sx * (dxo + (25 if arms else 0))) * u, ay * u, rx * u, ry * u, sx * arm_a + 90, fill, out, ow)

    if who == "daisy":       # cow farmer: white with brown patches, pink muzzle, straw hat, blue dungarees, red bandana
        Wt, WO = (255, 252, 246, 255), (190, 170, 160, 255)
        BR = (120, 80, 60, 255)
        PK, PKO = (255, 190, 200, 255), (220, 130, 150, 255)
        BL, BLO = (70, 130, 220, 255), (40, 80, 160, 255)
        for sx in (-1, 1):
            dr.rounded_rectangle([(300 + sx * 70 - 40) * u, 590 * u, (300 + sx * 70 + 40) * u, 650 * u], 14 * u, fill=(70, 50, 45, 255))
        arms_draw(455, 150, 52, 30, Wt, WO)
        E(170, 380, 430, 640, BL, BLO)
        dr.rounded_rectangle([215 * u, 380 * u, 385 * u, 470 * u], 20 * u, fill=BL, outline=BLO, width=ow)
        for sx in (-1, 1):
            E(300 + sx * 70 - 12, 430, 300 + sx * 70 + 12, 454, (255, 210, 60, 255))
        E(240, 500, 360, 560, BLO)
        for sx in (-1, 1):                                       # horns + ears
            P([(300 + sx * 95, 170), (300 + sx * 140, 95), (300 + sx * 120, 180)], (255, 240, 200, 255), (200, 170, 120, 255))
            _rot_ellipse(dr, (300 + sx * 175) * u, 240 * u, 30 * u, 62 * u, sx * 70, Wt, WO, ow)
        E(130, 150, 470, 450, Wt, WO)
        E(330, 170, 430, 270, BR)
        E(160, 300, 220, 360, BR)
        E(200, 330, 400, 455, PK, PKO)
        for sx in (-1, 1):
            E(300 + sx * 45 - 14, 370, 300 + sx * 45 + 14, 395, PKO)
        _face(dr, 300 * u, 280 * u, 150 * u, mouth, blink, dx=.40, my=.95)
        P([(190, 455), (410, 455), (300, 520)], (225, 60, 70, 255), (170, 30, 40, 255))   # bandana
        dr.ellipse([90 * u, 140 * u, 510 * u, 200 * u], fill=(236, 196, 100, 255), outline=(190, 145, 60, 255), width=ow)  # straw hat
        dr.pieslice([180 * u, 60 * u, 420 * u, 230 * u], 180, 360, fill=(240, 205, 110, 255), outline=(190, 145, 60, 255), width=ow)
        dr.rectangle([185 * u, 130 * u, 415 * u, 148 * u], fill=(225, 60, 70, 255))
        E(395, 110, 445, 160, (255, 230, 80, 255), (220, 170, 40, 255))                # sunflower pin
        E(410, 125, 430, 145, (130, 80, 40, 255))
    elif who == "piglet":    # little piglet: round pink, big snout, curly tail
        PK, PKO, DK = (255, 182, 200, 255), (225, 120, 150, 255), (240, 140, 170, 255)
        dr.arc([440 * u, 430 * u, 520 * u, 510 * u], 90, 400, fill=PKO, width=10 * u)
        for sx in (-1, 1):
            dr.rounded_rectangle([(300 + sx * 80 - 30) * u, 580 * u, (300 + sx * 80 + 30) * u, 650 * u], 12 * u, fill=DK, outline=PKO, width=ow)
        E(140, 330, 460, 640, PK, PKO)
        for sx in (-1, 1):
            P([(300 + sx * 70, 200), (300 + sx * 170, 150), (300 + sx * 150, 260)], PK, PKO)
        E(140, 170, 460, 470, PK, PKO)
        E(235, 330, 365, 420, DK, PKO)
        for sx in (-1, 1):
            E(300 + sx * 28 - 12, 362, 300 + sx * 28 + 12, 390, (170, 70, 100, 255))
        _face(dr, 300 * u, 290 * u, 150 * u, mouth, blink, dx=.40, my=.95)
    elif who == "gigi":      # baby goat: cream fluff, little horns, beard tuft, bell collar
        CR, CRO, TN = (255, 244, 222, 255), (200, 175, 140, 255), (225, 190, 140, 255)
        for sx in (-1, 1):
            dr.rounded_rectangle([(300 + sx * 70 - 24) * u, 570 * u, (300 + sx * 70 + 24) * u, 650 * u], 10 * u, fill=CR, outline=CRO, width=ow)
            dr.rounded_rectangle([(300 + sx * 70 - 24) * u, 625 * u, (300 + sx * 70 + 24) * u, 652 * u], 8 * u, fill=(110, 80, 60, 255))
        arms_draw(470, 150, 44, 26, CR, CRO)
        E(170, 390, 430, 630, CR, CRO)
        for sx in (-1, 1):
            P([(300 + sx * 60, 175), (300 + sx * 95, 90), (300 + sx * 100, 180)], (180, 150, 120, 255), (130, 100, 80, 255))
            _rot_ellipse(dr, (300 + sx * 170) * u, 260 * u, 28 * u, 70 * u, sx * 80, TN, CRO, ow)
        E(150, 160, 450, 450, CR, CRO)
        E(260, 150, 340, 215, (255, 250, 238, 255))
        P([(280, 445), (320, 445), (300, 500)], CR, CRO)
        _face(dr, 300 * u, 300 * u, 145 * u, mouth, blink, dx=.40, my=.42)
        E(285, 345, 315, 368, (200, 120, 120, 255))
        dr.rounded_rectangle([200 * u, 452 * u, 400 * u, 478 * u], 12 * u, fill=(225, 60, 70, 255))
        E(278, 465, 322, 512, (255, 205, 50, 255), (215, 150, 20, 255))
    elif who in ("robin", "chirp"):  # robin mama (orange chest, brown wings) / chirp baby bluebird
        if who == "robin":
            B, BO, CH_ = (150, 100, 70, 255), (100, 65, 45, 255), (245, 120, 60, 255)
        else:
            B, BO, CH_ = (90, 180, 240, 255), (40, 120, 190, 255), (255, 240, 210, 255)
        for sx in (-1, 1):
            E(300 + sx * 55 - 45, 610, 300 + sx * 55 + 45, 648, (255, 160, 40, 255), (210, 110, 20, 255))
        for sx in (-1, 1):
            _rot_ellipse(dr, (300 + sx * (165 + (20 if arms else 0))) * u, (450 - (60 if arms else 0)) * u, 50 * u, 110 * u, sx * (-35 if arms else 15), B, BO, ow)
        E(150, 160, 450, 640, B, BO)
        E(200, 380, 400, 620, CH_)
        if who == "chirp":
            for dx, h in ((-15, 130), (15, 120)):
                _rot_ellipse(dr, (300 + dx) * u, (h + 30) * u, 12 * u, 34 * u, dx * 2, B, BO, ow)
        else:
            P([(330, 640), (420, 650), (360, 600)], BO)
        _face(dr, 300 * u, 290 * u, 140 * u, mouth, blink, dx=.40, beak=True, my=.36)
    elif who == "shelly":    # baby sea turtle: mint skin, green shell with pattern, pink cheeks
        SK, SKO = (150, 225, 180, 255), (70, 160, 120, 255)
        SH, SHO = (60, 170, 110, 255), (30, 110, 70, 255)
        for sx in (-1, 1):
            _rot_ellipse(dr, (300 + sx * 170) * u, (560 - (40 if arms else 0)) * u, 34 * u, 80 * u, sx * (110 if arms else 60), SK, SKO, ow)
        E(130, 380, 470, 640, SH, SHO)
        for i, (cx, cy) in enumerate(((300, 450), (220, 520), (380, 520), (300, 580), (210, 590), (390, 590))):
            pts = [(cx + 42 * math.cos(a), cy + 36 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]]
            P(pts, (110, 200, 140, 255), SHO)
        E(160, 140, 440, 430, SK, SKO)
        _face(dr, 300 * u, 290 * u, 140 * u, mouth, blink, dx=.40, my=.42)
    elif who == "biscuit":   # golden puppy: floppy ears, red collar with a bone tag, waggy tail
        G, GO, CR = (240, 190, 110, 255), (180, 125, 60, 255), (255, 240, 215, 255)
        _rot_ellipse(dr, 455 * u, 470 * u, 26 * u, 70 * u, -40 + (25 if arms else 0), G, GO, ow)
        for sx in (-1, 1):
            E(300 + sx * 70 - 45, 590, 300 + sx * 70 + 45, 648, G, GO)
        arms_draw(475, 140, 40, 26, G, GO)
        E(170, 380, 430, 630, G, GO)
        E(225, 430, 375, 620, CR)
        for sx in (-1, 1):
            _rot_ellipse(dr, (300 + sx * 150) * u, 280 * u, 50 * u, 105 * u, sx * 12, (150, 95, 50, 255), (110, 65, 30, 255), ow)
        E(150, 150, 450, 450, G, GO)
        E(215, 300, 385, 445, CR)
        E(270, 320, 330, 365, (60, 40, 40, 255))
        _face(dr, 300 * u, 280 * u, 150 * u, mouth, blink, dx=.38, my=.62)
        dr.rounded_rectangle([200 * u, 448 * u, 400 * u, 474 * u], 12 * u, fill=(225, 60, 70, 255))
        dr.rounded_rectangle([272 * u, 470 * u, 328 * u, 500 * u], 12 * u, fill=(255, 205, 50, 255))
    return im.resize((CW, CH), Image.LANCZOS)


rchars._draw = _draw
rchars.CAST.update(NEW)
chars.CAST.update(NEW)
rvoice.RVOICE.update({
    "daisy":  ({"af_bella": .55, "af_heart": .45}, .97, 1.02),
    "gigi":   ({"af_sky": .7, "af_nova": .3}, .98, 1.24),
    "robin":  ({"bf_emma": .7, "bf_isabella": .3}, .96, 1.06),
    "chirp":  ({"af_nova": .6, "af_sky": .4}, 1.0, 1.30),
    "shelly": ({"af_heart": .6, "af_sky": .4}, .97, 1.22),
    "piglet": ({"af_sky": 1.0}, 1.0, 1.32),
    "biscuit": ({"am_puck": .5, "af_nova": .5}, 1.0, 1.26),
})
rvoice.FIX.update({"Gigi": "Jee-jee", "Shelly": "Shel-lee"})
import voices as _V
_V.VOICE.update({                       # singing voices for guests who sing a line
    "daisy":  ("af_bella", 1.0, 1.0, 1.06, 1.0),
    "robin":  ("bf_emma",  1.0, 1.0, 1.06, 1.0),
    "chirp":  ("af_nova",  1.0, 1.0, 1.12, 1.0),
    "shelly": ("af_sky",   1.0, 1.0, 1.10, 1.0),
    "gigi":   ("af_sky",   1.0, 1.0, 1.12, 1.0),
})
RC.PERS.update({"daisy": (4.0, 16), "piglet": (9, 26), "gigi": (7.0, 26), "robin": (4.5, 18), "chirp": (9, 28), "shelly": (6, 22), "biscuit": (8, 26)})
RC.SPOT.update({"daisy": 1.1, "piglet": .3, "gigi": 2.2, "robin": .9, "chirp": 1.6, "shelly": 2.8, "biscuit": 1.2})
for _w in NEW:
    if _w not in show.ORDER:
        show.ORDER.append(_w)
    show.XS.setdefault(_w, 1590)
RC.GUEST.extend([w for w in NEW if w not in RC.GUEST])

if __name__ == "__main__":
    names = list(NEW)
    sheet = Image.new("RGB", (CW * len(names), CH), "#bfe9ff")
    for i, w in enumerate(names):
        s = rchars.sprite(w, 2, 0, 1).img
        sheet.paste(s, (i * CW, 0), s)
    sheet.resize((sheet.width // 2, sheet.height // 2)).save("/tmp/claude-0/s/931036213999/scratchpad/guests.png")
