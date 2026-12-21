"""Bubbs & Friends, Episode 3: The Silly Party (bouncy beat, silly sound effects on the beat)."""
from show import Talk, Song, Game, Title, Card
from ep1 import FRERE, FRERE_CH, THEME, THEME_CH, L

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep3-the-silly-party"
EMOJI = ["1f44f", "1f9b6", "1f443", "1f44b", "1f412", "1f6cf", "1f9d1", "1f436", "26f5", "1f40a", "1f981", "1f42d", "1f986", "1f6c1", "1f570",
         "1f35c", "1f36e", "1f998", "1f427", "1f996", "1f426", "1f37f", "1fae7", "1f388", "1f389", "1f382", "1f973", "2b50", "1f634", "1f31e",
         "1f3b5", "1f431", "1f9e6"]

# ---- tunes (traditional, public domain; written straight 4/4 so every syllable lands on the beat) ----
# "If you're happy and you know it": 9 bars, '*' beats are filled by sound effects
HAPPY = ("r:3 G3:.5 G3:.5 | C4:.5 C4:.5 C4:.5 C4:.5 C4:.5 C4:.5 B3:.5 C4:.5 | D4 D4 D4 G3:.5 G3:.5 | D4:.5 D4:.5 D4:.5 D4:.5 D4:.5 D4:.5 C4:.5 D4:.5 | "
         "E4 E4 E4 E4:.5 E4:.5 | F4:.5 F4:.5 F4:.5 F4:.5 F4:.5 F4:.5 A4:.5 A4:.5 | F4:.5 F4:.5 E4:.5 E4:.5 E4:.5 E4:.5 C4:.5 C4:.5 | "
         "D4:.5 D4:.5 D4:.5 C4:.5 B3:.5 B3:.5 A3:.5 B3:.5 | C4 C4 C4 r")
HAPPY_CH = ["C", "C", "G", "G", "C", "F", "C", "G", "C"]
MONKEYS = ("G4 E4:.5 E4:.5 G4 E4 | G4:.5 G4:.5 E4:.5 E4:.5 G4 C5 | A4 A4 A4 G4:.5 G4:.5 | E4 C4 C4 r | "
           "D4:.5 D4:.5 D4:.5 D4:.5 E4:.5 E4:.5 F4:.5 F4:.5 | G4 G4 E4:2 | G4:.5 G4:.5 A4:.5 A4:.5 G4:.5 G4:.5 E4:.5 E4:.5 | C4:2 C5 r")
MONKEYS_CH = ["C", "C", "F", "C", "G", "C", "F/G", "C"]
HEAD = ("C4 E4:.5 E4:.5 G4:.5 G4:.5 A4 | G4:.5 G4:.5 A4 A4 r | D4 F4:.5 F4:.5 A4:.5 A4:.5 B4 | A4:.5 A4:.5 B4 B4 r | "
        "C5:.5 C5:.5 B4:.5 B4:.5 A4:.5 A4:.5 G4:.5 G4:.5 | C4 E4:.5 E4:.5 G4:.5 G4:.5 A4 | G4:.5 D4:.5 C4 C4 r | r:4")
HEAD_CH = ["C", "F/C", "G", "G/C", "F", "C", "G/C", "C"]
BINGO = ("r:3 G3 | C4 C4 G3 G3 | A3 A3 G3 G3 | C4 C4 D4 D4 | E4:2 C4:2 | E4:.5 E4:.5 F4:.5 F4:.5 G4:2 | D4:.5 D4:.5 E4:.5 E4:.5 F4:2 | "
         "C4:.5 C4:.5 D4:.5 D4:.5 E4:2 | D4 D4 C4 B3:.5 B3:.5 | C4:2 C4 r")
BINGO_CH = ["C", "C", "F", "C", "C", "C", "G", "C", "G", "C"]
ROW = ("C4 C4 C4:.5 D4:.5 E4 | E4:.5 D4:.5 E4:.5 F4:.5 G4:2 | C5:.5 C5:.25 C5:.25 G4:.5 G4:.25 G4:.25 E4:.5 E4:.25 E4:.25 C4:.5 C4:.25 C4:.25 | "
       "G4:.5 F4:.5 E4:.5 D4:.5 C4:2")
