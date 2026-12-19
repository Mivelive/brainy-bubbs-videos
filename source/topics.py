"""Lesson content for the Brainy Bubbs topic videos: alphabet, colours, shapes, animals, days."""
import random, re
import config
from config import PRAISE

THEMES = ["meadow", "ocean", "sunset", "candy", "night"]
E = lambda code: ("e", code)
T = lambda txt, col: ("t", txt, col)
B = lambda shape, col: ("b", shape, col)
PAL = ["#ff4d6d", "#ff8c1a", "#f2a900", "#2fbf71", "#1ea7fd", "#7a5cff", "#ff5ec4", "#00b8a9", "#e8590c", "#4263eb"]


def speak(key):
    """Text sent to the voice engine for a phrase. A bare 'A is' is read as 'uh', so add a comma."""
    if key in config.NUMSET:
        return key.capitalize() + "."
    return re.sub(r"\bA is\b", "A, is", key)


# ------------------------------------------------------------------ spec builders
def show(theme, hero, label, lead, examples, end, lead_text=None, end_text=None):
    return dict(type="show", theme=theme, hero=hero, label=label, lead=lead, lead_text=lead_text or lead.rstrip(".!"),
                examples=examples, end=end, end_text=end_text or end,
                voices=[lead, end] + [v for _, _, v in examples])


def quiz(theme, subject, q, a, a_text=None, reveal=None, label="", kind="quiz", **kw):
    return dict(type=kind, theme=theme, subject=subject, q=q, a=a, a_text=a_text or a, reveal=reveal or subject,
                label=label, voices=[q, a], **kw)


def pick(theme, options, correct, q, a, a_text=None, label=""):
    return dict(type="pick", theme=theme, options=options, correct=correct, q=q, a=a, a_text=a_text or a,
                label=label, voices=[q, a])


def line(theme, items, lead, end="Hooray!", lead_text=None):
    """items: (hero, voice, caption or None)"""
    return dict(type="line", theme=theme, items=items, lead=lead, lead_text=lead_text or lead, end=end,
                voices=[lead, end] + [v for _, v, _ in items])


def say(text, theme, emoji="1f31f"):
    return dict(type="say", text=text, theme=theme, emoji=emoji)


def chant(key, theme):
    return dict(type="chant", key=key, theme=theme)


def count(n, item, theme, q=False):
    return dict(type="count", n=n, item=item, theme=theme, quiz=q)


def cut(spec):
    spec["cut"] = True
    return spec


RH = {
    "abc1": ["A, B, C, come sing with me,", "letters are as fun as can be!",
             "From A to Z, we know them all,", "letters big and letters small!"],
    "abc2": ["Every letter has a sound,", "letters, letters, all around.",
             "In my name and in my book,", "letters everywhere I look!"],
    "col1": ["Red and yellow, green and blue,", "colours, colours, just for you!",
             "Orange, purple, pink and brown,", "colours all around the town!"],
    "col2": ["Look up high and look down low,", "see the colours of the rainbow.",
             "Paint the sky and paint the sea,", "colour the world with me!"],
    "shp1": ["Circle, square, triangle too,", "shapes are everywhere for you!",
             "Look around and you will see,", "shapes for you and shapes for me!"],
    "shp2": ["Round like a ball, a circle is round,", "four straight sides, a square I found.",
             "Three pointy corners, a triangle, see?", "Come and find the shapes with me!"],
    "ani1": ["Moo says the cow, and quack says the duck,", "the hen in the farmyard goes cluck, cluck, cluck!",
             "Roar says the lion, and hiss says the snake,", "what a lot of noise the animals make!"],
    "ani2": ["Animals big and animals small,", "animals short and animals tall.",
             "On the farm and in the sea,", "wave hello to them with me!"],
    "day1": ["Monday, Tuesday, Wednesday too,", "Thursday, Friday, just for you!",
             "Saturday, Sunday, then we say,", "seven days, hip hip hooray!"],
    "day2": ["Twelve months make up one whole year,", "say them loud so all can hear!",
             "Every month brings something new,", "lots of fun for me and you!"],
}
config.RHYMES.update(RH)

