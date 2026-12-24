"""Sunny Bay Rescue Crew, Episode 1: The Big Rescue Day.
Three missions (kite in the giant oak, the broken bridge, five ducklings lost in the fog),
counting 1-10, colours, shapes, up/down, animal sounds, kindness and safety."""
import math, functools
from PIL import Image
import show, render as R, rscene as SC, rchars
import rescue as RC
from rescue import Scene, Call, Launch, Travel, Quiz, Count, MissionCard, Title, RSong, act

SLUG = "sunny-bay-rescue-crew-ep1-the-big-rescue-day"
EMOJI = ["1f534", "1f535", "1f7e2", "1f53a", "1f7e6", "1f7e0", "1f424", "1f42e", "1f436", "1f989", "1f43b", "1f98a",
         "1fa81", "1f309", "1f986", "1f425", "1f9fa", "1f36f", "1f96a", "2764", "1f44b", "1f31f",
         "1f697", "1f6a4", "1f6b2", "1f34e", "1f528", "1f58c", "1f944", "1f353", "1f34a", "1f34c", "1f34f", "1fad0", "1f9ad", "1f30a"]

W, H = RC.W, RC.H
ROW = {"ollie": (330, 1040, 1.0), "fizz": (750, 1040, 1.0), "juno": (1170, 1040, 1.0), "bramble": (1590, 1040, 1.0)}


# ------------------------------------------------------------------ props
@functools.lru_cache(None)
def kite():
    p = SC.Pen(300, 520)
    p.L([(150, 300), (130, 360), (170, 420), (140, 480), (160, 515)], (90, 80, 120, 255), 4)
    for i, y in enumerate((370, 430, 490)):
        p.P([(150, y), (122, y - 16), (122, y + 16)], SC.C(["#ffd23f", "#1ea7fd", "#2fbf71"][i]))
        p.P([(150, y), (178, y - 16), (178, y + 16)], SC.C(["#ffd23f", "#1ea7fd", "#2fbf71"][i]))
    p.P([(150, 10), (270, 140), (150, 310), (30, 140)], SC.C("#ff3b5c"), SC.C("#b0203a"), 6)
    p.L([(150, 10), (150, 310)], SC.C("#ffd23f"), 6)
    p.L([(30, 140), (270, 140)], SC.C("#ffd23f"), 6)
    return R.Spr(p.out())


@functools.lru_cache(None)
def plank(broken=False):
    p = SC.Pen(60, 70)
    p.RR(4, 6, 56, 64, 6, SC.C("#c99a62"), SC.C("#8a5a34"), 3)
    p.L([(10, 26), (50, 24)], SC.C("#a8784a"), 3)
    p.L([(12, 46), (48, 46)], SC.C("#a8784a"), 3)
    return R.Spr(p.out())


@functools.lru_cache(None)
def triangle_brace():
    p = SC.Pen(520, 200)
    for i in range(3):
        x0 = 10 + i * 168
        p.P([(x0, 10), (x0 + 168, 10), (x0 + 84, 190)], None, SC.C("#8a5a34"), 12)
    return R.Spr(p.out())


@functools.lru_cache(None)
def lily():
    p = SC.Pen(200, 80)
    p.E(10, 10, 190, 70, SC.C("#4caf50"))
    p.P([(100, 40), (190, 30), (190, 50)], SC.C("#e3809c"))
    p.E(80, 18, 120, 42, SC.C("#ff9ecb"))
    return R.Spr(p.out())


def kite_at(f, x, y, ang=0, w=150):
    R.put(f, kite(), x, y, w, ang)


# ------------------------------------------------------------------ cold open at HQ
def morning():
    return Scene("hq", ROW, [
        ("teller", "Good morning, Sunny Bay! The sun is up, the sea is sparkly, and at the lighthouse... the Rescue Crew are waking up!"),
        ("ollie", "Good morning, Rescue Crew! Good morning, friends at home!", {"close": True}),
        ("fizz", "Morning, morning, MORNING! I've been up for hours. Well... minutes. Lots of minutes!", {"jump": True}),
        ("juno", "Hoo-hoo! Good morning. I already checked the weather. Sunny, with a little bit of wind."),
        ("bramble", "Mmm... good morning. Is it breakfast time yet?", {"fx": "honey", "close": True}),
        ("fizz", "Bramble, you just had breakfast!", {"laugh": True}),
        ("bramble", "That was first breakfast. This is... second breakfast.", {"laugh": True}),
        ("ollie", "Ha ha! Before any breakfast, a Rescue Crew warm-up! Will you do it with us? Stand up nice and tall!", {"ask": 2.0}),
        ("ollie", "Reach up high, high, high... like you're touching the clouds!", {"arms": True}),
        ("_wait", 1.2),
        ("juno", "And now touch your toes. Down, down, down!"),
        ("_wait", 1.2),
        ("fizz", "Now jump! One, two, three! Boing, boing, boing!", {"jump": True, "fx": "boing"}),
        ("_sfx", "boing"), ("_wait", .5), ("_sfx", "boing"), ("_wait", .6),
        ("bramble", "And now... the big bear stretch. Mmm-aaah. That's the best part.", {"close": True}),
        ("ollie", "Great job, everyone! Now we're ready for anything.", {"fx": "chime"}),
    ], mood="happy", tail=.6)


def fizz_invention():
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        tb = seg.mark.get("boing", 1e9)
        x, y = 960, 760
        if t < tb:
            R.put(f, SC.vehicle("buggy"), x, y, 460, 3 * math.sin(t * 9) if t > tb - 2 else 0)
        else:
            k = min(1, (t - tb) / .9)
            R.put(f, SC.vehicle("buggy"), x, y - 380 * math.sin(k * math.pi), 460, 360 * k)
            for i in range(10):
                a = i * .63 + (t - tb)
                r = 60 + 260 * min(1, (t - tb) / 1.2)
                R.put(f, R.emoji("1f31f"), x + r * math.cos(a), y - 120 + r * math.sin(a) * .6, 50)
    place = {"ollie": (300, 1040, 1.0), "juno": (560, 1040, .95), "fizz": (1350, 1040, 1.0), "bramble": (1680, 1040, 1.0)}
    return Scene("hq", place, [
        ("fizz", "Ooh! Ooh! Everybody, come look! I made a brand-new invention!", {"jump": True}),
        ("juno", "Another one? What does it do this time?"),
        ("fizz", "It's the Fizz-o-Matic Super Zoomer! It makes my buggy go extra, super, mega fast!", {"close": True}),
        ("bramble", "Does it make sandwiches?"),
        ("fizz", "No, Bramble. It makes things go ZOOM. Ready? Three... two... one... press the button!", {"fx": "pop"}),
        ("_mark", "boing"), ("_sfx", "boing"), ("_sfx", "zoom"), ("_wait", 1.4), ("_sfx", "bonk"),
        ("juno", "Oh dear. I think it went boing instead of zoom.", {"laugh": True}),
        ("fizz", "Hee hee! That's okay. When something doesn't work, you just try again! That's how fixers learn.", {"close": True}),
        ("ollie", "That's right, Fizz. Mistakes help us learn. Steady as the sea!"),
    ], mood="happy", hook=hook)


