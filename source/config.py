"""Shared configuration: timing grid, item pools, programme (scene list)."""
import math, os

ROOT = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, "assets")
BUILD = os.path.join(ROOT, "build")
OUT = os.path.join(ROOT, "out")

W, H, FPS = 1920, 1080, 30
BPM = int(os.environ.get("BPM", 100))
DANCE = os.environ.get("DANCE") == "1"
BEAT = 60.0 / BPM          # 0.6 s
BAR = 4 * BEAT             # 2.4 s
SR = 48000

ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
        "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen",
        "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]


def word(n):
    if n < 20:
        return ONES[n]
    if n == 1000:
        return "one thousand"
    if n >= 100:
        h, r = divmod(n, 100)
        return ONES[h] + " hundred" + (" and " + word(r) if r else "")
    t, o = divmod(n, 10)
    return TENS[t] + ("-" + ONES[o] if o else "")


# (emoji codepoint file stem, singular, plural)
I = lambda c, s, p=None: (c, s, p or s + "s")
SETS = {
    "garden": [I("1f31e", "sun"), I("1f986", "duck"), I("1f34e", "apple"), I("1f388", "balloon"),
               I("2b50", "star"), I("1f41f", "fish", "fish"), I("1f98b", "butterfly", "butterflies"),
               I("1f697", "car"), I("1f33c", "flower"), I("1f41e", "ladybug")],
    "animals": [I("1f981", "lion"), I("1f435", "monkey"), I("1f437", "pig"), I("1f42e", "cow"),
                I("1f436", "puppy", "puppies"), I("1f431", "kitten"), I("1f430", "bunny", "bunnies"),
                I("1f425", "chick"), I("1f989", "owl"), I("1f418", "elephant")],
    "food": [I("1f349", "watermelon"), I("1f350", "pear"), I("1f34a", "orange"), I("1f955", "carrot"),
             I("1f352", "cherry", "cherries"), I("1f34b", "lemon"), I("1f347", "grape"),
             I("1f369", "donut"), I("1f355", "pizza"), I("1f366", "ice cream")],
    "sea": [I("1f433", "whale"), I("1f42c", "dolphin"), I("1f419", "octopus", "octopuses"),
            I("1f980", "crab"), I("1f41a", "shell"), I("1f420", "fish", "fish"), I("1f9ad", "seal"),
            I("1f422", "turtle"), I("1f421", "puffer fish", "puffer fish"), I("1f990", "shrimp", "shrimp")],
    "toys": [I("1f9f8", "teddy bear"), I("1f941", "drum"), I("26bd", "ball"), I("1fa81", "kite"),
             I("1f3b8", "guitar"), I("1f381", "present"), I("1f451", "crown"), I("1f514", "bell"),
             I("1f511", "key"), I("1f9e6", "sock")],
    "farm": [I("1f434", "horse"), I("1f411", "sheep", "sheep"), I("1f414", "chicken"), I("1f410", "goat"),
             I("1f95a", "egg"), I("1f33d", "corn", "corn"), I("1f344", "mushroom"), I("1f41d", "bee"),
             I("1f345", "tomato", "tomatoes"), I("1f33b", "sunflower")],
    "teens1": [I("1f34c", "banana"), I("1f438", "frog"), I("1f9c1", "cupcake"), I("1f41d", "bee"),
               I("1f353", "strawberry", "strawberries"), I("1f422", "turtle"), I("2764", "heart"),
               I("1f680", "rocket"), I("1f36a", "cookie"), I("1f427", "penguin")],
    "teens2": [I("1f682", "train"), I("1f68c", "bus", "buses"), I("26f5", "boat"), I("2708", "plane"),
               I("1f6b2", "bike"), I("1f69c", "tractor"), I("1f69a", "truck"), I("1f681", "helicopter"),
               I("1f697", "car"), I("1f692", "fire truck")],
    "teens3": [I("1f98a", "fox", "foxes"), I("1f43b", "bear"), I("1f43c", "panda"), I("1f428", "koala"),
               I("1f42f", "tiger"), I("1f992", "giraffe"), I("1f993", "zebra"), I("1f99c", "parrot"),
               I("1f40c", "snail"), I("1f42d", "mouse", "mice")],
}
DECOR = ["1f440", "1f3b5", "1f44b", "1f319", "2601", "1f389", "2728", "1f44f", "1f31f", "1f308"]

