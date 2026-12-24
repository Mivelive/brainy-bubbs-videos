"""Sunny Bay Rescue Crew: original cast, drawn procedurally (mouth / blink / arm poses)."""
import math, functools
from PIL import Image, ImageDraw, ImageFilter
import render as R
from chars import _rot_ellipse, _face, INK

CW, CH, SS = 600, 660, 2

CAST = {
    "ollie":   dict(name="Captain Ollie", col="#1aa6b7"),
    "fizz":    dict(name="Fizz",          col="#ff7a1a"),
    "juno":    dict(name="Juno",          col="#8a63d2"),
    "bramble": dict(name="Bramble",       col="#c0782e"),
    "granny":  dict(name="Granny Goose",  col="#6f8fd6"),
    "lulu":    dict(name="Lulu",          col="#ff7eb3"),
    "mama":    dict(name="Mama Duck",     col="#2c9e6a"),
    "teller":  dict(name="",              col="#3a2e5a"),
}
GOLD, GOLDO = (255, 205, 50, 255), (215, 150, 20, 255)


def _star(dr, cx, cy, r, fill, out=None, w=0):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * .45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    dr.polygon(pts, fill=fill, outline=out, width=w)


def _draw(who, mouth, blink, arms):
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

    if who == "ollie":       # otter captain: brown, cream face, teal life vest, captain cap
        B, BO, C = (150, 98, 62, 255), (96, 60, 36, 255), (250, 228, 196, 255)
        TEAL, TEALO = (26, 176, 194, 255), (12, 110, 130, 255)
        _rot_ellipse(dr, 470 * u, 560 * u, 46 * u, 120 * u, 50, B, BO, ow)            # tail
        for sx in (-1, 1):
            E(300 + sx * 70 - 55, 596, 300 + sx * 70 + 55, 648, B, BO)
        arms_draw(455, 150, 54, 30, B, BO)
        E(170, 380, 430, 640, B, BO)
        E(205, 420, 395, 625, C)
        P([(185, 420), (415, 420), (430, 560), (300, 600), (170, 560)], TEAL, TEALO)   # life vest
        P([(268, 420), (332, 420), (318, 590), (282, 590)], C)
        for yy in (470, 530):
            dr.rounded_rectangle([200 * u, (yy - 9) * u, 262 * u, (yy + 9) * u], 6 * u, fill=GOLD)
            dr.rounded_rectangle([338 * u, (yy - 9) * u, 400 * u, (yy + 9) * u], 6 * u, fill=GOLD)
        _star(dr, 228 * u, 445 * u, 24 * u, GOLD, GOLDO, 3 * u)
        for sx in (-1, 1):
            E(300 + sx * 150 - 38, 170, 300 + sx * 150 + 38, 240, B, BO)
            E(300 + sx * 150 - 20, 188, 300 + sx * 150 + 20, 226, (230, 180, 150, 255))
        E(120, 160, 480, 470, B, BO)
        E(175, 265, 425, 460, C)
        _face(dr, 300 * u, 320 * u, 160 * u, mouth, blink, dx=.40, my=.48)
        E(278, 340, 322, 372, (70, 40, 30, 255))                                       # nose
        for sx in (-1, 1):
            for k in (-1, 1):
                dr.line([((300 + sx * 60) * u, (370 + k * 8) * u), ((300 + sx * 135) * u, (360 + k * 18) * u)], fill=(110, 70, 50, 255), width=4 * u)
        dr.pieslice([175 * u, 95 * u, 425 * u, 305 * u], 180, 360, fill=(255, 255, 255, 255), outline=(170, 190, 200, 255), width=ow)
        dr.rounded_rectangle([150 * u, 188 * u, 450 * u, 222 * u], 16 * u, fill=TEALO)
        dr.rounded_rectangle([160 * u, 180 * u, 440 * u, 205 * u], 12 * u, fill=TEAL)
        _star(dr, 300 * u, 150 * u, 30 * u, GOLD, GOLDO, 3 * u)
    elif who == "fizz":      # fox kit fixer: orange, white muzzle, goggles, tool belt, huge tail
        O, OO, W = (255, 134, 40, 255), (200, 82, 16, 255), (255, 250, 240, 255)
        _rot_ellipse(dr, 485 * u, 500 * u, 62 * u, 150 * u, 35, O, OO, ow)            # tail
        _rot_ellipse(dr, 540 * u, 400 * u, 34 * u, 48 * u, 35, W)
        for sx in (-1, 1):
            E(300 + sx * 66 - 50, 598, 300 + sx * 66 + 50, 648, (90, 60, 50, 255), (60, 40, 30, 255))
        arms_draw(455, 140, 52, 28, O, OO)
        E(180, 390, 420, 640, O, OO)
        E(225, 430, 375, 625, W)
        dr.rounded_rectangle([175 * u, 540 * u, 425 * u, 580 * u], 14 * u, fill=(130, 70, 200, 255))   # tool belt
        dr.rounded_rectangle([280 * u, 543 * u, 320 * u, 577 * u], 6 * u, fill=GOLD)
        dr.line([(370 * u, 560 * u), (395 * u, 615 * u)], fill=(170, 175, 190, 255), width=14 * u)       # wrench
        E(380, 600, 412, 632, (170, 175, 190, 255))
        for sx in (-1, 1):                                                             # ears
            P([(300 + sx * 70, 210), (300 + sx * 175, 40), (300 + sx * 185, 235)], O, OO)
            P([(300 + sx * 105, 205), (300 + sx * 170, 85), (300 + sx * 172, 215)], (60, 40, 40, 255))
        E(120, 165, 480, 475, O, OO)
        P([(175, 330), (300, 470), (425, 330), (300, 300)], W)
        E(180, 300, 420, 470, W)
        _face(dr, 300 * u, 330 * u, 160 * u, mouth, blink, dx=.38, my=.46)
        E(282, 355, 318, 382, (50, 30, 30, 255))
        for sx in (-1, 1):                                                             # goggles on forehead
            E(300 + sx * 62 - 46, 180, 300 + sx * 62 + 46, 255, (120, 210, 255, 255), (70, 70, 90, 255))
            E(300 + sx * 62 - 22, 192, 300 + sx * 62, 212, (255, 255, 255, 220))
        dr.line([(160 * u, 220 * u), (195 * u, 218 * u)], fill=(70, 70, 90, 255), width=10 * u)
        dr.line([(405 * u, 218 * u), (440 * u, 220 * u)], fill=(70, 70, 90, 255), width=10 * u)
    elif who == "juno":      # owl flyer and spotter: lavender, face discs, ear tufts, pink scarf
        L, LO, FD = (164, 128, 228, 255), (100, 70, 170, 255), (236, 226, 255, 255)
        for sx in (-1, 1):
            E(300 + sx * 60 - 42, 610, 300 + sx * 60 + 42, 645, (255, 170, 40, 255), (210, 120, 20, 255))
        for sx in (-1, 1):                                                             # wings
            ay = 420 - (110 if arms else 0)
            _rot_ellipse(dr, (300 + sx * (205 + (30 if arms else 0))) * u, ay * u, 50 * u, 118 * u, sx * (-40 if arms else 14), (140, 104, 210, 255), LO, ow)
        E(115, 150, 485, 640, L, LO)
        for i in range(3):
            for j in range(3):
                x, y = 245 + j * 55 + (i % 2) * 26, 470 + i * 45
                dr.arc([(x - 22) * u, (y - 14) * u, (x + 22) * u, (y + 14) * u], 20, 160, fill=(120, 90, 190, 255), width=5 * u)
        for sx in (-1, 1):                                                             # tufts
            P([(300 + sx * 90, 190), (300 + sx * 170, 85), (300 + sx * 175, 215)], L, LO)
        for sx in (-1, 1):
            E(300 + sx * 78 - 92, 228, 300 + sx * 78 + 92, 412, FD)
        _face(dr, 300 * u, 320 * u, 210 * u, mouth, blink, dx=.37, beak=True, my=.20)
        P([(200, 420), (400, 420), (380, 460), (220, 460)], (255, 110, 160, 255))      # scarf
        P([(350, 450), (420, 520), (385, 535), (330, 460)], (255, 110, 160, 255))
        for sx in (-1, 1):                                                             # flight goggles up top
            E(300 + sx * 52 - 36, 150, 300 + sx * 52 + 36, 205, (255, 220, 120, 255), (120, 80, 40, 255))
        dr.line([(220 * u, 176 * u), (380 * u, 176 * u)], fill=(120, 80, 40, 255), width=6 * u)
    elif who == "bramble":   # bear cub, strong and gentle: honey brown, hard hat with lamp, overalls
        B, BO, M = (196, 128, 62, 255), (130, 78, 30, 255), (246, 214, 160, 255)
        G, GO = (70, 170, 90, 255), (40, 110, 60, 255)
        for sx in (-1, 1):
            E(300 + sx * 85 - 60, 590, 300 + sx * 85 + 60, 650, B, BO)
            E(300 + sx * 85 - 30, 606, 300 + sx * 85 + 30, 640, M)
        arms_draw(450, 175, 64, 38, B, BO)
        E(130, 370, 470, 645, B, BO)
        dr.rounded_rectangle([180 * u, 440 * u, 420 * u, 640 * u], 40 * u, fill=G, outline=GO, width=ow)   # overalls
        dr.rounded_rectangle([250 * u, 480 * u, 350 * u, 545 * u], 14 * u, fill=(90, 190, 110, 255), outline=GO, width=4 * u)
        for sx in (-1, 1):
            dr.line([((300 + sx * 95) * u, 445 * u), ((300 + sx * 70) * u, 385 * u)], fill=G, width=22 * u)
            E(300 + sx * 95 - 12, 433, 300 + sx * 95 + 12, 457, GOLD)
        for sx in (-1, 1):
            E(300 + sx * 140 - 52, 135, 300 + sx * 140 + 52, 235, B, BO)
            E(300 + sx * 140 - 26, 160, 300 + sx * 140 + 26, 212, M)
        E(110, 150, 490, 470, B, BO)
        E(220, 330, 380, 455, M)
        _face(dr, 300 * u, 310 * u, 175 * u, mouth, blink, dx=.40, my=.52)
        E(272, 330, 328, 368, (70, 40, 25, 255))
        dr.pieslice([150 * u, 70 * u, 450 * u, 330 * u], 180, 360, fill=(255, 205, 40, 255), outline=(200, 140, 10, 255), width=ow)
        dr.rounded_rectangle([130 * u, 188 * u, 470 * u, 214 * u], 12 * u, fill=(230, 170, 20, 255))
        dr.line([(300 * u, 80 * u), (300 * u, 195 * u)], fill=(230, 170, 20, 255), width=14 * u)
        E(262, 120, 338, 176, (255, 255, 210, 255), (200, 140, 10, 255))
    elif who == "granny":    # Granny Goose: white goose, glasses, blue shawl, bonnet
        W, WO = (255, 255, 255, 255), (170, 170, 200, 255)
        for sx in (-1, 1):
            E(300 + sx * 60 - 55, 605, 300 + sx * 60 + 55, 648, (255, 160, 40, 255), (210, 110, 20, 255))
        arms_draw(470, 150, 70, 34, W, WO)
        E(150, 360, 450, 640, W, WO)
        P([(150, 420), (450, 420), (420, 540), (300, 590), (180, 540)], (111, 143, 214, 255), (70, 100, 170, 255))
        E(320, 430, 350, 460, (255, 255, 255, 220))
        E(250, 460, 280, 490, (255, 255, 255, 220))
        E(165, 130, 435, 420, W, WO)
        _face(dr, 300 * u, 270 * u, 140 * u, mouth, blink, dx=.40, beak=True, my=.38)
        for sx in (-1, 1):
            dr.ellipse([(300 + sx * 56 - 40) * u, 230 * u, (300 + sx * 56 + 40) * u, 310 * u], outline=(120, 90, 60, 255), width=6 * u)
        dr.line([(276 * u, 268 * u), (324 * u, 268 * u)], fill=(120, 90, 60, 255), width=6 * u)
        dr.pieslice([170 * u, 85 * u, 430 * u, 260 * u], 180, 360, fill=(255, 190, 210, 255), outline=(220, 120, 160, 255), width=ow)
        for i in range(4):
            E(205 + i * 60, 120, 235 + i * 60, 150, (255, 255, 255, 230))
    elif who == "lulu":      # little lamb: fluffy cloud body, pink bow
        W, WO, F = (255, 255, 255, 255), (200, 190, 220, 255), (255, 228, 214, 255)
        for sx in (-1, 1):
            dr.rounded_rectangle([(300 + sx * 70 - 22) * u, 560 * u, (300 + sx * 70 + 22) * u, 648 * u], 12 * u, fill=(90, 70, 80, 255))
        for i in range(10):
            a = i / 10 * 2 * math.pi
            E(300 + 140 * math.cos(a) - 70, 470 + 95 * math.sin(a) - 70, 300 + 140 * math.cos(a) + 70, 470 + 95 * math.sin(a) + 70, W, WO)
        E(170, 380, 430, 580, W)
        arms_draw(470, 165, 44, 26, F, (220, 170, 160, 255))
        for i in range(7):
            a = math.pi + i / 6 * math.pi
            E(300 + 150 * math.cos(a) - 58, 250 + 120 * math.sin(a) - 58, 300 + 150 * math.cos(a) + 58, 250 + 120 * math.sin(a) + 58, W, WO)
        for sx in (-1, 1):
            _rot_ellipse(dr, (300 + sx * 170) * u, 290 * u, 30 * u, 62 * u, sx * 60, F, (220, 170, 160, 255), ow)
        E(165, 170, 435, 440, F, (220, 170, 160, 255))
        for i in range(5):
            E(200 + i * 45, 150, 260 + i * 45, 210, W, WO)
        _face(dr, 300 * u, 320 * u, 140 * u, mouth, blink, dx=.38, my=.36)
        bx, by = 400 * u, 175 * u
        dr.polygon([(bx, by), (bx - 50 * u, by - 30 * u), (bx - 50 * u, by + 30 * u)], fill=(255, 110, 170, 255))
        dr.polygon([(bx, by), (bx + 50 * u, by - 30 * u), (bx + 50 * u, by + 30 * u)], fill=(255, 110, 170, 255))
        dr.ellipse([bx - 15 * u, by - 15 * u, bx + 15 * u, by + 15 * u], fill=(230, 70, 140, 255))
    elif who in ("mama", "duckling"):
        Y, YO = ((255, 236, 120, 255), (225, 180, 40, 255)) if who == "duckling" else ((255, 250, 235, 255), (200, 185, 150, 255))
        for sx in (-1, 1):
            E(300 + sx * 60 - 55, 605, 300 + sx * 60 + 55, 648, (255, 160, 40, 255), (210, 110, 20, 255))
        arms_draw(480, 165, 72, 34, Y, YO)
        E(140, 380, 460, 640, Y, YO)
        if who == "mama":
            P([(180, 410), (420, 410), (395, 455), (205, 455)], (44, 158, 106, 255))
            P([(360, 440), (420, 520), (385, 530), (335, 450)], (44, 158, 106, 255))
            E(150, 120, 450, 440, (60, 150, 90, 255), (30, 100, 60, 255))
            E(195, 190, 405, 440, Y)
        else:
            for dx, h in ((-20, 120), (10, 105), (35, 125)):
                _rot_ellipse(dr, (300 + dx) * u, (h + 35) * u, 14 * u, 38 * u, dx, Y, YO, ow)
            E(150, 130, 450, 440, Y, YO)
        _face(dr, 300 * u, 300 * u, 150 * u, mouth, blink, dx=.40, beak=True, my=.36)
    elif who == "teller":
        pass
    return im.resize((CW, CH), Image.LANCZOS)


@functools.lru_cache(None)
def sprite(who, mouth=0, blink=0, arms=0):
    return R.Spr(_draw(who, mouth, blink, arms))


if __name__ == "__main__":
    names = [w for w in CAST if w != "teller"] + ["duckling"]
    sheet = Image.new("RGB", (CW * len(names), CH * 2), "#bfe9ff")
    for i, who in enumerate(names):
        for j, (m, b, a) in enumerate([(0, 0, 0), (3, 0, 1)]):
            s = sprite(who, m, b, a).img
            sheet.paste(s, (i * CW, j * CH), s)
    sheet.resize((CW * len(names) // 2, CH)).save("build/rescue_cast.png")