# ================================================================== ALPHABET
ABC = {
    "A": [("1f34e", "apple"), ("1f41c", "ant"), ("1f951", "avocado"), ("1f40a", "alligator")],
    "B": [("26bd", "ball"), ("1f43b", "bear"), ("1f34c", "banana"), ("1f98b", "butterfly")],
    "C": [("1f431", "cat"), ("1f697", "car"), ("1f42e", "cow"), ("1f382", "cake")],
    "D": [("1f436", "dog"), ("1f986", "duck"), ("1f941", "drum"), ("1f42c", "dolphin")],
    "E": [("1f418", "elephant"), ("1f95a", "egg"), ("1f985", "eagle"), ("1f442", "ear")],
    "F": [("1f41f", "fish"), ("1f438", "frog"), ("1f33c", "flower"), ("1f98a", "fox")],
    "G": [("1f410", "goat"), ("1f347", "grapes"), ("1f3b8", "guitar"), ("1f992", "giraffe")],
    "H": [("1f434", "horse"), ("1f3a9", "hat"), ("1f3e0", "house"), ("2764", "heart")],
    "I": [("1f366", "ice cream"), ("1f3dd", "island"), ("1f9ca", "ice"), ("1f994", "itchy hedgehog")],
    "J": [("1f9c3", "juice"), ("1f456", "jeans"), ("1fad9", "jar"), ("1fabc", "jellyfish")],
    "K": [("1fa81", "kite"), ("1f511", "key"), ("1f428", "koala"), ("1f998", "kangaroo")],
    "L": [("1f981", "lion"), ("1f34b", "lemon"), ("1f343", "leaf"), ("1f41e", "ladybug")],
    "M": [("1f435", "monkey"), ("1f319", "moon"), ("1f42d", "mouse"), ("1f344", "mushroom")],
    "N": [("1f443", "nose"), ("1faba", "nest"), ("1f95c", "nuts"), ("1f4d3", "notebook")],
    "O": [("1f989", "owl"), ("1f34a", "orange"), ("1f419", "octopus"), ("1f9c5", "onion")],
    "P": [("1f437", "pig"), ("1f355", "pizza"), ("1f427", "penguin"), ("1f43c", "panda")],
    "Q": [("1f478", "queen"), ("1f986", "quack"), ("2753", "question"), ("1f92b", "quiet")],
    "R": [("1f430", "rabbit"), ("1f308", "rainbow"), ("1f680", "rocket"), ("1f916", "robot")],
    "S": [("1f31e", "sun"), ("2b50", "star"), ("1f40c", "snail"), ("1f9e6", "sock")],
    "T": [("1f42f", "tiger"), ("1f682", "train"), ("1f422", "turtle"), ("1f333", "tree")],
    "U": [("2602", "umbrella"), ("1f984", "unicorn"), ("2b06", "up"), ("1f9a6", "underwater otter")],
    "V": [("1f3bb", "violin"), ("1f690", "van"), ("1f30b", "volcano"), ("1f966", "vegetable")],
    "W": [("1f433", "whale"), ("1f349", "watermelon"), ("231a", "watch"), ("1fab1", "worm")],
    "X": [("1fa7b", "x-ray"), ("1f98a", "fox"), ("1f4e6", "box")],
    "Y": [("1fa80", "yo-yo"), ("1f9f6", "yarn"), ("1f49b", "yellow"), ("1f971", "yawn")],
    "Z": [("1f993", "zebra"), ("1f3ce", "zoom")],
}
ABC["I"] = ABC["I"][:3]
ABC["U"] = ABC["U"][:3]
LETTERS = list(ABC)
AGROUPS = ["ABCDEFG", "HIJKLMN", "OPQRSTU", "VWXYZ"]


def lcol(L):
    return PAL[LETTERS.index(L) % 10]


def lhero(L):
    return T(L + L.lower(), lcol(L))


def isfor(L, w):
    if L == "X" and w in ("fox", "box"):
        return f"X is in {w}."
    if w == "zzz":
        return "Z is for sleepy z z z."
    return f"{L} is for {w}."


def abc_chapter(ci, th):
    P = [cut(say(["Let's learn our A, B, C!", "Let's say the alphabet again!", "Time for more letters!",
                  "Let's find our letters!", "One more time! A, B, C!"][ci % 5], th, "1f524"))]
    leads = ["The letter {L}.", "Big {L}, little {l}.", "Here comes {L}.", "Look! The letter {L}."]
    for gi, grp in enumerate(AGROUPS):
        for L in grp:
            ws = ABC[L]
            ex = [ws[(ci + j) % len(ws)] for j in range(min(3, len(ws)))]
            lead = leads[ci % 4].format(L=L, l=L.lower())
            end = f"{L}! " + ", ".join(w.capitalize() if i == 0 else w for i, (_, w) in enumerate(ex)) + "!"
            s = show(th, lhero(L), f"{L} {L.lower()}", lead,
                     [(E(c), isfor(L, w).rstrip("."), isfor(L, w)) for c, w in ex], end,
                     lead_text=f"{L} {L.lower()}", end_text=", ".join(w for _, w in ex))
            P.append(cut(s) if L == grp[0] else s)
        P.append(line(th, [(T(L, lcol(L)), f"{L}.", None) for L in grp], "Say the letters with me!"))
    P.append(cut(chant("abc1" if ci % 2 == 0 else "abc2", th)))
    P.append(line(th, [(T(L, lcol(L)), f"{L}.", None) for L in LETTERS], "Let's say the whole alphabet!",
                  "We know our A, B, C!"))
    rnd = random.Random(100 + ci)
    order = LETTERS[:]
    rnd.shuffle(order)
    P.append(cut(say("What letter is this?", th, "1f440")))
    for L in order[:13]:
        c, w = ABC[L][(ci + 1) % len(ABC[L])]
        P.append(quiz(th, T(L, lcol(L)), "What letter is this?", f"It's {L}! " + isfor(L, w),
                      a_text=f"{L}!  " + isfor(L, w).rstrip("."), reveal=E(c), label=w))
    P.append(cut(say("Which one starts with the letter?", th, "1f914")))
    for L in order[13:]:
        if L == "X":
            continue
        c, w = ABC[L][ci % len(ABC[L])]
        if w in ("zzz", "zoom", "quack", "quiet", "up", "yellow", "yawn"):
            c, w = ABC[L][0]
        others = [x for x in LETTERS if x not in (L, "X", "Q", "Z", "Y", "U", "I")]
        d = rnd.sample(others, 2)
        opts = [E(c)] + [E(ABC[x][0][0]) for x in d]
        k = rnd.randrange(3)
        opts[0], opts[k] = opts[k], opts[0]
        P.append(pick(th, opts, k, f"Which one starts with {L}?", f"{w.capitalize()}! {w.capitalize()} starts with {L}.",
                      a_text=f"{w.capitalize()} starts with {L}!", label=f"{L} {L.lower()}"))
    return P