ROW_CH = ["C", "C/G", "C", "G/C"]
HICKORY = ("C4:.5 D4:.25 E4:.25 F4:.5 G4:.25 A4:.25 G4 r | E4:.5 E4:.5 F4:.5 F4:.5 G4:.5 G4 r:.5 | A4:.5 A4:.5 G4:.5 F4:.5 E4 r | "
           "D4:.5 E4:.5 F4:.5 D4:.5 G4 r | C4:.5 D4:.25 E4:.25 F4:.5 G4:.25 A4:.25 C4 r | G3 C4 G3 C4")
HICKORY_CH = ["C", "F/C", "C/G", "G", "C", "G/C"]
WEASEL = "C4 C4:.5 D4:.5 D4:.5 E4:.5 G4:.5 E4:.5 | C4:.5 C4:.5 D4:.5 D4:.5 E4:.5 E4:.5 C4 | C4:.5 C4:.5 D4:.5 D4:.5 E4:.5 G4:.5 E4:.5 C4:.5 | A4 D4:.5 F4:.5 E4 C4"
WEASEL_CH = ["C", "G/C", "C", "F/G"]
# an original bouncy tune for the freeze dance
NOODLE = ("E4:.5 E4:.5 G4:.5 E4:.5 D4 C4 | G4:.5 G4:.5 G4:.5 G4:.5 C5 C5 | F4:.5 F4:.5 A4:.5 F4:.5 E4 C4 | G4:.5 G4:.5 G4:.5 G4:.5 C4 r | "
          "A4:.5 A4:.5 A4:.5 A4:.5 G4:.5 G4:.5 E4 | A4:.5 A4:.5 A4:.5 A4:.5 G4:.5 G4:.5 E4 | F4:.5 F4:.5 F4:.5 F4:.5 E4:.5 E4:.5 D4:.5 D4:.5 | G4 C4:2 r")
NOODLE_CH = ["C", "C", "F", "C", "F", "C/G", "F/G", "C"]
_SND = "C4:.5 C4:.5 E4:.5 G4:.5 C5 C5 | A4:.5 A4:.5 G4:.5 E4:.5 C5 C5 | F4:.5 F4:.5 F4:.5 F4:.5 E4:.5 E4:.5 D4:.5 D4:.5 | G4:.5 G4:.5 G4:.5 G4:.5 C4:2"
SOUNDS = _SND + " | " + _SND
SOUNDS_CH = ["C", "F/C", "F", "G"] * 2


def happy(lead, act, h, move=None, feat=None):
    line = f"If you're hap-py and you know it {act}"
    return dict(move=move, feat=feat, lines=[(lead, f"{line} *{h} *{h}"), ("all", f"{line} *{h} *{h}"),
                                             (lead, "If you're hap-py and you know it then your face will sure-ly show it"), ("all", f"{line} *{h} *{h}")])


def monkeys(n, word, last="no more mon-keys jump-ing on the"):
    return dict(many=("1f412", n), lines=[("pip", f"{word} lit-tle {'mon-keys' if n > 1 else 'mon-key'} jump-ing on the bed *boing"),
                                          ("tuck", "one fell off and bumped his head *bonk"), ("momo", "Mo-mo called the doc-tor and the doc-tor said"),
                                          ("all", f"{last} bed *slide")])


def head(who="all"):
    return dict(move="reach", lines=[(who, "Head shoul-ders knees and toes"), ("all", "knees and toes *clap"), (who, "head shoul-ders knees and toes"),
                                     ("all", "knees and toes *clap"), (who, "and eyes and ears and mouth and nose"), ("all", "head shoul-ders knees and toes"),
                                     ("all", "knees and toes *clap")])


def bingo(lead, k, h="clap"):
    letters = ["B", "I", "N", "G", "O"]
    spell = " ".join(f"*{h}" if i < k else L(c) for i, c in enumerate(letters))
    return dict(mode="big", feat="1f436", lines=[(lead, "There was a far-mer had a dog and Bin-go was his name-o"), ("all", spell), ("all", spell), ("all", spell),
                                                  ("all", "and Bin-go was his name-o")])


def row(lead, where, line3, line4, code):
    return dict(feat=["26f5", code], lines=[("all", "Row row row your boat"), ("all", f"gent-ly {where}"), (lead, line3), (lead, line4)])


def hickory(lead, n, end, hit):
    return dict(feat=["1f570", "1f42d"], lines=[(lead, "Hick-o-ry dick-o-ry dock"), (lead, "the mouse ran up the clock"), ("all", f"the clock struck {n} *dong"),
                                                ("all", f"the mouse {end} *{hit}"), ("all", "hick-o-ry dick-o-ry dock"), ("all", "*tick *tock *tick *tock")])


