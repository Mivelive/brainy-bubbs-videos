"""Bubbs & Friends: Nursery Rhymes Vol. 2.
Built from what performs best on the channel: classic nursery rhymes as self-contained 1-3 minute songs (the top YouTube
single-song videos) plus quick "say it before Bubbs does" questions between songs (the top Instagram format).
Six classic rhymes we hadn't made yet, each with one classic verse and silly Bubbs & Friends verses."""
import show
from show import Song
import bfx
from bfx import FastTalk, FastGame, QuickTitle
import ep10  # noqa: F401  (places + emoji)
from ep1 import FRERE, FRERE_CH, LONDON, LONDON_CH, TWINKLE, TWINKLE_CH

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-nursery-rhymes-vol-2"
EMOJI = sorted(set(ep10.EMOJI + ["1f411", "1f404", "1f414", "1f95a", "1f95b", "1f9f6", "1f6cf", "1f514", "1f373", "1f309", "1f9f1", "1f36a",
                                 "1f967", "1f9c1", "1f327", "2600", "2602", "1f308", "1f44d", "1f45f", "1f576", "1f3d6", "1f9b6", "1f9b5", "1f6aa", "1f41d", "1f9b4",
                                 "1f415", "1f3e0", "1f3b5", "1f634", "1f430", "1f425", "1f422", "1f535", "1f34e", "1f382"]))

# ---------------------------------------------------------------- melodies (public domain tunes)
BAA = ("C4 C4 G4 G4 | A4:.5 A4:.5 A4:.5 A4:.5 G4:2 | F4 F4 E4 E4 | D4 D4 C4:2 | "
       "G4 G4:.5 G4:.5 F4 F4 | E4:.5 E4:.5 E4:.5 E4:.5 D4:2 | G4 G4:.5 G4:.5 F4:.5 F4:.5 F4 | E4:.5 E4:.5 E4:.5 E4:.5 D4:2 | "
       "C4 C4 G4 G4 | A4:.5 A4:.5 A4:.5 A4:.5 G4:2 | F4 F4 E4 E4 | D4 D4 C4:2")
BAA_CH = ["C", "F/C", "F/C", "G/C", "C/F", "C/G", "C/F", "C/G", "C", "F/C", "F/C", "G/C"]
BUNS = "E4 D4 C4:2 | E4 D4 C4:2 | C4:.5 C4:.5 C4:.5 C4:.5 D4:.5 D4:.5 D4:.5 D4:.5 | E4 D4 C4:2"
BUNS_CH = ["C", "C", "F/G", "C"]
RAIN = "G4 E4 G4:.5 G4:.5 E4 | G4:.5 G4:.5 E4:.5 E4:.5 A4:.5 G4:.5 E4 | G4:.5 G4:.5 E4 A4:.5 G4:.5 E4 | G4 E4 G4:.5 G4:.5 E4"
RAIN_CH = ["C", "C", "F/C", "C"]
OLDMAN = ("G4 E4 G4:2 | G4 E4 G4:2 | A4 G4 F4 E4 | D4:.5 E4:.5 F4:2 r | E4:.5 F4:.5 G4 C4:.5 C4:.5 C4:.5 C4:.5 | "
          "C4:.5 D4:.5 E4:.5 F4:.5 G4:2 | G4 D4:.5 D4:.5 F4 E4:.5 D4:.5 | C4:3 r")
OLDMAN_CH = ["C", "C", "F", "G", "C", "C", "G", "C"]

S = []


def T(bg, *ls):
    S.append(FastTalk(bg, list(ls)))


def G(bg, asker, q, opts, ans, who, a, show_=None):
    S.append(FastGame(bg, (asker, q), opts, ans, (who, a), show_))


def SONG(*a, **k):
    k.setdefault("gap", 2)
    S.append(Song(*a, **k))


def baa(lead, a1, a2, b, l3a, l3b, l4a, l4b, code):
    """Baa baa black sheep: a1+a2 = 9 syllables, b = 7, l3a/l3b = 5/5, l4a = 6, l4b = 5."""
    return dict(feat=code, lines=[(lead, f"{a1} {a2}"), ("all", b), (lead, l3a), (lead, l3b), (lead, l4a), (lead, l4b),
                                  ("all", f"{a1} {a2}"), ("all", b)])