# ================================================================== COLOURS
COL = {
    "red": ("#e03131", [("1f34e", "apple"), ("1f353", "strawberry"), ("2764", "heart"), ("1f692", "fire truck"),
                        ("1f345", "tomato"), ("1f352", "cherries")]),
    "orange": ("#f76707", [("1f34a", "orange"), ("1f955", "carrot"), ("1f3c0", "basketball"), ("1f98a", "fox"),
                           ("1f383", "pumpkin"), ("1f9e1", "heart")]),
    "yellow": ("#fcc419", [("1f31e", "sun"), ("1f34c", "banana"), ("1f34b", "lemon"), ("2b50", "star"),
                           ("1f425", "chick"), ("1f9c0", "cheese")]),
    "green": ("#2f9e44", [("1f438", "frog"), ("1f333", "tree"), ("1f966", "broccoli"), ("1f422", "turtle"),
                          ("1f350", "pear"), ("1f40a", "crocodile")]),
    "blue": ("#1c7ed6", [("1f433", "whale"), ("1f499", "heart"), ("1f456", "jeans"), ("1fad0", "blueberries"),
                         ("1f98b", "butterfly"), ("1f4a7", "water drop")]),
    "purple": ("#7950f2", [("1f347", "grapes"), ("1f346", "eggplant"), ("1f49c", "heart"), ("2602", "umbrella"),
                           ("1f52e", "magic ball"), ("1f47e", "monster")]),
    "pink": ("#f06595", [("1f437", "pig"), ("1f338", "flower"), ("1f9a9", "flamingo"), ("1f380", "bow"),
                         ("1f45b", "purse"), ("1f497", "heart")]),
    "brown": ("#8d5524", [("1f43b", "bear"), ("1f36b", "chocolate"), ("1f9f8", "teddy bear"), ("1f330", "nut"),
                          ("1f36a", "cookie"), ("1f90e", "heart")]),
    "black": ("#212529", [("1f5a4", "heart"), ("1f3a9", "hat"), ("1f577", "spider"), ("1f41c", "ant"),
                          ("1f3b1", "ball"), ("1f399", "microphone")]),
    "white": ("#ffffff", [("2601", "cloud"), ("26c4", "snowman"), ("1f95a", "egg"), ("1f95b", "milk"),
                          ("1f411", "sheep"), ("1f90d", "heart")]),
}
CNAMES = list(COL)
MIX = [("red", "yellow", "orange"), ("blue", "yellow", "green"), ("red", "blue", "purple"),
       ("red", "white", "pink"), ("black", "white", "grey"), ("yellow", "red", "orange"),
       ("yellow", "blue", "green"), ("blue", "red", "purple")]
GREY = "#868e96"


def chex(n):
    return GREY if n == "grey" else COL[n][0]


def an(w):
    return "an" if w[0] in "aeiou" else "a"


def plural(w):
    if w in ("cherries", "blueberries", "sheep", "jeans", "grapes", "broccoli", "milk", "chocolate", "cheese"):
        return w
    if w.endswith("y") and w[-2] not in "aeiou":
        return w[:-1] + "ies"
    if w.endswith(("x", "s", "ch")):
        return w + "es"
    if w == "tomato":
        return "tomatoes"
    return w + "s"


def col_phrase(c, w):
    if w in ("cherries", "blueberries", "jeans", "grapes", "broccoli", "milk", "chocolate", "cheese"):
        return f"{c.capitalize()} {w}."
    return f"A{'n' if c[0] in 'aeiou' else ''} {c} {w}."


def col_chapter(ci, th):
    P = [cut(say(["Let's learn our colours!", "Let's see the colours again!", "So many colours!",
                  "Colours are everywhere!", "Let's find more colours!", "One more colour party!"][ci % 6], th, "1f3a8"))]
    leads = ["This is {c}.", "Look! It's {c}.", "Here comes {c}.", "Say hello to {c}."]
    for i, c in enumerate(CNAMES):
        hx, objs = COL[c]
        ex = [objs[(2 * ci + j) % len(objs)] for j in range(3)]
        P.append(show(th, B("blob", hx), c, leads[ci % 4].format(c=c),
                      [(E(code), col_phrase(c, w).rstrip("."), col_phrase(c, w)) for code, w in ex],
                      f"{c.capitalize()}! We love {c}!", lead_text=c.capitalize(), end_text=f"We love {c}!"))
    P.append(cut(line(th, [(B("blob", COL[c][0]), f"{c.capitalize()}.", c) for c in CNAMES], "Say the colours with me!")))
    P.append(chant("col1" if ci % 2 == 0 else "col2", th))
    rnd = random.Random(200 + ci)
    P.append(cut(say("What colour is this?", th, "1f440")))
    order = CNAMES[:]
    rnd.shuffle(order)
    for c in order:
        code, w = COL[c][1][(2 * ci + 3) % 6]
        P.append(quiz(th, E(code), "What colour is this?", f"{c.capitalize()}! " + col_phrase(c, w),
                      a_text=col_phrase(c, w).rstrip("."), reveal=B("blob", COL[c][0]), label=c))
    P.append(cut(say("Let's mix the colours!", th, "1f3a8")))
    for a, b, r in [MIX[(3 * ci + j) % len(MIX)] for j in range(3)]:
        P.append(quiz(th, None, f"{a.capitalize()} and {b} make?", f"{r.capitalize()}! {a.capitalize()} and {b} make {r}.",
                      a_text=f"{a.capitalize()} and {b} make {r}!", reveal=B("blob", chex(r)), label=r, kind="mix",
                      a_col=chex(a), b_col=chex(b), r_col=chex(r)))
    P.append(cut(say("Can you find the colour?", th, "1f914")))
    rnd.shuffle(order)
    for c in order:
        code, w = COL[c][1][(2 * ci + 4) % 6]
        d = rnd.sample([x for x in CNAMES if x != c], 2)
        opts = [E(code)] + [E(COL[x][1][(ci + 1) % 6][0]) for x in d]
        k = rnd.randrange(3)
        opts[0], opts[k] = opts[k], opts[0]
        P.append(pick(th, opts, k, f"Which one is {c}?", f"The {w}! " + col_phrase(c, w),
                      a_text=col_phrase(c, w).rstrip(".") + "!", label=c))
    P.append(cut(say("Let's count the colours!", th, "1f522")))
    for j in range(5):
        c = CNAMES[(ci * 5 + j * 3) % 10]
        code, w = COL[c][1][(ci + j) % 6]
        if w in ("heart", "broccoli", "milk", "chocolate", "cheese", "jeans", "grapes", "cherries", "blueberries", "ball"):
            code, w = COL[c][1][0] if COL[c][1][0][1] != "heart" else COL[c][1][1]
        n = [3, 5, 2, 4, 6, 7, 8, 5, 4, 9][(ci * 3 + j) % 10]
        P.append(count(n, (code, f"{c} {w}", f"{c} {plural(w)}"), th, q=(j % 2 == 1)))
    return P


