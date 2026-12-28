"""Bubbs & Friends, Episode 12: Itsy Bitsy Garden Day! (1 hour).
Built from what performs on the channel: classic nursery rhymes sung through (the top YouTube videos) with quick
"say it before Bubbs" questions after every song (the top Instagram format), plus the research notes: a signature song
that comes back (Itsy Bitsy Spider opens, returns at the middle and closes the day), a 3-count think pause before every
answer (FastGame), calm moments between the bouncy songs, and short places that change every few minutes.
Story: a tiny spider called Itsy keeps climbing up things; the friends follow her through the garden, pond, farm, meadow,
forest, picnic and beach, singing at each stop, until she climbs up to see the moon at bedtime."""
import show
from show import Song
import bfx
from bfx import FastTalk, FastGame, QuickTitle
import nr2  # noqa: F401  (places, emoji, nursery tunes)
from nr2 import BAA, BAA_CH, BUNS, BUNS_CH, RAIN, RAIN_CH, OLDMAN, OLDMAN_CH, baa, sleeping, bridge, buns, rain
from ep10 import peek, NOOD
from ep7 import colour, sea, zoo, train, trip, zebra
from ep1 import (busverse, where, macverse, balverse, tenverse, FRERE, FRERE_CH, WHEELS, WHEELS_CH, TEN, TEN_CH, LONDON, LONDON_CH,
                 OLDMAC, OLDMAC_CH, MARY, MARY_CH, TWINKLE, TWINKLE_CH)
from ep3 import (HAPPY, HAPPY_CH, MONKEYS, MONKEYS_CH, HEAD, HEAD_CH, ROW, ROW_CH, NOODLE, NOODLE_CH, BINGO, BINGO_CH, HICKORY, HICKORY_CH,
                 happy, monkeys, head, row, bingo, hickory)

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep12-itsy-bitsy-garden-day"
EMOJI = sorted(set(nr2.EMOJI + [
    "1f577", "1f578", "1f6bf", "1f327", "2600", "1f308", "1f319", "2b50", "1f437", "1f986", "1f434", "1f411", "1f404", "1f414", "1f436",
    "1f431", "1f430", "1f422", "1f425", "1f41d", "1f33c", "1f338", "1f33b", "1f41e", "1f98b", "1f41b", "1f40c", "1f438", "1f41f", "1f980",
    "1f419", "1f433", "1f42c", "1f9a6", "1f6e5", "26f5", "1f68c", "1f6b2", "1f34e", "1f34c", "1f353", "1f347", "1f955", "1f966", "1f36a",
    "1f9c1", "1f382", "1f388", "1f3b5", "1f570", "1f42d", "1f412", "1f6cf", "1f9f8", "1f4a4", "1f60a", "1f600", "1f970", "1f44f", "1f9b6",
    "1f44b", "1f333", "1f344", "1f330", "1f994", "1f989", "1f98a", "1f43f", "1f3d6", "1f41a", "1f30a", "1f9fa", "1f96a", "1f9c3", "1f955",
    "1f36f", "1f95a", "1f33e", "1f69c", "1f3e0", "1f6aa", "1f45f", "1f9b5", "1f9e4", "1f3a9", "1f9e3", "1f4a7", "1f31f", "1f320", "1f6de", "1f697", "1f305", "1f443", "1f32c", "1f309", "1fae7", "1f35c", "1f36e", "1f44d", "1f682", "1f43b", "1f9ad", "1f40d", "1f418", "1f992", "1f981", "1f427", "1f993", "1f412", "26bd", "1f381", "1f355", "1f7e5", "1f7e2", "1f53a", "2764", "1f524", "1f6b2", "1f648"]))

ITSY = ("G3:.5 C4:.5 C4:.5 C4:.5 D4 E4 | E4:.5 E4:.5 D4:.5 C4:.5 D4 E4 | C4:2 r:2 | "
        "E4 E4:.5 F4:.5 G4:2 | G4 F4:.5 E4:.5 F4 G4 | E4:2 r:2 | "
        "C4 C4:.5 D4:.5 E4:2 | E4 D4:.5 C4:.5 D4 E4 | C4:2 r:2 | "
        "G3:.5 G3:.5 C4:.5 C4:.5 C4:.5 D4:.5 E4 | E4:.5 E4:.5 D4:.5 C4:.5 D4 E4 | C4:3 r")
ITSY_CH = ["C", "C", "C", "C", "G", "C", "C", "G", "C", "C", "G", "C"]

S = []


def T(bg, *ls):
    S.append(FastTalk(bg, list(ls)))


def G(bg, asker, q, opts, ans, who, a, show_=None):
    S.append(FastGame(bg, (asker, q), opts, ans, (who, a), show_))


def SONG(*a, **k):
    k.setdefault("gap", 2)
    S.append(Song(*a, **k))