def sleeping(lead, q, who, bells, hit):
    """Are you sleeping: q = 4 syllables, who = 3, bells = 6, then three hits."""
    return dict(lines=[("all", q), ("all", q.lower()), ("all", who), ("all", who.lower()), (lead, bells), (lead, bells.lower()),
                       ("all", f"*{hit} *{hit} *{hit}"), ("all", f"*{hit} *{hit} *{hit}")], move="sway")


def bridge(lead, a, b, code, end="my fair la-dy"):
    """London Bridge: a = 4 syllables, b = 3, end = 4."""
    return dict(feat=code, lines=[(lead, a + " " + b), ("all", b), ("all", b), (lead, (a + " " + b).lower()), ("all", end)])


def buns(lead, w, mid, code):
    """Hot cross buns: w = 3 syllables, mid = 8."""
    return dict(feat=code, lines=[(lead, w), ("all", w.lower()), (lead, mid), ("all", w.lower())])


def rain(lead, a, b, c, code):
    """Rain rain go away: a = 5 syllables, b = 7, c = 6, then a again."""
    return dict(feat=code, lines=[("all", a), (lead, b), (lead, c), ("all", a.lower())])


def oldman(lead, n, thing, code):
    """This old man: n = 1 syllable number, thing = 1 syllable rhyme."""
    return dict(feat=code, many=(code, {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}[n]),
                lines=[(lead, "This old man"), (lead, f"he played {n}"), (lead, f"he played knick-knack on my {thing}"),
                       ("all", "with a knick-knack pad-dy-whack"), ("all", "give a dog a bone"), ("all", "this old man came roll-ing home")])