# ------------------------------------------------------------------ mission 1: the kite in the giant oak
TOWN = {"ollie": (260, 1040, .9), "fizz": (560, 1040, .9), "bramble": (860, 1040, .95), "juno": (1110, 980, .82, "fly"), "lulu": (1300, 1050, .78)}


def call1():
    return Call("lulu", [
        ("ollie", "The rescue alarm! Someone needs our help. Juno, who's calling?"),
        ("juno", "It's Lulu the lamb, from Sunny Bay town!"),
        ("lulu", "Hello, Rescue Crew! My new kite flew away in the wind, and now it's stuck way up in the giant oak tree!", {"close": False}),
        ("lulu", "I can't reach it. Can you help me, please?"),
        ("ollie", "Don't worry, Lulu. No problem is too tricky when friends work together. We're on our way!", {"jump": True}),
    ], crew_lines_first=[("fizz", "Whoa! The lights are flashing!", {"jump": True})])


def travel1():
    return Travel([
        ("fizz", "Vroom vroom! Here we go!", {"fx": "honk"}),
        ("juno", "I'll fly ahead and look out for the giant oak tree."),
        ("bramble", "Ollie... are we nearly there?"),
        ("ollie", "Almost, Bramble! Hey friends, let's spot colours on the way. Look at the houses! I can see a pink house. Can you?", {"ask": 2.0}),
        ("fizz", "I see a yellow house! And a blue roof!"),
        ("juno", "And the trees are green. Lots and lots of green!"),
        ("bramble", "I see... a honey-coloured bear. Oh wait. That's me in the mirror.", {"laugh": True}),
        ("ollie", "Ha ha! Here we are. Sunny Bay town!", {"fx": "chime"}),
    ])


def kite_hook(state):
    def hook(seg, f, t, stage):
        if stage != "back" and state != "fly":
            pass
        if stage != "front":
            return
        stuck = (1440, 300)
        if state == "stuck":
            kite_at(f, stuck[0], stuck[1], 12 * math.sin((seg.t0 + t) * 3), 170)
            return
        if state == "rescue":
            g = seg.mark.get("grab", 1e9)
            gv = seg.mark.get("give", 1e9)
            if t < g:
                kite_at(f, stuck[0], stuck[1], 12 * math.sin((seg.t0 + t) * 3), 170)
            elif t < gv:
                x, feet, sc = seg.pos("juno", t)
                kite_at(f, x + 70, feet - 330 * sc, 8 * math.sin(t * 4), 150)
            else:
                x, feet, sc = seg.pos("lulu", t)
                kite_at(f, x + 80, feet - 300 * sc, -10, 140)
            return
        if state == "fly":
            x, feet, sc = seg.pos("lulu", t)
            T = seg.t0 + t
            kx, ky = 900 + 260 * math.sin(T * .5), 230 + 60 * math.sin(T * .9)
            from PIL import ImageDraw
            d = ImageDraw.Draw(f)
            hx, hy = x + 60, feet - 230 * sc
            d.line([(hx, hy), ((hx + kx) / 2, (hy + ky) / 2 + 60), (kx, ky + 60)], fill=(90, 80, 120), width=3, joint="curve")
            kite_at(f, kx, ky, 15 * math.sin(T * 1.3), 160)
    return hook


def town_arrive():
    return Scene("town", TOWN, [
        ("_sfx", "wind"),
        ("lulu", "Rescue Crew! You came! Look, my kite is up there!", {"jump": True}),
        ("juno", "Hoo-ray, I spy it! It's way up high in the giant oak tree.", {"close": True}),
        ("ollie", "Friends, can you see the kite? Is it up high... or down low?", {"ask": 2.6}),
        ("ollie", "Up high! You're right. It's very, very high.", {"fx": "chime"}),
        ("bramble", "Mmm. Too high for me. Bears are strong, but we're not very good at climbing tall, tall trees."),
        ("fizz", "I know! I'll get my ladder! Ladders go up, up, up!", {"jump": True, "fx": "knock"}),
        ("_sfx", "knock"), ("_wait", .4), ("_sfx", "knock"),
        ("fizz", "Hmm. Oh no. My ladder is too short. It only goes halfway!", {"close": True}),
        ("lulu", "Oh no... my poor kite.", {"close": True}),
    ], mood="worry", hook=kite_hook("stuck"))


def kite_quiz():
    return Quiz("town", TOWN, ("ollie", "Before we rescue it, let's check it's the right kite. Lulu's kite is red. Which colour is red?"),
                ["1f535", "1f534", "1f7e2"], 1, ("lulu", "Yes! The red one! That's my kite!"), mood="happy")


def kite_rescue():
    return Scene("town", TOWN, [
        ("ollie", "This is a job for Juno! Juno, can you fly up to the top of the tree?"),
        ("juno", "Owl be right there! Wings out... and fly!", {"jump": True, "fx": "flap"}),
        ("_sfx", "flap"), ("_movew", "juno", 1380, 560, 2.4, 40),
        ("juno", "Up, up, up! Friends, flap your arms with me! Up, up, up!", {"fx": "flap"}),
        ("_sfx", "wind"), ("_wait", .5),
        ("juno", "Got it! Gently does it, so the kite doesn't tear.", {"mark": "grab", "fx": "pop"}),
        ("_movew", "juno", 1220, 980, 2.4, 30),
        ("juno", "And now we fly down, down, down... to Lulu!"),
        ("_move", "juno", 1110, 980, .8),
        ("_mark", "give"), ("_sfx", "chime"), ("_sfx", "cheer"),
        ("lulu", "My kite! My kite! Thank you, Juno! Thank you, Rescue Crew!", {"jump": True}),
        ("ollie", "Hooray! Mission complete!", {"jump": True, "laugh": True}),
        ("ollie", "And remember, friends: never climb up high on your own. Always ask a grown-up to help you.", {"close": True}),
        ("bramble", "Safety first. Then snacks.", {"laugh": True}),
    ], mood="happy", hook=kite_hook("rescue"))


def kite_fly():
    return Scene("town", TOWN, [
        ("lulu", "Watch, everybody! I'll run and the wind will lift it up!", {"jump": True}),
        ("_sfx", "wind"),
        ("fizz", "Look at it go! Up, up, up into the sky!", {"jump": True}),
        ("juno", "Kites go up when the wind blows. Can you blow like the wind? Whoooo!", {"ask": 2.0}),
        ("_sfx", "wind"),
        ("bramble", "Whoooo! I'm the wind now. A big bear wind.", {"laugh": True}),
        ("lulu", "Thank you for helping me. You're the best!"),
        ("ollie", "When a friend needs help, we're always on our way! Bye, Lulu!", {"close": True}),
    ], mood="happy", hook=kite_hook("fly"))


# ------------------------------------------------------------------ songs
THEME = ("E4:.5 G4:.5 G4:.5 A4:.5 G4 E4 C5:2 r:2 D4:.5 E4:.5 F4:.5 G4:.5 A4 G4 E4:2 r:2 "
         "E4:.5 G4:.5 G4:.5 A4:.5 C5 A4 G4:2 r:2 A4:.5 G4:.5 E4:.5 D4:.5 E4 D4 C4:2 r:2")
HELP = ("G4:.5 E4:.5 G4:.5 A4:.5 G4 G4 G4:2 r:2 F4:.5 F4:.5 F4:.5 A4:.5 G4 F4 E4:2 r:2 "
        "G4:.5 E4:.5 G4:.5 C5:.5 B4 A4 G4:2 r:2 A4:.5 G4:.5 F4:.5 E4:.5 D4 E4 C4:2 r:2")
