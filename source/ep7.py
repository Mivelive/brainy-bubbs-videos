"""Bubbs & Friends, Episode 7: A Day at the Zoo! (1 hour, fast paced).
Lions, elephants, giraffes, monkeys, penguins, zebras, snakes, kangaroos, koalas and seals.
Learning: animal names and sounds, counting to 10, big and small, tall and short, colours, stripes and patterns,
hot and cold, animal moves, kindness to animals, zoo safety. Lots of songs, find-it games and move-along breaks."""
import math, random
from PIL import ImageDraw
import show, render as R
from show import Song
import bfx
from bfx import FastTalk, FastGame, QuickTitle
from ep1 import (balverse, FRERE, FRERE_CH, THEME, THEME_CH, L, WHEELS, WHEELS_CH, TEN, TEN_CH, LONDON, LONDON_CH, OLDMAC, OLDMAC_CH, MARY, MARY_CH,
                 TWINKLE, TWINKLE_CH, busverse, tenverse, actverse)
from ep3 import (HAPPY, HAPPY_CH, MONKEYS, MONKEYS_CH, HEAD, HEAD_CH, BINGO, BINGO_CH, ROW, ROW_CH, WEASEL, WEASEL_CH, NOODLE, NOODLE_CH,
                 monkeys, head, row, weasel, noodle)

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep7-a-day-at-the-zoo"
EMOJI = ["1f981", "1f418", "1f992", "1f412", "1f993", "1f427", "1f99b", "1f40a", "1f9a9", "1f998", "1f43c", "1f405", "1f40d", "1f989",
         "1f99c", "1f43b", "1f428", "1f422", "1f9ad", "1f98f", "1f98d", "1f9a5", "1f99a", "1f41f", "1f34c", "1f39f", "1f5fa", "1f68c",
         "1f366", "1f388", "1f4f7", "1f955", "1f34e", "1f343", "1f38d", "1f42d", "1f41c", "1f40c", "1f95c", "1f9ca", "2600", "1f525",
         "1f3c0", "26bd", "1f3be", "2b50", "1f31f", "2728", "1f308", "1f42f", "1f42a", "1f99d", "1f9a6", "1f986", "1f414", "1f42e",
         "1f437", "1f436", "1f431", "1f430", "1f438", "1f433", "1f42c", "1f420", "1f980", "1f344", "1f333", "1f334", "1f335", "1f33e",
         "1f36a", "1f96a", "1f6bd", "1f9fc", "1f6b0", "1f44b", "1f44f", "1f9b6", "1f4a6", "1f30a", "1f34a", "1f347", "1f353", "1f349",
         "1f965", "1f95d", "1f966", "1f352", "1f3a9", "1f451", "1f9e2", "1f45f", "1f392", "1f6d1", "1f91d", "1f64f", "2764", "1f917",
         "1f634", "1f319", "1f60b", "1f923", "1f62e", "1f440", "1f4a4", "1f381", "1f389", "1f3b5", "1f9e9", "1f7e2", "1f534", "1f535",
         "1f7e1", "1f7e3", "1f7e0", "26ab", "26aa", "1f7e4", "1fab6", "1f95a", "1f423", "1f424", "1f41d", "1f98b", "1fae7", "1f682", "1f419", "1f41a", "1faa3", "1f410", "1f35c", "1f36e", "1f996", "1f426", "1f3ba", "26f5", "1f534", "1f7e6", "1f53a", "1f406", "1f514", "1f443", "1f327", "1f9e5", "1fa73", "1f42a", "1fab9", "1f40c"]

# ------------------------------------------------------------------ zoo places (drawn on top of the stock backgrounds)
_bg0 = show.bg.__wrapped__ if hasattr(show.bg, "__wrapped__") else show.bg
_ZOO = {}


def _fence(d, y, col=(196, 140, 84), dark=(140, 96, 52)):
    for x in range(-20, 1940, 90):
        d.rounded_rectangle([x, y - 90, x + 26, y + 40], 8, fill=col, outline=dark, width=4)
        d.polygon([(x, y - 90), (x + 13, y - 112), (x + 26, y - 90)], fill=col, outline=dark)
    d.rounded_rectangle([-10, y - 70, 1930, y - 50], 6, fill=col, outline=dark, width=3)
    d.rounded_rectangle([-10, y - 10, 1930, y + 10], 6, fill=col, outline=dark, width=3)


def _tree(d, x, y, s=1.0, crown=(76, 175, 80)):
    d.rounded_rectangle([x - 22 * s, y - 220 * s, x + 22 * s, y], 14, fill=(150, 100, 60))
    for dx, dy, r in ((-70, -250, 95), (60, -260, 100), (0, -330, 110), (-20, -210, 90), (55, -200, 80)):
        d.ellipse([x + (dx - r) * s, y + (dy - r) * s, x + (dx + r) * s, y + (dy + r) * s], fill=crown)


def _acacia(d, x, y, s=1.0):
    d.polygon([(x - 14 * s, y), (x + 14 * s, y), (x + 6 * s, y - 200 * s), (x - 6 * s, y - 200 * s)], fill=(120, 80, 50))
    d.line([(x, y - 150 * s), (x - 80 * s, y - 230 * s)], fill=(120, 80, 50), width=int(12 * s))
    d.line([(x, y - 160 * s), (x + 90 * s, y - 235 * s)], fill=(120, 80, 50), width=int(12 * s))
    d.ellipse([x - 240 * s, y - 300 * s, x + 240 * s, y - 210 * s], fill=(96, 150, 60))
    d.ellipse([x - 170 * s, y - 330 * s, x + 170 * s, y - 250 * s], fill=(112, 170, 70))