def episode():
    S.clear()
    # ---------------------------------------------------------------- hook
    T("farm", ("pip", "Baa! Who says baa? A fluffy sheep!", "1f411", "ask"))
    qt = QuickTitle(SHOW, 0, "Nursery Rhymes!")
    qt.bgname = "farm"
    S.append(qt)

    # ---------------------------------------------------------------- 1. Baa Baa Black Sheep
    T("farm", ("momo", "Let's ask the sheep for some wool!", "1f9f6"))
    SONG("Baa Baa Black Sheep", "farm", 104, BAA, BAA_CH,
         [baa("bubbs", "Baa baa black sheep", "have you an-y wool", "yes sir yes sir three bags full",
              "one for the mas-ter", "and one for the dame", "one for the lit-tle boy", "who lives down the lane", "1f411"),
          baa("momo", "Moo moo brown cow", "have you an-y milk", "yes sir yes sir three jugs full",
              "one for the kit-ten", "and one for the pup", "one for the tur-tle Tuck", "who drinks it all up", "1f404"),
          baa("pip", "Cluck cluck red hen", "have you an-y eggs", "yes ma'am yes ma'am three eggs here",
              "one for the break-fast", "and one for the cake", "one for the hun-gry Pip", "who's al-ways a-wake", "1f414")],
         lead_col="#2f9e44", groove=True)
    G("farm", "tuck", "Who gives us wool?", ["1f411", "1f404", "1f414"], 0, "pip", "The sheep! Baa! The sheep gives wool!")
    G("farm", "bubbs", "Who gives us milk?", ["1f414", "1f404", "1f411"], 1, "momo", "The cow! Moo! The cow gives milk!")
    G("farm", "momo", "Who gives us eggs?", ["1f404", "1f411", "1f414"], 2, "tuck", "The hen. Cluck cluck. The hen gives eggs.")

    # ---------------------------------------------------------------- 2. Are You Sleeping
    T("night", ("pip", "Shh! Tuck is still asleep! Let's wake him up with a song!", "1f634", "ask"))
    SONG("Are You Sleeping, Little Tuck?", "night", 100, FRERE, FRERE_CH,
         [sleeping("pip", "Are you sleep-ing", "Lit-tle Tuck", "morn-ing bells are ring-ing", "dong"),
          sleeping("momo", "Are you hun-gry", "Lit-tle Pip", "break-fast time is read-y", "pop"),
          sleeping("bubbs", "Are you read-y", "Mo-mo bun", "wig-gle wig-gle wig-gle", "boing")],
         lead_col="#7048e8")
    T("playroom", ("tuck", "I'm awake. Mostly. Good morning, friends.", "1f634", "laugh"))
    G("playroom", "bubbs", "What do we eat in the morning?", ["1f373", "1f382", "1f319"], 0, "pip", "Breakfast! Yum! Breakfast in the morning!")

    # ---------------------------------------------------------------- 3. London Bridge
    T("road", ("momo", "Oh no! The bridge is wobbly! Let's fix it!", "1f309", "bonk"))
    SONG("London Bridge Is Falling Down", "road", 112, LONDON, LONDON_CH,
         [bridge("momo", "Lon-don Bridge is", "fall-ing down", "1f309"),
          bridge("bubbs", "Build it up with", "blocks and bricks", "1f9f1"),
          bridge("tuck", "Tuck is walk-ing", "ve-ry slow", "1f422", "mind the gap now"),
          bridge("pip", "Now the bridge is", "big and strong", "1f44d")],
         tr=3, lead_col="#e8590c", groove=True)
    G("road", "tuck", "How many bricks?", ["t:5", "t:2", "t:8"], 0, "momo", "Five bricks! Five! A strong bridge!", ("1f9f1", 5))

    # ---------------------------------------------------------------- 4. Hot Cross Buns (counting)
    T("picnic", ("tuck", "Something smells yummy. Buns. I love buns.", "1f9c1"))
    SONG("Hot Cross Buns", "picnic", 108, BUNS, BUNS_CH,
         [buns("bubbs", "Hot cross buns", "one a pen-ny two a pen-ny", "1f9c1"),
          buns("momo", "Yum-my cakes", "one for Pip and one for Mo-mo", "1f9c1"),
          buns("pip", "Count the buns", "one two three four five six sev-en", "1f9c1"),
          buns("tuck", "Ap-ple pie", "Tuck ate all of it al-read-y", "1f967")],
         tr=5, lead_col="#f08c00", groove=True)
    G("picnic", "pip", "Who ate all the pie?", ["1f422", "1f425", "1f430"], 0, "bubbs", "Tuck did! Silly Tuck! Ha ha!")
    G("picnic", "momo", "How many buns?", ["t:7", "t:3", "t:10"], 0, "pip", "Seven buns! Seven! Yum!", ("1f9c1", 7))

    # ---------------------------------------------------------------- 5. Rain Rain Go Away
    T("pond", ("pip", "Drip drop! It's raining! But I want to play outside!", "1f327", "ask"))
    SONG("Rain Rain Go Away", "pond", 104, RAIN, RAIN_CH,
         [rain("pip", "Rain rain go a-way", "come a-gain an-oth-er day", "lit-tle Pip wants to play", "1f327"),
          rain("momo", "Rain rain go a-way", "come a-gain an-oth-er day", "all the friends want to play", "2602"),
          rain("bubbs", "Sun sun come and stay", "shine up-on us all the day", "let's go out-side and play", "2600")],
         tr=4, lead_col="#1c7ed6")
    T("meadow", ("momo", "The sun came out! And look, a rainbow!", "1f308", "jump"))
    G("meadow", "bubbs", "What do we need in the rain?", ["2602", "1f576", "1f3d6"], 0, "tuck", "An umbrella. Keeps you dry. Like my shell.")

    # ---------------------------------------------------------------- 6. This Old Man (counting 1-5)
    T("playroom", ("bubbs", "Counting song! Hold up your fingers! Let's count to five!", None, "ask"))
    SONG("This Old Man", "playroom", 116, OLDMAN, OLDMAN_CH,
         [oldman("bubbs", "one", "thumb", "1f44d"), oldman("pip", "two", "shoe", "1f45f"), oldman("momo", "three", "knee", "1f9b5"),
          oldman("tuck", "four", "door", "1f6aa"), oldman("all", "five", "hive", "1f41d")],
         tr=4, lead_col="#ae3ec9", groove=True)
    G("playroom", "pip", "He played one on my...?", ["1f44d", "1f6aa", "1f41d"], 0, "momo", "Thumb! One on my thumb!")
    G("playroom", "tuck", "He played two on my...?", ["1f45f", "1f44d", "1f9b5"], 0, "bubbs", "Shoe! Two on my shoe!")

    # ---------------------------------------------------------------- bye
    T("sunset", ("pip", "Which song was your favourite? Sing it again with a grown-up!", "1f3b5", "ask"))
    S.append(show.Card("sunset", "See You Next Time!", "More Bubbs & Friends songs coming soon",
                       ("bubbs", "Bye bye! Sing with us again soon!")))
    return bfx.same_place_cuts(list(S))