def itsy(lead, l1, l2, l3, l4, code="1f577"):
    """Itsy Bitsy Spider: 13 / 10 / 10 / 14 syllables."""
    return dict(feat=code, lines=[(lead, l1), ("all", l2), ("all", l3), (lead, l4)])


def oldman(lead, n, k, thing, code):
    """This old man: n = 1 syllable number word, thing = 1 syllable rhyme."""
    return dict(feat=code, many=(code, k),
                lines=[(lead, "This old man"), (lead, f"he played {n}"), (lead, f"he played knick-knack on my {thing}"),
                       ("all", "with a knick-knack pad-dy-whack"), ("all", "give a dog a bone"), ("all", "this old man came roll-ing home")])


def episode():
    S.clear()
    # ================================================================ 1. Itsy at the window (signature song)
    T("playroom", ("pip", "Look! A tiny spider! She's climbing up the window!", "1f577", "ask"))
    qt = QuickTitle(SHOW, 12, "Itsy Bitsy Garden Day")
    qt.bgname = "playroom"
    S.append(qt)
    T("playroom", ("momo", "Her name is Itsy! Let's sing her song!", "1f577", "jump"))
    SONG("The Itsy Bitsy Spider", "playroom", 104, ITSY, ITSY_CH,
         [itsy("bubbs", "The it-sy bit-sy spi-der climbed up the wa-ter spout", "Down came the rain and washed the spi-der out",
               "Out came the sun and dried up all the rain", "And the it-sy bit-sy spi-der climbed up the spout a-gain"),
          itsy("tuck", "The slow and sleep-y tur-tle climbed up the gar-den wall", "Down came the leaves and cov-ered up his shell",
               "Out came the sun and dried up all the leaves", "And the slow and sleep-y tur-tle climbed up the wall a-gain", "1f422"),
          itsy("momo", "The fluff-y lit-tle bun-ny hopped up the gar-den hill", "Down came the snow and made the bun-ny still",
               "Out came the sun and warmed the bun-ny up", "And the fluff-y lit-tle bun-ny hopped up the hill a-gain", "1f430")],
         lead_col="#7048e8", groove=True)
    G("playroom", "tuck", "Who climbed up the spout?", ["1f577", "1f422", "1f430"], 0, "pip", "The spider! Itsy the spider!")
    G("playroom", "bubbs", "What washed the spider out?", ["2600", "1f327", "1f308"], 1, "momo", "The rain! Drip drop, the rain!")
    G("playroom", "pip", "What dried up the rain?", ["1f319", "1f327", "2600"], 2, "tuck", "The sun. The warm sunshine.")

    # ================================================================ 2. Rain at the pond
    T("pond", ("momo", "Oh no, more rain! Itsy ran outside to the pond!", "1f327", "bonk"))
    SONG("Rain Rain Go Away", "pond", 104, RAIN, RAIN_CH,
         [rain("momo", "Rain rain go a-way", "come a-gain an-oth-er day", "now It-sy wants to play", "1f327"),
          rain("pip", "Rain rain go a-way", "come a-gain an-oth-er day", "ducks and frogs want to play", "1f986"),
          rain("bubbs", "Sun sun come and stay", "shine up-on us all the day", "let's go out-side and play", "2600")],
         tr=4, lead_col="#1c7ed6")
    G("pond", "bubbs", "Who loves the rain?", ["1f986", "1f431", "1f42d"], 0, "pip", "The duck! Ducks love splashing in the rain!")
    T("pond", ("tuck", "Look. A little boat. Itsy is riding in it.", "26f5", "laugh"))
    SONG("Row, Row, Row Your Boat", "pond", 112, ROW, ROW_CH,
         [row("bubbs", "down the stream", "mer-ri-ly mer-ri-ly mer-ri-ly mer-ri-ly", "life is but a dream", "1f577"),
          row("pip", "round the pond", "look there is a green and jump-y jump-y frog-gy", "don't for-get to hop", "1f438"),
          row("momo", "to the shore", "look there is a big and hap-py quack-y duck-y", "don't for-get to quack", "1f986"),
          row("all", "down the stream", "mer-ri-ly mer-ri-ly mer-ri-ly mer-ri-ly", "life is but a dream", "1f31e")],
         lead_col="#1098ad", groove=True)
    G("pond", "momo", "Who says ribbit?", ["1f986", "1f438", "1f41f"], 1, "bubbs", "The frog! Ribbit ribbit!")
    G("pond", "pip", "How many ducks?", ["t:3", "t:5", "t:2"], 0, "tuck", "Three ducks. One, two, three.", ("1f986", 3))
    SONG("Ten Little Pond Friends", "pond", 108, TEN, TEN_CH,
         [tenverse("pip", "duck-ies", "swim", "1f986"), tenverse("tuck", "frog-gies", "hop", "1f438"),
          tenverse("momo", "fish-ies", "splash", "1f41f"), tenverse("all", "bub-bles", "pop", "1fae7")],
         tr=5, lead_col="#1c7ed6")
    G("pond", "bubbs", "Count the fish! How many?", ["t:6", "t:4", "t:9"], 1, "momo", "Four fish! One, two, three, four!", ("1f41f", 4))

    # ================================================================ 3. The farm
    T("farm", ("pip", "Itsy hopped on a sheep! Baa! We're at the farm!", "1f411", "jump"))
    SONG("Baa Baa Black Sheep", "farm", 104, BAA, BAA_CH,
         [baa("bubbs", "Baa baa black sheep", "have you an-y wool", "yes sir yes sir three bags full",
              "one for the mas-ter", "and one for the dame", "one for the lit-tle boy", "who lives down the lane", "1f411"),
          baa("pip", "Oink oink pink pig", "have you an-y mud", "yes sir yes sir three big tubs",
              "one for the pig-lets", "and one for the ducks", "one for the lit-tle Pip", "who splash-es in it", "1f437"),
          baa("momo", "Neigh neigh brown horse", "have you an-y hay", "yes sir yes sir three big bales",
              "one for the don-key", "and one for the cow", "one for the lit-tle lamb", "who's hun-gry right now", "1f434")],
         lead_col="#2f9e44", groove=True)
    G("farm", "tuck", "Who has the mud?", ["1f411", "1f437", "1f434"], 1, "pip", "The pig! Oink oink, muddy pig!")
    G("farm", "bubbs", "Who eats the hay?", ["1f434", "1f437", "1f414"], 0, "momo", "The horse! Neigh! Yummy hay!")
    T("farm", ("tuck", "Everybody. Animal sounds. Ready?", "1f404", "ask"))
    SONG("Old MacDonald Had a Farm", "farm", 116, OLDMAC, OLDMAC_CH,
         [macverse("bubbs", "cow", "moo", "1f404"), macverse("pip", "pig", "oink", "1f437"), macverse("momo", "duck", "quack", "1f986"),
          macverse("tuck", "sheep", "baa", "1f411"), macverse("all", "dog", "woof", "1f436")],
         lead_col="#e8590c", groove=True)
    G("farm", "pip", "Who says moo?", ["1f437", "1f404", "1f436"], 1, "bubbs", "The cow! Moooo!")
    G("farm", "momo", "Who says woof?", ["1f436", "1f986", "1f411"], 0, "tuck", "The dog. Woof woof.")
    G("farm", "tuck", "Who says quack?", ["1f404", "1f411", "1f986"], 2, "pip", "The duck! Quack quack!")
    T("farm", ("momo", "The farmer's dog wants a song too! What's his name?", "1f436", "ask"))
    SONG("Bingo", "farm", 120, BINGO, BINGO_CH,
         [bingo("momo", 0), bingo("pip", 1), bingo("tuck", 2), bingo("bubbs", 3), bingo("all", 4), bingo("all", 5)],
         lead_col="#f08c00", groove=True)
    G("farm", "bubbs", "What was the dog's name?", ["t:Bingo", "t:Rover", "t:Spot"], 0, "momo", "Bingo! B, I, N, G, O!")

    # ================================================================ 4. Count on fingers
    T("farm", ("pip", "Hold up your fingers! Let's count with the old man!", "1f44b", "ask"))
    SONG("This Old Man", "farm", 116, OLDMAN, OLDMAN_CH,
         [oldman("bubbs", "one", 1, "thumb", "1f44d"), oldman("pip", "two", 2, "shoe", "1f45f"), oldman("momo", "three", 3, "knee", "1f9b5"),
          oldman("tuck", "four", 4, "door", "1f6aa"), oldman("all", "five", 5, "hive", "1f41d"), oldman("bubbs", "six", 6, "sticks", "1f330"),
          oldman("pip", "eight", 8, "gate", "1f3e0"), oldman("all", "ten", 10, "hen", "1f414")],
         tr=4, lead_col="#ae3ec9", groove=True)
    G("farm", "momo", "He played one on my...?", ["1f44d", "1f6aa", "1f414"], 0, "pip", "Thumb! One on my thumb!")
    G("farm", "bubbs", "He played ten on my...?", ["1f41d", "1f414", "1f45f"], 1, "tuck", "Hen. Ten on my hen. Cluck.")
    G("farm", "pip", "How many bees?", ["t:2", "t:7", "t:5"], 2, "momo", "Five bees! Buzz buzz buzz!", ("1f41d", 5))

    # ================================================================ 5. Meadow: Itsy on a flower (calm moment, then wiggles)
    T("meadow", ("bubbs", "Shh. Itsy is resting on a flower. Let's sing softly.", "1f33c", "tweet"))
    SONG("Mary Had a Little Lamb", "meadow", 96, MARY, MARY_CH,
         [dict(feat="1f411", lines=[("momo", "Ma-ry had a lit-tle lamb"), ("all", "lit-tle lamb"), ("all", "lit-tle lamb"),
                                    ("momo", "Ma-ry had a lit-tle lamb its"), ("all", "fleece was white as snow")]),
          dict(feat="1f577", lines=[("pip", "It-sy had a lit-tle web"), ("all", "lit-tle web"), ("all", "lit-tle web"),
                                    ("pip", "It-sy had a lit-tle web it"), ("all", "sparkled=spar-kled in the sun")]),
          dict(feat="1f41d", lines=[("tuck", "Bus-y bee makes hon-ey sweet"), ("all", "hon-ey sweet"), ("all", "hon-ey sweet"),
                                    ("tuck", "bus-y bee makes hon-ey sweet so"), ("all", "yum yum yum for me")])],
         lead_col="#f06595", soft=True)
    G("meadow", "tuck", "What colour was the lamb?", ["b:#ffffff", "b:#4dabf7", "b:#51cf66"], 0, "momo", "White! White as snow!")
    G("meadow", "momo", "Who makes honey?", ["1f41b", "1f41d", "1f41e"], 1, "bubbs", "The bee! Buzz buzz, sweet honey!")
    T("meadow", ("pip", "Now wiggle time! Stand up everybody!", "1f98b", "jump"))
    SONG("If You're Happy and You Know It", "meadow", 126, HAPPY, HAPPY_CH,
         [happy("bubbs", "clap your hands", "clap", "clap"), happy("pip", "flap your wings", "boing", "wiggle"),
          happy("momo", "hop like me", "boing", "jump"), happy("tuck", "stomp your feet", "stomp", "jump"), happy("all", "shout hoo-ray", "pop", "jump")],
         lead_col="#f08c00", groove=True)
    SONG("Head, Shoulders, Knees and Toes", "meadow", 108, HEAD, HEAD_CH, [head("momo"), head()], lead_col="#2f9e44", groove=True)
    SONG("Head, Shoulders... Faster!", "meadow", 140, HEAD, HEAD_CH, [head("pip"), head()], lead_col="#e03131", groove=True)
    G("meadow", "bubbs", "Touch your nose! Which one is the nose?", ["1f443", "1f9b6", "1f44b"], 0, "pip", "The nose! Boop!")
    SONG("Can You See Something?", "meadow", 112, MARY, MARY_CH,
         [colour("pip", "red", "a red lad-y-bug", "1f41e"), colour("momo", "yel-low", "a sun-flow-er bright", "1f33b", True),
          colour("tuck", "green", "a cat-er-pil-lar", "1f41b"), colour("bubbs", "or-ange", "a big but-ter-fly", "1f98b", True)],
         lead_col="#ff6b6b")
    G("meadow", "tuck", "Which one is red?", ["1f41b", "1f41e", "1f33b"], 1, "momo", "The ladybug! Red with black spots!")
    G("meadow", "pip", "Which one is yellow?", ["1f33b", "1f41e", "1f41b"], 0, "bubbs", "The sunflower! Bright yellow!")

    # ================================================================ 6. Forest: where is everyone? + Itsy reprise
    T("forest", ("momo", "Itsy climbed up a tall tree! Where did Pip go?", "1f333", "ask"))
    SONG("Where Is Pip?", "forest", 100, FRERE, FRERE_CH, [where("pip", "Pip-py"), where("tuck", "Tuck-y"), where("momo", "Mo-mo")],
         lead_col="#2b8a3e")
    G("forest", "bubbs", "Who hides in the forest?", ["1f994", "1f42c", "1f42e"], 0, "pip", "The hedgehog! Spiky little hedgehog!")
    G("forest", "pip", "Who says hoo hoo?", ["1f98a", "1f989", "1f43f"], 1, "tuck", "The owl. Hoo hoo.")
    T("forest", ("bubbs", "Itsy's song again! Our friends want a turn!", "1f577", "jump"))
    SONG("The Itsy Bitsy Spider, Again!", "forest", 112, ITSY, ITSY_CH,
         [itsy("pip", "The yel-low lit-tle chick-en hopped up the sun-ny hill", "Down came the rain and Pip-py had a spill",
               "Out came the sun and dried up all the rain", "And the yel-low lit-tle chick-en hopped up the hill a-gain", "1f425"),
          itsy("bubbs", "The round and bounc-y Bubbs went bounc-ing up the big slide", "Down came the rain and made a splash-y ride",
               "Out came the sun and dried up all the slide", "And the round and bounc-y Bubbs bounced up the big slide a-gain", "1fae7"),
          itsy("momo", "The bus-y lit-tle bum-ble bee flew up the flow-er", "Down came the wind and blew the bee a-way",
               "Out came the sun and so the bee could play", "And the bus-y lit-tle bee flew up the flow-er a-gain", "1f41d"),
          itsy("all", "The it-sy bit-sy spi-der climbed up the wa-ter spout", "Down came the rain and washed the spi-der out",
               "Out came the sun and dried up all the rain", "And the it-sy bit-sy spi-der climbed up the spout a-gain")],
         lead_col="#7048e8", groove=True)
    G("forest", "momo", "Who hopped up the hill?", ["1f425", "1f41d", "1f577"], 0, "bubbs", "Pip! The little yellow chick!")
    G("forest", "tuck", "What blew the bee away?", ["2600", "1f32c", "1f319"], 1, "pip", "The wind! Whoosh!")
    T("forest", ("tuck", "Uh oh. A little mouse ran up the clock tower.", "1f42d", "pop"))
    SONG("Hickory Dickory Dock", "forest", 116, HICKORY, HICKORY_CH,
         [hickory("momo", "one", "ran down", "slide"), hickory("tuck", "two", "said boo", "boing"), hickory("pip", "three", "said whee", "slide"),
          hickory("bubbs", "four", "said more", "honk")], lead_col="#c2255c")
    G("forest", "bubbs", "Who ran up the clock?", ["1f42d", "1f577", "1f422"], 0, "momo", "The mouse! Squeak squeak!")
    G("forest", "pip", "How many mushrooms?", ["t:8", "t:6", "t:3"], 1, "tuck", "Six mushrooms. Count them. Six.", ("1f344", 6))

    # ================================================================ 7. Bus to the picnic
    T("road", ("pip", "Beep beep! The bus is here! Itsy wants to ride!", "1f68c", "jump"))
    SONG("The Wheels on the Bus", "road", 120, WHEELS, WHEELS_CH,
         [busverse("bubbs", "wheels", "go", ("round", "and", "round")), busverse("pip", "horn", "goes", ("beep", "beep", "beep")),
          busverse("momo", "bell", "goes", ("ding", "ding", "ding")), busverse("tuck", "pig", "says", ("oink", "oink", "oink"), "1f437"),
          busverse("all", "friends", "go", ("yay", "yay", "yay"))],
         lead_col="#f59f00", groove=True)
    G("road", "momo", "What goes round and round?", ["1f6aa", "1f6de", "1f6cf"], 1, "pip", "The wheels! Round and round!")
    G("road", "tuck", "What colour is the bus?", ["b:#ffd43b", "b:#ff4d4d", "b:#4dabf7"], 0, "bubbs", "Yellow! A big yellow bus!")
    T("road", ("momo", "Look out the window! Count the cars!", "1f697", "ask"))
    G("road", "pip", "How many cars?", ["t:4", "t:7", "t:2"], 0, "momo", "Four cars! Vroom vroom!", ("1f697", 4))

    # ================================================================ 8. Picnic
    T("picnic", ("tuck", "Picnic time. I smell hot buns.", "1f9c1", "laugh"))
    SONG("Hot Cross Buns", "picnic", 108, BUNS, BUNS_CH,
         [buns("bubbs", "Hot cross buns", "one a pen-ny two a pen-ny", "1f9c1"),
          buns("pip", "Straw-ber-ries", "one for Tuck-y one for Pip-py", "1f353"),
          buns("momo", "Count the plums", "one two three four five six sev-en", "1f347"),
          buns("tuck", "Yum-my cake", "Tuck ate all of it al-read-y", "1f382")],
         tr=5, lead_col="#f08c00", groove=True)
    G("picnic", "momo", "Who ate all the cake?", ["1f425", "1f422", "1f430"], 1, "pip", "Tuck! Silly Tuck! Ha ha!")
    G("picnic", "pip", "Which one is a strawberry?", ["1f353", "1f34c", "1f347"], 0, "bubbs", "The red strawberry! Yum!")
    G("picnic", "bubbs", "How many apples?", ["t:9", "t:5", "t:7"], 2, "tuck", "Seven apples. Seven. Crunch.", ("1f34e", 7))
    T("picnic", ("pip", "Balloons! Everyone gets one!", "1f388", "jump"))
    SONG("The Balloon Song", "picnic", 112, MARY, MARY_CH,
         [balverse("pip", "Mo-mo", "has", "red", "#ff4d4d"), balverse("momo", "Tuck", "has got", "blue", "#4dabf7"),
          balverse("tuck", "Pip", "has got", "gold", "#ffd43b"), balverse("bubbs", "It-sy", "has", "green", "#51cf66")],
         lead_col="#e64980", groove=True)
    G("picnic", "tuck", "What colour is Momo's balloon?", ["b:#4dabf7", "b:#ff4d4d", "b:#51cf66"], 1, "momo", "Red! My balloon is red!")
    G("picnic", "momo", "What colour is Tuck's balloon?", ["b:#ffd43b", "b:#51cf66", "b:#4dabf7"], 2, "pip", "Blue! Tuck's balloon is blue!")
    T("picnic", ("momo", "Uh oh, the monkeys are jumping on the picnic blanket!", "1f412", "laugh"))
    SONG("Five Little Monkeys", "picnic", 122, MONKEYS, MONKEYS_CH,
         [monkeys(5, "Five"), monkeys(4, "Four"), monkeys(3, "Three"), monkeys(2, "Two"), monkeys(1, "One")], lead_col="#e8590c", groove=True)
    G("picnic", "bubbs", "How many monkeys at the start?", ["t:5", "t:3", "t:1"], 0, "pip", "Five little monkeys!", ("1f412", 5))
    G("picnic", "pip", "Who called the doctor?", ["1f430", "1f422", "1f425"], 0, "tuck", "Momo did. Clever Momo.")

    # ================================================================ 9. Beach
    T("beach", ("bubbs", "Itsy found the beach! Splash splash!", "1f3d6", "jump"))
    SONG("Down in the Sea", "beach", 112, WHEELS, WHEELS_CH,
         [sea("bubbs", "fish", ("blub", "blub", "blub"), "1f41f"), sea("pip", "crabs", ("snip", "snip", "snip"), "1f980"),
          sea("momo", "whales", ("splash", "splash", "splash"), "1f433"), sea("tuck", "waves", ("swish", "swish", "swish"), "1f30a")],
         lead_col="#1c7ed6", groove=True)
    G("beach", "tuck", "Who goes snip snip?", ["1f433", "1f980", "1f41f"], 1, "momo", "The crab! Snip snip!")
    G("beach", "momo", "Which one is biggest?", ["1f41f", "1f980", "1f433"], 2, "bubbs", "The whale! A great big whale!")
    G("beach", "pip", "How many shells?", ["t:3", "t:8", "t:6"], 1, "tuck", "Eight shells. A lot of shells.", ("1f41a", 8))
    T("beach", ("pip", "Let's build a sand bridge! Then knock it down!", "1f309", "jump"))
    SONG("London Bridge", "beach", 112, LONDON, LONDON_CH,
         [bridge("pip", "Lon-don Bridge is", "fall-ing down", "1f309"), bridge("bubbs", "Build it up with", "sand and shells", "1f41a"),
          bridge("tuck", "Here's a wave so", "big and wet", "1f30a", "splash a-gain now"), bridge("all", "Now the bridge is", "big and strong", "1f44d")],
         tr=3, lead_col="#e8590c", groove=True)
    G("beach", "bubbs", "What knocked the bridge down?", ["1f30a", "1f41f", "2600"], 0, "pip", "A big wave! Splash!")
    SONG("The Silly Noodle Dance", "beach", 130, NOODLE, NOODLE_CH, [NOOD(), NOOD()], lead_col="#f76707", groove=True)

    # ================================================================ 9b. Afternoon: bus to the zoo
    T("road", ("momo", "Itsy climbed onto the zoo train! Let's follow her!", "1f682", "jump"))
    SONG("The Zoo Train", "road", 118, WHEELS, WHEELS_CH,
         [train("bubbs", "wheels", "go", "chug", "1f682"), train("pip", "horn", "goes", "toot"), train("momo", "bear", "goes", "grr", "1f43b"),
          train("tuck", "seal", "goes", "arf", "1f9ad"), train("all", "friends", "go", "yay")],
         lead_col="#f59f00", groove=True)
    G("road", "tuck", "What goes toot toot?", ["1f68c", "1f682", "1f6b2"], 1, "pip", "The train! Toot toot!")
    T("zoo", ("pip", "We made it to the zoo! Who can we see?", "1f981", "jump"))
    SONG("If You're Ready for the Zoo", "zoo", 126, HAPPY, HAPPY_CH,
         [trip("bubbs", "clap your hands", "clap", "clap"), trip("momo", "hop like me", "boing", "jump"),
          trip("tuck", "stomp your feet", "stomp", "jump"), trip("all", "shout hoo-ray", "pop", "jump")],
         lead_col="#e8590c", groove=True)
    SONG("Bubbs and Friends Went to the Zoo", "zoo", 116, OLDMAC, OLDMAC_CH,
         [zoo("pip", "bear", "grr", "1f43b"), zoo("momo", "seal", "arf", "1f9ad"), zoo("tuck", "snake", "hiss", "1f40d"), zoo("all", "owl", "hoo", "1f989")],
         lead_col="#2f9e44", groove=True)
    G("zoo", "bubbs", "Who says hiss?", ["1f40d", "1f43b", "1f989"], 0, "momo", "The snake! Hissss!")
    G("zoo", "pip", "Who says grr?", ["1f9ad", "1f989", "1f43b"], 2, "tuck", "The bear. Grrr. A big brown bear.")
    G("zoo", "momo", "Who has a long neck?", ["1f418", "1f992", "1f981"], 1, "pip", "The giraffe! So tall!")
    G("zoo", "tuck", "Who has a long trunk?", ["1f418", "1f993", "1f427"], 0, "bubbs", "The elephant! Toot!")
    T("zoo", ("momo", "Look! Penguins! Let's count them!", "1f427", "jump"))
    SONG("Ten Little Penguins", "zoo", 108, TEN, TEN_CH,
         [tenverse("momo", "pen-guins", "slide", "1f427"), tenverse("pip", "zeb-ras", "run", "1f993"),
          tenverse("tuck", "li-ons", "roar", "1f981"), tenverse("all", "pen-guins", "slide", "1f427")],
         tr=5, lead_col="#1c7ed6")
    G("zoo", "bubbs", "How many penguins?", ["t:6", "t:3", "t:9"], 0, "momo", "Six penguins! Waddle waddle!", ("1f427", 6))
    G("zoo", "pip", "How many lions?", ["t:2", "t:4", "t:8"], 0, "tuck", "Two lions. Roar. Roar.", ("1f981", 2))
    T("zoo", ("pip", "That zebra has a name! Let's spell it!", "1f993", "ask"))
    SONG("Z-E-B-R-A", "zoo", 128, BINGO, BINGO_CH,
         [zebra("pip", 0), zebra("momo", 1), zebra("tuck", 2), zebra("bubbs", 3), zebra("all", 4), zebra("all", 5)], lead_col="#495057", groove=True)
    G("zoo", "momo", "Which letter does zebra start with?", ["t:Z", "t:B", "t:M"], 0, "pip", "Z! Z for zebra!")
    T("zoo", ("momo", "Some animals are hiding! Peekaboo game!", "1f648", "ask"))
    SONG("Where's the Seal?", "zoo", 104, FRERE, FRERE_CH,
         [peek("pip", "seal", "1f9ad"), peek("tuck", "snake", "1f40d"), peek("momo", "owl", "1f989")], lead_col="#2b8a3e")
    G("zoo", "pip", "Who was hiding first?", ["1f9ad", "1f427", "1f412"], 0, "momo", "The seal! Peekaboo, seal!")
    G("zoo", "bubbs", "Who says hoo hoo?", ["1f427", "1f989", "1f412"], 1, "tuck", "The owl. Hoo hoo.")
    T("zoo", ("tuck", "Monkeys. Jumping again. Of course.", "1f412", "laugh"))
    SONG("Five Little Monkeys, Again!", "zoo", 130, MONKEYS, MONKEYS_CH, [monkeys(3, "Three"), monkeys(2, "Two"), monkeys(1, "One")],
         lead_col="#e8590c", groove=True)
    G("zoo", "bubbs", "How many monkeys now?", ["t:0", "t:2", "t:5"], 0, "momo", "None! No more monkeys jumping!")

    # ================================================================ 9c. Playground: shapes and letters (top quiz formats)
    T("playroom", ("bubbs", "Back home! Itsy wants to play a shape game!", "1f577", "jump"))
    SONG("Can You See a Shape?", "playroom", 112, MARY, MARY_CH,
         [colour("pip", "round", "a big bounc-y ball", "26bd"), colour("momo", "square", "a big pres-ent box", "1f381"),
          colour("tuck", "point-y", "a pi-zza slice yum", "1f355", True), colour("bubbs", "star-ry", "a big gold-en star", "2b50", True)],
         lead_col="#4263eb", groove=True)
    G("playroom", "momo", "Which one is a circle?", ["1f7e5", "1f7e2", "1f53a"], 1, "pip", "The circle! Round and round!")
    G("playroom", "tuck", "Which one is a triangle?", ["1f53a", "1f7e2", "1f7e5"], 0, "bubbs", "The triangle! Three pointy corners!")
    G("playroom", "pip", "Which one is a square?", ["1f7e2", "1f53a", "1f7e5"], 2, "momo", "The square! Four sides!")
    G("playroom", "bubbs", "Which one is a star?", ["2764", "2b50", "1f7e2"], 1, "tuck", "The star. Twinkle twinkle.")
    G("playroom", "momo", "Which one is a heart?", ["2b50", "1f53a", "2764"], 2, "pip", "The heart! A big red heart!")
    T("playroom", ("pip", "Now a letter game! Say it before Bubbs!", "1f524", "ask"))
    G("playroom", "bubbs", "Which one starts with B? B, b, bee!", ["1f41d", "1f34e", "1f436"], 0, "pip", "The bee! B for bee!")
    G("playroom", "pip", "Which one starts with A? A, a, apple!", ["1f431", "1f34e", "2600"], 1, "momo", "The apple! A for apple!")
    G("playroom", "momo", "Which one starts with D? D, d, dog!", ["1f436", "1f41f", "1f42e"], 0, "tuck", "The dog. D for dog. Woof.")
    G("playroom", "tuck", "Which one starts with F? F, f, fish!", ["1f437", "1f981", "1f41f"], 2, "bubbs", "The fish! F for fish!")
    G("playroom", "bubbs", "Which one starts with S? S, s, spider!", ["1f577", "1f434", "1f42d"], 0, "pip", "Itsy! S for spider!")
    T("playroom", ("momo", "Bubble time! Let's count and pop!", "1fae7", "jump"))
    SONG("Ten Little Bubbles", "playroom", 108, TEN, TEN_CH,
         [tenverse("bubbs", "bub-bles", "pop", "1fae7"), tenverse("pip", "ap-ples", "yum", "1f34e"), tenverse("all", "bub-bles", "pop", "1fae7")],
         tr=5, lead_col="#1c7ed6")
    G("playroom", "tuck", "How many bubbles?", ["t:10", "t:4", "t:7"], 0, "pip", "Ten bubbles! Pop pop pop!", ("1fae7", 10))
    SONG("Colours All Around", "playroom", 112, MARY, MARY_CH,
         [colour("momo", "pur-ple", "a juic-y grape bunch", "1f347", True), colour("pip", "red", "a big red ap-ple", "1f34e"),
          colour("tuck", "or-ange", "a crunch-y car-rot", "1f955", True), colour("bubbs", "blue", "a bub-ble like me", "1fae7")],
         lead_col="#ae3ec9", groove=True)
    G("playroom", "pip", "Which one is purple?", ["1f34e", "1f347", "1f955"], 1, "momo", "The grapes! Purple grapes!")
    G("playroom", "momo", "Which one is orange?", ["1f955", "1f347", "1f34e"], 0, "tuck", "The carrot. Crunchy and orange.")
    SONG("If You're Happy... Extra Fast!", "playroom", 144, HAPPY, HAPPY_CH,
         [happy("pip", "clap your hands", "clap", "clap"), happy("tuck", "stomp your feet", "stomp", "jump"), happy("all", "shout hoo-ray", "pop", "jump")],
         lead_col="#f08c00", groove=True)
    SONG("Head, Shoulders... Super Fast!", "playroom", 160, HEAD, HEAD_CH, [head("tuck"), head()], lead_col="#e03131", groove=True)

    # ================================================================ 10. Sunset: wind down
    T("sunset", ("momo", "The sun is going down. Itsy is getting sleepy.", "1f305", "dong"))
    SONG("Are You Sleepy, Friends?", "sunset", 92, FRERE, FRERE_CH,
         [sleeping("momo", "Are you sleep-y", "Lit-tle Tuck", "time to go to bed now", "dong"),
          sleeping("pip", "Are you yawn-ing", "Mo-mo bun", "stars are com-ing out now", "dong")],
         lead_col="#7048e8", soft=True)
    G("sunset", "tuck", "What comes out at night?", ["2600", "2b50", "1f308"], 1, "momo", "The stars! Twinkle twinkle!")
    SONG("Twinkle, Twinkle, Little Star", "night", 84, TWINKLE, TWINKLE_CH,
         [dict(mode="twinkle", lines=[("all", "Twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are"),
                                      ("momo", "up a-bove the world so high"), ("momo", "like a dia-mond in the sky"),
                                      ("all", "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")])],
         lead_col="#5f3dc4", soft=True)
    T("night", ("pip", "Look! Itsy is climbing up to see the moon!", "1f319", "pop"))
    SONG("The Itsy Bitsy Spider, Goodnight", "night", 90, ITSY, ITSY_CH,
         [itsy("all", "The it-sy bit-sy spi-der climbed up to see the moon", "Down came the night and stars came out so soon",
               "Out came a yawn and all the friends said night", "And the it-sy bit-sy spi-der slept in the warm moon-light")],
         lead_col="#5f3dc4", soft=True)
    G("night", "bubbs", "What did Itsy climb up to see?", ["2600", "1f319", "1f308"], 1, "pip", "The moon! Goodnight, moon!")
    T("night", ("tuck", "Which song was your favourite? Sing it again tomorrow.", "1f3b5", "dong"))
    S.append(show.Card("night", "See You Next Time!", "More Bubbs & Friends songs coming soon",
                       ("bubbs", "Bye bye! Goodnight, Itsy! Goodnight, friends!")))
    return bfx.same_place_cuts(list(S))
