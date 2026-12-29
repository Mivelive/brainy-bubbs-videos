"""Bubbs & Friends, Episode 13: Bubbs' Busy Day! (about 1 hour).

A whole day of routine songs, from waking up to bedtime: stretch, brush teeth, get dressed, breakfast, wash hands,
the park, tidy up, bath time and goodnight. Research behind it: the biggest preschool channels build short songs
around everyday routines (parents use them to help with real routines), our own best videos are classic nursery
rhymes and "say it before Bubbs" quizzes, and the new v2 voices and motion (bfx2) sound and move more naturally.
New places: bedroom, bathroom, kitchen. Running gag: Tuck keeps doing things the silly way (sock on his head,
toothbrush in his ear) and the viewer gets to say the right way."""
import show
from show import Song
import bfx
import bfx2
from bfx2 import MoveTalk, MoveGame
from bfx import QuickTitle
import nr2  # noqa: F401  (places, emoji, nursery tunes)
import home13  # noqa: F401  (bedroom, bathroom, kitchen)
from nr2 import BAA, BAA_CH, BUNS, BUNS_CH, RAIN, RAIN_CH, baa, sleeping, bridge, buns, rain
from ep10 import NOOD
from ep7 import colour
from ep12 import ITSY, ITSY_CH, itsy, oldman
from nr2 import OLDMAN, OLDMAN_CH
from ep1 import (where, busverse, macverse, tenverse, FRERE, FRERE_CH, WHEELS, WHEELS_CH, TEN, TEN_CH, LONDON, LONDON_CH,
                 OLDMAC, OLDMAC_CH, MARY, MARY_CH, TWINKLE, TWINKLE_CH)
from ep3 import (HAPPY, HAPPY_CH, MONKEYS, MONKEYS_CH, HEAD, HEAD_CH, ROW, ROW_CH, NOODLE, NOODLE_CH,
                 happy, monkeys, head, bingo, hickory, HICKORY, HICKORY_CH, BINGO, BINGO_CH)

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep13-bubbs-busy-day"
EMOJI = sorted(set(nr2.EMOJI + [
    "2600", "23f0", "1f305", "1f971", "1faa5", "1f9fc", "1f4a7", "1fae7", "1f9e6", "1f455", "1f45f", "1f9e2", "1f456", "1f457",
    "1f95e", "1f34c", "1f95b", "1f963", "1f353", "1f347", "1f34e", "1f95a", "1f404", "1f414", "1f41d", "1f36f", "1f9c1", "1f96a",
    "1f68c", "1f6de", "1f436", "1f431", "1f434", "1f986", "1f411", "1f437", "1f9a2", "1f327", "1f308", "1f577", "1f9f8", "1f9f1",
    "1f9e9", "1f4d6", "1f6c1", "1f6bf", "1f319", "2b50", "1f6cf", "1f4a4", "1f60a", "1f44b", "1f44f", "1f443", "1f9b6", "1f442",
    "1f412", "1f33c", "1f41e", "1f98b", "1f33b", "26bd", "1f381", "1f53a", "1f7e2", "1f7e5", "2764", "1f3b5", "1f388", "1f6dd",
    "1f9fa", "1f3c0", "1f570", "1f42d", "1f524", "1f44d", "1f9b5", "1f6aa", "1f955", "1f648", "1f923", "1f963", "1f6b2", "1f697", "1f4d5", "1f9f4", "1f45a", "1f9e4", "1f4a6", "1f30a", "1f41f", "1f438", "1f6a3", "26f5"]))

MULBERRY = "C4:.75 C4:.25 C4:.5 E4:.5 G4:.75 G4:.25 E4:.5 C4:.5 | D4 B3 G3:2 | E4 C4 C4:2 | " \
           "C4:.75 C4:.25 C4:.5 E4:.5 G4:.75 G4:.25 E4:.5 C4:.5 | D4:.5 D4:.5 G3:.5 B3:.5 D4:2 | B3 C4:2 r"
MULBERRY_CH = ["C", "G", "C", "C", "G", "C"]

S = []


def T(bg, *ls):
    S.append(MoveTalk(bg, list(ls)))


def G(bg, asker, q, opts, ans, who, a, show_=None):
    S.append(MoveGame(bg, (asker, q), opts, ans, (who, a), show_))


def SONG(*a, **k):
    k.setdefault("gap", 2)
    S.append(Song(*a, **k))


def mul(lead, act, end, code, move=None):
    """This is the way we ___: act = 3 syllables, end = 7."""
    return dict(feat=code, move=move, lines=[(lead, f"This is the way we {act}"), ("all", act), ("all", act),
                                             (lead, f"this is the way we {act}"), ("all", end)])


def rowv(lead, l1, l2, l3, l4, code, move=None):
    """Row row row your boat tune: 5 / 5 / 12 / 5 syllables."""
    return dict(feat=code, move=move, lines=[("all", l1), (lead, l2), ("all", l3), (lead, l4)])


def tidy(lead, a, b, c, hit="pop", end="clean clean clean"):
    """Frere Jacques tune: a = 4 syllables, b = 3, c = 6, then three hits and 3 syllables."""
    return dict(lines=[("all", a), ("all", a.lower()), (lead, b), (lead, b.lower()), ("all", c), ("all", c.lower()),
                       ("all", f"*{hit} *{hit} *{hit}"), ("all", end)], move="clap")