DUCKS = "C4 E4:.5 E4:.5 G4 G4 C5:2 r:2 D4 F4:.5 F4:.5 A4 A4 G4:2 r:2 E4 G4:.5 G4:.5 C5 C5 A4:2 r:2 A4 G4:.5 F4:.5 E4 D4 C4:2 r:2"
BYE = ("E4:.5 E4:.5 F4:.5 G4:.5 G4 F4 E4:2 r:2 D4:.5 D4:.5 E4:.5 F4:.5 F4 E4 D4:2 r:2 "
       "E4:.5 G4:.5 A4:.5 G4:.5 C5 A4 G4:2 r:2 F4:.5 E4:.5 D4:.5 E4:.5 G4 D4 C4:2 r:2")

CHORUS = [("all", "Sun-ny Bay Res-cue Crew, hey!"), ("all", "When you need us, call our name!"),
          ("all", "Help-ing friends is what we do,"), ("all", "Sun-ny Bay Res-cue Crew! *clap")]


def theme():
    return RSong("Sunny Bay Rescue Crew!", "hq", 116, THEME, ["C", "C", "F", "G", "C", "Am", "F/G", "C"], [
        dict(lines=CHORUS, move="clap"),
        dict(lines=[("ollie", "Cap-tain Ol-lie, brave and true,"), ("fizz", "Fizz can fix it, zoom zoom zoom!"),
                    ("juno", "Ju-no flies up in the blue,"), ("bramble", "Bram-ble's big and strong, *stomp *stomp")], move="jump"),
        dict(lines=CHORUS, move="clap"),
        dict(lines=[("all", "Big or small, we all can help,"), ("all", "Ev-ery friend can lend a hand,"),
                    ("all", "When a friend is in a fix,"), ("all", "Sun-ny Bay Res-cue Crew! *clap")], move="wiggle"),
        dict(lines=CHORUS, move="jump"),
    ], groove=True, lead_col="#e84a5f", bg="hq")


def helping_song():
    return RSong("Helping Hands", "hq", 104, HELP, ["C", "C", "F", "C", "C", "F", "G", "C"], [
        dict(lines=[("all", "Help-ing hands go clap, clap, clap,"), ("ollie", "When a friend is feel-ing sad,"),
                    ("juno", "Give a hug and lend a hand,"), ("all", "That's the way to be a friend!")], move="clap", feat="1f44b"),
        dict(lines=[("all", "Help-ing feet go stomp, stomp, stomp,"), ("bramble", "When a job is big and tough,"),
                    ("fizz", "Ev-ery-one can help a bit,"), ("all", "Work to-geth-er, we are tough!")], move="jump"),
        dict(lines=[("all", "Help-ing hearts are warm and kind,"), ("juno", "Share your toys and take your turn,"),
                    ("ollie", "Say a kind word, make a smile,"), ("all", "Help-ing hands are hap-py hands!")], move="sway", feat="2764"),
    ], groove=True, lead_col="#1aa6b7", bg="hq")


def duck_song():
    return RSong("Five Little Ducklings", "bay", 104, DUCKS, ["C", "C", "Dm", "G", "C", "F", "G", "C"], [
        dict(lines=[("all", "One lit-tle duck-ling, quack!"), ("all", "Two lit-tle duck-lings, quack!"),
                    ("all", "Three lit-tle duck-lings, splash!"), ("all", "Swim-ming home to Ma-ma!")], mode="count", feat="1f425"),
        dict(lines=[("all", "Four lit-tle duck-lings, quack!"), ("all", "Five lit-tle duck-lings, quack!"),
                    ("all", "Count them all to-geth-er:"), ("all", "One, two, three, four, five, *pop")], mode="count", feat="1f425"),
        dict(lines=[("all", "Splash-y splash-y, splash, splash!"), ("all", "Wig-gle, wag-gle, quack, quack!"),
                    ("all", "Lit-tle duck-lings, sleep-y,"), ("all", "Snug-gle up with Ma-ma!")], move="sway", feat="1f986"),
    ], groove=False, lead_col="#f2a900", bg="bay")


def bye_song():
    return RSong("Goodbye, Rescue Friends!", "party", 92, BYE, ["C", "C", "G", "G", "C", "F", "G", "C"], [
        dict(lines=[("all", "Now it's time to say good-bye,"), ("all", "Wave your hand up to the sky,"),
                    ("ollie", "When a friend needs help to-day,"), ("all", "Sun-ny Bay Crew's on the way!")], move="reach", feat="1f44b"),
        dict(lines=[("juno", "Thank you for your help-ing hands,"), ("fizz", "You're the best of all our friends,"),
                    ("bramble", "Come back soon and play a-gain,"), ("all", "Bye-bye, bye-bye, see you then!")], move="sway", feat="2764"),
    ], soft=True, lead_col="#8a63d2", bg="party")


# ------------------------------------------------------------------ mission 2: the broken bridge
VAL = {"ollie": (120, 1030, .78), "fizz": (300, 1030, .78), "bramble": (510, 1040, .82), "juno": (960, 560, .66, "fly"), "granny": (1620, 1030, .85)}
BR_X0, BR_DY, NPL = 724, 705, 10


def bridge_hook(state):
    def hook(seg, f, t, stage):
        if stage != "back":
            if stage == "front" and state in ("fixed", "picnic"):
                pass
            return
        if state == "broken":
            for i in (0, 9):
                R.put(f, plank(), BR_X0 + 24 + i * 48, BR_DY + 6, 48)
            T = seg.t0 + t
            R.put(f, plank(), BR_X0 + 24 + 8 * 48, BR_DY + 60 + 10 * math.sin(T * 2), 48, 70 + 5 * math.sin(T * 2))
            for i in range(3):
                R.put(f, plank(), (BR_X0 + 80 + i * 150 + T * 40) % 480 + BR_X0, 960 + 6 * math.sin(T * 2 + i), 48, 90)
        if state in ("fixed", "picnic", "count"):
            from PIL import ImageDraw
            d = ImageDraw.Draw(f)
            d.line([(690, 650), (960, 690), (1230, 650)], fill=(150, 110, 70), width=6, joint="curve")
        if state == "count":
            return
        if state in ("fixed", "picnic"):
            if state == "fixed":
                k = R.pop(t, seg.mark.get("tri", 1e9), .5)
            else:
                k = 1
            if k > 0:
                R.put(f, triangle_brace(), 960, BR_DY + 110, 480 * k)
            for i in range(NPL):
                R.put(f, plank(), BR_X0 + 24 + i * 48, BR_DY + 6, 48)
        if state == "picnic":
            R.put(f, R.emoji("1f9fa"), 1220, 1000, 140)
            R.put(f, R.emoji("1f96a"), 1060, 1010, 100)
            R.put(f, R.emoji("1f36f"), 860, 1010, 100)
    return hook


