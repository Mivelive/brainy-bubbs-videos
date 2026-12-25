"""Sunny Bay Rescue Crew, Episode 2: The Great Animal Rescue.
Fast paced for little viewers: snappy title, short lines, quick answer pauses, new places and more animation.
Missions: the runaway piglets (farm), Gigi on the snowy ledge (mountain), the fallen nest (forest),
the baby turtles (beach) and the big storm (rainy town, then a rainbow). Counting to 10, animal sounds,
colours of the rainbow, big and small, up and down, hot and cold, kindness, teamwork and safety."""
import math, random, functools
import numpy as np
from PIL import Image, ImageDraw
import show, render as R, rscene as SC, rchars, audio as A
import rescue as RC

# ---- pacing: brisk but natural (voices at their own speed, tight gaps, short waits)
RC.PACE.update(gap=.3, ask=2.0, wait=.65, lead=.45, tail=.45, think=2.4, alarm=1.2, card=.6, fast_title=True, anim=True)
RC.RSong.IB = 4

import rguests, rscene2                     # noqa: E402,F401  (new friends + new places)
from rescue import Scene, Call, Launch, Travel, Quiz, Count, MissionCard, Title, RSong, act   # noqa: E402

SLUG = "sunny-bay-rescue-crew-ep2-the-great-animal-rescue"
EMOJI = ["1f437", "1f42e", "1f411", "1f414", "1f986", "1f410", "2744", "26c4", "1f525", "1f9ca", "1f426", "1f95a", "1fab9",
         "1f422", "1f41a", "1f980", "1f308", "2602", "26c8", "1f534", "1f7e0", "1f7e1", "1f7e2", "1f535", "1f7e3",
         "2b50", "2728", "1f31f", "2764", "1f44b", "1f528", "1f6a4", "1f697", "1f33d", "1f955", "1f34e", "1f33b", "26aa", "1f69c", "1f4e1", "1fab5", "1f333", "1f30a", "1fab9", "2602", "1f525", "1f9ca", "2600", "1f41a", "1f980", "1fa73", "1f9e5", "1f97d", "1f436", "1f7e1", "1f7e5", "1f7e6", "1f53a", "1f34a", "1f34c", "1f347", "1f353", "1f414", "1f411", "1f327", "1f32c", "1f9e2", "26d1", "1f451", "1f91d", "1f3c3", "1f6b2", "1f4a8", "2764", "1f319", "1f388", "1f986", "1fae7", "1f30a", "1f425"]
W, H = RC.W, RC.H

# ------------------------------------------------------------------ new sound effects (sung as *moo, *oink, *baa ...)
_prev_hit = show.hit_sfx


@functools.lru_cache(None)
def _hit(kind):
    t = lambda d: np.arange(int(d * show.SR)) / show.SR
    SR = show.SR
    from scipy.signal import butter, lfilter
    if kind == "moo":
        x = t(.9)
        f = 140 + 40 * np.sin(np.pi * x / .9) - 30 * x
        y = sum(np.sin(2 * np.pi * k * np.cumsum(f) / SR) / k for k in (1, 2, 3, 4))
        return (y * np.sin(np.pi * x / .9) ** .6 * .35).astype(np.float32)
    if kind == "oink":
        out = np.zeros(int(.5 * SR))
        for i in range(2):
            x = t(.16)
            f = 300 + 160 * np.sin(np.pi * x / .16)
            y = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (1 + np.sin(2 * np.pi * 45 * x))
            b, a = butter(2, 1400 / (SR / 2))
            out[int(i * .2 * SR):int(i * .2 * SR) + len(x)] += lfilter(b, a, y) * np.sin(np.pi * x / .16) * .3
        return out.astype(np.float32)
    if kind == "baa":
        x = t(.7)
        f = 420 * (1 + .04 * np.sin(2 * np.pi * 7 * x))
        y = sum(np.sin(2 * np.pi * k * np.cumsum(f) / SR) / k for k in (1, 2, 3))
        return (y * np.sin(np.pi * x / .7) * .3).astype(np.float32)
    if kind == "thunder":
        x = t(2.2)
        rng = np.random.default_rng(3)
        b, a = butter(2, 160 / (SR / 2))
        return (lfilter(b, a, rng.standard_normal(len(x))) * np.exp(-x * 1.4) * np.minimum(1, x / .05) * 5).astype(np.float32)
    if kind == "crunch":
        x = t(.22)
        rng = np.random.default_rng(5)
        b, a = butter(2, [900 / (SR / 2), 5000 / (SR / 2)], "band")
        return (lfilter(b, a, rng.standard_normal(len(x))) * np.exp(-x * 18) * 1.4).astype(np.float32)
    if kind == "bleat":
        x = t(.5)
        f = 520 * (1 + .06 * np.sin(2 * np.pi * 9 * x))
        y = sum(np.sin(2 * np.pi * k * np.cumsum(f) / SR) / k for k in (1, 2, 3))
        return (y * np.sin(np.pi * x / .5) * .28).astype(np.float32)
    return _prev_hit(kind)


show.hit_sfx = _hit
show.HIT_LABEL.update({"moo": "MOO!", "oink": "OINK!", "baa": "BAA!", "crunch": "CRUNCH!", "bleat": "MEH-EH!", "thunder": "BOOM!", "quack": "QUACK!", "splash": "SPLASH!"})