def weasel(lead, a, b, c, d, code):
    return dict(feat=code, lines=[(lead, a), (lead, b), ("all", c), ("all", "*pop " + d)])


def noodle(lead, a1, a2, b1, b2, codes, move):
    return dict(feat=codes, move=move, lines=[(lead, a1), (lead, a2), ("all", b1), ("all", b2), ("all", "shake shake shake it to the left"),
                                              ("all", "shake shake shake it to the right"), ("all", "be a sil-ly sil-ly noo-dle"), ("all", "and freeze")])


def sound(lead, name, h, a=None):
    a = a or f"{name} goes " + " ".join([f"*{h}"] * (6 - 2 - name.count("-")))
    return dict(lines=[(lead, a), (lead, a), ("all", "that's the sil-li-est sound a-round"), ("all", "can you make it too"),
                       ("all", f"ev-ery-bod-y *{h} *{h}"), ("all", f"ev-ery-bod-y *{h} *{h}"), ("all", "that's the sil-li-est sound a-round"), ("all", f"ha ha ha ha *{h}")])


def episode():
    S = []
    S.append(Title(SHOW, 3, "The Silly Party"))
    S.append(Song("Bubbs and Friends!", "meadow", 124, THEME + " " + THEME, THEME_CH * 2,
                  [dict(lines=[("all", "Bubbs and friends hoo-ray"), ("all", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="clap"),
                   dict(lines=[("bubbs+tuck", "Stomp your feet hoo-ray"), ("pip+momo", "wig-gle all the way"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="jump")],
                  lead_col="#35b8f0", groove=True))
    S.append(Talk("playroom", [("pip", "Guess what day it is? It's party day!", "1f389"), ("tuck", "A party? With cake?", "1f382"),
                               ("momo", "With cake, balloons, and very silly songs!", "1f388"), ("bubbs", "If you are happy, show me a big smile!"),
                               ("pip", "Let's start the party. Clap along with us!", "1f44f")]))
    S.append(Song("If You're Happy and You Know It", "playroom", 126, HAPPY, HAPPY_CH,
                  [happy("bubbs", "clap your hands", "clap", "clap", "1f44f"), happy("tuck", "stomp your feet", "stomp", "jump", "1f9b6"),
                   happy("pip", "honk your nose", "honk", "wiggle", "1f443"), happy("momo", "jump up high", "boing", "jump"),
                   happy("tuck", "flap your wings", "tweet", "sway", "1f426"), happy("all", "clap your hands", "clap", "clap", "1f44f")],
                  gap=4, lead_col="#f03e8c", intro_say=("bubbs", "If you're happy and you know it!"), groove=True))
    S.append(Talk("playroom", [("tuck", "Honk honk! My nose is a trumpet!", "1f443"), ("momo", "Ha ha! Tuck, you are so silly."),
                               ("pip", "Quick! Can you find the right one?")]))
    S.append(Game("playroom", ("momo", "Which one do we clap? Find the hands!"), ["1f9b6", "1f44f", "1f443"], 1, ("pip", "Clap clap! Those are hands!")))
    S.append(Game("playroom", ("bubbs", "Which one do we stomp? Find the feet!"), ["1f9b6", "1f443", "1f44b"], 0, ("tuck", "Stomp stomp! That is a foot!")))
    S.append(Game("playroom", ("tuck", "Which one goes honk? Find the nose!"), ["1f44b", "1f44f", "1f443"], 2, ("momo", "Honk honk! That is a nose!")))
    S.append(Talk("playroom", [("pip", "Uh oh. Who is bouncing on my bed?", "1f6cf"), ("bubbs", "It's the monkeys! Five cheeky little monkeys!", "1f412"),
                               ("momo", "Monkeys! No jumping on the bed!"), ("tuck", "Let's count them as they fall. Boing!")]))
    S.append(Song("Five Little Monkeys", "playroom", 122, MONKEYS, MONKEYS_CH,
                  [monkeys(5, "Five"), monkeys(4, "Four"), monkeys(3, "Three"), monkeys(2, "Two"), monkeys(1, "One"),
                   dict(feat="1f634", lines=[("pip", "No lit-tle mon-keys jump-ing on the bed *boing"), ("tuck", "now they're snor-ing in the bed *bonk"),
                                             ("momo", "Mo-mo tip-toed in and then the doc-tor said"), ("all", "good night mon-keys sleep-ing in the bed *slide")])],
                  gap=4, lead_col="#e8590c", intro_say=("pip", "Five little monkeys!"), groove=True))
    S.append(Game("playroom", ("bubbs", "How many monkeys can you see?"), ["t:2", "t:3", "t:5"], 1, ("pip", "Three! One, two, three cheeky monkeys!"), show=("1f412", 3)))
    S.append(Game("playroom", ("momo", "How many monkeys now?"), ["t:1", "t:4", "t:2"], 0, ("tuck", "Just one! One little monkey!"), show=("1f412", 1)))
    S.append(Talk("meadow", [("momo", "Let's go outside and wiggle our bodies!", "1f31e"), ("bubbs", "Touch your head. Now your shoulders. Now your knees!"),
                             ("tuck", "And my toes... oof! They are far away."), ("pip", "Ready? Let's sing it nice and slow.")]))
    S.append(Song("Head, Shoulders, Knees and Toes", "meadow", 104, HEAD, HEAD_CH, [head("bubbs"), head()], lead_col="#2f9e44",
                  intro_say=("momo", "Head, shoulders, knees and toes!"), groove=True))
    S.append(Talk("meadow", [("pip", "That was too easy! Faster!"), ("tuck", "Faster? Oh no...")]))
    S.append(Song("Head, Shoulders... Faster!", "meadow", 132, HEAD, HEAD_CH, [head("pip"), head()], lead_col="#f08c00", groove=True))
    S.append(Talk("meadow", [("momo", "Super duper fast this time!"), ("tuck", "My arms are getting all tangled up!"), ("bubbs", "Ha ha! Go, go, go!")]))
    S.append(Song("Head, Shoulders... Super Fast!", "meadow", 156, HEAD, HEAD_CH, [head("momo"), head()], lead_col="#e03131", groove=True))
    S.append(Talk("meadow", [("tuck", "Phew! I am dizzy.", "1f973"), ("pip", "Tuck, your nose is on your knees! Ha ha!"), ("bubbs", "Everybody, take a big breath. In... and out.")]))
    S.append(Game("meadow", ("pip", "Which one do we use to see? Find the eyes!"), ["t:eyes", "t:toes", "t:knees"], 0, ("bubbs", "Eyes! We see with our eyes!")))
    S.append(Talk("farm", [("bubbs", "Look who came to the party! A farmer and his dog.", "1f436"), ("momo", "The dog's name is Bingo! Woof woof!"),
                           ("pip", "Let's spell his name. And each time, we swap a letter for a clap!", "1f44f")]))
    S.append(Song("Bingo", "farm", 120, BINGO, BINGO_CH,
                  [bingo("tuck", 0), bingo("pip", 1), bingo("momo", 2), bingo("bubbs", 3), bingo("tuck", 4), bingo("all", 5),
                   bingo("all", 5, "honk")], gap=4, lead_col="#ae3ec9", intro_say=("momo", "Bingo!"), groove=True))
    S.append(Talk("farm", [("tuck", "We honked the whole name! Honk honk!", "1f443"), ("momo", "Bingo is wagging his tail. He liked it!")]))
    S.append(Game("farm", ("momo", "Which letter does Bingo start with?"), ["t:D", "t:B", "t:O"], 1, ("bubbs", "B! B is for Bingo!")))
    S.append(Game("farm", ("tuck", "Which letter is at the end of Bingo?"), ["t:O", "t:N", "t:G"], 0, ("pip", "O! B, I, N, G, O!")))
    S.append(Talk("pond", [("pip", "Let's go sailing on the pond!", "26f5"), ("bubbs", "Row, row, row! Pull your arms like this."),
                           ("tuck", "But watch out... there could be a crocodile!", "1f40a"), ("momo", "If you see one... scream! Ha ha!")]))
    S.append(Song("Row, Row, Row Your Boat", "pond", 112, ROW, ROW_CH,
                  [row("bubbs", "down the stream", "mer-ri-ly mer-ri-ly mer-ri-ly mer-ri-ly", "life is but a dream", "1f986"),
                   row("tuck", "down the stream", "look there is a big snap-py snap-py croc-o-dile", "don't for-get to scream", "1f40a"),
                   row("momo", "to the shore", "look there is a big and hair-y roar-y li-on", "don't for-get to roar", "1f981"),
                   row("pip", "down the creek", "look there's a tin-y tin-y squeak-y lit-tle mouse", "don't for-get to squeak", "1f42d"),
                   row("tuck", "in the bath", "look there is a yel-low yel-low rub-ber duck-y", "don't for-get to laugh", "1f986"),
                   row("all", "down the stream", "mer-ri-ly mer-ri-ly mer-ri-ly mer-ri-ly", "life is but a dream", "1f31e")],
                  gap=4, lead_col="#1c7ed6", intro_say=("bubbs", "Row, row, row your boat!"), groove=True))
    S.append(Game("pond", ("pip", "Which one says roar?"), ["1f42d", "1f981", "1f986"], 1, ("momo", "Roar! That is the lion!")))
    S.append(Game("pond", ("tuck", "Which one says squeak?"), ["1f40a", "1f986", "1f42d"], 2, ("bubbs", "Squeak squeak! The little mouse!")))
    S.append(Talk("playroom", [("momo", "Tick, tock. Tick, tock. Listen to the big clock.", "1f570"), ("tuck", "A little mouse lives inside it!", "1f42d"),
                               ("bubbs", "When the clock goes dong, the mouse does something silly.")]))
    S.append(Song("Hickory Dickory Dock", "playroom", 116, HICKORY, HICKORY_CH,
                  [hickory("momo", "one", "ran down", "slide"), hickory("tuck", "two", "said boo", "boing"), hickory("pip", "three", "said whee", "slide"),
                   hickory("bubbs", "four", "said more", "honk"), hickory("all", "five", "did jive", "boing")],
                  gap=4, lead_col="#c2255c", intro_say=("momo", "Hickory dickory dock!"), groove=True))
    S.append(Game("playroom", ("bubbs", "What number did the clock strike first?"), ["t:3", "t:1", "t:5"], 1, ("momo", "One! Dong!")))
    S.append(Talk("rainbow", [("pip", "Time for party snacks! Popcorn!", "1f37f"), ("tuck", "And bubbles! And balloons!", "1fae7"),
                              ("bubbs", "Careful... everything at this party goes POP!"), ("momo", "Shout pop with us!")]))
    S.append(Song("Pop Goes the Weasel", "rainbow", 120, WEASEL, WEASEL_CH,
                  [weasel("bubbs", "All a-round the cob-bler's bench", "the mon-key chased the wea-sel", "the mon-key thought 'twas all in fun", "goes the wea-sel", "1f412"),
                   weasel("tuck", "Pip and Mo-mo ran a-round", "Tuck was chas-ing the bal-loon", "and Bubbs gave it a sil-ly squeeze", "goes the bal-loon", "1f388"),
                   weasel("pip", "Up and down the kitch-en floor", "the pup-py chased the kit-ty", "the kit-ty jumped up on the shelf", "goes the pop-corn", "1f37f"),
                   weasel("momo", "Bub-bles float-ing in the air", "Pip tried to catch a bub-ble", "Pip reached up high on tip-py toes", "goes the bub-ble", "1fae7"),
                   weasel("all", "All a-round the cob-bler's bench", "the mon-key chased the wea-sel", "the mon-key thought 'twas all in fun", "goes the wea-sel", "1f412")],
                  gap=4, lead_col="#f59f00", intro_say=("tuck", "Pop goes the weasel!"), groove=True))
    S.append(Game("rainbow", ("tuck", "Which one goes pop? Find the balloon!"), ["1f37f", "1f388", "1fae7"], 1, ("pip", "Pop! The balloon!")))
    S.append(Talk("rainbow", [("tuck", "I know a game! Everybody makes a silly sound.", "1f973"), ("pip", "Me first! Boing!"),
                              ("momo", "Copy each sound after us, okay? Ready?")]))
    S.append(Song("The Silly Sound Song", "rainbow", 126, SOUNDS, SOUNDS_CH,
                  [sound("tuck", "Tuck", "honk"), sound("pip", "Pip", "boing"), sound("momo", "Mo-mo", "pop"), sound("bubbs", "Bubbs", "bonk"),
                   sound("tuck", "Tuck", "slide"), sound("pip", "Pip", "tweet"), sound("all", "", "honk", "Tuck goes *honk Pip goes *boing")],
                  gap=4, lead_col="#7048e8", intro_say=("tuck", "The silly sound song!"), groove=True))
    S.append(Game("rainbow", ("momo", "Which one goes tweet tweet?"), ["1f427", "1f426", "1f412"], 1, ("pip", "Tweet tweet! The little bird!")))
    S.append(Game("rainbow", ("bubbs", "Which one goes woof?"), ["1f431", "1f42d", "1f436"], 2, ("tuck", "Woof woof! The puppy!")))
    S.append(Talk("meadow", [("bubbs", "Now it is time for the silly freeze dance!", "1f3b5"), ("momo", "Wiggle and shake, and when we say freeze... stop!"),
                             ("tuck", "No moving. Not even your nose."), ("pip", "Ready? Let's be noodles!", "1f35c")]))
    S.append(Song("The Silly Noodle Dance", "meadow", 128, NOODLE, NOODLE_CH,
                  [noodle("pip", "Wig-gle like a noo-dle", "wig-gle wig-gle *boing *boing", "wob-ble like a jel-ly", "wob-ble wob-ble *bonk", ["1f35c", "1f36e"], "wiggle"),
                   noodle("momo", "Bounce like a kan-ga-roo", "boun-cy boun-cy *boing *boing", "wad-dle like a pen-guin", "wad-dle wad-dle *honk", ["1f998", "1f427"], "jump"),
                   noodle("tuck", "Stomp like a di-no-saur", "stomp-y stomp-y *stomp *stomp", "flap like a lit-tle bird", "flap-py flap-py *tweet", ["1f996", "1f426"], "clap"),
                   noodle("all", "Wig-gle like a noo-dle", "wig-gle wig-gle *boing *boing", "wob-ble like a jel-ly", "wob-ble wob-ble *bonk", ["1f35c", "1f36e"], "wiggle")],
                  gap=8, lead_col="#f76707", intro_say=("pip", "The silly noodle dance!"), groove=True))
    S.append(Talk("meadow", [("tuck", "I froze like a statue! Did you?"), ("momo", "Pip wobbled! Ha ha!"), ("pip", "I did not! Well... maybe a little.")]))
    S.append(Game("meadow", ("momo", "Which one bounces like a kangaroo?"), ["1f427", "1f998", "1f996"], 1, ("tuck", "Boing boing! The kangaroo!")))
    S.append(Game("meadow", ("pip", "Which one waddles? Find the penguin!"), ["1f427", "1f426", "1f998"], 0, ("bubbs", "Waddle waddle! The penguin!")))
    S.append(Talk("playroom", [("bubbs", "One more time! The happy song, extra fast!"), ("pip", "And extra silly!"), ("momo", "Clap, stomp, honk, go!")]))
    S.append(Song("If You're Happy... Extra Fast!", "playroom", 140, HAPPY, HAPPY_CH,
                  [happy("all", "clap your hands", "clap", "clap", "1f44f"), happy("all", "honk your nose", "honk", "wiggle", "1f443"),
                   happy("all", "jump up high", "boing", "jump"), happy("all", "stomp your feet", "stomp", "jump", "1f9b6")], gap=4, lead_col="#f03e8c", groove=True))
    S.append(Talk("playroom", [("tuck", "Five little monkeys again, please!", "1f412"), ("momo", "This time you sing the boing!")]))
    S.append(Song("Five Little Monkeys, Again!", "playroom", 130, MONKEYS, MONKEYS_CH,
                  [monkeys(3, "Three"), monkeys(2, "Two"), monkeys(1, "One")], gap=4, lead_col="#e8590c", groove=True))
    S.append(Game("playroom", ("pip", "How many monkeys are jumping?"), ["t:4", "t:2", "t:5"], 2, ("momo", "Five! One, two, three, four, five!"), show=("1f412", 5)))
    S.append(Talk("farm", [("momo", "Bingo wants to play again!", "1f436"), ("tuck", "This time, every missing letter goes boing!"), ("pip", "Faster, faster!")]))
    S.append(Song("Bingo, Boing Boing!", "farm", 136, BINGO, BINGO_CH, [bingo("all", 2, "boing"), bingo("all", 3, "boing"), bingo("all", 4, "boing"), bingo("all", 5, "boing")],
                  gap=4, lead_col="#ae3ec9", groove=True))
    S.append(Game("farm", ("bubbs", "Which one is Bingo the dog?"), ["1f431", "1f436", "1f412"], 1, ("pip", "Woof! That is Bingo!")))
    S.append(Talk("pond", [("pip", "Back to the boat! Row, row, row!", "26f5"), ("tuck", "Don't forget to scream if you see the crocodile!", "1f40a")]))
    S.append(Song("Row Your Boat, Again!", "pond", 124, ROW, ROW_CH,
                  [row("all", "down the stream", "look there is a big snap-py snap-py croc-o-dile", "don't for-get to scream", "1f40a"),
                   row("all", "to the shore", "look there is a big and hair-y roar-y li-on", "don't for-get to roar", "1f981"),
                   row("all", "in the bath", "look there is a yel-low yel-low rub-ber duck-y", "don't for-get to laugh", "1f986")], gap=4, lead_col="#1c7ed6", groove=True))
    S.append(Talk("rainbow", [("bubbs", "One more pop song! Shout pop really loud!", "1f388"), ("momo", "Pop!")]))
    S.append(Song("Pop Goes the Weasel, Again!", "rainbow", 128, WEASEL, WEASEL_CH,
                  [weasel("all", "Pip and Mo-mo ran a-round", "Tuck was chas-ing the bal-loon", "and Bubbs gave it a sil-ly squeeze", "goes the bal-loon", "1f388"),
                   weasel("all", "Up and down the kitch-en floor", "the pup-py chased the kit-ty", "the kit-ty jumped up on the shelf", "goes the pop-corn", "1f37f"),
                   weasel("all", "Bub-bles float-ing in the air", "Pip tried to catch a bub-ble", "Pip reached up high on tip-py toes", "goes the bub-ble", "1fae7")],
                  gap=4, lead_col="#f59f00", groove=True))
    S.append(Talk("meadow", [("tuck", "Last dance! Wiggle like a noodle!", "1f35c"), ("pip", "And remember... freeze!")]))
    S.append(Song("The Silly Noodle Dance, Again!", "meadow", 134, NOODLE, NOODLE_CH,
                  [noodle("all", "Bounce like a kan-ga-roo", "boun-cy boun-cy *boing *boing", "wad-dle like a pen-guin", "wad-dle wad-dle *honk", ["1f998", "1f427"], "jump"),
                   noodle("all", "Stomp like a di-no-saur", "stomp-y stomp-y *stomp *stomp", "flap like a lit-tle bird", "flap-py flap-py *tweet", ["1f996", "1f426"], "clap")],
                  gap=8, lead_col="#f76707", groove=True))
    S.append(Game("meadow", ("momo", "Which one stomps? Find the dinosaur!"), ["1f996", "1f998", "1f427"], 0, ("bubbs", "Stomp stomp! The dinosaur!")))
    S.append(Talk("playroom", [("pip", "Tick tock! The clock wants one more song.", "1f570"), ("bubbs", "Listen for the dong!")]))
    S.append(Song("Hickory Dickory Dock, Again!", "playroom", 126, HICKORY, HICKORY_CH,
                  [hickory("all", "one", "ran down", "slide"), hickory("all", "two", "said boo", "boing"), hickory("all", "three", "said whee", "slide")],
                  gap=4, lead_col="#c2255c", groove=True))
    S.append(Game("playroom", ("tuck", "Who lives in the clock? Find the mouse!"), ["1f412", "1f42d", "1f436"], 1, ("momo", "Squeak! The little mouse!")))
    S.append(Game("playroom", ("momo", "Which one goes pop? Find the popcorn!"), ["1f37f", "1f35c", "1f382"], 0, ("pip", "Pop pop! Popcorn!")))
    S.append(Talk("sunset", [("momo", "What a party! I laughed so much.", "1f973"), ("tuck", "My tummy is full of cake.", "1f382"),
                             ("pip", "And my nose is tired from honking!"), ("bubbs", "The sun is going down. Let's say goodbye.")]))
    S.append(Song("The Goodbye Song", "sunset", 108, FRERE, FRERE_CH,
                  [dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("pip+momo", "thank you for the par-ty"),
                               ("bubbs+tuck", "thank you for the sil-ly"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="clap"),
                   dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("all", "we will sing to-mor-row"),
                               ("all", "we will dance to-mor-row"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="wiggle")],
                  tr=5, lead_col="#f59f00", groove=True))
    S.append(Card("night", "See You Next Time!", "More Bubbs & Friends songs coming soon", ("bubbs", "Bye bye! See you next time on Bubbs and Friends!")))
    return S