def call2():
    return Call("granny", [
        ("juno", "It's Granny Goose! Hello, Granny Goose!"),
        ("granny", "Oh, hello, dearies. I'm going to the big picnic with my grandgoslings, but the wooden bridge over the river has broken!", {}),
        ("granny", "The planks fell into the water, and now I can't get across. Oh dear, oh dear."),
        ("fizz", "A broken bridge? Ooh, that's a job for a fixer! That's ME!", {"jump": True}),
        ("ollie", "Hold on, Granny Goose. The Rescue Crew is coming!"),
    ], crew_lines_first=[("bramble", "Is that... the alarm? I was just about to eat my sandwich.", {"laugh": True})])


def travel2():
    return Travel([
        ("fizz", "Fix-It Buggy, full speed ahead!", {"fx": "honk"}),
        ("bramble", "My Big Scoop can carry the heavy logs. Rumble, rumble!", {"fx": "engine"}),
        ("juno", "I see the river valley! Turn left at the big hill!"),
        ("ollie", "Friends, can you be a driver too? Hold your steering wheel... turn left! Now turn right!", {"ask": 2.4}),
        ("fizz", "Beep beep! Great driving, everyone!", {"fx": "honk"}),
    ])


def valley_arrive():
    return Scene("valley", VAL, [
        ("_sfx", "creak"),
        ("granny", "Yoo-hoo! Over here, dearies! Mind the gap!", {"jump": True}),
        ("ollie", "Wow. The bridge is broken! Almost all the planks fell into the river.", {"close": True}),
        ("juno", "Hoo! I can see them floating away down the water."),
        ("fizz", "No problem! I'll build a brand-new bridge. I'll need ten planks. Bramble, can you help me?"),
        ("bramble", "Big job? Bramble's on it. I'll carry the wood.", {"close": True, "fx": "stomp"}),
        ("_sfx", "stomp"), ("_wait", .5), ("_sfx", "stomp"),
        ("bramble", "Hup! Huff... these are heavy. But I'm strong.", {"fx": "honey"}),
        ("ollie", "Friends, will you help Fizz count the planks? Let's count to ten together!", {"ask": 1.6}),
    ], mood="worry", hook=bridge_hook("broken"))


def bridge_count():
    def item(seg, f, i, k, t):
        R.put(f, plank(), BR_X0 + 24 + i * 48, BR_DY + 6 - 120 * (1 - k), 48 * max(.2, k))
    place = dict(VAL)
    place["fizz"] = (640, 1010, .78)
    place["bramble"] = (430, 1040, .82)
    place["ollie"] = (190, 1030, .78)
    return Count("valley", place, "fizz", 10, item,
                 intro=[("fizz", "Here we go! Bang it in with my hammer. Count with me!", {"fx": "knock"})],
                 outro=[("_sfx", "cheer"), ("fizz", "Ten planks! We did it! Fizz-tastic!", {"jump": True}),
                        ("ollie", "Great counting, friends! One, two, three, four, five, six, seven, eight, nine, ten!", {"close": True})],
                 fx="knock", mood="happy", hook=bridge_hook("count"))


def shape_quiz():
    return Quiz("valley", VAL, ("juno", "Now we need to make the bridge super strong. Builders use a special shape. Which shape is a triangle?"),
                ["1f7e6", "1f53a", "1f7e0"], 1, ("fizz", "The triangle! Three sides and three points. Triangles are super strong!"),
                mood="happy", extra=[])


def bridge_fixed():
    return Scene("valley", VAL, [
        ("fizz", "Triangles under the bridge... bang, bang, bang!", {"fx": "knock", "mark": "tri"}),
        ("_sfx", "knock"), ("_wait", .3), ("_sfx", "knock"), ("_wait", .3), ("_sfx", "chime"),
        ("ollie", "Let's test it first. Safety first! Bramble, you're the heaviest. Can you walk across?"),
        ("bramble", "Okay. Slowly... slowly...", {"close": True}),
        ("_movew", "bramble", 760, 720, 1.4, 14), ("_movew", "bramble", 1160, 720, 2.2, 10),
        ("_sfx", "stomp"),
        ("bramble", "It's strong! It didn't even wobble!", {"jump": True}),
        ("_movew", "bramble", 1380, 1040, 1.2, 10),
        ("granny", "Oh, well done! Here I come, then. Step, step, step.", {"fx": "quack"}),
        ("_movew", "granny", 1250, 720, 1.2, 10), ("_movew", "granny", 740, 720, 2.6, 12), ("_movew", "granny", 640, 1020, 1.0, 8),
        ("_sfx", "cheer"),
        ("granny", "I made it! Thank you, Rescue Crew. You're wonderful!", {"jump": True}),
    ], mood="happy", hook=bridge_hook("fixed"))


def picnic():
    place = {"ollie": (230, 1030, .78), "fizz": (420, 1030, .78), "granny": (620, 1030, .8), "bramble": (1380, 1040, .82), "juno": (960, 560, .66, "fly")}
    return Scene("valley", place, [
        ("granny", "And because you helped me, you're all invited to share my picnic!", {"jump": True}),
        ("bramble", "A picnic? With... honey sandwiches?", {"close": True, "fx": "honey"}),
        ("granny", "The biggest honey sandwiches in Sunny Bay, dear.", {"laugh": True}),
        ("bramble", "This is the best rescue ever.", {"laugh": True}),
        ("ollie", "Sharing is caring. Thank you, Granny Goose!"),
        ("juno", "Friends, what do you like to have at a picnic? Apples? Sandwiches? Juice?", {"ask": 2.6}),
        ("fizz", "Yum! I like everything. Especially cake!", {"jump": True}),
    ], mood="happy", hook=bridge_hook("picnic"))


# ------------------------------------------------------------------ mission 3: lost in the fog
BAY = {"ollie": (250, 1040, .86), "fizz": (520, 1040, .86), "bramble": (800, 1040, .9), "juno": (1060, 840, .74, "fly"), "mama": (1610, 1040, .86)}
SPOTS = [(300, 860, "Under the jetty!"), (1470, 900, "In the tall reeds!"), (930, 770, "On the lily pad!"), (1220, 690, "By the little island!"), (None, None, "In Bramble's hat!")]


def duck_spot(seg, i, t):
    x, y, _ = SPOTS[i]
    if x is None:
        bx, bf, bs = seg.pos("bramble", t)
        return bx, bf - 420 * bs
    return x, y


def bay_hook(found=0, light=False, home=False):
    def hook(seg, f, t, stage):
        if stage == "back":
            R.put(f, lily(), 930, 790, 170)
            R.put(f, SC.vehicle("boat"), 1180, 800 + 6 * math.sin((seg.t0 + t) * 1.5), 330)
            on = light or seg.mark.get("light", 1e9) <= t
            if on:
                T = seg.t0 + t
                from PIL import ImageDraw
                beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                a = math.pi + .5 * math.sin(T * .8)
                cx, cy = 1720, 300
                ImageDraw.Draw(beam).polygon([(cx, cy), (cx + 2600 * math.cos(a - .1), cy + 2600 * math.sin(a - .1)), (cx + 2600 * math.cos(a + .1), cy + 2600 * math.sin(a + .1))], fill=(255, 240, 160, 60))
                f.paste(beam, (0, 0), beam)
            if home:
                T = seg.t0 + t
                for i in range(5):
                    act(seg, f, "duckling", t, 1300 - i * 120 + 10 * math.sin(T + i), 1060, .3, -abs(math.sin(T * 5 + i)) * 10)
        if stage == "front":
            for i in range(found):
                x, y = duck_spot(seg, i, t)
                act(seg, f, "duckling", t, x, y + 60, .32)
    return hook