def night(lead, name, end="time to close your eyes"):
    """Mary had a little lamb tune: name = 1 syllable."""
    return dict(feat="1f319", lines=[(lead, f"Good-night good-night lit-tle {name}"), ("all", f"night night {name}"), ("all", f"night night {name}"),
                                     (lead, f"good-night good-night lit-tle {name} it's"), ("all", end)])


def episode():
    S.clear()
    # ================================================================ 1. Wake up! (bedroom)
    T("bedroom", ("pip", "Wake up, wake up! The sun is up!", "2600", "jump"))
    qt = QuickTitle(SHOW, 13, "Bubbs' Busy Day")
    qt.bgname = "bedroom"
    S.append(qt)
    T("bedroom", ("bubbs", "Good morning, friends! Let's stretch up high!", "1f305", "jump"),
      ("tuck", "Mmm... five more minutes.", "1f4a4", "dong"))
    SONG("Good Morning Song", "bedroom", 112, MULBERRY, MULBERRY_CH,
         [mul("bubbs", "stretch up high", "so ear-ly in the mor-ning", "2600", "reach"),
          mul("pip", "rub our eyes", "so ear-ly in the mor-ning", "1f60a", "sway"),
          mul("momo", "give a yawn", "so ear-ly in the mor-ning", "1f971", "sway"),
          mul("all", "jump a-round", "so ear-ly in the mor-ning", "1f305", "jump")],
         lead_col="#f59f00", groove=True)
    G("bedroom", "momo", "What comes up in the morning?", ["1f319", "2600", "2b50"], 1, "pip", "The sun! Good morning, sun!")
    T("bedroom", ("pip", "Oh no! Tuck is still sleeping!", "1f4a4", "ask"),
      ("momo", "Let's sing his wake up song!", "23f0", "jump"))
    SONG("Are You Sleeping, Tuck?", "bedroom", 104, FRERE, FRERE_CH,
         [sleeping("momo", "Are you sleep-ing", "Tuck-y Tuck", "mor-ning bells are ring-ing", "dong"),
          sleeping("pip", "Wake up wake up", "sleep-y head", "time to start the day now", "pop")],
         lead_col="#f08c00")
    T("bedroom", ("tuck", "I'm awake! I'm awake! Is it breakfast yet?", "1f95e", "laugh"))
    G("bedroom", "bubbs", "Who was still sleeping?", ["1f422", "1f425", "1f430"], 0, "momo", "Tuck! Sleepy Tuck!")
    G("bedroom", "pip", "What rings to wake us up?", ["23f0", "1f9f8", "1f4d6"], 0, "tuck", "The alarm clock. Ring ring.")

    # ================================================================ 2. Brush teeth (bathroom)
    T("bathroom", ("bubbs", "Bathroom time! First we brush our teeth!", "1faa5", "jump"),
      ("tuck", "Like this? In my ear?", "1faa5", "bonk"),
      ("pip", "No, Tuck! Teeth go in your mouth! Silly!", "1faa5", "laugh"))
    SONG("Brush Our Teeth", "bathroom", 116, MULBERRY, MULBERRY_CH,
         [mul("bubbs", "brush our teeth", "so ear-ly in the mor-ning", "1faa5", "wiggle"),
          mul("pip", "up and down", "and now our teeth are so clean", "1faa5", "jump"),
          mul("momo", "round and round", "and now our teeth are so clean", "1faa5", "sway"),
          mul("tuck", "spit it out", "and now our teeth are so clean", "1f4a7", "clap"),
          mul("all", "smile so big", "so ear-ly in the mor-ning", "1f60a", "jump")],
         lead_col="#1c7ed6", groove=True)
    G("bathroom", "tuck", "What do we brush our teeth with?", ["1f45f", "1faa5", "1f34c"], 1, "pip", "A toothbrush! Brush brush brush!")
    G("bathroom", "momo", "Where does the toothbrush go?", ["1f442", "1f9b6", "1f60a"], 2, "bubbs", "In our mouth! Not in our ear, Tuck!")
    T("bathroom", ("momo", "Now splash splash, wash our face!", "1f4a7", "jump"))
    SONG("Splash Your Face", "bathroom", 108, ROW, ROW_CH,
         [rowv("momo", "Splash splash splash your face", "wa-ter nice and cool", "splish-y splash-y splish-y splash-y splish-y splash-y",
               "now your face is clean", "1f4a7", "wiggle"),
          rowv("pip", "Rub rub rub with soap", "bub-bles ev-ery-where", "rub-a-dub-a rub-a-dub-a rub-a-dub-a",
               "bub-bles in the air", "1fae7", "sway")],
         lead_col="#1098ad", groove=True)
    G("bathroom", "bubbs", "How many bubbles?", ["t:5", "t:3", "t:8"], 0, "momo", "Five bubbles! Pop pop pop pop pop!", ("1fae7", 5))

    # ================================================================ 3. Get dressed (bedroom)
    T("bedroom", ("pip", "Now let's get dressed!", "1f455", "jump"),
      ("tuck", "Sock on my head. Done.", "1f9e6", "bonk"),
      ("momo", "Ha ha! Socks go on your feet, Tuck!", "1f9e6", "laugh"))
    SONG("Getting Dressed", "bedroom", 116, MULBERRY, MULBERRY_CH,
         [mul("momo", "put on socks", "one sock two socks on our feet", "1f9e6", "jump"),
          mul("pip", "put on pants", "and now it's time to get dressed", "1f456", "wiggle"),
          mul("bubbs", "put on shoes", "and now we're read-y to go", "1f45f", "clap"),
          mul("tuck", "put on hats", "and now we're read-y to go", "1f9e2", "jump")],
         lead_col="#e64980", groove=True)
    G("bedroom", "bubbs", "Where do socks go?", ["1f9b6", "1f443", "1f442"], 0, "pip", "On your feet! Not your head!")
    G("bedroom", "momo", "Which one is a shoe?", ["1f9e2", "1f45f", "1f9e6"], 1, "tuck", "The shoe. Okay. Shoes on feet.")
    SONG("What Colour Are You Wearing?", "bedroom", 112, MARY, MARY_CH,
         [colour("pip", "red", "a red t-shirt top", "1f455"), colour("momo", "pink", "a pink pret-ty dress", "1f457"),
          colour("tuck", "blue", "my blue jeans and me", "1f456"), colour("bubbs", "green", "a green cap like Tuck", "1f9e2")],
         lead_col="#f06595", groove=True)
    G("bedroom", "tuck", "What colour is this t-shirt?", ["b:#ff4d4d", "b:#4dabf7", "b:#51cf66"], 0, "momo", "Red! A red t-shirt!", ("1f455", 1))
    G("bedroom", "pip", "Which one is pink?", ["b:#4dabf7", "b:#ff8cc6", "b:#ffd43b"], 1, "bubbs", "Pink! Like Momo's dress!")
    G("bedroom", "momo", "Which one is blue?", ["b:#ffd43b", "b:#51cf66", "b:#4dabf7"], 2, "tuck", "Blue. Like my jeans.")

    # ================================================================ 4. Breakfast (kitchen)
    T("bedroom", ("pip", "Tick tock! The clock says breakfast time!", "1f570", "tick"))
    SONG("Hickory Dickory Dock", "bedroom", 116, HICKORY, HICKORY_CH,
         [hickory("momo", "one", "ran down", "slide"), hickory("tuck", "two", "said boo", "boing"), hickory("pip", "three", "said whee", "slide"),
          hickory("bubbs", "four", "said more", "honk")], lead_col="#c2255c")
    G("bedroom", "bubbs", "Who ran up the clock?", ["1f42d", "1f422", "1f425"], 0, "momo", "The mouse! Squeak squeak!")
    T("kitchen", ("tuck", "Breakfast! Finally! I'm so hungry!", "1f95e", "laugh"),
      ("bubbs", "Pancakes, milk and fruit! Let's sing!", "1f95e", "jump"))
    SONG("Pancakes Please", "kitchen", 108, BUNS, BUNS_CH,
         [buns("bubbs", "Pan-cakes please", "one for Mo-mo one for Tuck-y", "1f95e"),
          buns("pip", "Ba-na-nas", "one for Bub-bs one for Pip-py", "1f34c"),
          buns("momo", "Straw-ber-ries", "one two three four five six sev-en", "1f353"),
          buns("tuck", "More pan-cakes", "Tuck ate all of them al-read-y", "1f95e")],
         tr=5, lead_col="#f08c00", groove=True)
    G("kitchen", "momo", "Who ate all the pancakes?", ["1f422", "1f430", "1f425"], 0, "pip", "Tuck! Silly hungry Tuck!")
    G("kitchen", "bubbs", "Which one is a banana?", ["1f34e", "1f34c", "1f347"], 1, "tuck", "The banana. Yellow. Yum.")
    SONG("Moo Moo Brown Cow", "kitchen", 104, BAA, BAA_CH,
         [baa("bubbs", "Moo moo brown cow", "have you an-y milk", "yes sir yes sir three jugs full",
              "one for the ba-by", "and one for the cat", "one for the lit-tle Pip", "who drinks it like that", "1f404"),
          baa("pip", "Cluck cluck red hen", "have you an-y eggs", "yes sir yes sir three nests full",
              "one for the pan-cakes", "and one for the cake", "one for the lit-tle chick", "for break-fast to make", "1f414"),
          baa("momo", "Buzz buzz bee", "have you an-y hon-ey", "yes sir yes sir three pots full",
              "one for the toast now", "and one for the tea", "one for the lit-tle bun", "and one more for me", "1f41d")],
         lead_col="#2f9e44", groove=True)
    G("kitchen", "tuck", "Who gives us milk?", ["1f414", "1f404", "1f41d"], 1, "momo", "The cow! Moo!")
    G("kitchen", "pip", "Who gives us eggs?", ["1f414", "1f437", "1f436"], 0, "bubbs", "The hen! Cluck cluck!")
    G("kitchen", "momo", "Who makes honey?", ["1f41e", "1f41d", "1f98b"], 1, "tuck", "The bee. Buzz. Sweet honey.")
    SONG("Ten Little Berries", "kitchen", 108, TEN, TEN_CH,
         [tenverse("pip", "ber-ries", "yum", "1f353"), tenverse("momo", "ap-ples", "crunch", "1f34e"), tenverse("all", "grape-y", "yum", "1f347")],
         tr=5, lead_col="#e03131")
    G("kitchen", "bubbs", "How many strawberries?", ["t:4", "t:6", "t:9"], 1, "pip", "Six strawberries! Yum yum!", ("1f353", 6))
    G("kitchen", "tuck", "Which one is red?", ["1f34c", "1f347", "1f34e"], 2, "momo", "The apple! A red apple!")
    SONG("Colours at Breakfast", "kitchen", 112, MARY, MARY_CH,
         [colour("momo", "pur-ple", "a juic-y grape bunch", "1f347", True), colour("pip", "yel-low", "a ba-nan-a yum", "1f34c", True),
          colour("tuck", "white", "a big glass of milk", "1f95b"), colour("bubbs", "or-ange", "a crunch-y car-rot", "1f955", True)],
         lead_col="#ae3ec9", groove=True)
    G("kitchen", "pip", "Which one is purple?", ["1f34e", "1f347", "1f34c"], 1, "momo", "The grapes! Purple grapes!")
    G("kitchen", "momo", "Which one is yellow?", ["1f34c", "1f34e", "1f347"], 0, "bubbs", "The banana! Yellow banana!")
    G("kitchen", "bubbs", "Which one is orange?", ["1f95b", "1f955", "1f347"], 1, "tuck", "The carrot. Crunchy and orange.")
    G("kitchen", "tuck", "What colour is milk?", ["b:#ffffff", "b:#ff4d4d", "b:#51cf66"], 0, "pip", "White! White milk!")

    # ================================================================ 5. Wash hands (bathroom)
    T("bathroom", ("momo", "Before we go out, wash our hands!", "1f9fc", "jump"))
    SONG("Wash Your Hands", "bathroom", 112, ROW, ROW_CH,
         [rowv("bubbs", "Wash wash wash your hands", "bub-bly soap-y suds", "rub-a-dub rub-a-dub rub-a-dub rub-a-dub",
               "now they're nice and clean", "1f9fc", "wiggle"),
          rowv("pip", "Rub rub in be-tween", "fin-gers thumbs and all", "scrub-a scrub-a scrub-a scrub-a scrub-a scrub-a",
               "wash the germs a-way", "1f44f", "clap"),
          rowv("all", "Wash wash wash your hands", "dry them with a towel", "pat-a pat-a pat-a pat-a pat-a pat-a",
               "now they're nice and dry", "1f44b", "sway")],
         lead_col="#1c7ed6", groove=True)
    G("bathroom", "pip", "What do we wash our hands with?", ["1f9fc", "1f34c", "1f9e6"], 0, "momo", "Soap! Bubbly soap!")
    G("bathroom", "bubbs", "Show me your hands! Which one is a hand?", ["1f9b6", "1f44b", "1f443"], 1, "tuck", "The hand. Wave wave.")

    # ================================================================ 6. Bus to the park
    T("road", ("pip", "Beep beep! The bus is here! Off to the park!", "1f68c", "jump"))
    SONG("The Wheels on the Bus", "road", 120, WHEELS, WHEELS_CH,
         [busverse("bubbs", "wheels", "go", ("round", "and", "round")), busverse("pip", "horn", "goes", ("beep", "beep", "beep")),
          busverse("momo", "dog", "says", ("woof", "woof", "woof"), "1f436"), busverse("tuck", "cat", "says", ("mew", "mew", "mew"), "1f431"),
          busverse("all", "friends", "go", ("yay", "yay", "yay"))],
         lead_col="#f59f00", groove=True)
    G("road", "momo", "What goes round and round?", ["1f6de", "1f9e6", "1f4d6"], 0, "pip", "The wheels! Round and round!")
    G("road", "tuck", "Who says woof?", ["1f431", "1f436", "1f404"], 1, "bubbs", "The dog! Woof woof!")
    G("road", "pip", "How many cars?", ["t:3", "t:7", "t:5"], 0, "momo", "Three cars! Vroom vroom vroom!", ("1f697", 3))

    # ================================================================ 7. The park
    T("meadow", ("bubbs", "The park! Let's play! Clap if you're happy!", "1f33c", "jump"))
    SONG("If You're Happy and You Know It", "meadow", 126, HAPPY, HAPPY_CH,
         [happy("bubbs", "clap your hands", "clap", "clap"), happy("pip", "flap your wings", "boing", "wiggle"),
          happy("momo", "hop like me", "boing", "jump"), happy("tuck", "stomp your feet", "stomp", "jump"), happy("all", "shout hoo-ray", "pop", "jump")],
         lead_col="#f08c00", groove=True)
    SONG("Head, Shoulders, Knees and Toes", "meadow", 108, HEAD, HEAD_CH, [head("momo"), head()], lead_col="#2f9e44", groove=True)
    G("meadow", "pip", "Touch your ears! Which one is an ear?", ["1f442", "1f443", "1f9b6"], 0, "momo", "The ear! Listen!")
    G("meadow", "tuck", "Touch your nose! Which one is a nose?", ["1f9b6", "1f443", "1f44b"], 1, "pip", "The nose! Boop!")
    T("meadow", ("momo", "Look, a farm next to the park! Animal sounds!", "1f434", "ask"))
    SONG("Old MacDonald Had a Farm", "farm", 116, OLDMAC, OLDMAC_CH,
         [macverse("bubbs", "horse", "neigh", "1f434"), macverse("pip", "hen", "cluck", "1f414"), macverse("momo", "cat", "mew", "1f431"),
          macverse("tuck", "sheep", "baa", "1f411"), macverse("all", "pig", "oink", "1f437")],
         lead_col="#e8590c", groove=True)
    G("farm", "bubbs", "Who says neigh?", ["1f437", "1f434", "1f411"], 1, "tuck", "The horse. Neigh.")
    G("farm", "momo", "Who says oink?", ["1f437", "1f414", "1f431"], 0, "pip", "The pig! Oink oink!")
    G("farm", "pip", "Who says baa?", ["1f404", "1f436", "1f411"], 2, "momo", "The sheep! Baa baa!")
    T("meadow", ("tuck", "Uh oh. Monkeys on the climbing frame.", "1f412", "laugh"))
    SONG("Five Little Monkeys", "meadow", 122, MONKEYS, MONKEYS_CH,
         [monkeys(5, "Five"), monkeys(4, "Four"), monkeys(3, "Three"), monkeys(2, "Two"), monkeys(1, "One")], lead_col="#e8590c", groove=True)
    G("meadow", "bubbs", "How many monkeys at the start?", ["t:5", "t:2", "t:9"], 0, "pip", "Five little monkeys!", ("1f412", 5))
    G("meadow", "momo", "Which one is a ball?", ["26bd", "1f388", "1f6b2"], 0, "tuck", "The ball. Kick it. Goal.")
    T("meadow", ("tuck", "Monkeys again. Of course.", "1f412", "laugh"))
    SONG("Five Little Monkeys, Again!", "meadow", 130, MONKEYS, MONKEYS_CH, [monkeys(3, "Three"), monkeys(2, "Two"), monkeys(1, "One")],
         lead_col="#e8590c", groove=True)
    G("meadow", "pip", "How many monkeys now?", ["t:0", "t:3", "t:5"], 0, "momo", "None! No more monkeys jumping!")
    T("meadow", ("momo", "Hide and seek! Close your eyes and count!", "1f648", "ask"))
    SONG("Where Is Pip?", "meadow", 100, FRERE, FRERE_CH, [where("pip", "Pip-py"), where("tuck", "Tuck-y"), where("momo", "Mo-mo")],
         lead_col="#2b8a3e")
    G("meadow", "bubbs", "Who hid first?", ["1f425", "1f422", "1f430"], 0, "momo", "Pip! Peekaboo, Pip!")
    G("meadow", "pip", "How many flowers?", ["t:6", "t:3", "t:9"], 0, "tuck", "Six flowers. Pretty.", ("1f33c", 6))
    G("meadow", "tuck", "How many butterflies?", ["t:2", "t:4", "t:7"], 1, "pip", "Four butterflies! Flap flap!", ("1f98b", 4))
    G("meadow", "momo", "How many ladybugs?", ["t:5", "t:1", "t:3"], 2, "bubbs", "Three ladybugs! One, two, three!", ("1f41e", 3))
    T("farm", ("pip", "A little lamb is following us!", "1f411", "laugh"))
    SONG("Mary Had a Little Lamb", "farm", 96, MARY, MARY_CH,
         [dict(feat="1f411", lines=[("momo", "Ma-ry had a lit-tle lamb"), ("all", "lit-tle lamb"), ("all", "lit-tle lamb"),
                                    ("momo", "Ma-ry had a lit-tle lamb its"), ("all", "fleece was white as snow")]),
          dict(feat="1f411", lines=[("pip", "Ev-ery-where that Ma-ry went"), ("all", "Ma-ry went"), ("all", "Ma-ry went"),
                                    ("pip", "ev-ery-where that Ma-ry went the"), ("all", "lamb was sure to go")]),
          dict(feat="1f9f8", lines=[("tuck", "Tuck-y had a lit-tle bear"), ("all", "lit-tle bear"), ("all", "lit-tle bear"),
                                    ("tuck", "Tuck-y had a lit-tle bear it"), ("all", "went to sleep with him")])],
         lead_col="#f06595", soft=True)
    SONG("Baa Baa Black Sheep", "farm", 104, BAA, BAA_CH,
         [baa("bubbs", "Baa baa black sheep", "have you an-y wool", "yes sir yes sir three bags full",
              "one for the mas-ter", "and one for the dame", "one for the lit-tle boy", "who lives down the lane", "1f411"),
          baa("tuck", "Baa baa white sheep", "have you an-y wool", "yes sir yes sir three bags full",
              "one for my blan-ket", "and one for my bed", "one for a cos-y hat", "to keep warm my head", "1f411")],
         lead_col="#2f9e44", groove=True)
    G("farm", "bubbs", "What colour was the lamb?", ["b:#ffffff", "b:#ff4d4d", "b:#4dabf7"], 0, "momo", "White! White as snow!")
    T("farm", ("momo", "The farm dog wants his song! What's his name?", "1f436", "ask"))
    SONG("Bingo", "farm", 120, BINGO, BINGO_CH,
         [bingo("momo", 0), bingo("pip", 1), bingo("tuck", 2), bingo("bubbs", 3), bingo("all", 4), bingo("all", 5)],
         lead_col="#f08c00", groove=True)
    G("farm", "tuck", "What was the dog's name?", ["t:Spot", "t:Bingo", "t:Max"], 1, "pip", "Bingo! B, I, N, G, O!")

    # ================================================================ 8. Rain! (pond)
    T("pond", ("pip", "Drip drop! It's raining! Puddles!", "1f327", "jump"))
    SONG("Rain Rain Go Away", "pond", 104, RAIN, RAIN_CH,
         [rain("momo", "Rain rain go a-way", "come a-gain an-oth-er day", "lit-tle Pip wants to play", "1f327"),
          rain("tuck", "Rain rain go a-way", "come a-gain an-oth-er day", "lit-tle Tuck wants to play", "1f422"),
          rain("bubbs", "Sun sun come and stay", "shine up-on us all the day", "let's go out-side and play", "2600")],
         tr=4, lead_col="#1c7ed6")
    T("pond", ("momo", "Look! Our friend Itsy is climbing up!", "1f577", "ask"))
    SONG("The Itsy Bitsy Spider", "pond", 108, ITSY, ITSY_CH,
         [itsy("bubbs", "The it-sy bit-sy spi-der climbed up the wa-ter spout", "Down came the rain and washed the spi-der out",
               "Out came the sun and dried up all the rain", "And the it-sy bit-sy spi-der climbed up the spout a-gain"),
          itsy("pip", "The yel-low lit-tle chick-en hopped up the sun-ny hill", "Down came the rain and Pip-py had a spill",
               "Out came the sun and dried up all the rain", "And the yel-low lit-tle chick-en hopped up the hill a-gain", "1f425")],
         lead_col="#7048e8", groove=True)
    G("pond", "tuck", "What came out after the rain?", ["1f319", "2600", "2b50"], 1, "momo", "The sun! And a rainbow!")
    G("pond", "bubbs", "Which one is a rainbow?", ["1f308", "1f327", "1f319"], 0, "pip", "The rainbow! So many colours!")
    SONG("Row, Row, Row Your Boat", "pond", 112, ROW, ROW_CH,
         [rowv("bubbs", "Row row row your boat", "gent-ly down the stream", "mer-ri-ly mer-ri-ly mer-ri-ly mer-ri-ly",
               "life is but a dream", ["26f5", "1f6a3"], "sway"),
          rowv("momo", "Splash splash in the pond", "jump in pud-dles too", "splish-y splash-y splish-y splash-y splish-y splash-y",
               "pud-dles are such fun", "1f4a6", "jump")],
         lead_col="#1098ad", groove=True)
    G("pond", "momo", "Who says ribbit?", ["1f986", "1f438", "1f41f"], 1, "tuck", "The frog. Ribbit. Hop.")
    SONG("Ten Little Puddle Frogs", "pond", 108, TEN, TEN_CH,
         [tenverse("pip", "frog-gies", "hop", "1f438"), tenverse("momo", "fish-ies", "splash", "1f41f"), tenverse("all", "duck-ies", "swim", "1f986")],
         tr=5, lead_col="#1c7ed6")
    G("pond", "bubbs", "How many fish?", ["t:4", "t:8", "t:2"], 0, "momo", "Four fish! Blub blub!", ("1f41f", 4))
    T("road", ("tuck", "Bus home now. Beep beep.", "1f68c", "pop"))
    SONG("The Bus Goes Home", "road", 116, WHEELS, WHEELS_CH,
         [busverse("pip", "wheels", "go", ("round", "and", "round")), busverse("momo", "bell", "goes", ("ding", "ding", "ding")),
          busverse("all", "friends", "go", ("yay", "yay", "yay"))],
         lead_col="#f59f00", groove=True)

    # ================================================================ 9. Tidy up (playroom)
    T("playroom", ("bubbs", "Back home! Oh my, toys everywhere!", "1f9f8", "bonk"),
      ("pip", "Tidy up time! Let's sing and clean!", "1f9fa", "jump"))
    SONG("Tidy Up Song", "playroom", 108, FRERE, FRERE_CH,
         [tidy("pip", "Ti-dy up now", "toys a-way", "put them in the toy box"),
          tidy("momo", "Books on the shelf", "nice and neat", "one two three four five six", "clap"),
          tidy("tuck", "Blocks in the bin", "ev-ery one", "now our room is so clean", "boing", "yay yay yay")],
         lead_col="#2f9e44")
    G("playroom", "tuck", "Where do the toys go?", ["1f6c1", "1f9fa", "1f95e"], 1, "momo", "In the toy box!")
    G("playroom", "momo", "Which block is blue?", ["b:#ff4d4d", "b:#4dabf7", "b:#ffd43b"], 1, "pip", "The blue block!")
    G("playroom", "pip", "How many blocks?", ["t:7", "t:4", "t:2"], 1, "bubbs", "Four blocks! One, two, three, four!", ("1f9f1", 4))
    SONG("Can You See a Shape?", "playroom", 112, MARY, MARY_CH,
         [colour("pip", "round", "a big bounc-y ball", "26bd"), colour("momo", "square", "a big pres-ent box", "1f381"),
          colour("tuck", "point-y", "a red tri-an-gle", "1f53a", True), colour("bubbs", "heart-y", "a big red heart shape", "2764", True)],
         lead_col="#4263eb", groove=True)
    G("playroom", "momo", "Which one is a circle?", ["1f7e5", "1f7e2", "1f53a"], 1, "pip", "The circle! Round and round!")
    G("playroom", "tuck", "Which one is a triangle?", ["1f53a", "1f7e2", "1f7e5"], 0, "bubbs", "The triangle! Three pointy corners!")
    G("playroom", "pip", "Which one is a square?", ["1f7e2", "1f53a", "1f7e5"], 2, "momo", "The square! Four sides!")
    T("playroom", ("tuck", "Let's build a bridge with the blocks.", "1f9f1", "ask"))
    SONG("London Bridge", "playroom", 112, LONDON, LONDON_CH,
         [bridge("pip", "Lon-don Bridge is", "fall-ing down", "1f309"), bridge("bubbs", "Build it up with", "big blue blocks", "1f9f1"),
          bridge("tuck", "Teddy=Ted-dy knocked it", "down a-gain", "1f9f8", "sil-ly ted-dy"), bridge("all", "Now the bridge is", "big and strong", "1f44d")],
         tr=3, lead_col="#e8590c", groove=True)
    G("playroom", "bubbs", "Who knocked the bridge down?", ["1f9f8", "1f412", "1f436"], 0, "pip", "Teddy! Silly teddy!")
    SONG("Ten Little Teddies", "playroom", 108, TEN, TEN_CH,
         [tenverse("tuck", "ted-dies", "hug", "1f9f8"), tenverse("all", "ted-dies", "hug", "1f9f8")], tr=5, lead_col="#c2255c")
    G("playroom", "momo", "How many teddies?", ["t:10", "t:3", "t:6"], 0, "tuck", "Ten teddies. Big hug.", ("1f9f8", 10))
    SONG("The Silly Noodle Dance", "playroom", 130, NOODLE, NOODLE_CH, [NOOD(), NOOD()], lead_col="#f76707", groove=True)
    T("playroom", ("momo", "Silly Tuck game! Is Tuck right or silly?", "1f923", "ask"))
    G("playroom", "tuck", "I wear my shoe on my... head?", ["1f9b6", "1f443", "1f442"], 0, "pip", "No, silly! Shoes go on your feet!")
    G("playroom", "tuck", "I eat my soup with a... sock?", ["1f9e6", "1f963", "1f45f"], 1, "momo", "No, Tuck! A bowl and a spoon!")
    G("playroom", "tuck", "The cow says... quack?", ["1f986", "1f404", "1f411"], 0, "bubbs", "Quack is the duck! The cow says moo!")
    G("playroom", "tuck", "I sleep in the... bath?", ["1f6c1", "1f6cf", "1f68c"], 1, "pip", "In the bed, silly Tuck!")
    T("playroom", ("pip", "Letter game! Say it before Bubbs!", "1f524", "ask"))
    G("playroom", "bubbs", "Which one starts with B? B, b, ball!", ["26bd", "1f34e", "1f436"], 0, "pip", "The ball! B for ball!")
    G("playroom", "pip", "Which one starts with A? A, a, apple!", ["1f431", "1f34e", "2600"], 1, "momo", "The apple! A for apple!")
    G("playroom", "momo", "Which one starts with T? T, t, teddy!", ["1f9f8", "1f41f", "1f404"], 0, "tuck", "Teddy. T for teddy. And Tuck.")
    G("playroom", "tuck", "Which one starts with S? S, s, sock!", ["1f437", "1f981", "1f9e6"], 2, "bubbs", "The sock! S for sock!")
    G("playroom", "bubbs", "Which one starts with D? D, d, duck!", ["1f986", "1f434", "1f42d"], 0, "momo", "The duck! D for duck!")
    G("playroom", "momo", "Which one starts with M? M, m, moon!", ["2600", "1f319", "2b50"], 1, "pip", "The moon! M for moon!")
    T("playroom", ("bubbs", "Hold up your fingers! Let's count with the old man!", "1f44b", "ask"))
    SONG("This Old Man", "playroom", 116, OLDMAN, OLDMAN_CH,
         [oldman("bubbs", "one", 1, "thumb", "1f44d"), oldman("pip", "two", 2, "shoe", "1f45f"), oldman("momo", "three", 3, "knee", "1f9b5"),
          oldman("tuck", "four", 4, "door", "1f6aa"), oldman("all", "five", 5, "hive", "1f41d")],
         tr=4, lead_col="#ae3ec9", groove=True)
    G("playroom", "pip", "He played two on my...?", ["1f45f", "1f6aa", "1f44d"], 0, "tuck", "Shoe. Two on my shoe.")
    SONG("If You're Happy... Extra Fast!", "playroom", 144, HAPPY, HAPPY_CH,
         [happy("pip", "clap your hands", "clap", "clap"), happy("tuck", "stomp your feet", "stomp", "jump"), happy("all", "shout hoo-ray", "pop", "jump")],
         lead_col="#f08c00", groove=True)
    SONG("Head, Shoulders... Faster!", "playroom", 140, HEAD, HEAD_CH, [head("momo"), head()], lead_col="#e03131", groove=True)
    SONG("Head, Shoulders... Super Fast!", "playroom", 156, HEAD, HEAD_CH, [head("pip"), head()], lead_col="#e03131", groove=True)

    # ================================================================ 10. Bath time (bathroom)
    T("bathroom", ("momo", "Muddy paws! Bath time!", "1f6c1", "jump"),
      ("tuck", "Can I bring my duck?", "1f986", "ask"))
    SONG("Bath Time Song", "bathroom", 108, ROW, ROW_CH,
         [rowv("bubbs", "Splash splash in the bath", "bub-bles all a-round", "rub-a-dub rub-a-dub rub-a-dub rub-a-dub",
               "now we're nice and clean", "1f6c1", "wiggle"),
          rowv("tuck", "Squeak squeak lit-tle duck", "float-ing on the top", "quack-a quack-a quack-a quack-a quack-a quack-a",
               "duck-y loves the bath", "1f986", "sway"),
          rowv("momo", "Wash wash wash your hair", "bub-bles on your head", "scrub-a scrub-a scrub-a scrub-a scrub-a scrub-a",
               "rinse and splash a-way", "1f6bf", "jump")],
         lead_col="#1c7ed6", groove=True)
    SONG("Ten Little Rubber Ducks", "bathroom", 108, TEN, TEN_CH,
         [tenverse("pip", "duck-ies", "quack", "1f986"), tenverse("momo", "bub-bles", "pop", "1fae7"), tenverse("all", "duck-ies", "quack", "1f986")], tr=5, lead_col="#f59f00")
    G("bathroom", "pip", "How many ducks?", ["t:2", "t:5", "t:8"], 2, "momo", "Eight ducks! Quack quack!", ("1f986", 8))
    G("bathroom", "bubbs", "What do we wash in?", ["1f6c1", "1f6cf", "1f68c"], 0, "tuck", "The bath. Splash.")

    # ================================================================ 11. Bedtime (bedroom, night)
    T("bedroom", ("bubbs", "The sun is going down. Time to get ready for bed.", "1f319", "dong"))
    SONG("Bedtime Song", "bedroom", 100, MULBERRY, MULBERRY_CH,
         [mul("momo", "brush our teeth", "and then it's time for bed now", "1faa5", "sway"),
          mul("pip", "read a book", "and then it's time for bed now", "1f4d6", "sway"),
          mul("bubbs", "hug good-night", "and then it's time for bed now", "1f9f8", "sway")],
         lead_col="#7048e8", soft=True)
    G("bedroom", "momo", "What do we read at bedtime?", ["1f4d6", "1f34c", "26bd"], 0, "pip", "A book! A bedtime story!")
    SONG("Are You Sleepy, Friends?", "sunset", 92, FRERE, FRERE_CH,
         [sleeping("momo", "Are you sleep-y", "Lit-tle Pip", "time to go to bed now", "dong"),
          sleeping("tuck", "Are you yawn-ing", "Mo-mo bun", "stars are com-ing out now", "dong")],
         lead_col="#7048e8", soft=True)
    G("sunset", "tuck", "What comes out at night?", ["2600", "2b50", "1f308"], 1, "momo", "The stars! Twinkle twinkle!")
    SONG("Twinkle, Twinkle, Little Star", "night", 84, TWINKLE, TWINKLE_CH,
         [dict(mode="twinkle", lines=[("all", "Twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are"),
                                      ("momo", "up a-bove the world so high"), ("momo", "like a dia-mond in the sky"),
                                      ("all", "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")])],
         lead_col="#5f3dc4", soft=True)
    SONG("Goodnight, Friends", "night", 88, MARY, MARY_CH,
         [night("bubbs", "Pip"), night("pip", "Tuck"), night("tuck", "Mo"), night("all", "friend", "sweet dreams see you soon")],
         lead_col="#5f3dc4", soft=True)
    SONG("The Itsy Bitsy Spider, Goodnight", "night", 90, ITSY, ITSY_CH,
         [itsy("all", "The it-sy bit-sy spi-der climbed up to see the moon", "Down came the night and stars came out so soon",
               "Out came a yawn and all the friends said night", "And the it-sy bit-sy spi-der slept in the warm moon-light")],
         lead_col="#5f3dc4", soft=True)
    G("night", "pip", "What did we do first today?", ["1f305", "1f6c1", "1f4d6"], 0, "bubbs", "We woke up! Good morning, sun!")
    T("night", ("tuck", "What a busy day. Goodnight, everybody.", "1f4a4", "dong"))
    S.append(show.Card("night", "See You Next Time!", "More Bubbs & Friends songs coming soon",
                       ("bubbs", "Bye bye! Sweet dreams, friends!")))
    return bfx.same_place_cuts(list(S))