PRAISE = ["Great counting!", "Yay! Well done!", "You did it!", "Super job!", "Hooray!",
          "Wonderful!", "Clever you!", "Fantastic!"]

RHYMES = {
    "r1": ["One, two, three, four, five,", "counting makes us come alive!",
           "Six, seven, eight, nine, ten,", "let's all count them once again!"],
    "r2": ["Count the stars up in the sky,", "count the birds as they fly by.",
           "Count your fingers, count your toes,", "counting everywhere we go!"],
    "r3": ["Eleven, twelve, let's count some more,", "thirteen, fourteen, numbers galore!",
           "Fifteen, sixteen, nearly there,", "seventeen, eighteen, wave in the air!",
           "Nineteen, twenty, that's the end,", "give a clap, my counting friend!"],
    "r4": ["Big numbers, small numbers,", "numbers all around,",
           "let's count them up,", "and let's count them down!"],
}


def count_round(setname, start, theme, quiz_idx=()):
    out = []
    for k, item in enumerate(SETS[setname]):
        n = start + k
        out.append(dict(type="count", n=n, item=item, theme=theme, quiz=(k in quiz_idx)))
    return out


def quiz_round(setname, numbers, theme):
    items = SETS[setname]
    return [dict(type="count", n=n, item=items[(n * 3 + j) % len(items)], theme=theme, quiz=True)
            for j, n in enumerate(numbers)]


def programme():
    P = []
    say = lambda text, theme, emoji="1f31f": P.append(dict(type="say", text=text, theme=theme, emoji=emoji))
    # ---------------- Chapter 1: meadow ----------------
    t = "meadow"
    P.append(dict(type="intro", theme=t))
    P += count_round("garden", 1, t)
    P.append(dict(type="chant", key="r1", theme=t))
    P.append(dict(type="parade", lo=1, hi=10, theme=t))
    P += count_round("animals", 1, t)
    P.append(dict(type="rocket", theme="night"))
    say("Now let's count some bigger numbers!", t)
    P += count_round("teens1", 11, t)
    P.append(dict(type="parade", lo=11, hi=20, theme=t))
    P.append(dict(type="grid", lo=1, hi=50, theme=t, lead="Let's count all the way to fifty!",
                  end="We counted to fifty! Hooray!"))
    # ---------------- Chapter 2: ocean ----------------
    t = "ocean"
    say("Let's count under the sea!", t, "1f420")
    P += count_round("sea", 1, t)
    P.append(dict(type="chant", key="r2", theme=t))
    say("How many can you see?", t, "1f440")
    P += quiz_round("food", [3, 5, 2, 6, 4, 8, 7, 10, 9], t)
    P.append(dict(type="rocket", theme="night"))
    P += count_round("teens2", 11, t)
    P.append(dict(type="chant", key="r3", theme=t))
    P.append(dict(type="grid", lo=51, hi=100, theme=t, lead="Let's keep counting! Fifty-one to one hundred!",
                  end="We counted to one hundred! Amazing!"))
    P.append(dict(type="tens", theme=t))
    # ---------------- Chapter 3: sunset ----------------
    t = "sunset"
    say("Let's count yummy food!", t, "1f34e")
    P += count_round("food", 1, t)
    P.append(dict(type="parade", lo=1, hi=10, theme=t))
    say("How many can you see?", t, "1f440")
    P += quiz_round("animals", [4, 2, 7, 5, 9, 3, 6, 10, 8], t)
    P.append(dict(type="chant", key="r4", theme=t))
    P += count_round("teens3", 11, t)
    P.append(dict(type="parade", lo=11, hi=20, theme=t))
    P.append(dict(type="rocket", theme="night"))
    P.append(dict(type="grid", lo=1, hi=100, theme=t, lead="Let's count all the way to one hundred!",
                  end="We counted to one hundred! Amazing!"))
    # ---------------- Chapter 4: candy ----------------
    t = "candy"
    say("Let's count our toys!", t, "1f9f8")
    P += count_round("toys", 1, t)
    P.append(dict(type="chant", key="r1", theme=t))
    P += count_round("farm", 1, t)
    P.append(dict(type="parade", lo=1, hi=10, theme=t))
    P += count_round("teens2", 11, t)
    P.append(dict(type="parade", lo=11, hi=20, theme=t))
    P += count_round("animals", 1, t)
    say("How many can you see?", t, "1f440")
    P += quiz_round("garden", [5, 3, 8, 6, 10, 12, 15], t)
    P.append(dict(type="tens", theme=t))
    P.append(dict(type="chant", key="r2", theme=t))
    P += count_round("teens1", 11, t, quiz_idx=(1, 4, 7))
    P.append(dict(type="rocket", theme="night"))
    P.append(dict(type="grid", lo=1, hi=100, theme="night", lead="One last time! Let's count to one hundred!",
                  end="We counted to one hundred! Amazing!"))
    P.append(dict(type="outro", theme="night"))
    return P