def call3():
    return Call("mama", [
        ("mama", "Rescue Crew, please help! The fog rolled in over the bay, and my five little ducklings are lost!"),
        ("mama", "It's nearly bedtime, and I can't see them anywhere."),
        ("ollie", "Don't worry, Mama Duck. We'll find every single one. Rescue Crew, to the bay!", {"jump": True}),
    ], crew_lines_first=[("juno", "The alarm again! It's getting late. The sun is going down.")], mood="worry")


def travel3():
    return Travel([
        ("ollie", "Wave Runner, wheels down! We'll drive to the bay, then float on the water.", {"fx": "splash"}),
        ("juno", "The sky is turning orange and pink. That means it's sunset."),
        ("bramble", "Sunset means... nearly dinner time.", {"laugh": True}),
        ("fizz", "Ha ha! Bramble, you're always hungry!", {"laugh": True}),
        ("juno", "Friends, look at the sky. Can you see orange? And pink? And purple?", {"ask": 2.4}),
        ("ollie", "Beautiful sunset colours! Nearly there. Hold on, Mama Duck!"),
    ], mood="action")


def bay_arrive():
    def fogl(seg, t):
        return .9 if t < seg.mark.get("light", 1e9) else max(.4, .9 - (t - seg.mark["light"]) * .2)
    return Scene("bay", BAY, [
        ("mama", "Oh, thank goodness you're here! Quack, quack!", {"fx": "quack"}),
        ("juno", "Hoo... this fog is so thick. Even my big owl eyes can't see through it!", {"close": True}),
        ("ollie", "Then we need some light. Fizz, can you fix the old lighthouse lamp on the island?"),
        ("fizz", "Leave it to me! Wires... switch... and... ON!", {"fx": "pop"}),
        ("_mark", "light"), ("_sfx", "chime"),
        ("juno", "Wow! The light is shining through the fog!", {"jump": True}),
        ("ollie", "Now let's use our ears too. Shh... everybody listen very carefully.", {"close": True}),
        ("_wait", .6), ("_sfx", "peep"), ("_wait", .4), ("_sfx", "peep"), ("_wait", .8),
    ], mood="fog", hook=bay_hook(0), fog=fogl)


def sound_quiz():
    return Quiz("bay", BAY, ("ollie", "Peep, peep! What animal says peep, peep?"), ["1f42e", "1f424", "1f436"], 1,
                ("mama", "A baby duckling! That's my little ones. Peep peep!"), mood="fog")


def duck_count():
    def item(seg, f, i, k, t):
        x, y = duck_spot(seg, i, t)
        act(seg, f, "duckling", t, x, y + 60, .32 * k, -abs(math.sin((t - seg.mark[f"c{i}"]) * 6)) * 14 if t - seg.mark[f"c{i}"] < 1.5 else 0)
    between = {}
    for i, (_, _, where) in enumerate(SPOTS):
        who = ["juno", "fizz", "ollie", "juno", "fizz"][i]
        between[i] = [(who, where if i < 4 else "Bramble... don't move. There's something in your hat!", {"jump": i < 4}), ("_sfx", "peep")]
    between[4] = [("fizz", "Bramble... don't move. There's something in your hat!"), ("bramble", "Is it a honey sandwich?", {"close": True}), ("_sfx", "peep"), ("fizz", "No! It's a sleepy duckling!", {"laugh": True})]
    return Count("bay", BAY, "ollie", 5, item,
                 intro=[("ollie", "Let's find them and count them, one by one. Ready?")],
                 outro=[("_sfx", "cheer"), ("mama", "All five of my ducklings! One, two, three, four, five! Oh, thank you, thank you!", {"jump": True}),
                        ("bramble", "The little one was having a nap in my hat. That's okay. It's a very cosy hat.", {"laugh": True, "close": True})],
                 fx="peep", mood="fog", hook=bay_hook(0, light=True), fog=.4, between=between)


def ducks_home():
    return Scene("bay", BAY, [
        ("mama", "Come along, little ones. Follow me in a line. It's time to swim home."),
        ("ollie", "And the Rescue Crew will light the way. Mission complete!", {"jump": True}),
        ("juno", "Let's sing them home, friends!"),
    ], mood="calm", hook=bay_hook(0, light=True, home=True))


# ------------------------------------------------------------------ party at HQ
PARTY = {"ollie": (330, 1040, .95), "fizz": (750, 1040, .95), "juno": (1170, 1040, .95), "bramble": (1590, 1040, .95)}


def party_hook(seg, f, t, stage):
    if stage == "back":
        T = seg.t0 + t
        SC.lanterns(f, T)
        SC.fireworks(f, T, seed=int(seg.t0) % 7)


def party():
    return Scene("party", PARTY, [
        ("_sfx", "cheer"),
        ("ollie", "What a big rescue day! We helped Lulu, Granny Goose and Mama Duck.", {"close": True}),
        ("fizz", "And I fixed a whole bridge! And a lighthouse! I'm so proud!", {"jump": True}),
        ("juno", "Look up, friends! Fireworks! How many colours can you see?", {"ask": 2.6}),
        ("bramble", "I see red, and blue, and green... and a honey-coloured one. My favourite.", {"laugh": True}),
        ("ollie", "Let's see what you remember from today's missions!"),
    ], mood="party", hook=party_hook)


def recap():
    return [
        Quiz("party", PARTY, ("ollie", "Who flew up the giant oak tree to rescue Lulu's kite?"), ["1f43b", "1f989", "1f98a"], 1,
             ("juno", "It was me, Juno the owl! Hoo-ray!")),
        Quiz("party", PARTY, ("fizz", "Which shape made our bridge super strong?"), ["1f7e0", "1f7e6", "1f53a"], 2,
             ("fizz", "The triangle! Three sides! Fizz-tastic!")),
        Quiz("party", PARTY, ("juno", "Who did Captain Ollie rescue from the rocks?"), ["1f9ad", "1f42e", "1f436"], 0,
             ("ollie", "The baby seal! Arf, arf!")),
        Quiz("party", PARTY, ("bramble", "How many little ducklings did we find in the fog?"), ["t:3", "t:5", "t:10"], 1,
             ("bramble", "Five ducklings! And one was in my hat.")),
        Scene("party", PARTY, [
            ("ollie", "You remembered everything! You're a real member of the Rescue Crew now!", {"jump": True, "fx": "chime"}),
            ("juno", "Remember: when a friend needs help, you can help too. Big or small, everyone can help."),
            ("fizz", "And if something goes boing instead of zoom... just try again!", {"laugh": True}),
            ("bramble", "And always share your sandwiches. Well... most of them.", {"laugh": True}),
        ], mood="party", hook=party_hook),
    ]