# ================================================================== SHAPES
SHP = {
    "circle": ("A circle is round.", [("26bd", "The ball is a circle."), ("1f36a", "The cookie is a circle."),
                                      ("1f34a", "The orange is a circle."), ("1fa99", "The coin is a circle.")]),
    "square": ("A square has four sides.", [("1f381", "The present is a square."), ("1f9c7", "The waffle is a square."),
                                            ("1f5bc", "The picture is a square."), ("1fa9f", "The window is a square.")]),
    "triangle": ("A triangle has three sides.", [("1f355", "The pizza slice is a triangle."),
                                                 ("1f9c0", "The cheese is a triangle."),
                                                 ("1f349", "The watermelon slice is a triangle."),
                                                 ("1f4d0", "The ruler is a triangle.")]),
    "rectangle": ("A rectangle has two long sides and two short sides.",
                  [("1f6aa", "The door is a rectangle."), ("1f4d5", "The book is a rectangle."),
                   ("1f36b", "The chocolate is a rectangle."), ("1f4f1", "The phone is a rectangle.")]),
    "star": ("A star has five points.", [("2b50", "A shiny yellow star."), ("1f31f", "A star that glows."),
                                         ("1f320", "A shooting star."), ("1f929", "Stars in your eyes!")]),
    "heart": ("A heart means love.", [("2764", "A red heart."), ("1f49b", "A yellow heart."),
                                      ("1f499", "A blue heart."), ("1f49a", "A green heart.")]),
    "oval": ("An oval looks like an egg.", [("1f95a", "The egg is an oval."), ("1f3c9", "The football is an oval."),
                                            ("1f954", "The potato is an oval."), ("1f95d", "The kiwi is an oval.")]),
    "diamond": ("A diamond has four sides.", [("1fa81", "The kite is a diamond."), ("1f536", "An orange diamond."),
                                              ("1f537", "A blue diamond."), ("2666", "A red diamond.")]),
    "pentagon": ("A pentagon has five sides.", []),
    "hexagon": ("A hexagon has six sides.", [("1f41d", "Bees make hexagons."), ("1f36f", "Honey comes from hexagons."),
                                             ("1f529", "The nut is a hexagon."), ("2744", "A snowflake has six points.")]),
}
SNAMES = list(SHP)
SCOL = dict(zip(SNAMES, ["#1ea7fd", "#ff4d6d", "#2fbf71", "#ff8c1a", "#f2a900", "#ff5ec4", "#7a5cff", "#00b8a9", "#4263eb", "#e8590c"]))
CWORD = {"#ff4d6d": "red", "#ff8c1a": "orange", "#f2a900": "yellow", "#2fbf71": "green", "#1ea7fd": "blue",
         "#7a5cff": "purple", "#ff5ec4": "pink", "#00b8a9": "teal", "#e8590c": "orange", "#4263eb": "blue"}
SIDES = {"square": 4, "triangle": 3, "rectangle": 4, "diamond": 4, "pentagon": 5, "hexagon": 6, "star": 5}