def phrases_for(spec):
    """All spoken phrases a scene needs -> list of text."""
    ty = spec["type"]
    if ty == "intro":
        return ["Hello, little friends!", "Let's count together!"]
    if ty == "outro":
        return ["Great counting, everyone!", "See you next time! Bye bye!"]
    if ty == "say":
        return [spec["text"]]
    if ty == "count":
        n, (_, s, p) = spec["n"], spec["item"]
        name = s if n == 1 else p
        out = [word(i) for i in range(1, n + 1)]
        out += [f"{word(n).capitalize()} {name}!"] + PRAISE
        if spec["quiz"]:
            out += [f"How many {p}?", "Let's count!"]
        return out
    if ty == "parade":
        return [f"Let's count from {word(spec['lo'])} to {word(spec['hi'])}!", "Hooray!"] + \
               [word(i) for i in range(spec["lo"], spec["hi"] + 1)]
    if ty == "grid":
        return [spec["lead"], spec["end"]] + [word(i) for i in range(spec["lo"], spec["hi"] + 1)]
    if ty == "tens":
        return ["Now let's count by tens!", "Counting by tens is fun!"] + [word(i) for i in range(10, 101, 10)]
    if ty == "rocket":
        return ["Let's count backwards! Ready?", "Blast off!"] + [word(i) for i in range(1, 11)]
    if ty == "chant":
        return list(RHYMES[spec["key"]])
    return []


def clip_text(key):
    """Text fed to TTS for a phrase key. Bare numbers get a full stop for clean intonation."""
    if key in NUMSET:
        return key.capitalize() + "."
    return key


def clip_file(key):
    import hashlib
    return os.path.join(BUILD, "voice", hashlib.md5(key.encode()).hexdigest()[:12] + ".wav")


def all_emoji():
    s = set(DECOR)
    for v in SETS.values():
        s |= {c for c, _, _ in v}
    return sorted(s)


NUMSET = {word(i) for i in range(0, 1001)}
MASCOTS = ["1f981", "1f435", "1f427", "1f438", "1f430", "1f418", "1f98a", "1f43c", "1f989", "1f9f8"]
K_THEMES = ["meadow", "ocean", "sunset", "candy", "night"] * 2
K_EXTRA = ["Let's dance and count to one thousand!", "Dance break!", "Let's count all the way to one thousand!", "Great counting!", "Let's keep counting!", "Wow!",
           "One thousand! We did it!", "Hello, little friends!", "Let's count together!",
           "Great counting, everyone!", "See you next time! Bye bye!", "You are a counting superstar!"]

if DANCE:
    K_THEMES = ["disco", "ocean", "candy", "sunset", "night"] * 2