# ------------------------------------------------------------------ props
@functools.lru_cache(None)
def nest():
    im = Image.new("RGBA", (300, 170), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([10, 40, 290, 165], fill=(150, 100, 55, 255), outline=(100, 65, 35, 255), width=8)
    d.ellipse([40, 30, 260, 110], fill=(110, 70, 40, 255))
    rnd = random.Random(2)
    for _ in range(30):
        x, y = rnd.randrange(20, 280), rnd.randrange(60, 150)
        d.line([(x - 30, y + rnd.randrange(-8, 8)), (x + 30, y + rnd.randrange(-8, 8))], fill=(185, 135, 80, 255), width=5)
    return R.Spr(im)


@functools.lru_cache(None)
def umbrella(col="#ff5d8f"):
    im = Image.new("RGBA", (360, 380), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.pieslice([10, 20, 350, 300], 180, 360, fill=R.rgb(col) + (255,), outline=(120, 40, 80, 255), width=6)
    for x in (70, 180, 290):
        d.arc([x - 60, 130, x + 60, 190], 180, 360, fill=(120, 40, 80, 255), width=6)
    d.line([(180, 160), (180, 340)], fill=(90, 70, 80, 255), width=12)
    d.arc([180, 310, 240, 370], 0, 180, fill=(90, 70, 80, 255), width=12)
    return R.Spr(im)


@functools.lru_cache(None)
def rainbow():
    im = Image.new("RGBA", (1600, 820), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, c in enumerate(["#ff4d4d", "#ff9a2e", "#ffd93d", "#4cd964", "#3fa7ff", "#5b5bd6", "#a66cff"]):
        r = 780 - i * 60
        d.arc([800 - r, 800 - r, 800 + r, 800 + r], 180, 360, fill=R.rgb(c) + (230,), width=60)
    return R.Spr(im)


@functools.lru_cache(None)
def snowball(r=60):
    im = Image.new("RGBA", (2 * r + 8, 2 * r + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([4, 4, 2 * r + 4, 2 * r + 4], fill=(255, 255, 255, 255), outline=(180, 200, 235, 255), width=5)
    d.ellipse([r * .5, r * .4, r * .9, r * .8], fill=(235, 243, 255, 255))
    return R.Spr(im)


def step_block(f, x, y, w=150, h=60):
    d = ImageDraw.Draw(f)
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], 14, fill=(250, 252, 255), outline=(170, 190, 230), width=5)


# ------------------------------------------------------------------ shared stage layouts
ROW = {"ollie": (330, 1040, 1.0), "fizz": (750, 1040, 1.0), "juno": (1170, 1040, 1.0), "bramble": (1590, 1040, 1.0)}
FARM = {"ollie": (230, 1050, .82), "fizz": (500, 1050, .82), "bramble": (770, 1050, .86), "juno": (1020, 960, .74, "fly"), "daisy": (1660, 1050, .86)}
SNOW = {"ollie": (230, 1050, .82), "fizz": (500, 1050, .82), "bramble": (800, 1050, .86), "juno": (1060, 900, .74, "fly"), "gigi": (1450, 500, .55)}
FOREST = {"ollie": (900, 1050, .82), "fizz": (1170, 1050, .82), "bramble": (1440, 1050, .86), "juno": (1720, 930, .74, "fly"),
          "robin": (300, 1050, .7), "chirp": (560, 1060, .42)}
BEACH = {"ollie": (230, 1050, .82), "fizz": (500, 1050, .82), "bramble": (770, 1050, .86), "juno": (1050, 900, .74, "fly"), "shelly": (1500, 1060, .5)}
RAIN = {"ollie": (260, 1050, .86), "fizz": (560, 1050, .86), "bramble": (860, 1050, .9), "juno": (1110, 960, .78, "fly"), "granny": (1380, 1050, .82)}
PARTY = {"ollie": (330, 1040, .95), "fizz": (750, 1040, .95), "juno": (1170, 1040, .95), "bramble": (1590, 1040, .95)}

# ------------------------------------------------------------------ songs (every line = 7 sung notes)
THEME = ("E4:.5 G4:.5 G4:.5 A4:.5 G4 E4 C5:2 r:2 D4:.5 E4:.5 F4:.5 G4:.5 A4 G4 E4:2 r:2 "
         "E4:.5 G4:.5 G4:.5 A4:.5 C5 A4 G4:2 r:2 A4:.5 G4:.5 E4:.5 D4:.5 E4 D4 C4:2 r:2")
HELP = ("G4:.5 E4:.5 G4:.5 A4:.5 G4 G4 G4:2 r:2 F4:.5 F4:.5 F4:.5 A4:.5 G4 F4 E4:2 r:2 "
        "G4:.5 E4:.5 G4:.5 C5:.5 B4 A4 G4:2 r:2 A4:.5 G4:.5 F4:.5 E4:.5 D4 E4 C4:2 r:2")
BUILD = ("G4:.5 G4:.5 E4:.5 G4:.5 A4 G4 E4:2 r:2 F4:.5 F4:.5 D4:.5 F4:.5 G4 F4 D4:2 r:2 "
         "E4:.5 G4:.5 C5:.5 C5:.5 B4 A4 G4:2 r:2 A4:.5 G4:.5 F4:.5 D4:.5 E4 D4 C4:2 r:2")
DANCE = ("C5:.5 A4:.5 C5:.5 A4:.5 G4 E4 G4:2 r:2 F4:.5 A4:.5 F4:.5 A4:.5 G4 F4 E4:2 r:2 "
         "C5:.5 A4:.5 C5:.5 D5:.5 C5 A4 G4:2 r:2 A4:.5 G4:.5 E4:.5 D4:.5 E4 D4 C4:2 r:2")
SOFT = ("C4:.5 E4:.5 G4:.5 E4:.5 A4 G4 E4:2 r:2 F4:.5 A4:.5 G4:.5 F4:.5 E4 D4 C4:2 r:2 "
        "E4:.5 G4:.5 C5:.5 B4:.5 A4 G4 E4:2 r:2 F4:.5 E4:.5 D4:.5 B3:.5 D4 D4 C4:2 r:2")
BYE = ("E4:.5 E4:.5 F4:.5 G4:.5 G4 F4 E4:2 r:2 D4:.5 D4:.5 E4:.5 F4:.5 F4 E4 D4:2 r:2 "
       "E4:.5 G4:.5 A4:.5 G4:.5 C5 A4 G4:2 r:2 F4:.5 E4:.5 D4:.5 E4:.5 G4 D4 C4:2 r:2")
CHORUS = [("all", "Sun-ny Bay Res-cue Crew, hey!"), ("all", "When you need us, call our name!"),
          ("all", "Help-ing friends is what we do,"), ("all", "Sun-ny Bay Res-cue Crew! *clap")]


def theme():
    return RSong("Sunny Bay Rescue Crew!", "hq", 122, THEME, ["C", "C", "F", "G", "C", "Am", "F/G", "C"], [
        dict(lines=CHORUS, move="clap"),
        dict(lines=[("ollie", "Cap-tain Ol-lie, brave and true,"), ("fizz", "Fizz can fix it, zoom zoom zoom!"),
                    ("juno", "Ju-no flies up in the blue,"), ("bramble", "Bram-ble's big and strong, *stomp *stomp")], move="jump"),
    ], groove=True, lead_col="#e84a5f", bg="hq", gap=2)


def farm_song():
    return RSong("Animal Sounds on the Farm", "farm", 112, HELP, ["C", "C", "F", "C", "C", "F", "G", "C"], [
        dict(lines=[("all", "On the farm the cow says *moo"), ("daisy", "Moo, moo, moo, and how are you?"),
                    ("all", "On the farm the pig says *oink"), ("all", "Oink, oink, oink, a mud-dy pink!")], move="jump", feat="1f42e"),
        dict(lines=[("all", "On the farm the sheep says *baa"), ("juno", "Baa, baa, baa, a fluf-fy star!"),
                    ("all", "On the farm the duck says *quack"), ("all", "Quack, quack, quack, and wad-dle back!")], move="clap", feat="1f411"),
    ], groove=True, lead_col="#e0457b", bg="farm", gap=2)


def snow_song():
    return RSong("Snowflakes Falling Down", "snow", 104, SOFT, ["C", "Am", "F", "C", "C", "F", "G", "C"], [
        dict(lines=[("juno", "Snow-flakes fall-ing, soft and white,"), ("all", "Twirl-ing, swirl-ing, oh so bright,"),
                    ("all", "Catch one on your nose, *pop *pop"), ("all", "Spin a-round un-til you stop!")], move="sway", feat="2744"),
        dict(lines=[("all", "Big snow-ball and small snow-ball,"), ("bramble", "Roll them, roll them, one and all,"),
                    ("all", "Stack them up and look, hoo-ray!"), ("all", "Snow-man says, let's go and play!")], move="jump", feat="26c4"),
    ], lead_col="#3aa7e8", bg="snow", gap=2)


def nest_song():
    return RSong("Little Bird, Fly High", "forest", 108, BUILD, ["C", "C", "F", "G", "C", "F", "G", "C"], [
        dict(lines=[("all", "Lit-tle bird goes *tweet *tweet *tweet"), ("robin", "Back up in your nest so sweet,"),
                    ("fizz", "Up the lad-der, step by step,"), ("all", "Home a-gain with Ma-ma's help!")], move="clap", feat="1f426"),
        dict(lines=[("all", "Flap your wings and *tweet *tweet *tweet"), ("chirp", "One day I will fly up high,"),
                    ("all", "Up a-bove the tall, tall trees,"), ("all", "Wave hel-lo in the blue sky!")], move="reach", feat="1fab9"),
    ], groove=True, lead_col="#d9622b", bg="forest", gap=2)


def turtle_song():
    return RSong("Ten Little Turtles", "beach", 112, HELP, ["C", "C", "F", "C", "C", "F", "G", "C"], [
        dict(lines=[("all", "One, two, three lit-tle tur-tles,"), ("all", "Four, five, six, they wig-gle *pop"),
                    ("all", "Sev-en, eight, nine, tap, tap, tap,"), ("all", "Ten lit-tle tur-tles, splash! *clap")], mode="count", feat="1f422"),
        dict(lines=[("shelly", "Swim-ming in the big blue sea,"), ("all", "Wave good-bye from you and me,"),
                    ("all", "Tur-tles, tur-tles, swim a-way,"), ("all", "See you on an-oth-er day!")], move="sway", feat="1f30a"),
    ], groove=True, lead_col="#2fae7a", bg="beach", gap=2)


def rainbow_song():
    return RSong("The Rainbow Song", "town", 116, DANCE, ["C", "F", "C", "G", "C", "F", "G", "C"], [
        dict(lines=[("all", "Red and or-ange, yel-low too,"), ("all", "Green and blue and pur-ple, oo!"),
                    ("all", "Af-ter rain the sun comes out,"), ("all", "Rain-bow col-ours, sing and shout!")], move="reach", feat="1f308"),
        dict(lines=[("ollie", "Red like ap-ples, crunch-y, sweet,"), ("fizz", "Or-ange car-rots, yum to eat,"),
                    ("juno", "Yel-low sun-flow-ers so tall,"), ("all", "Rain-bow col-ours, love them all!")], move="jump", feat=["1f34e", "1f955", "1f33b"]),
    ], groove=True, lead_col="#ff5d8f", bg="town", gap=2)


DV1 = [("fizz", "Jump like Fiz-zy, *boing *boing *boing"), ("juno", "Flap like Ju-no in the sky,"),
       ("bramble", "Stomp like Bram-ble, *stomp *stomp *stomp"), ("ollie", "Swim like Ol-lie, way up high!")]


def dance():
    return RSong("The Rescue Crew Dance!", "party", 124, DANCE, ["C", "F", "C", "G", "C", "F", "G", "C"], [
        dict(lines=DV1, move="jump"),
        dict(lines=[("all", "Wig-gle, wig-gle, side to side,"), ("all", "Spin a-round and touch the ground,"),
                    ("all", "Hands up high and wave hel-lo,"), ("all", "Res-cue Crew, *clap *clap let's go!")], move="wiggle"),
    ], groove=True, lead_col="#ff5d8f", bg="party", gap=2)


def bye_song():
    return RSong("Goodbye, Rescue Friends!", "party", 98, BYE, ["C", "C", "G", "G", "C", "F", "G", "C"], [
        dict(lines=[("all", "Now it's time to say good-bye,"), ("all", "Wave your hand up to the sky,"),
                    ("ollie", "When a friend needs help to-day,"), ("all", "Sun-ny Bay Crew's on the way!")], move="reach", feat="1f44b"),
    ], soft=True, lead_col="#8a63d2", bg="party", gap=2)


# ------------------------------------------------------------------ cold open
def morning():
    return Scene("hq", ROW, [
        ("ollie", "Good morning, friends! Welcome back to Sunny Bay!", {"jump": True}),
        ("fizz", "Today is a big day. I can feel it in my tail!", {"jump": True}),
        ("juno", "Hoo-hoo! I can see lots of animal friends from up here."),
        ("bramble", "Mmm. Do animal friends like honey?", {"fx": "honey", "laugh": True}),
        ("ollie", "Let's warm up! Stand up, rescuers!", {"jump": True}),
        ("fizz", "Jump like a frog! Ribbit, ribbit, boing!", {"jump": True, "fx": "boing", "ask": 1.6}),
        ("juno", "Flap like a bird! Flap, flap, flap!", {"fx": "flap", "ask": 1.6}),
        ("bramble", "Stomp like a bear. Stomp... stomp!", {"fx": "stomp", "ask": 1.6}),
        ("ollie", "Wiggle like a fish! Wiggle, wiggle!", {"laugh": True, "ask": 1.6}),
        ("ollie", "Great job! Now we're ready for anything!", {"fx": "chime", "close": True}),
    ], mood="happy")


def gadget():
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        tb = seg.mark.get("beep", 1e9)
        if t < tb:
            return
        k = min(1, (t - tb) / .5)
        rr = 120 + 30 * math.sin(t * 8)
        d = ImageDraw.Draw(f)
        for i in range(3):
            rad = (rr + i * 80) * k
            d.ellipse([1000 - rad, 520 - rad * .6, 1000 + rad, 520 + rad * .6], outline=(26, 176, 194), width=6)
        show.put_fit(f, R.emoji("1f4e1"), 1000, 520 + 8 * math.sin(t * 4), 170 * k)
    place = {"ollie": (300, 1040, 1.0), "juno": (620, 1040, .95), "fizz": (1350, 1040, 1.0), "bramble": (1680, 1040, 1.0)}
    return Scene("hq", place, [
        ("fizz", "Ta-da! My new invention! The Animal Finder!", {"jump": True, "fx": "pop"}),
        ("juno", "What does it do?"),
        ("fizz", "It beeps when an animal friend needs help!", {"close": True}),
        ("_mark", "beep"), ("_sfx", "tweet"), ("_wait", .4), ("_sfx", "tweet"),
        ("bramble", "It's beeping! Or... is that my tummy?", {"laugh": True, "fx": "honey"}),
        ("fizz", "Ha ha! No, Bramble. It's a real call!", {"laugh": True}),
    ], mood="happy", hook=hook)


# ------------------------------------------------------------------ mission 1: the runaway piglets (farm)
PIG_SPOTS = [((1600, 700), "Behind the hay bales!"), ((1500, 900), "In the muddy puddle!"), ((380, 770), "In the big red barn!"),
             ((1010, 820), "By the windmill!"), ((800, 980), "Bramble... one is behind YOU!")]


def call1():
    return Call("daisy", [
        ("daisy", "Hello, Rescue Crew! It's Farmer Daisy!", {"jump": True}),
        ("daisy", "My five little piglets ran away! Can you help me find them?"),
        ("ollie", "Don't worry, Daisy. We're on our way!", {"jump": True}),
    ], crew_lines_first=[("fizz", "The alarm! Someone needs us!", {"jump": True})])


def travel1():
    return Travel([
        ("fizz", "Vroom! To the farm!", {"fx": "honk"}),
        ("juno", "What sound does a pig make, friends?", {"ask": 1.8}),
        ("bramble", "Oink, oink! I love that sound.", {"fx": "oink", "laugh": True}),
        ("ollie", "There's the red barn! We're here!", {"fx": "chime"}),
    ])


def farm_hook(found=0, mud_out=False):
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        n = found
        for i in range(5):
            mk = seg.mark.get(f"c{i}")
            if mk is not None and t >= mk:
                n = max(n, i + 1)
        for i in range(n, 5):                                             # hidden piglets peek out
            (x, y), _ = PIG_SPOTS[i]
            if i in (0, 4):
                continue
            peek = (math.sin((seg.t0 + t) * 1.4 + i) > .55)
            if peek:
                act(seg, f, "piglet", t, x, y + 40, .22, -10, 0, 0, None, 0)
    return hook


def farm_arrive():
    return Scene("farm", FARM, [
        ("daisy", "Rescue Crew! Thank you for coming!", {"jump": True}),
        ("daisy", "The piglets opened the gate and ran off to play!", {"close": True}),
        ("juno", "I'll look from up high. Hoo-hoo!", {"fx": "flap"}),
        ("ollie", "Friends, help us look! Shout when you see a pink piglet!", {"ask": 1.8}),
    ], mood="happy", hook=farm_hook())


def piglet_count():
    def item(seg, f, i, k, t):
        tc = seg.mark[f"c{i}"]
        (x0, y0), _ = PIG_SPOTS[i]
        x1, y1 = 1180 + (i % 5) * 120, 1060
        m = min(1, max(0, (t - tc - .8) / 1.0))                             # run over to Daisy
        x, y = x0 + (x1 - x0) * RC.ease(m), y0 + (y1 - y0) * RC.ease(m)
        hop = -abs(math.sin((t - tc) * 9)) * 18 if m < 1 else -abs(math.sin(t * 4 + i)) * 6
        act(seg, f, "piglet", t, x, y, .26 * k, hop, 6 * math.sin(t * 6 + i), 0, None, 0)
    between = {}
    for i, (_, where) in enumerate(PIG_SPOTS):
        who = ["juno", "fizz", "ollie", "juno", "fizz"][i]
        between[i] = [(who, where, {"jump": True}), ("_sfx", "oink")]
    between[4] = [("fizz", "Bramble... don't move. One is right behind you!"), ("bramble", "Is it a honey pot?", {"close": True}),
                  ("_sfx", "oink"), ("fizz", "No! It's a muddy piglet!", {"laugh": True})]
    return Count("farm", FARM, "ollie", 5, item,
                 intro=[("ollie", "Let's count the piglets as we find them!")],
                 outro=[("_sfx", "cheer"), ("daisy", "All five piglets! One, two, three, four, five! Thank you!", {"jump": True})],
                 fx="pop", mood="happy", hook=farm_hook(), between=between)


def sound_quiz():
    return Quiz("farm", FARM, ("daisy", "Which animal says moo?"), ["1f437", "1f42e", "1f414"], 1,
                ("daisy", "The cow! Moo! That's me!"), mood="happy", extra=[("_sfx", "moo")])


def tractor():
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        tp = seg.mark.get("pull", 1e9)
        k = min(1, max(0, (t - tp) / 2.4))
        x = 1500 - 300 * RC.ease(k)
        y = 880 - 30 * math.sin(k * math.pi)
        shake = 6 * math.sin(t * 30) if t > seg.mark.get("stuck", 1e9) and k < 1 else 0
        show.put_fit(f, R.emoji("1f69c"), x + shake, y, 300, -3 if k < 1 else 0)
        if k <= 0:
            for i in range(4):
                R.put(f, R.text("~", 60, "#8a6440"), x - 120 + i * 80, y + 110 + 6 * math.sin(t * 6 + i))
        R.put(f, SC.vehicle("digger"), 660 + 140 * RC.ease(k) if t > tp else 660, 930, 360)
    place = {"ollie": (170, 1050, .8), "bramble": (380, 1050, .86), "fizz": (1000, 1050, .8), "juno": (1180, 900, .72, "fly"), "daisy": (1780, 1050, .84)}
    return Scene("farm", place, [
        ("_mark", "stuck"), ("daisy", "Oh no! Now my tractor is stuck in the mud!", {"close": True}),
        ("bramble", "This is a job for Big Scoop. Pull... and pull!", {"jump": True, "fx": "engine"}),
        ("ollie", "Help Bramble pull, friends! Pull, pull, pull!", {"ask": 2.0}),
        ("_mark", "pull"), ("_sfx", "engine"), ("_wait", 1.0), ("_sfx", "pop"), ("_sfx", "cheer"),
        ("fizz", "It's out! Bramble, you're so strong!", {"jump": True}),
        ("bramble", "Strong and gentle. That's me.", {"close": True}),
    ], mood="action", hook=hook)


def farm_bye():
    return Scene("farm", FARM, [
        ("daisy", "Thank you, Rescue Crew! Let's sing the animal song!", {"jump": True}),
        ("ollie", "Mission one complete!", {"jump": True, "fx": "chime"}),
    ], mood="happy")


# ------------------------------------------------------------------ mission 2: Gigi on the snowy ledge (mountain)
def call2():
    return Call("gigi", [
        ("gigi", "Help! Help! It's Gigi!", {"jump": True}),
        ("gigi", "I climbed up the snowy mountain, and now I can't get down!"),
        ("ollie", "Hold on, Gigi. We're coming!", {"jump": True}),
    ])


def travel2():
    return Travel([
        ("juno", "Brrr! It's getting cold!", {"fx": "wind"}),
        ("fizz", "Is snow hot or cold, friends?", {"ask": 1.8}),
        ("bramble", "Cold! Very, very cold. My nose is cold.", {"laugh": True}),
        ("ollie", "Snowy Mountain! We're here!", {"fx": "chime"}),
    ])


def snow_hook(steps=0, down=False):
    def hook(seg, f, t, stage):
        if stage != "back":
            return
        n = steps
        for i in range(5):
            mk = seg.mark.get(f"c{i}")
            if mk is not None and t >= mk:
                n = max(n, i + 1)
        for i in range(n):
            mk = seg.mark.get(f"c{i}", -9)
            k = R.pop(t, mk, .35) if mk > -9 else 1
            step_block(f, 1180 + i * 40, 1010 - i * 105, 170 * max(k, .05), 70 * max(k, .05))
    return hook


def snow_arrive():
    return Scene("snow", SNOW, [
        ("_sfx", "bleat"),
        ("gigi", "Up here! I'm up on the rocky ledge!", {"jump": True}),
        ("juno", "I see her! She's up high. Very, very high.", {"close": True}),
        ("gigi", "It's too high to jump. I'm a little bit scared."),
        ("ollie", "It's okay to feel scared, Gigi. We'll help you.", {"close": True}),
        ("fizz", "I know! Let's build snow steps! Big strong steps!", {"jump": True}),
    ], mood="worry")


def step_count():
    def item(seg, f, i, k, t):
        pass
    between = {0: [("bramble", "I'll roll the snow. Roll, roll, roll!", {"fx": "crunch"}), ("_sfx", "crunch")]}
    return Count("snow", SNOW, "fizz", 5, item,
                 intro=[("fizz", "Count the steps with me! Ready?")],
                 outro=[("_sfx", "cheer"), ("ollie", "Five snow steps! Come down slowly, Gigi.", {"close": True})],
                 fx="crunch", mood="happy", hook=snow_hook(), between=between)


def gigi_down():
    place = dict(SNOW)
    return Scene("snow", place, [
        ("gigi", "Step, step, step... I did it!", {"jump": True}),
        ("_movew", "gigi", 1300, 960, 2.6, 60), ("_move", "gigi", 1350, 1060, .8, 30),
        ("_sfx", "cheer"),
        ("gigi", "Thank you, Rescue Crew! I'm safe!", {"jump": True}),
        ("ollie", "Remember, friends: don't climb up high alone. Ask a grown-up!", {"close": True}),
        ("juno", "Let's play in the snow! Is a snowball big or small?", {"ask": 1.8}),
    ], mood="happy", hook=snow_hook(5))


def big_small_quiz():
    return Quiz("snow", SNOW, ("bramble", "Which one is the BIG snowball?"), [("26aa", .55), ("26aa", 1.25), ("26aa", .8)], 1,
                ("bramble", "The big one! Just like me. Big and round.", {"laugh": True}))


def snowman():
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        parts = [(seg.mark.get("s1", 1e9), 1660, 960, 95), (seg.mark.get("s2", 1e9), 1660, 820, 70), (seg.mark.get("s3", 1e9), 1660, 715, 48)]
        for tm, x, y, r in parts:
            k = R.pop(t, tm, .4)
            if k > 0:
                R.put(f, snowball(r), x, y, (2 * r + 8) * k)
        if t > seg.mark.get("s3", 1e9) + .4:
            d = ImageDraw.Draw(f)
            for sx in (-1, 1):
                d.ellipse([1660 + sx * 16 - 7, 700, 1660 + sx * 16 + 7, 714], fill=(40, 30, 60))
            d.polygon([(1660, 720), (1720, 730), (1660, 738)], fill=(255, 130, 40))
            d.line([(1590, 820), (1500, 760)], fill=(120, 80, 50), width=8)
            d.line([(1730, 820), (1820, 760)], fill=(120, 80, 50), width=8)
    place = {"ollie": (230, 1050, .82), "fizz": (500, 1050, .82), "bramble": (780, 1050, .86), "juno": (1040, 900, .74, "fly"), "gigi": (1320, 1060, .5)}
    return Scene("snow", place, [
        ("bramble", "Let's build a snowman! First, a big snowball.", {"fx": "crunch"}),
        ("_mark", "s1"), ("_sfx", "pop"),
        ("fizz", "Then a middle snowball!", {"jump": True}),
        ("_mark", "s2"), ("_sfx", "pop"),
        ("gigi", "And a little one for his head!", {"jump": True}),
        ("_mark", "s3"), ("_sfx", "pop"), ("_sfx", "cheer"),
        ("juno", "Big, middle, little! Hello, Mr Snowman!", {"laugh": True}),
        ("ollie", "Mission two complete!", {"jump": True, "fx": "chime"}),
    ], mood="happy", hook=hook)


# ------------------------------------------------------------------ mission 3: the fallen nest (forest)
def call3():
    return Call("robin", [
        ("robin", "Rescue Crew! It's Mama Robin!", {"jump": True}),
        ("robin", "The wind blew our nest down, and baby Chirp fell out!"),
        ("ollie", "Hold on, Mama Robin. We're on our way!", {"jump": True}),
    ])


def travel3():
    return Travel([
        ("fizz", "To the Whispering Forest! Vroom!", {"fx": "honk"}),
        ("juno", "Listen, friends. Can you hear the birds? Tweet tweet!", {"fx": "tweet", "ask": 1.6}),
        ("bramble", "Forests have berries. Just saying.", {"laugh": True}),
        ("ollie", "There's the tall tree! We're here!", {"fx": "chime"}),
    ])


def nest_hook(state):
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        top = (800, 270)
        ground = (720, 1010)
        up = seg.mark.get("up", 1e9)
        k = min(1, max(0, (t - up) / 2.6)) if state == "lift" else (1 if state == "home" else 0)
        x = ground[0] + (top[0] - ground[0]) * RC.ease(k)
        y = ground[1] + (top[1] - ground[1]) * RC.ease(k)
        R.put(f, nest(), x, y, 230)
        if state == "lift":
            d = ImageDraw.Draw(f)
            for i in range(9):                                             # Fizz's ladder against the tree
                yy = 1040 - i * 85
                d.line([(640, yy), (700, yy)], fill=(200, 140, 70), width=10)
            d.line([(640, 1060), (640, 320)], fill=(170, 110, 50), width=14)
            d.line([(700, 1060), (700, 320)], fill=(170, 110, 50), width=14)
    return hook


def forest_arrive():
    return Scene("forest", FOREST, [
        ("chirp", "Cheep! Cheep! Mama! I'm down here!", {"jump": True}),
        ("robin", "My baby! Our nest was way up high in the tree.", {"close": True}),
        ("juno", "Is the nest up high or down low now, friends?", {"ask": 1.8}),
        ("juno", "Down low! It fell all the way down."),
        ("fizz", "No problem! My tallest ladder goes up, up, up!", {"jump": True, "fx": "knock"}),
        ("_sfx", "knock"), ("_wait", .3), ("_sfx", "knock"),
    ], mood="worry", hook=nest_hook("down"))


def egg_count():
    cols = ["#7fd3ff", "#ffd166", "#ff9fb2"]
    def item(seg, f, i, k, t):
        d = ImageDraw.Draw(f)
        x, y = 650 + i * 70, 960
        w, h = 52 * k, 66 * k
        d.ellipse([x - w / 2, y - h / 2, x + w / 2, y + h / 2], fill=R.rgb(cols[i]), outline=(120, 90, 70), width=4)
    return Count("forest", FOREST, "robin", 3, item,
                 intro=[("robin", "Wait! My eggs are in the nest too. Let's count them!")],
                 outro=[("chirp", "Three eggs! My brothers and sisters!", {"jump": True}),
                        ("ollie", "Blue, yellow and pink. Pretty eggs!", {"close": True})],
                 fx="pop", mood="happy", hook=nest_hook("down"))


def nest_lift():
    return Scene("forest", FOREST, [
        ("ollie", "Bramble, hold the ladder nice and steady.", {"close": True}),
        ("bramble", "Steady as a bear. I've got it."),
        ("fizz", "Up we go! Step, step, step!", {"jump": True, "fx": "knock", "mark": "up"}),
        ("_sfx", "creak"), ("_wait", .8),
        ("juno", "A little higher... higher... there!", {"fx": "flap"}),
        ("_sfx", "chime"), ("_sfx", "cheer"),
        ("robin", "Our nest is home! Up in the tree again!", {"jump": True}),
        ("ollie", "Now Chirp! Juno, can you fly Chirp up?", {"jump": True}),
        ("juno", "Hold on tight, little one. Up, up, up!", {"fx": "flap"}),
        ("_movew", "chirp", 800, 260, 2.2, 30), ("_movew", "juno", 960, 330, .1),
        ("chirp", "I'm home! Tweet tweet! Thank you!", {"jump": True, "fx": "tweet"}),
        ("ollie", "Mission three complete!", {"jump": True, "fx": "chime"}),
    ], mood="happy", hook=nest_hook("lift"))


# ------------------------------------------------------------------ mission 4: the baby turtles (beach)
def call4():
    return Call("shelly", [
        ("shelly", "Hi, Rescue Crew! I'm Shelly the turtle!", {"jump": True}),
        ("shelly", "My nine baby brothers and sisters need to get to the sea, but the path is blocked!"),
        ("ollie", "Ten little turtles? We're on our way!", {"jump": True}),
    ])


def travel4():
    return Travel([
        ("fizz", "Beach time! Vroom vroom!", {"fx": "honk"}),
        ("juno", "Is the sun hot or cold, friends?", {"ask": 1.8}),
        ("bramble", "Hot! Don't forget your sun hat.", {"close": True}),
        ("ollie", "Sandy Beach! We're here!", {"fx": "chime"}),
    ])


def beach_hook(cleared=False):
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        cl = cleared or t > seg.mark.get("clear", 1e9)
        if not cl:
            d = ImageDraw.Draw(f)
            for i in range(7):
                x = 1150 + i * 40
                d.line([(x, 900), (x + 30 * math.sin(i), 780)], fill=(40, 120, 70), width=16)
            show.put_fit(f, R.emoji("1fab5"), 1240, 930, 260)
    return hook


def beach_arrive():
    return Scene("beach", BEACH, [
        ("shelly", "Here we are! But look, a big log is in the way!", {"jump": True}),
        ("juno", "And lots of seaweed too.", {"close": True}),
        ("bramble", "Logs are heavy. Good thing I'm strong.", {"jump": True, "fx": "stomp"}),
        ("ollie", "Help Bramble push, friends! Push, push, push!", {"ask": 2.0}),
        ("_mark", "clear"), ("_sfx", "slide"), ("_sfx", "cheer"),
        ("fizz", "The path is clear! Go, little turtles!", {"jump": True}),
    ], mood="action", hook=beach_hook())


def turtle_count():
    def item(seg, f, i, k, t):
        tc = seg.mark[f"c{i}"]
        m = min(1, max(0, (t - tc) / 6.0))
        x = 1360 + (i % 5) * 70 - 200 * m
        y = 1050 - (i // 5) * 60 - 330 * RC.ease(m)
        act(seg, f, "shelly", t, x, y, .28 * k * (1 - .3 * m), -abs(math.sin((t - tc) * 7)) * 6, 4 * math.sin(t * 5 + i), 1 if int(t * 4 + i) % 2 else 0, None, 0)
    return Count("beach", BEACH, "ollie", 10, item,
                 intro=[("ollie", "Let's count the turtles as they go! Ready?")],
                 outro=[("_sfx", "splash"), ("_sfx", "cheer"),
                        ("shelly", "Ten little turtles in the big blue sea! Thank you!", {"jump": True}),
                        ("ollie", "Mission four complete!", {"jump": True, "fx": "chime"})],
                 fx="pop", mood="happy", hook=beach_hook(True))


def shell_quiz():
    return Quiz("beach", BEACH, ("juno", "Where do turtles love to swim? In the sea, in a tree, or in a car?"), ["1f30a", "1f333", "1f697"], 0,
                ("shelly", "In the sea! Splish, splash!"))


# ------------------------------------------------------------------ mission 5: the big storm (rainy town, then a rainbow)
def call5():
    return Call("granny", [
        ("_sfx", "thunder"),
        ("granny", "Oh my, dearies! A big storm is coming to Sunny Bay!", {"close": True}),
        ("granny", "And the wind blew my umbrella away!"),
        ("ollie", "Don't worry, Granny Goose. We're coming!", {"jump": True}),
    ])


def umbrella_hook(state):
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        T = seg.t0 + t
        if state == "flying":
            g = seg.mark.get("grab", 1e9)
            if t < g:
                R.put(f, umbrella(), 1500 + 120 * math.sin(T * 1.3), 300 + 50 * math.sin(T * 2.1), 220, 25 * math.sin(T * 2))
            else:
                x, feet, sc = seg.pos("juno", t)
                R.put(f, umbrella(), x + 90, feet - 360 * sc, 200, 10 * math.sin(t * 3))
        elif state == "back":
            x, feet, sc = seg.pos("granny", t)
            R.put(f, umbrella(), x - 30, feet - 430 * sc, 300)
        if state == "rainbow":
            k = R.pop(t, seg.mark.get("bow", 1e9), 1.2)
            if k > 0:
                im = rainbow().get(1600)
                im = im.copy()
                a = im.split()[3].point(lambda v: int(v * min(1, k)))
                im.putalpha(a)
                f.paste(im, (160, 120), im)
    return hook


class RainScene(Scene):
    def backdrop(self, t):
        if t < self.mark.get("sun", 1e9):
            f = SC.bg("townrain").copy()
            SC.living(f, "townrain", self.t0 + t)
            if int((self.t0 + t) * 1.3) % 9 == 0 and ((self.t0 + t) * 1.3) % 1 < .12:
                f = Image.blend(f, Image.new("RGB", f.size, (255, 255, 255)), .5)       # lightning flash
            return f
        return super().backdrop(t)


def storm():
    return RainScene("town", RAIN, [
        ("_sfx", "thunder"),
        ("granny", "There it goes! Up in the sky!", {"jump": True}),
        ("ollie", "Juno, can you catch it? Careful in the wind!", {"close": True}),
        ("juno", "Owl get it! Wings out!", {"fx": "flap", "jump": True}),
        ("_movew", "juno", 1500, 520, 2.0, 30),
        ("_mark", "grab"), ("_sfx", "pop"),
        ("juno", "Got it! Coming back down!", {"jump": True}),
        ("_movew", "juno", 1120, 960, 1.6, 20),
        ("granny", "My umbrella! Thank you, dear Juno!", {"jump": True}),
    ], mood="worry", hook=umbrella_hook("flying"))


def puddles():
    return RainScene("town", RAIN, [
        ("fizz", "Look at all the puddles! Can you jump in a puddle? Splash!", {"jump": True, "fx": "splash", "ask": 1.6}),
        ("_sfx", "splash"), ("_wait", .3), ("_sfx", "splash"),
        ("bramble", "Big bear splash! Oops. I'm all wet.", {"laugh": True, "fx": "splash"}),
        ("granny", "Remember, dearies, wear your raincoat and boots in the rain!", {"close": True}),
        ("juno", "Look! The rain is stopping. The sun is coming out!", {"jump": True, "mark": "sun"}),
        ("_mark", "bow"), ("_sfx", "chime"), ("_sfx", "cheer"),
        ("ollie", "A rainbow! Let's name the colours!", {"jump": True}),
    ], mood="happy", hook=umbrella_hook("back"))


def rainbow_colours():
    return Scene("town", RAIN, [
        ("ollie", "Red!", {"jump": True}),
        ("fizz", "Orange!", {"jump": True}),
        ("juno", "Yellow!", {"jump": True}),
        ("bramble", "Green!", {"jump": True}),
        ("ollie", "Blue!", {"jump": True}),
        ("fizz", "And purple!", {"jump": True}),
        ("granny", "What a beautiful rainbow. Thank you, Rescue Crew!", {"close": True}),
        ("ollie", "Mission five complete! Let's sing the rainbow song!", {"jump": True, "fx": "chime"}),
    ], mood="happy", hook=umbrella_hook("rainbow"))


def colour_quiz():
    return Quiz("town", RAIN, ("juno", "Which colour is the top of the rainbow?"), ["1f535", "1f534", "1f7e2"], 1,
                ("juno", "Red! Red is at the very top."), extra=[])


# ------------------------------------------------------------------ party + recap
def party_hook(seg, f, t, stage):
    if stage == "back":
        T = seg.t0 + t
        SC.lanterns(f, T)
        SC.fireworks(f, T, seed=int(seg.t0) % 7)


def party():
    return Scene("party", PARTY, [
        ("_sfx", "cheer"),
        ("ollie", "What a day! Five rescues!", {"jump": True}),
        ("fizz", "Piglets, a goat, a baby bird, turtles and an umbrella!", {"jump": True}),
        ("juno", "Fireworks! How many colours can you see?", {"ask": 1.8}),
        ("bramble", "I see a honey-coloured one. My favourite.", {"laugh": True}),
        ("ollie", "Quiz time! What do you remember?", {"jump": True}),
    ], mood="party", hook=party_hook)


def recap():
    return [
        Quiz("party", PARTY, ("ollie", "How many piglets did we find on the farm?"), ["t:3", "t:5", "t:10"], 1,
             ("daisy", "Five little piglets! Oink, oink!")),
        Quiz("party", PARTY, ("fizz", "Who was stuck on the snowy ledge?"), ["1f410", "1f437", "1f422"], 0,
             ("gigi", "Me! Gigi the goat! Meh-eh!")),
        Quiz("party", PARTY, ("juno", "Who swam to the big blue sea?"), ["1f426", "1f422", "1f42e"], 1,
             ("shelly", "The baby turtles! Splash!")),
        Scene("party", PARTY, [
            ("ollie", "You got them all! You're a super rescuer!", {"jump": True, "fx": "chime"}),
            ("juno", "Remember: big or small, everyone can help.", {"close": True}),
            ("fizz", "Dance party! Let's go!", {"jump": True}),
        ], mood="party", hook=party_hook),
    ]


class EndCard(Scene):
    def __init__(self):
        super().__init__("party", PARTY, [
            ("ollie", "Thanks for helping, friends! See you next mission! Bye-bye!", {"jump": True}),
            ("_wait", 2.4)], mood="party", hook=party_hook)
        self.sfx.append((.3, "cheer"))
        self.title = "End card"

    def draw(self, t):
        f = super().draw(t)
        k = R.pop(t, .3, .5)
        if k > 0:
            ts = show.rainbow_text("See you next time!", 130)
            R.put(f, show.pill(1500, 230), 960, 330, 1524 * k)
            R.put(f, ts, 960, 326, min(1380, ts.img.width) * k)
            R.put(f, R.text("Subscribe to Brainy Bubbs for more rescues!", 58, "#ffffff", "#e84a5f", 8, max_w=1500), 960, 540)
        return f


def episode():
    segs = [
        Title(2, "The Great Animal Rescue"),
        theme(),
        morning(), gadget(),
        MissionCard(1, "The Runaway Piglets", "1f437", "#ff5d8f"),
        call1(), Launch(), travel1(), farm_arrive(), piglet_count(), sound_quiz(), tractor(), farm_bye(), farm_song(),
        MissionCard(2, "Gigi on the Snowy Ledge", "1f410", "#3aa7e8"),
        call2(), Launch(short=True), travel2(), snow_arrive(), step_count(), gigi_down(), big_small_quiz(), snowman(), snow_song(),
        MissionCard(3, "The Fallen Nest", "1f426", "#d9622b"),
        call3(), Launch(short=True), travel3(), forest_arrive(), egg_count(), nest_lift(), nest_song(),
        MissionCard(4, "Ten Little Turtles", "1f422", "#2fae7a"),
        call4(), Launch(short=True), travel4(), beach_arrive(), turtle_count(), shell_quiz(), turtle_song(),
        MissionCard(5, "The Big Storm", "2602", "#5b5bd6"),
        call5(), Launch(short=True), storm(), puddles(), rainbow_colours(), colour_quiz(), rainbow_song(),
        party(), *recap(), dance(), bye_song(), EndCard(),
    ]
    prev = None                              # same place as the last scene: just cut, no wipe or pop-in
    for s in segs:
        bgn = getattr(s, "bgname", None)
        if isinstance(s, Scene) and prev is not None and bgn == prev:
            s.no_iris = s.no_pop = True
        prev = bgn
    return segs


# ================================================================== extra segments (fill out a full 30-minute episode)
def training():
    return Scene("hq", ROW, [
        ("ollie", "Rescue training time! Stand up and train with us!", {"jump": True, "close": True}),
        ("fizz", "Run on the spot! Fast, fast, fast!", {"jump": True, "ask": 2.0}),
        ("juno", "Now fly like an owl! Arms out wide!", {"fx": "flap", "ask": 2.0}),
        ("bramble", "Now carry a big heavy box. Lift... and up!", {"fx": "stomp", "ask": 2.0}),
        ("ollie", "Balance on one foot. Wobble, wobble!", {"ask": 2.2}),
        ("fizz", "Whoa! Hee hee! I fell over!", {"laugh": True, "fx": "bonk"}),
        ("juno", "Climb the ladder! Hands up, step, step, step!", {"ask": 2.0}),
        ("ollie", "And the Rescue Crew pose! Hands on hips. Big smile!", {"jump": True, "ask": 1.6}),
        ("ollie", "You're ready, rescuer!", {"fx": "chime"}),
        ("_sfx", "cheer"),
    ], mood="happy")


def feed_animals():
    def item(seg, f, i, k, t):
        show.put_fit(f, R.emoji("1f955"), 470 + (i % 5) * 150, 700 + (i // 5) * 130 + 10 * math.sin(t * 4 + i), 100 * k, 20 * math.sin(t * 3 + i))
    return Count("farm", FARM, "daisy", 10, item,
                 intro=[("daisy", "The animals are hungry after all that running!"),
                        ("bramble", "Me too. I mean... let's feed them!", {"laugh": True}),
                        ("daisy", "Count the carrots with me!")],
                 outro=[("_sfx", "oink"), ("fizz", "Ten carrots! Crunch, crunch, yum!", {"jump": True, "fx": "crunch"}),
                        ("daisy", "Carrots help you grow big and strong!", {"close": True})],
                 fx="pop", mood="happy")


def egg_hunt():
    return Quiz("farm", FARM, ("daisy", "Which animal lays eggs? The cow, the chicken or the pig?"), ["1f42e", "1f414", "1f437"], 1,
                ("daisy", "The chicken! Cluck, cluck! Eggs for breakfast!"), mood="happy")


def hot_cold_quiz():
    return Quiz("snow", SNOW, ("fizz", "Which one is cold, like snow?"), ["1f525", "1f9ca", "2600"], 1,
                ("fizz", "The ice! Brrr! Ice is cold, cold, cold!"))


def snow_angels():
    return Scene("snow", SNOW, [
        ("juno", "Let's make snow angels! Lie down... arms up and down!", {"jump": True, "ask": 2.0}),
        ("_sfx", "crunch"), ("_wait", .3), ("_sfx", "crunch"),
        ("gigi", "Swish, swish! Look at mine!", {"jump": True, "laugh": True}),
        ("bramble", "Mine is a snow bear. A big one.", {"laugh": True}),
        ("ollie", "Now shake like a wet puppy! Shake, shake, shake!", {"ask": 1.8}),
        ("gigi", "Meh-eh! That was fun!", {"fx": "bleat", "jump": True}),
    ], mood="happy")


def i_spy_forest():
    return Scene("forest", FOREST, [
        ("juno", "I spy with my owl eye... something red and spotty!", {"close": True, "ask": 2.2}),
        ("juno", "A mushroom! Do you see them on the grass?", {"fx": "chime"}),
        ("fizz", "I spy something blue that goes splash!", {"ask": 2.2}),
        ("fizz", "The stream! Splish, splash!", {"fx": "splash"}),
        ("bramble", "I spy... a butterfly! Flutter, flutter!", {"jump": True, "ask": 1.6}),
        ("chirp", "I spy my mama! Hello, Mama!", {"jump": True, "laugh": True}),
    ], mood="happy", hook=nest_hook("home"))


def shell_count():
    sc = ["1f41a", "1f41a", "1f980", "1f41a", "2b50", "1f41a", "1f41a"]
    def item(seg, f, i, k, t):
        show.put_fit(f, R.emoji(["1f41a", "1f41a", "1f41a", "1f41a", "1f41a", "1f41a", "1f41a"][i]),
                     300 + i * 180, 960 + 8 * math.sin(t * 4 + i), 110 * k, 15 * math.sin(t * 2 + i))
    return Count("beach", BEACH, "fizz", 7, item,
                 intro=[("shelly", "Look at all the pretty shells! Let's count them!", {"jump": True})],
                 outro=[("fizz", "Seven shells! Fizz-tastic!", {"jump": True}),
                        ("ollie", "Can you snap like a crab? Snap, snap, snap!", {"ask": 1.8, "laugh": True})],
                 fx="pop", mood="happy", hook=beach_hook(True))


def raincoat_quiz():
    return Quiz("town", RAIN, ("granny", "What do we wear in the rain, dearies?"), ["1fa73", "1f9e5", "1f97d"], 1,
                ("granny", "A raincoat! Nice and dry!"), extra=[])


# ---- mission 6: Biscuit the lost puppy (town park)
TOWNP = {"ollie": (230, 1050, .84), "fizz": (520, 1050, .84), "bramble": (810, 1050, .88), "juno": (1060, 940, .76, "fly"), "lulu": (1280, 1060, .76)}
PAWS = ["1f7e1", "1f7e5", "1f535", "1f7e2", "2b50"]


def call6():
    return Call("lulu", [
        ("lulu", "Rescue Crew! It's Lulu!", {"jump": True}),
        ("lulu", "My puppy Biscuit ran away in the park! I can't find him!"),
        ("ollie", "Don't worry, Lulu. We'll find Biscuit!", {"jump": True}),
    ])


def paw_hook(n_show=0, found=False):
    def hook(seg, f, t, stage):
        if stage != "back":
            return
        n = n_show
        for i in range(5):
            mk = seg.mark.get(f"p{i}")
            if mk is not None and t >= mk:
                n = max(n, i + 1)
        for i in range(n):
            mk = seg.mark.get(f"p{i}", -9)
            k = R.pop(t, mk, .3) if mk > -9 else 1
            x, y = 520 + i * 230, 990 - (i % 2) * 40
            d = ImageDraw.Draw(f)
            r = 34 * k
            d.ellipse([x - r, y - r * .8, x + r, y + r * .8], fill=(150, 100, 60))
            for j in range(4):
                tx = x - 36 * k + j * 24 * k
                d.ellipse([tx - 10 * k, y - 50 * k - (8 if j in (1, 2) else 0) * k, tx + 10 * k, y - 30 * k - (8 if j in (1, 2) else 0) * k], fill=(150, 100, 60))
    return hook


def park_arrive():
    lines = [("lulu", "Biscuit loves to play. Where could he be?", {"close": True}),
             ("juno", "Look! Paw prints! Let's follow them!", {"jump": True})]
    words = ["One paw print!", "Two paw prints!", "Three paw prints!", "Four paw prints!", "Five! They go behind the big tree!"]
    for i, w in enumerate(words):
        lines += [("_mark", f"p{i}"), ("_sfx", "pop"), (["ollie", "fizz", "juno", "bramble", "ollie"][i], w, {"jump": True})]
    lines += [("_sfx", "arf"), ("fizz", "I hear barking! Woof woof!", {"jump": True})]
    return Scene("town", TOWNP, lines, mood="happy", hook=paw_hook())


def biscuit_found():
    place = dict(TOWNP)
    place["biscuit"] = (1560, 900, .45)
    return Scene("town", place, [
        ("_sfx", "arf"),
        ("biscuit", "Woof! Woof! Hello! I was chasing a butterfly!", {"jump": True}),
        ("lulu", "Biscuit! You found him!", {"jump": True}),
        ("_move", "biscuit", 1540, 1060, 1.0, 40),
        ("ollie", "Biscuit, always stay close to your grown-up, okay?", {"close": True}),
        ("biscuit", "Okay! Can we play fetch now?", {"jump": True}),
        ("bramble", "Fetch! Throw the ball... and go!", {"fx": "boing"}),
        ("_sfx", "boing"), ("_move", "biscuit", 1760, 1060, .8, 40), ("_wait", .5), ("_move", "biscuit", 1540, 1060, .8, 40),
        ("biscuit", "Got it! Again! Again!", {"jump": True, "laugh": True}),
        ("ollie", "Mission six complete!", {"jump": True, "fx": "chime"}),
    ], mood="happy", hook=paw_hook(5))


def shape_corner():
    return Quiz("hq", ROW, ("fizz", "Fizz's Fix-It Corner! My wheel is a shape. Which shape rolls?"), ["1f7e6", "1f53a", "1f534"], 2,
                ("fizz", "The circle! Circles roll round and round!"), mood="happy",
                extra=[("fizz", "Fix-it time, friends!", {"jump": True, "fx": "knock"})])


def snack():
    fr = ["1f34e", "1f34a", "1f34c", "1f347", "1f353"]
    def item(seg, f, i, k, t):
        show.put_fit(f, R.emoji(fr[i]), 560 + i * 190, 720 + 10 * math.sin(t * 3 + i), 130 * k)
    return Count("hq", ROW, "bramble", 5, item,
                 intro=[("bramble", "Snack time! My favourite time!", {"jump": True, "fx": "honey"}),
                        ("bramble", "A rainbow fruit snack. Count with me!")],
                 outro=[("fizz", "Five yummy fruits! Fruit gives us energy for rescues!", {"jump": True}),
                        ("bramble", "Crunch. Munch. Mmm.", {"laugh": True})],
                 fx="pop", mood="happy")


def more_recap():
    return [
        Quiz("party", PARTY, ("bramble", "What helped Gigi come down the mountain?"), ["2744", "1f697", "1f6a4"], 0,
             ("bramble", "Snow steps! Five snow steps!")),
        Quiz("party", PARTY, ("juno", "Who did we find in the park?"), ["1f436", "1f437", "1f411"], 0,
             ("biscuit", "Me! Biscuit! Woof woof!")),
    ]


def episode():
    segs = [
        Title(2, "The Great Animal Rescue"),
        theme(),
        morning(), gadget(), training(),
        MissionCard(1, "The Runaway Piglets", "1f437", "#ff5d8f"),
        call1(), Launch(), travel1(), farm_arrive(), piglet_count(), sound_quiz(), tractor(), feed_animals(), egg_hunt(), farm_bye(), farm_song(),
        MissionCard(2, "Gigi on the Snowy Ledge", "1f410", "#3aa7e8"),
        call2(), Launch(short=True), travel2(), snow_arrive(), step_count(), gigi_down(), big_small_quiz(), hot_cold_quiz(), snowman(), snow_angels(), snow_song(),
        shape_corner(),
        MissionCard(3, "The Fallen Nest", "1f426", "#d9622b"),
        call3(), Launch(short=True), travel3(), forest_arrive(), egg_count(), nest_lift(), i_spy_forest(), nest_song(),
        snack(),
        MissionCard(4, "Ten Little Turtles", "1f422", "#2fae7a"),
        call4(), Launch(short=True), travel4(), beach_arrive(), turtle_count(), shell_quiz(), shell_count(), turtle_song(),
        MissionCard(5, "The Big Storm", "2602", "#5b5bd6"),
        call5(), Launch(short=True), storm(), puddles(), rainbow_colours(), colour_quiz(), raincoat_quiz(), rainbow_song(),
        MissionCard(6, "Biscuit the Lost Puppy", "1f436", "#d99a3c"),
        call6(), Launch(short=True), park_arrive(), biscuit_found(),
        party(), *recap()[:3], *more_recap(), recap()[3], dance(), bye_song(), EndCard(),
    ]
    prev = None
    for s in segs:
        bgn = getattr(s, "bgname", None)
        if isinstance(s, Scene) and prev is not None and bgn == prev:
            s.no_iris = s.no_pop = True
        prev = bgn
    return segs


# ================================================================== more fun (round the episode out to ~30 minutes)
def weather():
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        cur = None
        for key, code in (("w1", "2600"), ("w2", "1f327"), ("w3", "2744"), ("w4", "1f32c")):
            if seg.mark.get(key, 1e9) <= t:
                cur = (key, code)
        if cur:
            k = R.pop(t, seg.mark[cur[0]], .35)
            R.put(f, show.card(300), 960, 440)
            show.put_fit(f, R.emoji(cur[1]), 960, 430 + 10 * math.sin(t * 3), 220 * k, 8 * math.sin(t * 2))
    return Scene("hq", ROW, [
        ("juno", "Juno's Weather Report! Do the moves with me!", {"jump": True, "close": True}),
        ("_mark", "w1"), ("_sfx", "chime"),
        ("juno", "Sunny! Make a big sunshine with your arms!", {"ask": 1.8}),
        ("_mark", "w2"), ("_sfx", "splash"),
        ("fizz", "Rainy! Wiggle your fingers like rain! Pitter patter!", {"ask": 1.8}),
        ("_mark", "w3"), ("_sfx", "crunch"),
        ("bramble", "Snowy! Shiver, shiver! Brrr!", {"ask": 1.8, "laugh": True}),
        ("_mark", "w4"), ("_sfx", "wind"),
        ("ollie", "Windy! Sway like a tree! Whoosh!", {"ask": 1.8}),
        ("juno", "Great weather moves, friends!", {"fx": "chime"}),
    ], mood="happy", hook=hook)


def safety_quiz():
    return [
        Quiz("hq", ROW, ("ollie", "Ollie's Safety Quiz! What do you wear on your head when you ride a bike?"), ["1f9e2", "26d1", "1f451"], 1,
             ("ollie", "A helmet! It keeps your head safe!"), extra=[("ollie", "Safety time, rescuers!", {"jump": True, "fx": "chime"})]),
        Quiz("hq", ROW, ("juno", "When we cross the road, what do we do?"), ["1f91d", "1f3c3", "1f6b2"], 0,
             ("juno", "Hold a grown-up's hand! Stop, look and listen!")),
        Quiz("hq", ROW, ("bramble", "Is the stove hot or cold? Can we touch it?"), ["1f525", "1f9ca", "2744"], 0,
             ("bramble", "Hot! Never touch the stove. Ouch!", {"close": True})),
    ]


def freeze_dance():
    lines = [("fizz", "Freeze dance! When the music stops... freeze like a statue!", {"jump": True})]
    for i, (move, freeze) in enumerate([("Dance, dance, dance!", "Freeze!"), ("Wiggle your tail!", "Freeze!"), ("Flap your wings!", "Freeze!"), ("Stomp your feet!", "Freeze!")]):
        who = ["fizz", "juno", "bramble", "ollie"][i]
        lines += [(who, move, {"jump": True, "laugh": True}), ("_sfx", "boing"), ("_wait", 1.6), ("_sfx", "pop"),
                  (who, freeze, {"close": True}), ("_wait", 1.4)]
    lines += [("fizz", "Ha ha! Bramble moved! Bramble, you wiggled!", {"laugh": True}),
              ("bramble", "My tummy wiggled. Not me.", {"laugh": True, "fx": "honey"})]
    return Scene("party", PARTY, lines, mood="party", hook=party_hook)


def jokes():
    return Scene("hq", ROW, [
        ("bramble", "Bramble's joke time! What do you call a sleeping bear?", {"close": True, "ask": 1.6}),
        ("bramble", "A bear-y tired bear! Ha ha!", {"laugh": True}),
        ("fizz", "My turn! Why did the cow cross the road?", {"jump": True, "ask": 1.6}),
        ("fizz", "To go to the moo-vies!", {"laugh": True}),
        ("juno", "What do owls say when it's funny? Hoo-hoo-hoo!", {"laugh": True}),
        ("ollie", "Ha ha! You're all so silly!", {"laugh": True, "jump": True}),
    ], mood="happy")


def sound_game():
    return [
        Quiz("farm", FARM, ("daisy", "Listen! Who says oink, oink?"), ["1f437", "1f411", "1f414"], 0, ("daisy", "The pig! Oink, oink!"),
             extra=[("daisy", "Animal sound game! Listen carefully!", {"jump": True}), ("_sfx", "oink")]),
        Quiz("farm", FARM, ("daisy", "Who says baa, baa?"), ["1f42e", "1f411", "1f437"], 1, ("daisy", "The sheep! Baa, baa!"), extra=[("_sfx", "baa")]),
        Quiz("farm", FARM, ("daisy", "Who says cluck, cluck?"), ["1f414", "1f42e", "1f986"], 0, ("daisy", "The chicken! Cluck, cluck!")),
    ]


# ---- mission 7: the stuck balloon (valley)
VALLEY = {"ollie": (200, 1050, .82), "fizz": (440, 1050, .82), "bramble": (1450, 1050, .86), "juno": (1330, 640, .66, "fly"), "mama": (1720, 1050, .8)}


@functools.lru_cache(None)
def balloon_spr():
    im = Image.new("RGBA", (420, 560), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cols = ["#ff4d6d", "#ffd23f", "#3fa7ff", "#4cd964", "#a66cff"]
    for i, c in enumerate(cols):
        d.pieslice([20, 10, 400, 400], 180 + i * 36, 216 + i * 36, fill=R.rgb(c))
    d.ellipse([20, 10, 400, 400], outline=(120, 60, 90), width=6)
    d.polygon([(70, 300), (350, 300), (260, 420), (160, 420)], fill=R.rgb("#ff4d6d"))
    for x in (170, 250):
        d.line([(x, 420), (x - 10 + (x - 210) * .4, 470)], fill=(110, 80, 60), width=5)
    d.rounded_rectangle([140, 460, 280, 550], 14, fill=(170, 110, 60), outline=(110, 70, 40), width=6)
    return R.Spr(im)


def balloon_hook(state):
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        T = seg.t0 + t
        if state == "stuck":
            R.put(f, balloon_spr(), 960 + 6 * math.sin(T * 9), 470, 360, 4 * math.sin(T * 7))
        else:
            up = seg.mark.get("lift", 1e9)
            k = min(1, max(0, (t - up) / 4.0))
            R.put(f, balloon_spr(), 960 + 200 * k, 470 - 300 * RC.ease(k), 360, 4 * math.sin(T * 1.5))
            if k > 0 and k < 1:
                for i in range(5):
                    R.put(f, R.emoji("1f4a8"), 900 + i * 30 + 200 * k, 690 - 300 * RC.ease(k) + i * 12, 40)
    return hook


def call7():
    return Call("mama", [
        ("mama", "Quack! Rescue Crew! It's Mama Duck!", {"jump": True}),
        ("mama", "Our hot air balloon is stuck on the broken bridge in the valley!"),
        ("ollie", "Hold on, Mama Duck! We're coming!", {"jump": True}),
    ])


def valley_arrive():
    return Scene("valley", VALLEY, [
        ("mama", "There it is! It's caught on the bridge post!", {"close": True}),
        ("juno", "The balloon is up high. We need to get it free.", {"fx": "flap"}),
        ("fizz", "The burner is broken. I can fix it! Tick, tock, twist!", {"jump": True, "fx": "knock"}),
        ("_sfx", "knock"), ("_wait", .3), ("_sfx", "knock"),
        ("fizz", "Fixed! Now it needs to be lighter to go up.", {"close": True}),
    ], mood="worry", hook=balloon_hook("stuck"))


def sandbag_count():
    def item(seg, f, i, k, t):
        tc = seg.mark[f"c{i}"]
        m = min(1, max(0, (t - tc) / .6))
        x, y = 900 + (i % 4) * 40 + 600 * m * 0 + (i % 4) * 0, 700 + 360 * RC.ease(m)
        d = ImageDraw.Draw(f)
        xx = 590 + (i % 4) * 62
        yy = 1030 - (i // 4) * 46 if m >= 1 else 700 + 330 * RC.ease(m)
        d.rounded_rectangle([xx - 30 * k, yy - 24 * k, xx + 30 * k, yy + 24 * k], 10, fill=(200, 160, 100), outline=(140, 100, 60), width=4)
    return Count("valley", VALLEY, "bramble", 8, item,
                 intro=[("bramble", "Let's take out the heavy sandbags. Count them with me!")],
                 outro=[("bramble", "Eight sandbags! Now it's light as a feather!", {"jump": True})],
                 fx="stomp", mood="happy", hook=balloon_hook("stuck"))


def balloon_up():
    return Scene("valley", VALLEY, [
        ("ollie", "Ready? Let's count down! Three... two... one!", {"close": True, "ask": 1.0}),
        ("_mark", "lift"), ("_sfx", "zoom"), ("_sfx", "cheer"),
        ("juno", "It's going up, up, up! Wave to the balloon!", {"jump": True, "ask": 1.4}),
        ("mama", "Thank you, Rescue Crew! Quack, quack!", {"jump": True, "fx": "quack"}),
        ("ollie", "Mission seven complete!", {"jump": True, "fx": "chime"}),
    ], mood="happy", hook=balloon_hook("up"))


def cloud_quiz():
    return Quiz("valley", VALLEY, ("juno", "Look at the clouds! Which one is shaped like a heart?"), ["2b50", "2764", "1f319"], 1,
                ("juno", "The heart! A big fluffy heart in the sky!"))


def theme_reprise():
    return RSong("Sunny Bay Rescue Crew!", "party", 124, THEME, ["C", "C", "F", "G", "C", "Am", "F/G", "C"], [
        dict(lines=CHORUS, move="jump"),
    ], groove=True, lead_col="#e84a5f", bg="party", gap=2)


def animal_yoga():
    return Scene("hq", ROW, [
        ("juno", "Animal yoga! Copy the animals with me.", {"close": True}),
        ("juno", "Be a tall giraffe! Stretch your neck up high!", {"ask": 2.0}),
        ("fizz", "Be a frog! Squat down low... and hop!", {"jump": True, "fx": "boing", "ask": 2.0}),
        ("bramble", "Be a cat. Arch your back. Meow.", {"ask": 2.0, "laugh": True}),
        ("ollie", "Be a starfish! Arms and legs out wide!", {"jump": True, "ask": 2.0}),
        ("juno", "Lovely! Animal yoga makes us strong and calm.", {"fx": "chime"}),
    ], mood="calm")


def i_spy_beach():
    return Scene("beach", BEACH, [
        ("juno", "I spy something yellow and hot in the sky!", {"close": True, "ask": 2.0}),
        ("juno", "The sun! Remember your sun cream!", {"fx": "chime"}),
        ("fizz", "I spy a sandcastle with a red flag!", {"jump": True, "ask": 1.8}),
        ("bramble", "I spy a coconut. Can bears eat coconuts?", {"laugh": True}),
        ("shelly", "I spy my new friends! The Rescue Crew!", {"jump": True}),
    ], mood="happy", hook=beach_hook(True))


def episode():
    import resc1 as E1
    segs = [
        Title(2, "The Great Animal Rescue"),
        theme(),
        morning(), gadget(), training(),
        MissionCard(1, "The Runaway Piglets", "1f437", "#ff5d8f"),
        call1(), Launch(), travel1(), farm_arrive(), piglet_count(), sound_quiz(), tractor(), feed_animals(), *sound_game(), egg_hunt(), farm_bye(), farm_song(),
        weather(),
        MissionCard(2, "Gigi on the Snowy Ledge", "1f410", "#3aa7e8"),
        call2(), Launch(short=True), travel2(), snow_arrive(), step_count(), gigi_down(), big_small_quiz(), hot_cold_quiz(), snowman(), snow_angels(), snow_song(),
        shape_corner(), jokes(),
        MissionCard(3, "The Fallen Nest", "1f426", "#d9622b"),
        call3(), Launch(short=True), travel3(), forest_arrive(), egg_count(), nest_lift(), i_spy_forest(), nest_song(),
        E1.helping_song(),
        snack(),
        MissionCard(4, "Ten Little Turtles", "1f422", "#2fae7a"),
        call4(), Launch(short=True), travel4(), beach_arrive(), turtle_count(), shell_quiz(), shell_count(), turtle_song(),
        *safety_quiz(),
        MissionCard(5, "The Big Storm", "2602", "#5b5bd6"),
        call5(), Launch(short=True), storm(), puddles(), rainbow_colours(), colour_quiz(), raincoat_quiz(), rainbow_song(),
        MissionCard(6, "Biscuit the Lost Puppy", "1f436", "#d99a3c"),
        call6(), Launch(short=True), park_arrive(), biscuit_found(),
        MissionCard(7, "The Stuck Balloon", "1f388", "#ff9f1c"),
        call7(), Launch(short=True), valley_arrive(), sandbag_count(), balloon_up(), cloud_quiz(),
        party(), *recap()[:3], *more_recap(), recap()[3], freeze_dance(), dance(), theme_reprise(), bye_song(), EndCard(),
    ]
    prev = None
    for s in segs:
        bgn = getattr(s, "bgname", None)
        if isinstance(s, Scene) and prev is not None and bgn == prev:
            s.no_iris = s.no_pop = True
        prev = bgn
    return segs


# ================================================================== final layer: mission 8, the thank-you parade, cool-down, longer songs
_farm_song0, _turtle_song0, _rainbow_song0, _snow_song0 = farm_song, turtle_song, rainbow_song, snow_song


def farm_song():
    s = _farm_song0
    return RSong("Animal Sounds on the Farm", "farm", 112, HELP, ["C", "C", "F", "C", "C", "F", "G", "C"], [
        dict(lines=[("all", "On the farm the cow says *moo"), ("daisy", "Moo, moo, moo, and how are you?"),
                    ("all", "On the farm the pig says *oink"), ("all", "Oink, oink, oink, a mud-dy pink!")], move="jump", feat="1f42e"),
        dict(lines=[("all", "On the farm the sheep says *baa"), ("juno", "Baa, baa, baa, a fluf-fy star!"),
                    ("all", "On the farm the duck says *quack"), ("all", "Quack, quack, quack, and wad-dle back!")], move="clap", feat="1f411"),
        dict(lines=[("all", "All the an-i-mals sing now,"), ("all", "*moo *oink *baa and *quack *quack *quack"),
                    ("all", "On the farm we sing all day,"), ("all", "Thank you, farm, hip hip hoo-ray!")], move="wiggle", feat="1f437"),
    ], groove=True, lead_col="#e0457b", bg="farm", gap=2)


def turtle_song():
    return RSong("Ten Little Turtles", "beach", 112, HELP, ["C", "C", "F", "C", "C", "F", "G", "C"], [
        dict(lines=[("all", "One, two, three lit-tle tur-tles,"), ("all", "Four, five, six, they wig-gle *pop"),
                    ("all", "Sev-en, eight, nine, tap, tap, tap,"), ("all", "Ten lit-tle tur-tles, splash! *clap")], mode="count", feat="1f422"),
        dict(lines=[("shelly", "Swim-ming in the big blue sea,"), ("all", "Wave good-bye from you and me,"),
                    ("all", "Tur-tles, tur-tles, swim a-way,"), ("all", "See you on an-oth-er day!")], move="sway", feat="1f30a"),
        dict(lines=[("all", "One, two, three lit-tle tur-tles,"), ("all", "Four, five, six, they wig-gle *pop"),
                    ("all", "Sev-en, eight, nine, tap, tap, tap,"), ("all", "Ten lit-tle tur-tles, splash! *clap")], mode="count", feat="1f422"),
    ], groove=True, lead_col="#2fae7a", bg="beach", gap=2)


def rainbow_song():
    return RSong("The Rainbow Song", "town", 116, DANCE, ["C", "F", "C", "G", "C", "F", "G", "C"], [
        dict(lines=[("all", "Red and or-ange, yel-low too,"), ("all", "Green and blue and pur-ple, oo!"),
                    ("all", "Af-ter rain the sun comes out,"), ("all", "Rain-bow col-ours, sing and shout!")], move="reach", feat="1f308"),
        dict(lines=[("ollie", "Red like ap-ples, crunch-y, sweet,"), ("fizz", "Or-ange car-rots, yum to eat,"),
                    ("juno", "Yel-low sun-flow-ers so tall,"), ("all", "Rain-bow col-ours, love them all!")], move="jump", feat=["1f34e", "1f955", "1f33b"]),
        dict(lines=[("all", "Red and or-ange, yel-low too,"), ("all", "Green and blue and pur-ple, oo!"),
                    ("all", "Af-ter rain the sun comes out,"), ("all", "Rain-bow col-ours, sing and shout!")], move="wiggle", feat="1f308"),
    ], groove=True, lead_col="#ff5d8f", bg="town", gap=2)


# ---- mission 8: the swimming lesson (bay at sunset)
BAYP = {"ollie": (260, 1040, .86), "fizz": (560, 1040, .86), "bramble": (860, 1040, .9), "juno": (1110, 930, .78, "fly"), "mama": (1450, 1050, .8)}


def call8():
    return Call("mama", [
        ("mama", "Quack! It's Mama Duck again!", {"jump": True}),
        ("mama", "My ducklings want to learn to swim, but they're scared of the water."),
        ("ollie", "Captain Ollie loves swimming! We're on our way!", {"jump": True}),
    ])


def swim_lesson():
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        sw = seg.mark.get("swim", 1e9)
        for i in range(5):
            k = min(1, max(0, (t - sw - i * .5) / 2.5))
            x = 1400 + i * 90 - 500 * RC.ease(k)
            y = 1060 - 330 * RC.ease(k)
            act(seg, f, "duckling", t, x, y + (6 * math.sin(t * 4 + i) if k >= 1 else -abs(math.sin(t * 7 + i)) * 10), .26, 0,
                6 * math.sin(t * 3 + i), 0, None, 0)
            if k >= 1 and int(t * 2 + i) % 3 == 0:
                d = ImageDraw.Draw(f)
                d.arc([x - 50, y - 20, x + 50, y + 10], 0, 180, fill=(255, 255, 255), width=4)
    return Scene("bay", BAYP, [
        ("ollie", "Little ducklings, swimming is fun! Let me show you.", {"close": True}),
        ("ollie", "Paddle your feet! Paddle, paddle, paddle!", {"jump": True, "fx": "splash", "ask": 1.8}),
        ("fizz", "Friends, paddle your hands with them!", {"jump": True}),
        ("mama", "Ready, little ones? One... two... three... swim!", {"jump": True, "fx": "quack"}),
        ("_mark", "swim"), ("_sfx", "splash"), ("_wait", .6), ("_sfx", "quack"), ("_wait", 1.6), ("_sfx", "cheer"),
        ("juno", "They're swimming! All five ducklings!", {"jump": True}),
        ("bramble", "And nobody is scared anymore.", {"close": True}),
        ("ollie", "Remember, friends: only swim with a grown-up watching!", {"close": True}),
        ("mama", "Thank you, Rescue Crew! Quack, quack!", {"jump": True, "fx": "quack"}),
        ("ollie", "Mission eight complete!", {"jump": True, "fx": "chime"}),
    ], mood="calm", hook=hook)


def ring_count():
    cols = ["#ff4d6d", "#ff9a2e", "#ffd23f", "#4cd964", "#3fa7ff", "#a66cff"]
    names = ["red", "orange", "yellow", "green", "blue", "purple"]
    def item(seg, f, i, k, t):
        d = ImageDraw.Draw(f)
        x, y = 420 + i * 200, 660 + 8 * math.sin(t * 2 + i)
        r = 60 * k
        d.ellipse([x - r, y - r * .5, x + r, y + r * .5], outline=R.rgb(cols[i]), width=int(22 * k) + 1)
    between = {i: [("fizz", f"A {names[i]} swim ring!", {"jump": True})] for i in range(6)}
    return Count("bay", BAYP, "ollie", 6, item,
                 intro=[("fizz", "Swim rings keep you floating! Let's count them!", {"jump": True})],
                 outro=[("ollie", "Six swim rings! One for every duckling, and one for Mama!", {"jump": True})],
                 fx="splash", mood="calm", between=between)


def parade():
    place = {"ollie": (200, 1040, .78), "fizz": (430, 1040, .78), "juno": (660, 1040, .78), "bramble": (890, 1040, .82)}
    guests = [("daisy", "Thank you for finding my piglets!"), ("gigi", "Thank you for the snow steps!"),
              ("robin", "Thank you for our nest!"), ("shelly", "Thank you for the clear path!"),
              ("granny", "Thank you for my umbrella, dearies!"), ("biscuit", "Woof! Thank you for finding me!"),
              ("mama", "Quack! Thank you for everything!")]
    for i, (g, _) in enumerate(guests):
        place[g] = (2300, 1050, .62)
    lines = [("ollie", "Look! Our animal friends came to the party!", {"jump": True})]
    for i, (g, txt) in enumerate(guests):
        x = 1120 + (i % 4) * 210
        feet = 1060 if i < 4 else 900
        lines += [("_sfx", "pop"), ("_movew", g, x, feet, .7, 40), (g, txt, {"jump": True})]
    lines += [("_sfx", "cheer"), ("ollie", "You're welcome, everyone! That's what friends are for!", {"jump": True, "close": True})]
    return Scene("party", place, lines, mood="party", hook=party_hook)


def cool_down():
    return Scene("party", PARTY, [
        ("juno", "Time to cool down. Big breath in... and out.", {"close": True, "ask": 2.2}),
        ("bramble", "Stretch up tall like a tree... and relax.", {"ask": 2.2}),
        ("ollie", "Give yourself a big hug. You helped so many friends today!", {"close": True, "ask": 1.8}),
    ], mood="calm", hook=party_hook)


def fizz_oops():
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        tb = seg.mark.get("boom", 1e9)
        if t >= tb:
            for i in range(14):
                a = i * .45 + (t - tb) * 1.5
                rr = 60 + 300 * min(1, (t - tb) / 1.0)
                show.put_fit(f, R.emoji("1fae7"), 1350 + rr * math.cos(a), 560 + rr * math.sin(a) * .6, 70)
    place = {"ollie": (300, 1040, 1.0), "juno": (620, 1040, .95), "fizz": (1350, 1040, 1.0), "bramble": (1680, 1040, 1.0)}
    return Scene("hq", place, [
        ("fizz", "New invention! The Bubble Blaster 3000!", {"jump": True, "fx": "pop"}),
        ("juno", "Is it safe?"),
        ("fizz", "Totally! Three, two, one... blast!", {"close": True}),
        ("_mark", "boom"), ("_sfx", "pop"), ("_sfx", "boing"), ("_wait", .8),
        ("bramble", "Bubbles! So many bubbles! Pop them, friends! Pop, pop, pop!", {"laugh": True, "ask": 1.8}),
        ("fizz", "Hee hee! It's a bubble party!", {"laugh": True}),
    ], mood="happy", hook=hook)


def animal_yoga():
    return Scene("hq", ROW, [
        ("juno", "Animal yoga! Copy the animals with me.", {"close": True}),
        ("juno", "Be a tall giraffe! Stretch your neck up high!", {"ask": 2.0}),
        ("fizz", "Be a frog! Squat down low... and hop!", {"jump": True, "fx": "boing", "ask": 2.0}),
        ("bramble", "Be a cat. Arch your back. Meow.", {"ask": 2.0, "laugh": True}),
        ("ollie", "Be a starfish! Arms and legs out wide!", {"jump": True, "ask": 2.0}),
        ("juno", "Lovely! Animal yoga makes us strong and calm.", {"fx": "chime"}),
    ], mood="calm")


def i_spy_beach():
    return Scene("beach", BEACH, [
        ("juno", "I spy something yellow and hot in the sky!", {"close": True, "ask": 2.0}),
        ("juno", "The sun! Remember your sun cream!", {"fx": "chime"}),
        ("fizz", "I spy a sandcastle with a red flag!", {"jump": True, "ask": 1.8}),
        ("bramble", "I spy a coconut. Can bears eat coconuts?", {"laugh": True}),
        ("shelly", "I spy my new friends! The Rescue Crew!", {"jump": True}),
    ], mood="happy", hook=beach_hook(True))


def episode():
    import resc1 as E1
    segs = [
        Title(2, "The Great Animal Rescue"),
        theme(),
        morning(), gadget(), training(),
        MissionCard(1, "The Runaway Piglets", "1f437", "#ff5d8f"),
        call1(), Launch(), travel1(), farm_arrive(), piglet_count(), sound_quiz(), tractor(), feed_animals(), *sound_game(), egg_hunt(), farm_bye(), farm_song(),
        weather(), animal_yoga(),
        MissionCard(2, "Gigi on the Snowy Ledge", "1f410", "#3aa7e8"),
        call2(), Launch(short=True), travel2(), snow_arrive(), step_count(), gigi_down(), big_small_quiz(), hot_cold_quiz(), snowman(), snow_angels(), snow_song(),
        shape_corner(), jokes(),
        MissionCard(3, "The Fallen Nest", "1f426", "#d9622b"),
        call3(), Launch(short=True), travel3(), forest_arrive(), egg_count(), nest_lift(), i_spy_forest(), nest_song(),
        E1.helping_song(),
        snack(), fizz_oops(),
        MissionCard(4, "Ten Little Turtles", "1f422", "#2fae7a"),
        call4(), Launch(short=True), travel4(), beach_arrive(), turtle_count(), shell_quiz(), shell_count(), i_spy_beach(), turtle_song(),
        *safety_quiz(),
        MissionCard(5, "The Big Storm", "2602", "#5b5bd6"),
        call5(), Launch(short=True), storm(), puddles(), rainbow_colours(), colour_quiz(), raincoat_quiz(), rainbow_song(),
        MissionCard(6, "Biscuit the Lost Puppy", "1f436", "#d99a3c"),
        call6(), Launch(short=True), park_arrive(), biscuit_found(),
        MissionCard(7, "The Stuck Balloon", "1f388", "#ff9f1c"),
        call7(), Launch(short=True), valley_arrive(), sandbag_count(), balloon_up(), cloud_quiz(), E1.build_song(),
        MissionCard(8, "The Swimming Lesson", "1f986", "#1ea7fd"),
        call8(), Launch(short=True), ring_count(), swim_lesson(), E1.duck_song(),
        party(), parade(), *recap()[:3], *more_recap(), recap()[3], freeze_dance(), dance(), cool_down(), theme_reprise(), bye_song(), EndCard(),
    ]
    prev = None
    for s in segs:
        bgn = getattr(s, "bgname", None)
        if isinstance(s, Scene) and prev is not None and bgn == prev:
            s.no_iris = s.no_pop = True
        prev = bgn
    return segs