def shp_chapter(ci, th):
    P = [cut(say(["Let's learn our shapes!", "Let's see the shapes again!", "Shapes are everywhere!",
                  "Time for more shapes!", "Let's find the shapes!", "One more shape party!"][ci % 6], th, "1f537"))]
    leads = ["This is {a} {s}.", "Look! {A} {s}.", "Here comes {a} {s}.", "Say hello to the {s}."]
    for i, s in enumerate(SNAMES):
        fact, objs = SHP[s]
        col = PAL[(i + 3 * ci) % 10]
        ex = [(B(s, col), fact.rstrip("."), fact)]
        if objs:
            for j in range(2):
                code, txt = objs[(2 * ci + j) % len(objs)]
                ex.append((E(code), txt.rstrip(".!"), txt))
        else:
            c2, c3 = PAL[(i + 3 * ci + 4) % 10], PAL[(i + 3 * ci + 7) % 10]
            ex += [(B(s, c2), f"A {CWORD[c2]} {s}", f"A {CWORD[c2]} {s}."), (B(s, c3), f"A {CWORD[c3]} {s}", f"A {CWORD[c3]} {s}.")]
        P.append(show(th, B(s, SCOL[s]), s, leads[ci % 4].format(a=an(s), A=an(s).capitalize(), s=s), ex,
                      f"{s.capitalize()}! Well done!", lead_text=s.capitalize(), end_text=s.capitalize() + "!"))
    P.append(cut(line(th, [(B(s, SCOL[s]), f"{s.capitalize()}.", s) for s in SNAMES], "Say the shapes with me!")))
    P.append(chant("shp1" if ci % 2 == 0 else "shp2", th))
    rnd = random.Random(300 + ci)
    order = SNAMES[:]
    rnd.shuffle(order)
    P.append(cut(say("What shape is this?", th, "1f440")))
    for j, s in enumerate(order):
        col = PAL[(j * 3 + ci) % 10]
        P.append(quiz(th, B(s, col), "What shape is this?", f"{an(s).capitalize()} {s}! " + SHP[s][0],
                      a_text=f"{an(s).capitalize()} {s}!", reveal=B(s, col), label=s))
    P.append(cut(say("Can you find the shape?", th, "1f914")))
    rnd.shuffle(order)
    for j, s in enumerate(order):
        d = rnd.sample([x for x in SNAMES if x != s], 2)
        cols = rnd.sample(PAL, 3)
        opts = [B(s, cols[0]), B(d[0], cols[1]), B(d[1], cols[2])]
        k = rnd.randrange(3)
        opts[0], opts[k] = opts[k], opts[0]
        P.append(pick(th, opts, k, f"Which one is the {s}?", f"Here it is! The {s}!", a_text=f"The {s}!", label=s))
    P.append(cut(say("Let's count the sides!", th, "1f522")))
    for s in [x for x in SNAMES if x in SIDES and x != "star"][ci % 2::2] + ["star"][: ci % 2]:
        n = SIDES[s]
        what = "points" if s == "star" else "sides"
        P.append(dict(type="sides", theme=th, shape=s, col=SCOL[s], n=n, what=what,
                      q=f"How many {what} does {an(s)} {s} have?", a=f"{config.word(n).capitalize()} {what}!",
                      voices=[f"How many {what} does {an(s)} {s} have?", f"{config.word(n).capitalize()} {what}!"]
                      + [config.word(k) for k in range(1, n + 1)]))
    P.append(cut(say("Let's count the shapes!", th, "1f522")))
    for j in range(4):
        s = SNAMES[(ci * 4 + j * 3) % 10]
        n = [4, 6, 3, 5, 7, 8, 2, 9][(ci * 3 + j) % 8]
        P.append(count(n, (B(s, PAL[(j * 2 + ci) % 10]), s, s + "s"), th, q=(j % 2 == 1)))
    return P