class EndCard(Scene):
    def __init__(self):
        super().__init__("party", PARTY, [
            ("ollie", "Thanks for helping us today, friends! See you on the next mission. Bye-bye!", {"jump": True}),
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
    return [
        Title(1, "The Big Rescue Day"),
        theme(),
        morning(),
        fizz_invention(),
        MissionCard(1, "The Kite in the Giant Oak", "1fa81", "#ff5d8f"),
        call1(), Launch(), travel1(), town_arrive(), kite_quiz(), kite_rescue(), kite_fly(),
        helping_song(),
        MissionCard(2, "The Broken Bridge", "1f309", "#ff9f1c"),
        call2(), Launch(), travel2(), valley_arrive(), bridge_count(), shape_quiz(), bridge_fixed(), picnic(),
        MissionCard(3, "Lost in the Fog", "1f986", "#8a63d2"),
        call3(), Launch(), travel3(), bay_arrive(), sound_quiz(), duck_count(), ducks_home(), duck_song(),
        party(), *recap(), bye_song(), EndCard(),
    ]


# ------------------------------------------------------------------ extra adventures (added for a full-length episode)
def meet_crew():
    def hook(seg, f, t, stage):
        if stage != "front":
            return
        show_ = None
        for key, veh in (("v1", "boatcar"), ("v2", "buggy"), ("v3", "digger"), ("v4", None)):
            if seg.mark.get(key, 1e9) <= t:
                show_ = (key, veh)
        if not show_ or show_[1] is None and show_[0] != "v4":
            return
        key, veh = show_
        k = R.pop(t, seg.mark[key], .45)
        if veh:
            R.put(f, SC.vehicle(veh, int(t * 3) % 2), 960, 470 + 8 * math.sin(t * 2), 560 * k, 3 * math.sin(t * 1.5))
        else:
            show.put_fit(f, R.emoji("1f31f"), 960, 450, 220 * k, 10 * math.sin(t * 2))
    return Scene("hq", ROW, [
        ("ollie", "Friends, do you want to see our rescue vehicles? Come on, let's take a look!", {"jump": True}),
        ("_mark", "v1"), ("_sfx", "zoom"),
        ("ollie", "This is my Wave Runner. It's a boat, so it floats on the water. But when I press this button...", {"close": True}),
        ("_sfx", "pop"), ("_wait", .3),
        ("ollie", "Wheels pop out! So it can drive on the road too!", {"jump": True}),
        ("_mark", "v2"), ("_sfx", "honk"),
        ("fizz", "My turn! This is my Fix-It Buggy! It has a ladder, and a toolbox full of tools. A hammer, a screwdriver, and super sticky tape!", {"jump": True}),
        ("_mark", "v3"), ("_sfx", "engine"),
        ("bramble", "And this is Big Scoop. It can dig, and lift, and carry really heavy things. Scoop... scoop.", {"close": True}),
        ("_mark", "v4"), ("_sfx", "flap"),
        ("juno", "And I don't need a vehicle at all. I have wings! And my flying goggles help me see far, far away.", {"jump": True}),
    ], mood="happy", hook=hook)


def vehicle_quiz():
    return Quiz("hq", ROW, ("ollie", "Which one can float on the water, like my Wave Runner?"), ["1f697", "1f6a4", "1f6b2"], 1,
                ("ollie", "The boat! Boats float on the water. Steady as the sea!"))


def apples():
    def item(seg, f, i, k, t):
        tc = seg.mark[f"c{i}"]
        fall = min(1, (t - tc) / .5)
        x = 1360 + [-120, 60, -40, 140, -200][i]
        y = 330 + (930 - 330) * fall * fall
        show.put_fit(f, R.emoji("1f34e"), x, y, 80)
    return Count("town", TOWN, "juno", 5, item,
                 intro=[("bramble", "Maybe I can shake the tree. Just a little bit. Gently... gently...", {"close": True}),
                        ("_sfx", "wind"), ("_wait", .4)],
                 outro=[("bramble", "Oopsie-daisy. Five apples fell down. But the kite is still stuck.", {"laugh": True}),
                        ("fizz", "Ha ha! At least we have a snack for later!", {"laugh": True})],
                 fx="bonk", mood="happy", hook=kite_hook("stuck"))


BUILD = ("G4:.5 G4:.5 E4:.5 G4:.5 A4 G4 E4:2 r:2 F4:.5 F4:.5 D4:.5 F4:.5 G4 F4 D4:2 r:2 "
         "E4:.5 G4:.5 C5:.5 C5:.5 B4 A4 G4:2 r:2 A4:.5 G4:.5 F4:.5 D4:.5 E4 D4 C4:2 r:2")


def build_song():
    return RSong("Bang, Bang, Build It!", "valley", 112, BUILD, ["C", "C", "F", "G", "C", "F", "G", "C"], [
        dict(lines=[("fizz", "Ham-mer, ham-mer, *bonk *bonk *bonk"), ("all", "Build a bridge that's big and strong,"),
                    ("bramble", "One plank, two planks, side by side,"), ("all", "Build it up and sing a-long!")], move="jump", feat="1f528"),
        dict(lines=[("juno", "Tri-an-gles go *bonk *bonk *bonk"), ("all", "Three straight sides and three points too,"),
                    ("ollie", "When we work as one big team,"), ("all", "There is noth-ing we can't do!")], move="clap", feat="1f53a"),
    ], groove=True, lead_col="#ff7a1a", bg="valley")


def tool_quiz():
    return Quiz("valley", VAL, ("fizz", "Which tool do I use to bang in the planks?"), ["1f58c", "1f528", "1f944"], 1,
                ("fizz", "The hammer! Bang, bang, bang!"))


def snack():
    place = {"ollie": (330, 1040, .95), "fizz": (750, 1040, .95), "juno": (1170, 1040, .95), "bramble": (1590, 1040, .95)}
    fruit = ["1f353", "1f34a", "1f34c", "1f34f", "1fad0"]
    names = ["A red strawberry!", "An orange orange!", "A yellow banana!", "A green apple!", "And blue blueberries!"]

    def item(seg, f, i, k, t):
        show.put_fit(f, R.emoji(fruit[i]), 520 + i * 220, 440 + 10 * math.sin(t * 3 + i), 170 * k)
    between = {i: [("bramble", names[i], {"gap": .3})] for i in range(5)}
    return Count("hq", place, "bramble", 5, item,
                 intro=[("bramble", "Rescuing makes me hungry. It's snack time! Let's eat a rainbow of fruit.", {"close": True, "fx": "honey"})],
                 outro=[("juno", "Red, orange, yellow, green and blue. A real fruit rainbow!", {"fx": "chime"}),
                        ("fizz", "Fruit gives us energy for the next mission! Yum, yum!", {"jump": True})],
                 between=between, fx="pop", mood="calm")


def seal_hook(phase):
    def hook(seg, f, t, stage):
        T = seg.t0 + t
        if stage != "back":
            return
        sx, sy = 250, 470
        if phase == "spot":
            rise = min(1, t / max(1, seg.dur)) * 25
            from PIL import ImageDraw
            ImageDraw.Draw(f).rectangle([0, 600 - rise, 980, 640 - rise], fill=(47, 143, 214))
            show.put_fit(f, R.emoji("1f9ad"), sx, sy - 4 * math.sin(T * 3), 130, 8 * math.sin(T * 2))
            R.put(f, SC.vehicle("boat"), 450, 720, 300)
            return
        b, bk = seg.mark.get("board", 1e9), seg.mark.get("back", 1e9)
        go, come = 3.0, 3.0
        if t < b:
            bx, by = 450, 720
        elif t < b + go:
            k = ease((t - b) / go)
            bx, by = 450 + (300 - 450) * k, 720 + (630 - 720) * k
        elif t < bk:
            bx, by = 300, 630
        else:
            k = ease((t - bk) / come)
            bx, by = 300 + (700 - 300) * k, 630 + (730 - 630) * k
        by += 6 * math.sin(T * 1.8)
        if t >= b:
            act(seg, f, "ollie", t, bx - 95, by + 30, .4)
        R.put(f, SC.vehicle("boat"), bx, by, 300)
        got = seg.mark.get("got", 1e9)
        if t < got:
            show.put_fit(f, R.emoji("1f9ad"), sx, sy - 4 * math.sin(T * 3), 130, 8 * math.sin(T * 2))
        elif t < bk + come + .5:
            show.put_fit(f, R.emoji("1f9ad"), bx + 70, by - 70, 110)
        else:
            k = ease((t - bk - come - .5) / 2.5)
            show.put_fit(f, R.emoji("1f9ad"), 700 + (120 - 700) * k, 680 - 40 * math.sin(k * math.pi), 110)
            show.put_fit(f, R.emoji("1f9ad"), 140, 660, 180)
    return hook


from rescue import ease

SEA = {"ollie": (720, 1040, .9), "fizz": (1000, 1040, .9), "bramble": (1260, 1040, .92), "juno": (1700, 900, .78, "fly")}


def seal_spot():
    return Scene("hq", SEA, [
        ("juno", "Hoo! Wait, everybody! I can see something far away on the little island. It's a baby seal!", {"jump": True, "close": True}),
        ("_sfx", "arf"),
        ("fizz", "Oh no! The water is getting higher and higher. The tide is coming in!"),
        ("ollie", "The little seal is stuck on the rocks. This is a job for my Wave Runner!", {"jump": True}),
        ("ollie", "But first... safety! On a boat, we always wear a life jacket. Look, mine is on! Click, click!", {"close": True, "fx": "knock"}),
        ("juno", "Friends, can you pretend to put on your life jacket? Arms in... and click!", {"ask": 2.4}),
        ("ollie", "Great job! Now we're safe. Let's go!", {"fx": "chime"}),
    ], mood="worry", hook=seal_hook("spot"))


def wave_quiz():
    return Quiz("hq", SEA, ("juno", "The waves are getting bigger! Which wave is the biggest?"), [("1f30a", .45), ("1f30a", 1.0), ("1f30a", .7)], 1,
                ("ollie", "That one! The biggest wave. Hold on tight!"), mood="worry")


def seal_rescue():
    place = dict(SEA)
    return Scene("hq", place, [
        ("_move", "ollie", -900, 1040, .01), ("_mark", "board"), ("_sfx", "engine"),
        ("ollie", "Wave Runner, let's go! Splash, splash!", {"fx": "splash"}),
        ("_wait", 1.6), ("_sfx", "splash"),
        ("ollie", "Hello, little seal. Don't be scared. I'm here to help you.", {}),
        ("_sfx", "arf"), ("_mark", "got"), ("_sfx", "pop"),
        ("ollie", "Hop in! You're safe now.", {"fx": "chime"}),
        ("_mark", "back"), ("_sfx", "engine"), ("_wait", 3.4),
        ("fizz", "Look! Over there! It's the mama seal! She's been looking everywhere!", {"jump": True}),
        ("_wait", 2.2), ("_sfx", "arf"), ("_sfx", "cheer"),
        ("juno", "The baby seal swam home to its mama. Hoo-ray!", {"jump": True}),
        ("bramble", "Aww. Everyone needs a hug from their mama.", {"close": True}),
    ], mood="action", hook=seal_hook("rescue"))


DANCE = ("C5:.5 A4:.5 C5:.5 A4:.5 G4 E4 G4:2 r:2 F4:.5 A4:.5 F4:.5 A4:.5 G4 F4 E4:2 r:2 "
         "C5:.5 A4:.5 C5:.5 D5:.5 C5 A4 G4:2 r:2 A4:.5 G4:.5 E4:.5 D4:.5 E4 D4 C4:2 r:2")
DV1 = [("fizz", "Jump like Fiz-zy, *boing *boing *boing"), ("juno", "Flap like Ju-no in the sky,"),
       ("bramble", "Stomp like Bram-ble, *stomp *stomp *stomp"), ("ollie", "Swim like Ol-lie, splash-y splash!")]


def dance():
    return RSong("The Rescue Crew Dance!", "party", 120, DANCE, ["C", "F", "C", "G", "C", "F", "G", "C"], [
        dict(lines=DV1, move="jump"),
        dict(lines=[("all", "Wig-gle, wig-gle, side to side,"), ("all", "Spin a-round and touch the ground,"),
                    ("all", "Hands up high and wave hel-lo,"), ("all", "Res-cue Crew, *clap *clap let's go!")], move="wiggle"),
        dict(lines=DV1, move="jump"),
    ], groove=True, lead_col="#ff5d8f", bg="party")


def promise():
    return Scene("party", PARTY, [
        ("ollie", "Before we say goodbye, let's say the Rescue Crew promise. Put your hand on your heart, like this.", {"close": True}),
        ("ollie", "I will be kind.", {"ask": 1.8}),
        ("juno", "I will help my friends.", {"ask": 1.8}),
        ("fizz", "When things go wrong, I will try again!", {"ask": 1.8}),
        ("bramble", "And I will be brave... even when I'm a little bit scared.", {"ask": 1.8}),
        ("ollie", "Now you're a real Sunny Bay Rescue Crew member! Hooray!", {"jump": True, "fx": "chime"}),
        ("_sfx", "cheer"),
    ], mood="calm", hook=party_hook)


def episode():
    return [
        Title(1, "The Big Rescue Day"),
        theme(),
        morning(), meet_crew(), vehicle_quiz(), fizz_invention(),
        MissionCard(1, "The Kite in the Giant Oak", "1fa81", "#ff5d8f"),
        call1(), Launch(), travel1(), town_arrive(), apples(), kite_quiz(), kite_rescue(), kite_fly(),
        helping_song(),
        MissionCard(2, "The Broken Bridge", "1f309", "#ff9f1c"),
        call2(), Launch(), travel2(), valley_arrive(), tool_quiz(), bridge_count(), build_song(), shape_quiz(), bridge_fixed(), picnic(),
        snack(),
        MissionCard(3, "The Little Seal", "1f9ad", "#1ea7fd"),
        seal_spot(), wave_quiz(), seal_rescue(),
        MissionCard(4, "Lost in the Fog", "1f986", "#8a63d2"),
        call3(), Launch(), travel3(), bay_arrive(), sound_quiz(), duck_count(), ducks_home(), duck_song(),
        party(), *recap(), dance(), promise(), bye_song(), EndCard(),
    ]


# ------------------------------------------------------------------ mission 5: the little lost star (bedtime)
NIGHT = {"ollie": (330, 1040, .92), "fizz": (720, 1040, .92), "bramble": (1500, 1040, .95), "juno": (1180, 880, .8, "fly")}
BAL = ["#ff4d6d", "#ff8c1a", "#f2a900", "#2fbf71", "#1ea7fd"]
BAL_N = ["A red balloon!", "An orange balloon!", "A yellow balloon!", "A green balloon!", "A blue balloon!"]
SKY = [(220, 160), (420, 300), (640, 120), (860, 260), (1080, 140), (1300, 300), (1500, 110), (1700, 240), (330, 420), (1610, 420)]


def star_hook(phase, nballoons=0):
    def hook(seg, f, t, stage):
        if stage != "back":
            return
        T = seg.t0 + t
        lift = seg.mark.get("lift", 1e9) if phase == "lift" else (1e9 if phase in ("find", "balloons") else -1e9)
        if phase == "home":
            sx, sy = 960, 170
        elif t < lift:
            sx, sy = 960, 900 - 6 * abs(math.sin(T * 2))
        else:
            k = ease((t - lift) / 6.0)
            sx, sy = 960 + 60 * math.sin(T * 1.5) * (1 - k), 900 + (170 - 900) * k
        nb = 5 if phase in ("lift", "home") else nballoons
        if phase != "home":
            for i in range(nb):
                bx, by = sx - 160 + i * 80, sy - 260 - 30 * (i % 2) + 8 * math.sin(T * 2 + i)
                from PIL import ImageDraw
                ImageDraw.Draw(f).line([(sx, sy - 40), (bx, by + 90)], fill=(220, 220, 240), width=3)
                show.put_fit(f, show.thing("b:" + BAL[i]), bx, by, 150)
        show.put_fit(f, R.emoji("1f31f"), sx, sy, 150 * (1 + .08 * math.sin(T * 4)), 8 * math.sin(T * 2))
    return hook


def star_find():
    return Scene("party", NIGHT, [
        ("teller", "That night, when the moon was high, something special happened at the lighthouse."),
        ("_sfx", "chime"),
        ("juno", "Hoo! Look on the grass! Something is twinkling!", {"jump": True}),
        ("fizz", "It's a little star! It fell all the way down from the sky!", {"close": True}),
        ("bramble", "Aww. It looks sad. And a little bit sleepy. Like me.", {"laugh": True}),
        ("ollie", "The little star needs to get back home, up in the sky. But how? It's so, so high!"),
        ("fizz", "My ladder? No... my ladder is too short. Remember?", {"laugh": True}),
        ("juno", "I can fly, but not that high. The sky is way up past the clouds."),
        ("ollie", "Friends, what goes up, up, up into the sky? Can you think of something?", {"ask": 3.0}),
        ("fizz", "I know! Balloons! Balloons float up! I'll tie balloons to the little star!", {"jump": True, "fx": "pop"}),
    ], mood="calm", hook=star_hook("find"))


def balloon_count():
    def item(seg, f, i, k, t):
        pass
    between = {i: [("fizz", BAL_N[i], {"gap": .3})] for i in range(5)}

    class BC(Count):
        def _hook(self, seg, f, t, stage):
            n = sum(1 for i in range(5) if self.mark[f"c{i}"] <= t)
            star_hook("balloons", n)(seg, f, t, stage)
            super()._hook(seg, f, t, stage)
    return BC("party", NIGHT, "ollie", 5, item,
              intro=[("fizz", "Let's count the balloons as I tie them on. Five colours, like a rainbow!")],
              outro=[("fizz", "Five balloons! Red, orange, yellow, green and blue!", {"fx": "chime"})],
              between=between, fx="pop", mood="calm")


def star_lift():
    return Scene("party", NIGHT, [
        ("ollie", "Ready, little star? Let's all count down together. Three... two... one...", {"close": True}),
        ("_wait", .6), ("_mark", "lift"), ("_sfx", "zoom"), ("_sfx", "chime"),
        ("juno", "It's floating! Up, up, up! Wave goodbye, friends!", {"jump": True}),
        ("_wait", 1.5),
        ("bramble", "Bye-bye, little star. Fly home safely.", {"close": True}),
        ("_wait", 1.0),
    ], mood="calm", hook=star_hook("lift"))


def star_count():
    def item(seg, f, i, k, t):
        x, y = SKY[i]
        show.put_fit(f, R.emoji("2b50"), x, y, 90 * k * (1 + .1 * math.sin((seg.t0 + t) * 3 + i)), 10 * math.sin(t + i))
    return Count("party", NIGHT, "juno", 10, item,
                 intro=[("juno", "Look! The little star is home, and it's waking up all its star friends. Let's count the stars as they shine!")],
                 outro=[("ollie", "Ten twinkly stars! The sky is so bright and beautiful now.", {"fx": "chime"}),
                        ("teller", "And the little star twinkled extra bright, to say thank you to the Sunny Bay Rescue Crew.")],
                 fx="chime", mood="calm", hook=star_hook("home"))


STARMEL = ("C4:.5 E4:.5 G4:.5 E4:.5 A4 G4 E4:2 r:2 F4:.5 A4:.5 G4:.5 F4:.5 E4 D4 C4:2 r:2 "
           "E4:.5 G4:.5 C5:.5 B4:.5 A4 G4 E4:2 r:2 F4:.5 E4:.5 D4:.5 B3:.5 D4 D4 C4:2 r:2")


def star_song():
    return RSong("Little Star, Fly Home", "party", 84, STARMEL, ["C", "Am", "F", "C", "C", "F", "G", "C"], [
        dict(lines=[("juno", "Lit-tle star, so far from home,"), ("all", "Float up high, up in the sky,"),
                    ("all", "Shine so bright to say good-night,"), ("all", "Lit-tle star, fly home to-night!")], mode="twinkle"),
        dict(lines=[("all", "Twin-kle, twin-kle, way up high,"), ("ollie", "Watch-ing o-ver Sun-ny Bay,"),
                    ("all", "Close your eyes and dream a dream,"), ("all", "See you all a-no-ther day.")], mode="twinkle"),
    ], soft=True, lead_col="#3d4bb0", bg="party")


_ep_before_star = episode


def episode():
    segs = _ep_before_star()
    i = next(k for k, s in enumerate(segs) if isinstance(s, Scene) and s.bgname == "party")
    star = [MissionCard(5, "The Little Lost Star", "1f31f", "#3d4bb0"), star_find(), balloon_count(), star_lift(), star_count(), star_song()]
    return segs[:i] + star + segs[i:]


def training():
    return Scene("hq", ROW, [
        ("ollie", "Every rescuer needs to practise. It's Rescue Crew training time! Will you train with us? Stand up!", {"jump": True, "close": True}),
        ("fizz", "First, run on the spot! Run, run, run, as fast as you can!", {"jump": True, "ask": 2.4}),
        ("juno", "Now flap your wings like an owl. Flap, flap, flap!", {"fx": "flap", "ask": 2.4}),
        ("bramble", "Now stomp like a big strong bear. Stomp... stomp... stomp.", {"fx": "stomp", "ask": 2.4}),
        ("ollie", "Now balance on one foot, like a flamingo. Wobble, wobble! Can you stay up?", {"ask": 3.0}),
        ("fizz", "Whoa, whoa! Hee hee! I fell over!", {"laugh": True, "fx": "bonk"}),
        ("juno", "Now climb the ladder. Hands up high, and step, step, step!", {"ask": 2.4}),
        ("ollie", "And last of all, the Rescue Crew pose! Hands on your hips, and a big brave smile!", {"jump": True, "ask": 2.0}),
        ("ollie", "Amazing! You're ready for anything, rescuer!", {"fx": "chime"}),
        ("_sfx", "cheer"),
    ], mood="happy")


_ep_before_training = episode


def episode():
    segs = _ep_before_training()
    i = next(k for k, s in enumerate(segs) if isinstance(s, MissionCard))
    return segs[:i] + [training()] + segs[i:]