def zoo_bg(name):
    if name in _ZOO:
        return _ZOO[name]
    if name == "zoo":                                        # the zoo gate: big arch, flags and fence
        im = _bg0("meadow").copy()
        d = ImageDraw.Draw(im)
        _fence(d, 640)
        _tree(d, 140, 640, .9)
        _tree(d, 1800, 640, .95)
        d.rounded_rectangle([600, 330, 660, 640], 16, fill=(230, 120, 60), outline=(160, 70, 30), width=6)
        d.rounded_rectangle([1260, 330, 1320, 640], 16, fill=(230, 120, 60), outline=(160, 70, 30), width=6)
        d.rounded_rectangle([560, 250, 1360, 380], 50, fill=(255, 210, 63), outline=(200, 140, 20), width=8)
        t = R.text("BUBBS ZOO", 100, "#e8590c", "#ffffff", 10)
        R.put(im, t, 960, 315)
        for i, c in enumerate(["#ff5d8f", "#35b8f0", "#51cf66", "#ffd43b", "#ae3ec9", "#ff922b"]):
            x = 640 + i * 128
            d.polygon([(x, 382), (x + 64, 382), (x + 32, 436)], fill=R.rgb(c))
    elif name == "savanna":                                  # lions, giraffes, zebras: golden grass and acacias
        im = _bg0("sunset").copy()
        d = ImageDraw.Draw(im)
        d.ellipse([-300, 520, 2200, 1500], fill=(232, 196, 110))
        _acacia(d, 300, 640, 1.1)
        _acacia(d, 1640, 610, .9)
        rnd = random.Random(4)
        for _ in range(140):
            x, y = rnd.randrange(0, 1920), rnd.randrange(600, 1080)
            d.line([(x, y), (x + rnd.randrange(-10, 10), y - rnd.randrange(20, 50))], fill=(196, 150, 70), width=4)
        _fence(d, 650, (170, 120, 70), (120, 80, 40))
    elif name == "jungle":                                   # monkeys: big trees and hanging vines
        im = _bg0("forest").copy()
        d = ImageDraw.Draw(im)
        rnd = random.Random(9)
        for i in range(9):
            x = 80 + i * 225 + rnd.randrange(-30, 30)
            ln = rnd.randrange(220, 430)
            pts = [(x + 18 * math.sin(j * .6), j * 10) for j in range(ln // 10)]
            d.line(pts, fill=(60, 140, 60), width=10)
            for j in range(3, ln // 10, 6):
                px, py = pts[j]
                d.ellipse([px - 26, py - 12, px + 4, py + 12], fill=(90, 180, 80))
        d.rounded_rectangle([700, 290, 1220, 316], 12, fill=(150, 100, 60))      # monkey bars
        for x in (720, 1200):
            d.line([(x, 316), (x, 640)], fill=(150, 100, 60), width=20)
    elif name == "ice":                                      # penguins: icy pool with snowy rocks
        im = _bg0("beach").copy()
        d = ImageDraw.Draw(im)
        d.rectangle([0, 560, 1920, 1080], fill=(220, 240, 255))
        d.ellipse([360, 640, 1560, 900], fill=(80, 170, 230))
        d.ellipse([420, 660, 1500, 880], fill=(110, 195, 245))
        for x, y, w, h in ((160, 600, 320, 160), (1500, 580, 360, 190), (900, 560, 200, 90)):
            d.ellipse([x, y, x + w, y + h], fill=(255, 255, 255), outline=(190, 215, 240), width=6)
        _fence(d, 600, (200, 220, 240), (150, 180, 210))
    elif name == "reptile":                                  # reptile house: warm glass tanks
        im = _bg0("playroom").copy()
        d = ImageDraw.Draw(im)
        for i, x in enumerate((140, 760, 1380)):
            d.rounded_rectangle([x, 120, x + 400, 470], 26, fill=(160, 220, 170), outline=(120, 90, 60), width=14)
            d.rectangle([x + 20, 400, x + 380, 455], fill=(200, 170, 110))
            for j in range(3):
                d.ellipse([x + 40 + j * 110, 330, x + 120 + j * 110, 420], fill=(80, 170, 90))
            d.rounded_rectangle([x + 120, 486, x + 280, 530], 10, fill=(255, 210, 63))
    elif name == "outback":                                  # kangaroos and koalas: red earth and gum trees
        im = _bg0("sunset").copy()
        d = ImageDraw.Draw(im)
        d.ellipse([-300, 540, 2200, 1500], fill=(214, 120, 70))
        for x in (260, 1680):
            d.rounded_rectangle([x - 26, 260, x + 26, 680], 18, fill=(235, 225, 210))
            for dx, dy, r in ((-90, 230, 90), (80, 220, 95), (0, 160, 100)):
                d.ellipse([x + dx - r, dy - r, x + dx + r, dy + r], fill=(120, 160, 110))
        rnd = random.Random(2)
        for _ in range(40):
            x, y = rnd.randrange(0, 1920), rnd.randrange(640, 1080)
            d.ellipse([x - 8, y - 5, x + 8, y + 5], fill=(180, 95, 55))
    elif name == "seals":                                    # the seal show: a pool with a stage
        im = _bg0("beach").copy()
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([200, 560, 1720, 700], 30, fill=(70, 160, 230))
        d.rounded_rectangle([200, 540, 1720, 572], 16, fill=(255, 255, 255))
        for i in range(12):
            d.arc([220 + i * 125, 600, 320 + i * 125, 650], 200, 340, fill=(255, 255, 255), width=5)
        for i, c in enumerate(["#ff5d8f", "#ffd43b", "#35b8f0", "#51cf66", "#ae3ec9"]):
            x = 300 + i * 330
            d.line([(x, 120), (x + 330, 120)], fill=(150, 150, 150), width=3)
            d.polygon([(x + 40, 122), (x + 100, 122), (x + 70, 190)], fill=R.rgb(c))
            d.polygon([(x + 200, 122), (x + 260, 122), (x + 230, 190)], fill=R.rgb(c))
    elif name == "aquarium":                                 # big blue fish tanks
        im = _bg0("night").copy()
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 1920, 1080], fill=(20, 70, 140))
        d.rounded_rectangle([80, 60, 1840, 700], 60, fill=(40, 140, 210), outline=(15, 45, 90), width=24)
        for i in range(9):
            d.polygon([(140 + i * 200, 700), (200 + i * 200, 470 - (i % 3) * 60), (260 + i * 200, 700)], fill=(40, 170, 110))
        d.rectangle([0, 700, 1920, 1080], fill=(240, 220, 170))
        rnd = random.Random(5)
        for _ in range(30):
            x, y, r = rnd.randrange(120, 1800), rnd.randrange(90, 660), rnd.randrange(6, 18)
            d.ellipse([x - r, y - r, x + r, y + r], outline=(200, 240, 255), width=3)
    elif name == "aviary":                                   # the bird show: perches under a big net
        im = _bg0("meadow").copy()
        d = ImageDraw.Draw(im)
        for x in range(0, 1920, 80):
            d.line([(x, 0), (x + 200, 640)], fill=(255, 255, 255), width=2)
            d.line([(x + 200, 0), (x, 640)], fill=(255, 255, 255), width=2)
        for x, y in ((240, 420), (980, 330), (1660, 440)):
            d.rounded_rectangle([x - 160, y - 12, x + 160, y + 12], 10, fill=(150, 100, 60))
            d.line([(x, y + 12), (x, 640)], fill=(150, 100, 60), width=16)
        _tree(d, 1840, 660, .8)
    elif name == "picnic":                                   # snack time on the grass
        im = _bg0("meadow").copy()
        d = ImageDraw.Draw(im)
        d.polygon([(380, 720), (1540, 720), (1720, 1040), (200, 1040)], fill=(255, 90, 90))
        for i in range(8):
            for j in range(4):
                if (i + j) % 2 == 0:
                    x0 = 380 - j * 45 + i * 145
                    d.polygon([(x0, 720 + j * 80), (x0 + 145, 720 + j * 80), (x0 + 145 - 45, 800 + j * 80), (x0 - 45, 800 + j * 80)],
                              fill=(255, 255, 255))
        _tree(d, 160, 680, 1.0)
    else:
        return _bg0(name)
    _ZOO[name] = im
    return im


show.bg = zoo_bg


# ------------------------------------------------------------------ helpers
def zoo(lead, animal, snd, code):
    return dict(feat=code, lines=[(lead, "Bubbs and friends went to the zoo"), ("all", "E I E I O"), (lead, f"and at the zoo they saw a {animal}"),
                                  ("all", "E I E I O"), ("all", f"with a {snd} {snd} here and a {snd} {snd} there"),
                                  ("all", f"here a {snd} there a {snd} every=eve-ry-where a {snd} {snd}"),
                                  (lead, "Bubbs and friends went to the zoo"), ("all", "E I E I O")])


def trip(lead, act, h, move=None, feat=None):
    line = f"If you're read-y for the zoo trip {act}"
    return dict(move=move, feat=feat, lines=[(lead, f"{line} *{h} *{h}"), ("all", f"{line} *{h} *{h}"),
                                             (lead, "If you're read-y for the zoo trip then let's go and meet the li-ons"), ("all", f"{line} *{h} *{h}")])


def colour(lead, c, end, code, two=False):
    a = f"Can you see some-thing {c}" if two else f"Can you see some-thing that's {c}"
    b = f"some {c}" if two else f"some-thing {c}"
    return dict(feat=code, lines=[(lead, a), ("all", b), ("all", b), (lead, a.lower() + " like"), ("all", end)])


def zebra(lead, k, h="clap"):
    letters = ["Z", "E", "B", "R", "A"]
    spell = " ".join(f"*{h}" if i < k else L(c) for i, c in enumerate(letters))
    return dict(mode="big", feat="1f993", lines=[(lead, "There was a zoo that had a horse and Zeb-ra was his name-o"), ("all", spell), ("all", spell),
                                                  ("all", spell), ("all", "and Zeb-ra was his name-o")])


def train(lead, thing, verb, s, code=None):
    return dict(feat=["1f682"] + ([code] if code else []), mode="drive",
                lines=[(lead, f"The {thing} on the train {verb} {s} {s} {s}"), ("all", f"{s} {s} {s}"), ("all", f"{s} {s} {s}"),
                       (lead, f"the {thing} on the train {verb} {s} {s} {s}"), ("all", "all through the zoo")])


def sea(lead, thing, snd, code):
    a, b, c = snd
    return dict(feat=["1f30a", code], lines=[(lead, f"The {thing} in the sea go {a} {b} {c}"), ("all", f"{a} {b} {c}"), ("all", f"{a} {b} {c}"),
                                            (lead, f"the {thing} in the sea go {a} {b} {c}"), ("all", "down in the sea")])


def baby(lead, name, code):
    n = f"Where's the {name}"
    return dict(feat=code, lines=[("all", n), ("all", n.lower()), (lead, "Here I am"), (lead, "here I am"),
                                  ("all", "hap-py day to see you"), ("all", "hap-py day to see you"), (lead, "wave hel-lo friends"), ("all", "wave hel-lo friends")])


S = []


def T(bg, *ls):
    S.append(FastTalk(bg, list(ls)))


def G(bg, asker, q, opts, ans, who, a, show_=None):
    S.append(FastGame(bg, (asker, q), opts, ans, (who, a), show_))


def SONG(*a, **k):
    k.setdefault("gap", 4)
    S.append(Song(*a, **k))


def episode():
    S.clear()
    S.append(QuickTitle(SHOW, 7, "A Day at the Zoo!"))
    SONG("Bubbs and Friends!", "zoo", 124, THEME + " " + THEME, THEME_CH * 2,
         [dict(lines=[("all", "Bubbs and friends hoo-ray"), ("all", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="clap"),
          dict(lines=[("pip+momo", "Zoo day zoo day hey"), ("bubbs+tuck", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="jump")],
         lead_col="#35b8f0", groove=True)

    # ================================================================ the trip
    T("meadow",
      ("pip", "Guess what, guess what? We're going to the zoo!", "1f39f", "jump"),
      ("momo", "The zoo! With lions and monkeys and penguins!"),
      ("tuck", "And snacks?", "1f96a"),
      ("bubbs", "Ha ha! Yes, Tuck. Snacks too.", None, "laugh"),
      ("bubbs", "Hop on the zoo bus, everyone!", "1f68c", "honk"))
    SONG("The Wheels on the Zoo Bus", "road", 128, WHEELS, WHEELS_CH,
         [busverse("pip", "wheels", "go", ("round", "and", "round")), busverse("momo", "horn", "goes", ("beep", "beep", "beep"), "1f3ba"),
          busverse("tuck", "snake", "goes", ("hiss", "hiss", "hiss"), "1f40d"), busverse("bubbs", "friends", "go", ("up", "and", "down")),
          busverse("pip", "bell", "goes", ("ding", "ding", "ding"), "1f514"), busverse("all", "wheels", "go", ("round", "and", "round"))],
         lead_col="#f08c00", groove=True)
    T("zoo",
      ("bubbs", "We're here! Welcome to the zoo!", "1f5fa", "pop"),
      ("momo", "Look at the big map! So many animals!"),
      ("bubbs", "Zoo rule number one: stay with your grown-up.", "1f91d"),
      ("pip", "Zoo rule number two: no feeding the animals your shoes!", "1f45f", "laugh"),
      ("tuck", "Who would feed them shoes?"),
      ("pip", "Nobody, Tuck. That's why it's a rule! Peep!", None, "laugh"))
    G("zoo", "bubbs", "Who do we always stay with at the zoo?", ["1f91d", "1f40d", "1f388"], 0, "momo", "Our grown-up! Hold hands!")
    T("zoo",
      ("bubbs", "First stop... the lions!", "1f981"),
      ("pip", "Lions! Let's run! Zoom zoom zoom!", None, "slide"),
      ("tuck", "Wait for me... I'm coming... slowly.", None, "laugh"))

    # ================================================================ lions
    T("savanna",
      ("momo", "Ooh! There's the lion! He's so fluffy!", "1f981"),
      ("bubbs", "The lion is called the king of the animals.", "1f451"),
      ("pip", "Can you roar like a lion? Roar!", None, "ask"),
      ("tuck", "Roar. That was my big roar.", None, "laugh"),
      ("momo", "Tuck! That's the tiniest roar ever!", None, "laugh"))
    G("savanna", "pip", "Which one is the lion?", ["1f42f", "1f981", "1f43b"], 1, "bubbs", "The lion! Roar!")
    G("savanna", "momo", "How many lion cubs can you see?", ["t:2", "t:3", "t:5"], 1, "bubbs", "Three! One, two, three cubs!", ("1f981", 3))
    T("savanna",
      ("bubbs", "Lions sleep a lot. Up to twenty hours a day!", "1f634"),
      ("tuck", "Twenty hours? Lions are my heroes.", None, "laugh"),
      ("pip", "Ha ha! Tuck wants to be a lion!", None, "laugh"),
      ("bubbs", "Let's row our boat to the lions! Ready?", "26f5"))
    SONG("Row Row Row Your Boat (at the Zoo)", "pond", 118, ROW, ROW_CH,
         [row("momo", "to the shore", "look there is a big and hair-y roar-y li-on", "don't for-get to roar", "1f981"),
          row("tuck", "down the stream", "look there's a hap-py hap-py hip-po-pot-a-mus", "don't for-get to splash", "1f99b"),
          row("pip", "down the stream", "look there is a big snap-py snap-py croc-o-dile", "don't for-get to scream", "1f40a"),
          row("momo", "to the pool", "look there is a black and white and wad-dly pen-guin", "don't for-get to swim", "1f427"),
          row("all", "down the stream", "look there is a chee-ky swing-y lit-tle mon-key", "don't for-get to swing", "1f412")],
         lead_col="#1c7ed6", groove=True)
    G("pond", "tuck", "Which one is the hippo?", ["1f99b", "1f418", "1f98f"], 0, "momo", "The hippo! Big and round!")
    G("pond", "pip", "Who has a big snappy mouth?", ["1f40a", "1f430", "1f424"], 0, "tuck", "The crocodile. Snap. Not my friend.")

    # ================================================================ elephants (big and small)
    T("savanna",
      ("pip", "Whoa! What's that? It's HUGE!", "1f418", "stomp"),
      ("bubbs", "That's an elephant! The biggest animal on land!"),
      ("momo", "Look at its long nose. It's called a trunk!"),
      ("bubbs", "Elephants use their trunk to drink and spray water. Splash!", "1f4a6", "pop"),
      ("tuck", "It splashed me. Now I'm a wet turtle. Same as always.", None, "laugh"))
    G("savanna", "bubbs", "Which one is BIG?", ["1f42d", "1f418", "1f41c"], 1, "momo", "The elephant! Big, big, big!")
    G("savanna", "momo", "Which one is small?", ["1f418", "1f99b", "1f42d"], 2, "pip", "The mouse! Squeak! Tiny like me!")
    G("savanna", "pip", "How many peanuts for the elephant?", ["t:4", "t:6", "t:1"], 0, "tuck", "Four peanuts. One, two, three, four.", ("1f95c", 4))
    T("savanna",
      ("bubbs", "Let's move like the zoo animals! Stand up!", None, "jump"),
      ("momo", "Stomp like an elephant. Stomp, stomp!", None, "stomp"))
    SONG("Move Like the Animals", "savanna", 114, LONDON, LONDON_CH,
         [actverse("pip", "Stomp a-round like", "el-e-phants", "jump"), actverse("momo", "Hop a-round like", "kan-ga-roos", "jump"),
          actverse("tuck", "Stretch up tall like", "gi-raffes do", "reach"), actverse("bubbs", "Wad-dle like the", "pen-guins do", "sway"),
          actverse("pip", "Slith-er like a", "sil-ly snake", "wiggle"),
          actverse("momo", "Flap your arms like", "lit-tle birds", "clap"), actverse("all", "Swing your arms like", "mon-keys do", "wiggle")],
         tr=2, lead_col="#f76707", groove=True)

    # ================================================================ giraffes (tall and short)
    T("savanna",
      ("momo", "Look up! Way, way up!", "1f992"),
      ("bubbs", "That's a giraffe. Giraffes are the tallest animals in the world!"),
      ("pip", "Its neck is so long! Can you stretch your neck up high?", None, "ask"),
      ("tuck", "I can stretch my neck too. Look.", None, "boing"),
      ("momo", "Tuck! Your neck went out of your shell! Ha ha!", None, "laugh"))
    G("savanna", "tuck", "Who is the tallest?", ["1f992", "1f422", "1f430"], 0, "bubbs", "The giraffe! So tall!")
    G("savanna", "bubbs", "Who is short? Find the short one!", ["1f992", "1f418", "1f422"], 2, "tuck", "Me! Short and proud.")
    G("savanna", "pip", "What does the giraffe like to eat?", ["1f343", "1f36a", "1f366"], 0, "momo", "Leaves! From the very top of the trees!")
    T("savanna",
      ("bubbs", "Giraffes have spots. Lots and lots of brown spots."),
      ("pip", "Let's count the giraffes! Ready?", "1f992"))
    G("savanna", "pip", "How many giraffes?", ["t:2", "t:3", "t:7"], 0, "momo", "Two! One, two giraffes!", ("1f992", 2))

    # ================================================================ monkeys
    T("jungle",
      ("pip", "Ooh ooh ah ah! I hear monkeys!", "1f412", "jump"),
      ("momo", "They're swinging on the vines! Wheee!", None, "slide"),
      ("bubbs", "Monkeys love bananas. And they love to play!", "1f34c"),
      ("tuck", "One monkey took my hat.", "1f3a9"),
      ("pip", "Tuck, you don't have a hat!"),
      ("tuck", "Exactly. He took it.", None, "laugh"))
    G("jungle", "momo", "What do monkeys love to eat?", ["1f34c", "1f955", "1f41f"], 0, "pip", "Bananas! Yum yum!")
    G("jungle", "bubbs", "How many bananas can you see?", ["t:5", "t:3", "t:8"], 0, "tuck", "Five bananas. One, two, three, four, five.", ("1f34c", 5))
    T("jungle",
      ("bubbs", "Oh no! The monkeys are jumping on the bed!", None, "boing"),
      ("momo", "Let's sing about the silly monkeys!"))
    SONG("Three Little Monkeys", "jungle", 120, MONKEYS, MONKEYS_CH,
         [monkeys(5, "Five"), monkeys(4, "Four"), monkeys(3, "Three"), monkeys(2, "Two"), monkeys(1, "One", "no more mon-keys jump-ing on the")],
         lead_col="#e8590c", groove=True)
    G("jungle", "pip", "Who jumped on the bed?", ["1f412", "1f427", "1f418"], 0, "momo", "The cheeky monkeys!")
    T("jungle",
      ("pip", "A monkey is chasing a banana!", "1f34c"),
      ("momo", "Round and round the monkey bars! Pop goes the banana!", None, "pop"))
    SONG("Pop Goes the Banana", "jungle", 120, WEASEL, WEASEL_CH,
         [weasel("pip", "All a-round the jun-gle gym", "the mon-key chased ba-na-nas", "the mon-key thought 'twas all in fun", "goes ba-na-na", "1f34c"),
          weasel("momo", "Round and round the pen-guin pool", "the pen-guin chased a fish-y", "the fish-y thought 'twas all in fun", "goes the fish-y", "1f41f"),
          weasel("tuck", "Up and down the li-on's den", "the cub chased a but-ter-fly", "the cub he thought 'twas all in fun", "goes but-ter-fly", "1f98b")],
         lead_col="#f59f00", groove=True)
    G("jungle", "tuck", "Which animal has a long curly tail and swings in trees?", ["1f412", "1f422", "1f41f"], 0, "bubbs", "The monkey!")

    # ================================================================ penguins (hot and cold)
    T("ice",
      ("momo", "Brrr! It's cold here!", "1f9ca", "pop"),
      ("bubbs", "This is the penguin house. Penguins love the cold!"),
      ("pip", "Look how they waddle! Waddle, waddle, waddle!", "1f427"),
      ("bubbs", "Can you waddle like a penguin? Side to side!", None, "ask"),
      ("tuck", "I waddle all the time. I'm basically a penguin.", None, "laugh"))
    G("ice", "bubbs", "Is ice hot or cold?", ["1f525", "1f9ca"], 1, "momo", "Cold! Brrr! Ice is very cold!")
    G("ice", "momo", "Which one is hot?", ["1f9ca", "2600", "1f427"], 1, "pip", "The sun! Hot, hot, hot!")
    G("ice", "pip", "What do penguins eat?", ["1f41f", "1f34c", "1f366"], 0, "bubbs", "Fish! Penguins love fishy fish!")
    T("ice",
      ("pip", "Splash! A penguin jumped in the water!", "1f4a6", "pop"),
      ("momo", "Let's count the penguins as they splash!"))
    SONG("Ten Little Penguins", "ice", 120, TEN, TEN_CH,
         [tenverse("pip", "pen-guins", "splash", "1f427"), tenverse("momo", "fish-ies", "swim", "1f41f"), tenverse("all", "mon-keys", "swing", "1f412")],
         tr=5, lead_col="#1c7ed6", groove=True)
    G("ice", "tuck", "How many penguins?", ["t:6", "t:10", "t:4"], 2, "momo", "Four! One, two, three, four penguins!", ("1f427", 4))
    G("ice", "bubbs", "What colours is a penguin?", ["26ab", "1f534", "1f7e2"], 0, "pip", "Black and white! Like a little suit!")

    # ================================================================ snack time (colours)
    T("picnic",
      ("tuck", "Is it snack time? It feels like snack time.", "1f96a"),
      ("bubbs", "Yes, Tuck! Picnic time!", None, "pop"),
      ("momo", "I brought rainbow fruit! Red, orange, yellow, green!", "1f353"),
      ("pip", "And ice cream! Pink ice cream!", "1f366", "jump"),
      ("tuck", "I brought... a sandwich. For me.", "1f96a", "laugh"))
    G("picnic", "momo", "Which fruit is red?", ["1f34c", "1f353", "1f95d"], 1, "pip", "The strawberry! Red and yummy!")
    G("picnic", "pip", "Which one is yellow?", ["1f347", "1f34c", "1f966"], 1, "tuck", "The banana. Yellow. Like Pip.")
    G("picnic", "bubbs", "Which one is green?", ["1f966", "1f34a", "1f353"], 0, "momo", "Broccoli! Little green trees!")
    G("picnic", "tuck", "How many strawberries?", ["t:3", "t:6", "t:9"], 1, "bubbs", "Six! One, two, three, four, five, six!", ("1f353", 6))
    T("picnic",
      ("bubbs", "The zoo is full of colours too! Let's sing about them!", "1f308"))
    SONG("Zoo Colours", "picnic", 108, MARY, MARY_CH,
         [colour("pip", "pink", "a pink fla-min-go", "1f9a9"), colour("bubbs", "grey", "a grey el-e-phant", "1f418"),
          colour("momo", "or-ange", "a stripe-y ti-ger", "1f405", True), colour("tuck", "green", "a green croc-o-dile", "1f40a"),
          colour("pip", "blue", "the blue pea-cock bird", "1f99a"),
          colour("momo", "yel-low", "a tall tall gi-raffe", "1f992", True), colour("bubbs", "black", "a stripe-y zeb-ra", "1f993")],
         tr=4, lead_col="#ae3ec9")
    G("picnic", "momo", "Which animal is pink?", ["1f9a9", "1f418", "1f40a"], 0, "pip", "The flamingo! It stands on one leg!")
    T("picnic",
      ("bubbs", "Flamingos stand on one leg. Can you stand on one leg?", "1f9a9", "ask"),
      ("pip", "Wobble, wobble... whoa!", None, "bonk"),
      ("tuck", "I'm standing on four legs. Still counts.", None, "laugh"),
      ("bubbs", "Washing hands after our snack. Scrub scrub!", "1f9fc", "pop"))

    # ================================================================ zebras (stripes and patterns)
    T("savanna",
      ("momo", "Look! A horse in pyjamas!", "1f993", "laugh"),
      ("bubbs", "Ha ha! That's a zebra, Momo! Zebras have stripes.", None, "laugh"),
      ("pip", "Black stripe, white stripe, black stripe, white stripe!", None, "tick"),
      ("bubbs", "That's a pattern! It goes again and again."),
      ("tuck", "My shell has a pattern too. Hexagons. Very fancy.", "1f422"))
    G("savanna", "bubbs", "Which one has stripes?", ["1f993", "1f418", "1f99b"], 0, "momo", "The zebra! Stripy stripes!")
    G("savanna", "pip", "What comes next? Black, white, black...", ["26aa", "1f534", "1f7e2"], 0, "tuck", "White! Black, white, black, white!")
    G("savanna", "momo", "Which one has stripes too? It goes roar!", ["1f405", "1f43c", "1f427"], 0, "bubbs", "The tiger! Orange and black stripes!")
    T("savanna",
      ("pip", "The zebra's name is Zebra! Let's spell it and clap!", None, "clap"))
    SONG("Z-E-B-R-A", "savanna", 132, BINGO, BINGO_CH,
         [zebra("pip", 0), zebra("momo", 1), zebra("bubbs", 2), zebra("tuck", 3), zebra("pip", 4), zebra("all", 5)],
         lead_col="#495057", groove=True)

    # ================================================================ reptile house
    T("reptile",
      ("bubbs", "Next stop, the reptile house! It's warm in here.", "1f40d"),
      ("pip", "Sss! A snake! It's long and wiggly!", None, "slide"),
      ("momo", "Snakes don't have legs. They slither. Slither, slither!"),
      ("tuck", "Hey. That big turtle looks like me.", "1f422"),
      ("bubbs", "That's a giant tortoise! He's one hundred years old!"),
      ("tuck", "One hundred? He's slower than me. I like him.", None, "laugh"))
    G("reptile", "momo", "Which one is the snake?", ["1f40d", "1f40c", "1f41c"], 0, "pip", "The snake! Ssss!")
    G("reptile", "tuck", "Which one is slow, like me?", ["1f422", "1f998", "1f412"], 0, "pip", "The turtle! Slow and steady!")
    G("reptile", "bubbs", "Snakes make a shape. Which letter looks like a snake?", ["t:S", "t:O", "t:T"], 0, "momo", "S! S for snake! Ssss!")
    T("reptile",
      ("pip", "Let's sing about all the zoo animals! Old MacDonald style!", "1f3b5", "jump"))
    SONG("Bubbs and Friends Went to the Zoo", "zoo", 126, OLDMAC, OLDMAC_CH,
         [zoo("bubbs", "bear", "growl", "1f43b"), zoo("pip", "snake", "hiss", "1f40d"), zoo("momo", "owl", "hoot", "1f989"),
          zoo("tuck", "seal", "arf", "1f9ad"), zoo("pip", "bee", "buzz", "1f41d"), zoo("all", "frog", "croak", "1f438")],
         lead_col="#e03131", groove=True)
    G("zoo", "pip", "Who says hoot hoot?", ["1f989", "1f43b", "1f40d"], 0, "bubbs", "The owl! Hoot hoot!")
    G("zoo", "momo", "Who says growl?", ["1f430", "1f43b", "1f424"], 1, "tuck", "The bear. Grrr. Polite bear though.")

    # ================================================================ kangaroos and koalas
    T("outback",
      ("momo", "Boing! Boing! Look who hops like me!", "1f998", "boing"),
      ("bubbs", "Kangaroos! They come from Australia!"),
      ("pip", "And look up in the tree! A koala! It's so cuddly!", "1f428"),
      ("bubbs", "Koalas eat leaves and sleep all day."),
      ("tuck", "Another one who sleeps all day. This zoo gets me.", None, "laugh"),
      ("momo", "Can you hop like a kangaroo? Hop, hop, hop!", None, "ask"))
    G("outback", "bubbs", "Who carries a baby in a pocket?", ["1f998", "1f428", "1f412"], 0, "momo", "The kangaroo! The pocket is called a pouch!")
    G("outback", "pip", "Who is sleeping in the tree?", ["1f428", "1f998", "1f40d"], 0, "tuck", "The koala. Shhh. Don't wake him.")
    G("outback", "momo", "How many hops? Count them!", ["t:7", "t:5", "t:2"], 0, "pip", "Seven hops! Boing boing boing!", ("1f998", 7))
    T("outback",
      ("pip", "Time to be silly noodles! Wiggle, wobble, bounce!", None, "boing"))
    SONG("Silly Zoo Moves", "outback", 126, NOODLE, NOODLE_CH,
         [noodle("pip", "Bounce like a kan-ga-roo", "boun-cy boun-cy *boing *boing", "wad-dle like a pen-guin", "wad-dle wad-dle *honk", ["1f998", "1f427"], "jump"),
          noodle("momo", "Stomp like an el-e-phant", "stomp-y stomp-y *stomp *stomp", "flap like a lit-tle bird", "flap-py flap-py *tweet", ["1f418", "1f99c"], "clap")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ the seal show
    T("seals",
      ("bubbs", "Now it's the seal show! Find a seat, everyone!", "1f9ad", "pop"),
      ("momo", "The seal has a ball on its nose!", "1f3c0"),
      ("pip", "Arf arf! Clap for the seal!", None, "clap"),
      ("bubbs", "Clap, clap, clap! Great job, seal!", None, "clap"),
      ("tuck", "I could do that. I just don't want to.", None, "laugh"))
    G("seals", "momo", "Which ball is red?", ["1f535", "1f534", "1f7e1"], 1, "bubbs", "Red! Catch, seal!")
    G("seals", "pip", "Which ball is blue?", ["1f7e2", "1f7e1", "1f535"], 2, "tuck", "Blue. Splendid.")
    G("seals", "bubbs", "How many balls can you see?", ["t:3", "t:8", "t:5"], 0, "momo", "Three balls! One, two, three!", ("1f3c0", 3))
    T("seals",
      ("pip", "The seal is doing a happy dance! Let's dance too!", None, "jump"))
    SONG("If You're Ready for the Zoo Trip", "seals", 130, HAPPY, HAPPY_CH,
         [trip("bubbs", "clap your hands", "clap", "clap", "1f44f"), trip("pip", "stomp your feet", "stomp", "jump", "1f9b6"),
          trip("momo", "jump up high", "boing", "jump", "1f430"), trip("tuck", "honk your nose", "honk", "wiggle", "1f443"),
          trip("pip", "flap your wings", "tweet", "sway", "1f426"), trip("all", "clap your hands", "clap", "clap", "1f44f")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ stretch break
    T("zoo",
      ("bubbs", "Phew! So much walking! Let's stretch.", None, "boing"),
      ("momo", "Head, shoulders, knees and toes! Touch them with me!"))
    SONG("Head, Shoulders, Knees and Toes", "zoo", 116, HEAD, HEAD_CH, [head("momo"), head("pip"), head("tuck"), head("all")], lead_col="#f76707", groove=True)


    # ================================================================ the zoo train
    T("zoo",
      ("pip", "Choo choo! There's a little zoo train!", "1f682", "honk"),
      ("bubbs", "All aboard! Let's ride around the zoo!", None, "jump"),
      ("tuck", "Finally. Sitting down. Best ride ever.", None, "laugh"))
    SONG("The Animals on the Zoo Train", "road", 128, WHEELS, WHEELS_CH,
         [train("bubbs", "bears", "go", "growl", "1f43b"), train("pip", "ducks", "go", "quack", "1f986"),
          train("momo", "seals", "go", "arf", "1f9ad"), train("tuck", "owls", "go", "hoot", "1f989"), train("all", "frogs", "go", "croak", "1f438")],
         lead_col="#f08c00", groove=True)
    G("road", "momo", "Who said quack quack on the train?", ["1f986", "1f43b", "1f989"], 0, "pip", "The ducks! Quack quack!")

    # ================================================================ the aquarium
    T("aquarium",
      ("momo", "Ooh! It's all blue in here!", "1f30a", "pop"),
      ("bubbs", "This is the aquarium. Animals that live in water!"),
      ("pip", "Fish! Fish everywhere! Red fish, blue fish, stripy fish!", "1f420"),
      ("tuck", "I live in water too. Sometimes. On weekends.", None, "laugh"),
      ("bubbs", "Look! An octopus! It has eight arms!", "1f419"),
      ("pip", "Eight arms? That's a lot of hugs!", None, "laugh"))
    G("aquarium", "bubbs", "How many arms does an octopus have? Count them!", ["t:8", "t:4", "t:2"], 0, "momo", "Eight! One, two, three, four, five, six, seven, eight!", ("1f419", 1))
    G("aquarium", "momo", "Which one lives in the sea?", ["1f42c", "1f42e", "1f412"], 0, "tuck", "The dolphin. Very clever. Like me.")
    G("aquarium", "pip", "Which one is the crab?", ["1f41f", "1f980", "1f419"], 1, "bubbs", "The crab! Snap snap! It walks sideways!")
    T("aquarium",
      ("bubbs", "Crabs walk sideways. Can you walk sideways like a crab?", "1f980", "ask"),
      ("momo", "Side, side, side! Snap, snap!", None, "laugh"),
      ("pip", "Let's sing about the sea animals!", "1f3b5"))
    SONG("The Fish in the Sea", "aquarium", 124, WHEELS, WHEELS_CH,
         [sea("pip", "fish", ("swish", "swish", "swish"), "1f420"), sea("momo", "crabs", ("snap", "snap", "snap"), "1f980"),
          sea("bubbs", "whales", ("splash", "splash", "splash"), "1f433"), sea("tuck", "shells", ("shh", "shh", "shh"), "1f41a"), sea("all", "fish", ("swish", "swish", "swish"), "1f420")],
         lead_col="#1098ad", groove=True)
    G("aquarium", "tuck", "How many fish can you see?", ["t:9", "t:6", "t:3"], 1, "pip", "Six! Six swishy fish!", ("1f420", 6))
    G("aquarium", "momo", "Who is the biggest in the sea?", ["1f433", "1f41f", "1f980"], 0, "bubbs", "The whale! The biggest animal of all!")

    # ================================================================ the bird show
    T("aviary",
      ("bubbs", "Next, the bird show! Birds can fly!", "1f99c", "tweet"),
      ("pip", "I'm a bird too! Watch me fly! Flap flap flap!", None, "jump"),
      ("momo", "Pip, you're hopping, not flying!", None, "laugh"),
      ("pip", "It's hop-flying. It's a thing. Peep!", None, "laugh"),
      ("bubbs", "Look! The parrot can talk! It says hello!", "1f99c"),
      ("tuck", "Hello, parrot. Nice feathers."))
    G("aviary", "pip", "Which one can fly?", ["1f99c", "1f422", "1f418"], 0, "momo", "The parrot! Up, up in the sky!")
    G("aviary", "momo", "Which bird has a big rainbow tail?", ["1f99a", "1f427", "1f414"], 0, "pip", "The peacock! So many colours!")
    G("aviary", "bubbs", "Which one is a bird that can't fly, but can swim?", ["1f427", "1f99c", "1f989"], 0, "tuck", "The penguin. Swimming is better anyway.")
    T("aviary",
      ("momo", "Let's flap our wings and fly with the birds!", None, "tweet"))
    SONG("Fly Like the Birds", "aviary", 114, LONDON, LONDON_CH,
         [actverse("pip", "Flap your wings just", "like a bird", "clap"), actverse("momo", "Spin a-round like", "par-rots do", "wiggle"),
          actverse("bubbs", "Stand on one leg", "fla-min-gos", "reach"), actverse("all", "Flap your wings just", "like a bird", "clap")],
         tr=2, lead_col="#2f9e44", groove=True)
    G("aviary", "pip", "How many parrots?", ["t:2", "t:5", "t:4"], 2, "momo", "Four parrots! One, two, three, four!", ("1f99c", 4))

    # ================================================================ baby animals
    T("meadow",
      ("momo", "Aww! The baby animal nursery!", "1f423"),
      ("bubbs", "Baby animals have special names!"),
      ("bubbs", "A baby lion is called a cub.", "1f981"),
      ("pip", "A baby kangaroo is called a joey!", "1f998"),
      ("momo", "And a baby chicken is a chick, just like Pip!", "1f424"),
      ("pip", "That's me! Peep peep!", None, "jump"),
      ("tuck", "And a baby turtle is called a hatchling. I was very cute.", "1f422", "laugh"))
    G("meadow", "bubbs", "What is a baby lion called?", ["t:cub", "t:pup", "t:joey"], 0, "momo", "A cub! A little lion cub!")
    G("meadow", "pip", "Which baby lives in a pouch?", ["1f998", "1f424", "1f427"], 0, "bubbs", "The joey! In mummy kangaroo's pouch!")
    G("meadow", "momo", "Who hatches out of an egg?", ["1f423", "1f418", "1f981"], 0, "pip", "The chick! Crack crack, peep!")
    T("meadow",
      ("bubbs", "Where are the babies hiding? Let's sing and find them!", "1f440"))
    SONG("Where's the Baby?", "meadow", 104, FRERE, FRERE_CH,
         [baby("momo", "cub", "1f981"), baby("pip", "chick", "1f424"), baby("bubbs", "calf", "1f418"), baby("tuck", "lamb", "1f411"), baby("all", "pup", "1f436")],
         lead_col="#f59f00", groove=True)

    # ================================================================ zookeeper for a day
    T("zoo",
      ("bubbs", "Guess what? The zookeeper needs helpers!", "1f91d", "pop"),
      ("pip", "Me! Me! Pick me!", None, "jump"),
      ("bubbs", "We're all helpers! It's feeding time!"),
      ("momo", "Every animal likes different food. Let's match them!"))
    G("zoo", "bubbs", "What does the monkey eat?", ["1f41f", "1f34c", "1f38d"], 1, "momo", "Bananas! Here you go, monkey!")
    G("zoo", "momo", "What does the penguin eat?", ["1f41f", "1f955", "1f34c"], 0, "pip", "Fish! Gulp gulp!")
    G("zoo", "pip", "What does the panda eat?", ["1f36a", "1f38d", "1f41f"], 1, "tuck", "Bamboo. Crunchy.")
    G("zoo", "tuck", "What does the rabbit eat?", ["1f955", "1f41f", "1f36a"], 0, "momo", "Carrots! My favourite too!")
    G("zoo", "bubbs", "What does the koala eat?", ["1f343", "1f34c", "1f41f"], 0, "pip", "Leaves! Munch munch!")
    T("zoo",
      ("pip", "Feeding time song! Yum yum yum!", "1f3b5", "jump"))
    SONG("Feeding Time!", "zoo", 112, LONDON, LONDON_CH,
         [actverse("bubbs", "Give the mon-key", "ba-na-nas", "clap"), actverse("momo", "Give the pen-guin", "fish-y fish", "sway"),
          actverse("pip", "Give the pan-da", "bam-boo sticks", "jump"), actverse("all", "Give the gi-raffe", "leaf-y leaves", "reach")],
         tr=2, lead_col="#e8590c", groove=True)
    G("zoo", "momo", "How many buckets of food?", ["t:5", "t:10", "t:3"], 1, "bubbs", "Ten buckets! We counted to ten!", ("1faa3", 10))
    T("zoo",
      ("bubbs", "Great job, helpers! All the animals are full!", "2b50", "pop"),
      ("tuck", "I'm not full. Just saying.", None, "laugh"))

    # ================================================================ the petting zoo
    T("farm",
      ("momo", "The petting zoo! Goats and sheep and bunnies!", "1f411"),
      ("bubbs", "We touch gently. Soft, soft hands.", "1f64f"),
      ("pip", "The goat is eating my feather! Hey! Ha ha!", None, "laugh"),
      ("tuck", "The sheep is so fluffy. Like a cloud with legs."),
      ("momo", "Let's sing about the little lamb!", "1f3b5"))
    SONG("Mary Had a Little Lamb", "farm", 104, MARY, MARY_CH,
         [dict(feat="1f411", lines=[("momo", "Ma-ry had a lit-tle lamb"), ("all", "lit-tle lamb"), ("all", "lit-tle lamb"),
                                    ("momo", "Ma-ry had a lit-tle lamb its"), ("all", "fleece was white as snow")]),
          dict(feat="1f410", lines=[("pip", "Pip has got a sil-ly goat"), ("all", "sil-ly goat"), ("all", "sil-ly goat"),
                                    ("pip", "Pip has got a sil-ly goat it"), ("all", "ate up Pip-py's coat")])],
         tr=4, lead_col="#ae3ec9")
    G("farm", "pip", "How do we touch the animals?", ["1f64f", "1f6d1", "1f3c0"], 0, "momo", "Gently! Soft, soft hands!")
    G("farm", "bubbs", "Which one is fluffy and says baa?", ["1f411", "1f437", "1f414"], 0, "tuck", "The sheep. Baa. Very fluffy.")
    G("farm", "momo", "After petting the animals, what do we do?", ["1f9fc", "1f36a", "1f6bd"], 0, "pip", "Wash our hands! Scrub scrub!")

    # ================================================================ shapes at the zoo
    T("zoo",
      ("bubbs", "The zoo is full of shapes too! Look around!", "1f9e9"),
      ("pip", "The sign is a circle!", "1f534"),
      ("momo", "The ticket is a rectangle!", "1f39f"),
      ("tuck", "The roof is a triangle. Pointy.", "1f53a"))
    G("zoo", "momo", "Which one is a circle?", ["1f534", "1f7e6", "1f53a"], 0, "pip", "The circle! Round and round!")
    G("zoo", "pip", "Which one is a triangle?", ["1f7e6", "1f53a", "1f534"], 1, "bubbs", "The triangle! Three sides!")
    G("zoo", "bubbs", "Which one is a star?", ["1f534", "2b50", "1f7e6"], 1, "momo", "The star! Twinkle twinkle!")

    # ================================================================ dance party
    T("seals",
      ("pip", "Zoo dance party! Everybody up!", "1f389", "jump"),
      ("momo", "Wiggle like a noodle! Bounce like a kangaroo!", None, "boing"))
    SONG("Zoo Dance Party", "seals", 130, NOODLE, NOODLE_CH,
         [noodle("all", "Wig-gle like a noo-dle", "wig-gle wig-gle *boing *boing", "wob-ble like a jel-ly", "wob-ble wob-ble *bonk", ["1f35c", "1f36e"], "wiggle"),
          noodle("all", "Stomp like a di-no-saur", "stomp-y stomp-y *stomp *stomp", "flap like a lit-tle bird", "flap-py flap-py *tweet", ["1f996", "1f426"], "clap")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ night zoo
    T("night",
      ("bubbs", "Shhh. It's getting dark. Some animals wake up at night!", "1f319"),
      ("momo", "Look! Two big eyes in the tree!", "1f440"),
      ("pip", "Who's there? Hello?", None, "ask"),
      ("bubbs", "It's an owl! Owls are awake at night. Hoot hoot!", "1f989"),
      ("tuck", "Night animals. They sleep in the day. Smart.", None, "laugh"))
    G("night", "momo", "Who stays awake at night?", ["1f989", "1f414", "1f98b"], 0, "pip", "The owl! Hoot hoot!")
    G("night", "pip", "How many stars?", ["t:7", "t:3", "t:5"], 2, "bubbs", "Five stars! Twinkle twinkle!", ("2b50", 5))
    G("night", "bubbs", "What do we see in the night sky?", ["1f319", "2600", "1f308"], 0, "momo", "The moon! Hello, moon!")


    # ================================================================ opposites: fast and slow, loud and quiet
    T("savanna",
      ("pip", "Whoosh! What was that? It was so fast!", "1f406", "slide"),
      ("bubbs", "That's a cheetah! The fastest animal on land!"),
      ("tuck", "And I'm the slowest. We're opposites.", "1f422", "laugh"),
      ("momo", "Fast and slow are opposites! Like loud and quiet!"),
      ("bubbs", "Let's play the opposites game!", None, "pop"))
    G("savanna", "momo", "Who is fast?", ["1f422", "1f406", "1f40c"], 1, "pip", "The cheetah! Zoom zoom!")
    G("savanna", "pip", "Who is slow?", ["1f406", "1f998", "1f40c"], 2, "tuck", "The snail. Even slower than me. Respect.")
    G("savanna", "bubbs", "Who is loud? Roar!", ["1f981", "1f42d", "1f40c"], 0, "momo", "The lion! Roar!")
    G("savanna", "tuck", "Who is quiet? Shhh.", ["1f981", "1f42d", "1f418"], 1, "bubbs", "The little mouse. Squeak.")
    SONG("Fast and Slow", "savanna", 116, LONDON, LONDON_CH,
         [actverse("pip", "Run real fast like", "chee-tahs do", "jump"), actverse("tuck", "Walk real slow like", "tur-tles do", "sway"),
          actverse("momo", "Jump up high like", "kan-ga-roos", "jump"), actverse("bubbs", "Crouch down low like", "croc-o-diles", "reach"),
          actverse("all", "Run real fast like", "chee-tahs do", "jump")],
         tr=3, lead_col="#e8590c", groove=True)

    # ================================================================ the lost balloon
    T("zoo",
      ("pip", "Oh no! My balloon! It's floating away!", "b:#ffd43b", "pop"),
      ("momo", "It's stuck up in a tall tree!"),
      ("tuck", "I can't reach it. My arms are... short."),
      ("bubbs", "Who is tall enough to help us?", None, "ask"))
    G("zoo", "bubbs", "Who can reach up high to get the balloon?", ["1f992", "1f422", "1f42d"], 0, "pip", "The giraffe! Thank you, giraffe!")
    T("zoo",
      ("pip", "She got it! Thank you, giraffe! You're the best!", "1f992", "jump"),
      ("bubbs", "When we help each other, everybody smiles.", "2764"),
      ("momo", "Let's sing the balloon song!", "1f388"))
    SONG("The Zoo Balloon Song", "zoo", 104, MARY, MARY_CH,
         [balverse("bubbs", "Pip", "has got", "red", "#ff4d4d"), balverse("pip", "Mo-mo", "has", "blue", "#4dabf7"),
          balverse("momo", "Tuck", "has got", "green", "#51cf66")],
         tr=4, lead_col="#ae3ec9")
    G("zoo", "pip", "Which balloon is green?", ["b:#ff4d4d", "b:#51cf66", "b:#4dabf7"], 1, "tuck", "Green. Like me. My balloon.")

    # ================================================================ animal homes
    T("ice",
      ("bubbs", "Every animal has a home it loves."),
      ("momo", "Polar bears live where it's snowy and icy!", "1f43b"),
      ("pip", "Camels live in the hot sandy desert!", "1f42a"),
      ("bubbs", "Fish live in the water, and birds live in nests!", "1fab9"),
      ("tuck", "I live in my shell. Wherever I go. Very handy.", "1f422", "laugh"))
    G("ice", "momo", "Who lives in the hot desert?", ["1f42a", "1f427", "1f41f"], 0, "bubbs", "The camel! It has humps!")
    G("ice", "pip", "Who lives in the water?", ["1f41f", "1f42a", "1f412"], 0, "momo", "The fish! Swish swish!")
    G("ice", "bubbs", "Who lives in a nest?", ["1f426", "1f418", "1f40a"], 0, "pip", "The bird! Tweet tweet!")
    G("ice", "tuck", "Who lives in the snowy ice?", ["1f427", "1f42a", "1f981"], 0, "momo", "The penguin! Brrr!")

    # ================================================================ rainy zoo
    T("pond",
      ("momo", "Pitter patter! It's raining!", "1f327", "pop"),
      ("pip", "Jump in the puddles! Splash splash splash!", None, "jump"),
      ("bubbs", "The ducks and frogs love the rain!", "1f986"),
      ("tuck", "I love the rain too. More water for my pond.", None, "laugh"),
      ("bubbs", "Can you be the rain? Wiggle your fingers. Pitter patter!", None, "ask"))
    G("pond", "bubbs", "What do we wear in the rain?", ["1f9e5", "1fa73", "1f45f"], 0, "momo", "A raincoat! Nice and dry!")
    G("pond", "pip", "Who loves splashing in the rain?", ["1f986", "1f42a", "1f981"], 0, "tuck", "The duck. Quack. Wet and happy.")
    SONG("Rain on the Zoo", "pond", 104, MARY, MARY_CH,
         [dict(feat="1f327", lines=[("momo", "Rain is fall-ing on the zoo"), ("all", "on the zoo"), ("all", "on the zoo"),
                                    ("momo", "rain is fall-ing on the zoo and"), ("all", "splash-ing in the pond")]),
          dict(feat="1f308", lines=[("bubbs", "Now the sun is shin-ing bright"), ("all", "shin-ing bright"), ("all", "shin-ing bright"),
                                    ("bubbs", "now the sun is shin-ing bright and"), ("all", "here's a rain-bow too")])],
         tr=4, lead_col="#1c7ed6")

    # ================================================================ animal counting parade
    T("zoo",
      ("bubbs", "The animals are having a parade! Let's count them!", "1f389", "pop"),
      ("pip", "Here they come! One, two, three...", None, "jump"))
    SONG("The Animal Counting Parade", "zoo", 120, TEN, TEN_CH,
         [tenverse("pip", "li-ons", "roar", "1f981"), tenverse("momo", "ze-bras", "run", "1f993"), tenverse("bubbs", "pan-das", "munch", "1f43c")],
         tr=5, lead_col="#1c7ed6", groove=True)
    G("zoo", "momo", "How many lions?", ["t:10", "t:6", "t:2"], 0, "pip", "Ten lions! We counted to ten!", ("1f981", 10))


    # ================================================================ zoo hide and seek
    T("jungle",
      ("momo", "Let's play hide and seek with the animals!", "1f440", "pop"),
      ("pip", "I'll count! One, two, three... ready or not, here I come!", None, "jump"),
      ("bubbs", "Look carefully. Who is hiding behind the tree?", "1f333", "ask"))
    G("jungle", "bubbs", "Who has a long neck and is peeking over the tree?", ["1f992", "1f40d", "1f427"], 0, "momo", "The giraffe! Found you!")
    G("jungle", "momo", "Who is hiding in the water with just its eyes showing?", ["1f40a", "1f99c", "1f428"], 0, "pip", "The crocodile! Snap snap! Found you!")
    G("jungle", "pip", "Who is hiding high up in the branches?", ["1f412", "1f99b", "1f42a"], 0, "tuck", "The monkey. Ooh ooh. Found you.")
    G("jungle", "tuck", "Who is curled up in a shell?", ["1f422", "1f406", "1f998"], 0, "bubbs", "Tuck! Ha ha! We found you, Tuck!")
    T("jungle",
      ("tuck", "I wasn't hiding. I was napping.", None, "laugh"),
      ("pip", "Tuck is the best hider and the best napper!", None, "laugh"))

    # ================================================================ animal sounds quiz
    T("zoo",
      ("bubbs", "Listen closely! Who makes this sound?", None, "ask"))
    G("zoo", "bubbs", "Who says roar?", ["1f981", "1f411", "1f986"], 0, "pip", "The lion! Roar!")
    G("zoo", "pip", "Who says ooh ooh ah ah?", ["1f43c", "1f412", "1f40d"], 1, "momo", "The monkey! Ooh ooh ah ah!")
    G("zoo", "momo", "Who says hiss?", ["1f40d", "1f43b", "1f998"], 0, "tuck", "The snake. Sss.")
    G("zoo", "tuck", "Who says arf arf?", ["1f9ad", "1f992", "1f418"], 0, "bubbs", "The seal! Arf arf!")

    # ================================================================ being kind to animals
    T("zoo",
      ("bubbs", "The zookeepers look after all the animals.", "2764"),
      ("momo", "They give them food and water, and a nice home."),
      ("pip", "We can be kind to animals too!"),
      ("bubbs", "We look with our eyes, and we use quiet voices.", "1f440"),
      ("tuck", "Quiet voices. My favourite kind.", None, "laugh"))
    G("zoo", "bubbs", "How do we look at the animals?", ["1f440", "1f6d1", "1f45f"], 0, "momo", "With our eyes! Gently and quietly!")
    G("zoo", "momo", "What do animals need?", ["1f4a6", "1f388", "1f3a9"], 0, "pip", "Water! And food, and a home!")

    # ================================================================ animal quiz
    T("zoo",
      ("bubbs", "Big zoo quiz time! Are you ready?", "1f31f", "pop"),
      ("pip", "I'm ready! I'm so ready! Peep peep!", None, "jump"))
    G("zoo", "bubbs", "Who is the king of the animals?", ["1f981", "1f42d", "1f414"], 0, "momo", "The lion! Roar!")
    G("zoo", "pip", "Who has a long trunk?", ["1f992", "1f418", "1f998"], 1, "tuck", "The elephant. Trumpet trumpet.")
    G("zoo", "momo", "Who is the tallest?", ["1f412", "1f427", "1f992"], 2, "bubbs", "The giraffe!")
    G("zoo", "tuck", "Who loves the cold ice?", ["1f427", "1f981", "1f428"], 0, "pip", "The penguin! Brrr!")
    G("zoo", "bubbs", "Who has black and white stripes?", ["1f993", "1f43c", "1f405"], 0, "momo", "The zebra!")
    G("zoo", "pip", "Who carries a baby in a pouch?", ["1f428", "1f998", "1f9ad"], 1, "tuck", "The kangaroo. Boing.")
    G("zoo", "momo", "Who balanced the ball on its nose?", ["1f9ad", "1f40d", "1f99b"], 0, "pip", "The seal! Arf arf!")
    T("zoo",
      ("bubbs", "You got them all! You're a zoo superstar!", "2b50", "pop"),
      ("_sfx", "cheer"),
      ("pip", "Zoo superstar! Zoo superstar!", None, "jump"))

    T("zoo",
      ("pip", "One more time! Super fast this time!", None, "jump"),
      ("tuck", "Super fast? Oh no.", None, "laugh"))
    SONG("If You're Ready... Super Fast!", "zoo", 144, HAPPY, HAPPY_CH,
         [trip("all", "clap your hands", "clap", "clap", "1f44f"), trip("all", "stomp your feet", "stomp", "jump", "1f9b6"),
          trip("all", "jump up high", "boing", "jump", "1f430")], lead_col="#f03e8c", groove=True)
    T("zoo",
      ("tuck", "Phew. That was fast. I need a lie down.", "1f634", "laugh"))

    # ================================================================ panda and the gift shop
    T("jungle",
      ("momo", "One more animal! Look, it's munching bamboo!", "1f43c"),
      ("bubbs", "A panda! Pandas are black and white too."),
      ("pip", "It's rolling around! Roly poly panda!", None, "slide"),
      ("tuck", "Rolling. That's a good idea. I'll try.", None, "bonk"),
      ("momo", "Tuck rolled into a bush! Ha ha!", None, "laugh"))
    G("jungle", "tuck", "What does the panda eat?", ["1f38d", "1f41f", "1f36a"], 0, "bubbs", "Bamboo! Crunch crunch!")
    G("jungle", "pip", "How many pandas?", ["t:1", "t:4", "t:2"], 2, "momo", "Two pandas! One, two!", ("1f43c", 2))
    T("zoo",
      ("bubbs", "Before we go, the gift shop! We can pick one thing.", "1f381"),
      ("momo", "I want a lion toy!", "1f981"),
      ("pip", "I want a balloon! A yellow balloon!", "1f388"),
      ("tuck", "I want... a nap.", "1f634", "laugh"))
    G("zoo", "momo", "Which balloon is yellow?", ["b:#ff4d4d", "b:#ffd43b", "b:#4dabf7"], 1, "pip", "Yellow! That's mine!")

    # ================================================================ goodbye
    T("sunset",
      ("bubbs", "What a wonderful day at the zoo!", "2600"),
      ("momo", "The lion, the elephant, the giraffe..."),
      ("pip", "The monkeys, the penguins, the zebra!"),
      ("tuck", "And the sleepy koala. My new best friend."),
      ("bubbs", "Let's sing goodbye to the animals!"))
    SONG("Bubbs and Friends!", "sunset", 124, THEME + " " + THEME, THEME_CH * 2,
         [dict(lines=[("all", "Bubbs and friends hoo-ray"), ("all", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="clap"),
          dict(lines=[("pip+momo", "Zoo day zoo day hey"), ("bubbs+tuck", "what a hap-py day"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="jump")],
         lead_col="#35b8f0", groove=True)
    SONG("Goodbye, Zoo Animals!", "sunset", 104, FRERE, FRERE_CH,
         [dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "li-ons too"), ("all", "mon-keys too"), ("pip+momo", "thank you for the zoo day"),
                      ("bubbs+tuck", "thank you for the sing-ing"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="clap", feat=["1f981", "1f412"]),
          dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "pen-guins too"), ("all", "pan-das too"), ("pip+momo", "thank you for the zoo day"),
                      ("bubbs+tuck", "thank you for the sing-ing"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="sway", feat=["1f427", "1f43c"]),
          dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("all", "we will sing to-mor-row"),
                      ("all", "we will dance to-mor-row"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="wiggle")],
         tr=5, lead_col="#f59f00", groove=True)
    T("night",
      ("momo", "Look, the stars are out. The animals are going to sleep.", "1f319"),
      ("bubbs", "Goodnight, lions. Goodnight, monkeys. Goodnight, penguins."),
      ("tuck", "Goodnight, koala. Sleep well, buddy."),
      ("pip", "Goodnight, everyone! Yawn...", "1f4a4"))
    SONG("Twinkle, Twinkle, Zoo Star", "night", 84, TWINKLE, TWINKLE_CH,
         [dict(mode="twinkle", lines=[("momo", "Twin-kle twin-kle lit-tle star"), ("momo", "how I won-der what you are"), ("all", "up a-bove the world so high"),
                                      ("all", "like a dia-mond in the sky"), ("momo", "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")]),
          dict(mode="twinkle", lines=[("bubbs", "Twin-kle stars a-bove the zoo"), ("bubbs", "li-ons pan-das pen-guins too"), ("all", "close your eyes and have a rest"),
                                      ("all", "dream of all you love the best"), ("bubbs", "twin-kle twin-kle lit-tle star"), ("all", "night night friends from near and far")])],
         soft=True, lead_col="#f59f00")
    S.append(show.Card("night", "See You Next Time!", "More Bubbs & Friends adventures coming soon",
                       ("bubbs", "Bye bye! See you next time on Bubbs and Friends!")))
    return bfx.same_place_cuts(list(S))