# ================================================================== ANIMALS
# name, emoji, sound line, sound caption, "who" question, facts [(text, emoji)]
A = lambda name, code, line1, cap, who, facts: dict(name=name, code=code, line1=line1, cap=cap, who=who, facts=facts)
ANI = [
    [A("cow", "1f404", "The cow says moo!", "Moo!", "Who says moo?", [("Cows give us milk.", "1f95b"), ("Cows eat grass.", "1f33f")]),
     A("pig", "1f416", "The pig says oink!", "Oink!", "Who says oink?", [("Pigs love the mud.", "1f4a6"), ("Pigs have curly tails.", "1f43d")]),
     A("sheep", "1f411", "The sheep says baa!", "Baa!", "Who says baa?", [("Sheep give us wool.", "1f9f6"), ("Sheep eat grass.", "1f33f")]),
     A("horse", "1f40e", "The horse says neigh!", "Neigh!", "Who says neigh?", [("Horses run very fast.", "1f4a8"), ("Horses love carrots.", "1f955")]),
     A("duck", "1f986", "The duck says quack!", "Quack!", "Who says quack?", [("Ducks love to swim.", "1f4a7"), ("Ducks have flat feet.", "1f9b6")]),
     A("chicken", "1f414", "The chicken says cluck!", "Cluck!", "Who says cluck?", [("Chickens lay eggs.", "1f95a"), ("Baby chickens are chicks.", "1f425")]),
     A("rooster", "1f413", "The rooster says cock-a-doodle-doo!", "Cock-a-doodle-doo!", "Who wakes up the farm?", [("Roosters wake up early.", "1f305"), ("Roosters have a red comb.", "2764")]),
     A("dog", "1f415", "The dog says woof!", "Woof!", "Who says woof?", [("Dogs wag their tails.", "1f9b4"), ("Dogs love to play ball.", "1f3be")]),
     A("cat", "1f408", "The cat says meow!", "Meow!", "Who says meow?", [("Cats love to nap.", "1f4a4"), ("Cats drink milk.", "1f95b")]),
     A("goat", "1f410", "The goat says maa!", "Maa!", "Who says maa?", [("Goats love to climb.", "26f0"), ("Goats have little horns.", "1f33f")])],
    [A("lion", "1f981", "The lion says roar!", "Roar!", "Who says roar?", [("The lion is the king.", "1f451"), ("Lions have big manes.", "1f31e")]),
     A("elephant", "1f418", "The elephant has a long trunk!", "Long trunk!", "Who has a long trunk?", [("Elephants are very big.", "1f4aa"), ("Elephants love water.", "1f4a6")]),
     A("monkey", "1f412", "The monkey says ooh ooh, ah ah!", "Ooh ooh, ah ah!", "Who says ooh ooh, ah ah?", [("Monkeys love bananas.", "1f34c"), ("Monkeys swing in trees.", "1f334")]),
     A("giraffe", "1f992", "The giraffe has a long neck!", "Long neck!", "Who has a long neck?", [("Giraffes are very tall.", "1f333"), ("Giraffes eat leaves.", "1f343")]),
     A("zebra", "1f993", "The zebra has stripes!", "Stripes!", "Who has black and white stripes?", [("Zebras run in the grass.", "1f33f"), ("Zebras look like stripy horses.", "1f40e")]),
     A("tiger", "1f405", "The tiger says grr!", "Grr!", "Who is orange with stripes?", [("Tigers are big cats.", "1f408"), ("Tigers can swim.", "1f4a7")]),
     A("bear", "1f43b", "The bear says growl!", "Growl!", "Who says growl?", [("Bears love honey.", "1f36f"), ("Bears sleep all winter.", "1f4a4")]),
     A("kangaroo", "1f998", "The kangaroo goes hop, hop, hop!", "Hop, hop, hop!", "Who goes hop, hop, hop?", [("Kangaroos have a pouch.", "1f45c"), ("Kangaroos have big feet.", "1f9b6")]),
     A("snake", "1f40d", "The snake says hiss!", "Hiss!", "Who says hiss?", [("Snakes have no legs.", "1f6ab"), ("Snakes slide on the ground.", "1f33f")]),
     A("owl", "1f989", "The owl says hoo, hoo!", "Hoo, hoo!", "Who says hoo, hoo?", [("Owls wake up at night.", "1f319"), ("Owls have big eyes.", "1f440")])],
    [A("whale", "1f433", "The whale goes splash!", "Splash!", "Who is the biggest in the sea?", [("Whales are very, very big.", "1f30a"), ("Whales blow water up high.", "1f4a6")]),
     A("dolphin", "1f42c", "The dolphin says click, click!", "Click, click!", "Who jumps out of the sea?", [("Dolphins love to jump.", "1f30a"), ("Dolphins are very clever.", "1f31f")]),
     A("octopus", "1f419", "The octopus has eight arms!", "Eight arms!", "Who has eight arms?", [("One, two, three, four, five, six, seven, eight!", "0038_20e3"), ("An octopus can squirt ink.", "1f4a7")]),
     A("crab", "1f980", "The crab goes snap, snap!", "Snap, snap!", "Who goes snap, snap?", [("Crabs walk sideways.", "2194"), ("Crabs live on the beach.", "1f3d6")]),
     A("turtle", "1f422", "The turtle swims slowly!", "Slow and steady!", "Who has a shell on its back?", [("Turtles have a hard shell.", "1f41a"), ("Turtles lay eggs in the sand.", "1f95a")]),
     A("shark", "1f988", "The shark goes chomp!", "Chomp!", "Who has lots of sharp teeth?", [("Sharks have lots of teeth.", "1f9b7"), ("Sharks swim very fast.", "1f4a8")]),
     A("fish", "1f420", "The fish goes blub, blub!", "Blub, blub!", "Who goes blub, blub?", [("Fish swim with their fins.", "1f30a"), ("Fish live in the water.", "1f4a7")]),
     A("seal", "1f9ad", "The seal says arf, arf!", "Arf, arf!", "Who says arf, arf?", [("Seals love to eat fish.", "1f41f"), ("Seals clap their flippers.", "1f44f")]),
     A("penguin", "1f427", "The penguin goes waddle, waddle!", "Waddle, waddle!", "Who goes waddle, waddle?", [("Penguins love the snow.", "2744"), ("Penguins slide on their tummies.", "1f9ca")]),
     A("frog", "1f438", "The frog says ribbit!", "Ribbit!", "Who says ribbit?", [("Frogs jump very high.", "2b06"), ("Frogs live by the pond.", "1f4a7")])],
]
AGRP = [("on the farm", "1f33e"), ("in the wild", "1f334"), ("by the water", "1f30a")]


def ani_chapter(ci, th):
    P = []
    rnd = random.Random(400 + ci)
    leads = ["This is {a} {n}.", "Look! {A} {n}!", "Who is this? It's {a} {n}!", "Say hello to the {n}."]
    ends = ["Hello, {n}!", "Bye bye, {n}!", "We love the {n}!", "Clever {n}!"]
    for gi in range(3):
        g = (gi + ci) % 3
        grp = ANI[g]
        P.append(cut(say(["Let's meet the animals {w}!", "Who lives {w}?", "More animal friends {w}!"][ci % 3].format(w=AGRP[g][0]), th, AGRP[g][1])))
        for a in grp:
            n = a["name"]
            f1 = a["facts"][ci % 2]
            ex = [(E(a["code"]), a["cap"], a["line1"]), (E(f1[1]), f1[0].rstrip(".!"), f1[0])]
            P.append(show(th, E(a["code"]), n, leads[ci % 4].format(a=an(n), A=an(n).capitalize(), n=n), ex,
                          ends[ci % 4].format(n=n), lead_text=n.capitalize(), end_text=ends[ci % 4].format(n=n)))
        P.append(cut(line(th, [(E(a["code"]), a["name"].capitalize() + ".", a["name"]) for a in grp], "Say the animals with me!")))
        if gi == 0:
            P.append(chant("ani1" if ci % 2 == 0 else "ani2", th))
        order = grp[:]
        rnd.shuffle(order)
        P.append(cut(say("Who is it?", th, "1f914")))
        for a in order[:5]:
            P.append(quiz(th, T("?", PAL[5]), a["who"], f"The {a['name']}! " + a["line1"], a_text=f"The {a['name']}!",
                          reveal=E(a["code"]), label=a["name"], after=E(a["code"])))
        for a in order[5:]:
            d = rnd.sample([x for x in grp if x is not a] + ANI[(g + 1) % 3][:4], 2)
            opts = [E(a["code"]), E(d[0]["code"]), E(d[1]["code"])]
            k = rnd.randrange(3)
            opts[0], opts[k] = opts[k], opts[0]
            P.append(pick(th, opts, k, f"Which one is the {a['name']}?", f"Here is the {a['name']}!",
                          a_text=f"The {a['name']}!", label=a["name"]))
        if gi == 1:
            for j in range(3):
                a = ANI[(g + j) % 3][(ci * 3 + j * 4) % 10]
                n = [3, 5, 4, 6, 2, 7][(ci + j) % 6]
                nm = a["name"]
                pl = nm if nm in ("sheep", "fish") else ("octopuses" if nm == "octopus" else nm + "s")
                P.append(count(n, (a["code"], nm, pl), th, q=(j == 1)))
    return P


# ================================================================== DAYS + MONTHS
DAYS = [("Monday", [("we play ball", "26bd"), ("we go to the park", "1f333"), ("we build with blocks", "1f9f1"), ("we ride a bike", "1f6b2")]),
        ("Tuesday", [("we paint a picture", "1f3a8"), ("we read a book", "1f4d6"), ("we sing a song", "1f3b5"), ("we fly a kite", "1fa81")]),
        ("Wednesday", [("we dance", "1f483"), ("we bake a cake", "1f382"), ("we water the plants", "1f331"), ("we play the drum", "1f941")]),
        ("Thursday", [("we go for a walk", "1f45f"), ("we play with teddy", "1f9f8"), ("we eat an apple", "1f34e"), ("we blow bubbles", "1fae7")]),
        ("Friday", [("we splash in puddles", "1f4a6"), ("we draw with crayons", "1f58d"), ("we play with trains", "1f682"), ("we have pizza", "1f355")]),
        ("Saturday", [("we go to the beach", "1f3d6"), ("we visit our friends", "1f46b"), ("we have a picnic", "1f9fa"), ("we go to the zoo", "1f992")]),
        ("Sunday", [("we rest at home", "1f3e0"), ("we hug our family", "1f917"), ("we look at the stars", "2b50"), ("we eat ice cream", "1f366")])]
ORD = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth", "eleventh", "twelfth"]
MONTHS = [("January", [("In January, we say happy new year!", "1f386"), ("January starts the year.", "1f4c5")]),
          ("February", [("February is the shortest month.", "1f4c5"), ("In February, we share hearts.", "1f496")]),
          ("March", [("In March, we march along!", "1f941"), ("In March, we fly kites.", "1fa81")]),
          ("April", [("In April, we hunt for eggs.", "1f95a"), ("In April, we jump in puddles.", "2614")]),
          ("May", [("In May, we hug our mums.", "1f490"), ("In May, we play outside.", "26bd")]),
          ("June", [("June is in the middle of the year.", "1f4c5"), ("In June, we read lots of books.", "1f4da")]),
          ("July", [("In July, we tell stories.", "1f4d6"), ("In July, we sing together.", "1f3b6")]),
          ("August", [("In August, we fly paper planes.", "2708"), ("In August, we paint pictures.", "1f3a8")]),
          ("September", [("In September, we hug our dads.", "1f917"), ("In September, we plant seeds.", "1f331")]),
          ("October", [("In October, we carve pumpkins.", "1f383"), ("In October, we dress up.", "1f3a9")]),
          ("November", [("In November, we say thank you.", "1f64f"), ("In November, we bake pies.", "1f967")]),
          ("December", [("In December, we give presents.", "1f381"), ("December ends the year.", "1f389")])]


def dcol(i):
    return ["#ff4d6d", "#ff8c1a", "#f2a900", "#2fbf71", "#1ea7fd", "#7a5cff", "#ff5ec4"][i % 7]


def day_chapter(ci, th):
    P = [cut(say(["Let's learn the days of the week!", "Let's say the days again!", "Seven days in a week!",
                  "What day is it today?", "Time for the days of the week!", "One more time! The days of the week!"][ci % 6], th, "1f4c5"))]
    for i, (d, acts) in enumerate(DAYS):
        ex = [(T(str(i + 1), dcol(i)), f"{d} is day {i + 1}", f"{d} is the {ORD[i]} day.")] if ci % 2 == 0 else []
        for j in range(2 if ex else 3):
            a, code = acts[(ci + j) % 4]
            ex.append((E(code), f"On {d}, {a}", f"On {d}, {a}."))
        P.append(show(th, T(d[:3], dcol(i)), d, f"{d}.", ex, f"Hooray for {d}!", lead_text=d, end_text=f"Hooray for {d}!"))
    P.append(cut(line(th, [(T(d, dcol(i)), f"{d}.", None) for i, (d, _) in enumerate(DAYS)], "Say the days with me!",
                      "Seven days in a week!")))
    P.append(chant("day1", th))
    P.append(cut(say("What day comes next?", th, "1f914")))
    rnd = random.Random(500 + ci)
    idx = list(range(7))
    rnd.shuffle(idx)
    for i in idx:
        d, nx = DAYS[i][0], DAYS[(i + 1) % 7][0]
        if ci % 2 == 0:
            P.append(quiz(th, T(d, dcol(i)), f"What day comes after {d}?", f"{nx}! {nx} comes after {d}.",
                          a_text=f"{nx} comes after {d}!", reveal=T(nx[:3], dcol(i + 1)), label=nx))
        else:
            P.append(quiz(th, T(nx, dcol(i + 1)), f"What day comes before {nx}?", f"{d}! {d} comes before {nx}.",
                          a_text=f"{d} comes before {nx}!", reveal=T(d[:3], dcol(i)), label=d))
    P.append(cut(say(["Monday to Friday, we learn and play.", "Saturday and Sunday are the weekend!"][ci % 2], th, "1f389")))
    P.append(count(7, ("1f31e", "day", "days"), th, q=(ci % 2 == 1)))
    P.append(cut(say(["Now let's learn the months of the year!", "Let's say the months again!", "Twelve months in a year!"][ci % 3], th, "1f4c5")))
    for i, (m, facts) in enumerate(MONTHS):
        ex = [(T(str(i + 1), PAL[i % 10]), f"{m} is month {i + 1}", f"{m} is the {ORD[i]} month."),
              (E(facts[ci % 2][1]), facts[ci % 2][0].rstrip(".!"), facts[ci % 2][0])]
        P.append(show(th, T(m[:3], PAL[i % 10]), m, f"{m}.", ex, f"Hello, {m}!", lead_text=m, end_text=f"Hello, {m}!"))
    P.append(cut(line(th, [(T(m, PAL[i % 10]), f"{m}.", None) for i, (m, _) in enumerate(MONTHS)], "Say the months with me!",
                      "Twelve months in a year!")))
    P.append(chant("day2", th))
    P.append(cut(say("What month comes next?", th, "1f914")))
    idx = list(range(12))
    rnd.shuffle(idx)
    for i in idx[:6]:
        m, nx = MONTHS[i][0], MONTHS[(i + 1) % 12][0]
        P.append(quiz(th, T(m, PAL[i % 10]), f"What month comes after {m}?", f"{nx}! {nx} comes after {m}.",
                      a_text=f"{nx} comes after {m}!", reveal=T(nx[:3], PAL[(i + 1) % 10]), label=nx))
    return P


# ================================================================== registry
TOPICS = {
    "alphabet": dict(slug="abc-alphabet", title="Learn the ABC!", short="A B C", chapter=abc_chapter,
                     hello="Let's learn the alphabet!", bye="Great job with your letters!", bye_text="Great letters!",
                     row=[T(c, PAL[i]) for i, c in enumerate("ABCDE")],
                     corners=["1f34e", "1f43b", "1f431", "1f436"]),
    "colours": dict(slug="colours", title="Learn Colours!", short="Colours", chapter=col_chapter,
                    hello="Let's learn our colours!", bye="Great job with your colours!", bye_text="Great colours!",
                    row=[B("blob", COL[c][0]) for c in ("red", "yellow", "green", "blue", "purple")],
                    corners=["1f308", "1f3a8", "1f34e", "1f438"]),
    "shapes": dict(slug="shapes", title="Learn Shapes!", short="Shapes", chapter=shp_chapter,
                   hello="Let's learn our shapes!", bye="Great job with your shapes!", bye_text="Great shapes!",
                   row=[B(s, SCOL[s]) for s in ("circle", "square", "triangle", "star", "heart")],
                   corners=["26bd", "1f381", "1f355", "1fa81"]),
    "animals": dict(slug="animals", title="Animal Friends!", short="Animals", chapter=ani_chapter,
                    hello="Let's meet the animals!", bye="Great job, animal friends!", bye_text="Great job!",
                    row=[E(c) for c in ("1f404", "1f981", "1f433", "1f412", "1f427")],
                    corners=["1f986", "1f418", "1f438", "1f422"]),
    "days": dict(slug="days-and-months", title="Days & Months!", short="Days", chapter=day_chapter,
                 hello="Let's learn the days and the months!", bye="Great job with your days and months!", bye_text="Great job!",
                 row=[T(d, dcol(i)) for i, d in enumerate(("Mon", "Tue", "Wed", "Thu", "Fri"))],
                 corners=["1f4c5", "1f31e", "1f319", "2b50"]),
}


def programme(topic, chapters=8):
    tp = TOPICS[topic]
    P = [dict(type="lintro", theme="meadow", topic=topic, voices=["Hello, little friends!", tp["hello"]])]
    for ci in range(chapters):
        P += tp["chapter"](ci, THEMES[ci % 5])
    return P


def outro(topic):
    tp = TOPICS[topic]
    return dict(type="loutro", theme="night", topic=topic, voices=[tp["bye"], "See you next time! Bye bye!"])


def voices(spec):
    return spec["voices"] if "voices" in spec else config.phrases_for(spec)


def heroes(spec):
    out = []
    def walk(x):
        if isinstance(x, tuple) and x and x[0] == "e" and len(x) == 2 and isinstance(x[1], str):
            out.append(x[1])
        elif isinstance(x, (list, tuple)):
            for y in x:
                walk(y)
        elif isinstance(x, dict):
            for y in x.values():
                walk(y)
    walk(spec)
    if spec["type"] == "say":
        out.append(spec["emoji"])
    if spec["type"] == "count" and isinstance(spec["item"][0], str):
        out.append(spec["item"][0])
    if spec["type"] in ("lintro",):
        out += TOPICS[spec["topic"]]["corners"]
    return out
