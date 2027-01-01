"""Bubbs & Friends, Episode 14: Bubbs' Birthday Party! (about 1 hour).

It's Bubbs' birthday: balloons and colours, baking the cake, the farm animals come as guests, party games, pass the
present, candles and cake, then bath and bed. Built on what works for us (classic nursery rhymes, "say it before
Bubbs" quizzes, counting and colours) with the v3 engine (bfx3): clear, natural, well-spoken voices with singing
sung as whole phrases, livelier characters and a colour grade. It opens with a calm, clear hello, not a loud
jingle (the user found the start of an earlier episode annoying)."""
import show
from show import Song
import bfx
import ep13  # noqa: F401  (home places, MULBERRY, helpers)
import party14  # noqa: F401  (the party room)
import bfx3
from bfx3 import MoveTalk, MoveGame
from bfx import QuickTitle
import nr2
from nr2 import BAA, BAA_CH, BUNS, BUNS_CH, baa, sleeping, bridge, buns
from ep10 import NOOD
from ep7 import colour
from ep12 import ITSY, ITSY_CH, itsy, oldman
from nr2 import OLDMAN, OLDMAN_CH
from ep13 import MULBERRY, MULBERRY_CH, mul, rowv, tidy, night
from ep1 import (balverse, where, busverse, macverse, tenverse, FRERE, FRERE_CH, WHEELS, WHEELS_CH, TEN, TEN_CH, LONDON, LONDON_CH,
                 OLDMAC, OLDMAC_CH, MARY, MARY_CH, TWINKLE, TWINKLE_CH)
from ep3 import (HAPPY, HAPPY_CH, MONKEYS, MONKEYS_CH, HEAD, HEAD_CH, ROW, ROW_CH, NOODLE, NOODLE_CH,
                 happy, monkeys, head, bingo, hickory, HICKORY, HICKORY_CH, BINGO, BINGO_CH)

assert bfx3
SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep14-bubbs-birthday-party"
EMOJI = sorted(set(ep13.EMOJI + nr2.EMOJI + [
    "1f382", "1f389", "1f388", "1f381", "1f56f", "1f370", "1f9c1", "1f944", "1f95a", "1f499", "1f49a", "1f49b", "1f49c",
    "1f514", "1f412", "1f422", "1f425", "1f430", "1f309", "1f435", "1f9b5", "1f6aa", "1f41d", "1f45f", "1f44d", "1f577",
    "1f9f8", "1f697", "26bd", "1f9f1", "1f4d6", "1f53a", "1f7e2", "1f7e5", "2b50", "1fae7", "1f6c1", "1faa5", "1f319", "1f973", "1f426", "1f9b6", "1f60a", "1f44b"]))

S = []


def T(bg, *ls):
    S.append(MoveTalk(bg, list(ls)))


def G(bg, asker, q, opts, ans, who, a, show_=None):
    S.append(MoveGame(bg, (asker, q), opts, ans, (who, a), show_))


def SONG(*a, **k):
    k.setdefault("gap", 2)
    S.append(Song(*a, **k))


BDAY = "a hap-py birth-day for Bubbs"


def episode():
    S.clear()
    # ================================================================ 1. Birthday morning (bedroom)
    T("bedroom", ("bubbs", "Hello, friends! It's me, Bubbs. Guess what? Today is my birthday!", "1f382", "jump"))
    qt = QuickTitle(SHOW, 14, "Bubbs' Birthday Party")
    qt.bgname = "bedroom"
    S.append(qt)
    T("bedroom", ("pip", "Happy birthday, Bubbs! Let's get ready for the party!", "1f389", "jump"),
      ("tuck", "Is there... cake?", "1f382", "ask"),
      ("momo", "Yes, Tuck! A big birthday cake!", "1f382", "laugh"))
    SONG("Birthday Morning", "bedroom", 112, MULBERRY, MULBERRY_CH,
         [mul("pip", "sing hoo-ray", BDAY, "1f389", "jump"), mul("momo", "hang bal-loons", BDAY, "1f388", "reach"),
          mul("tuck", "wrap a gift", BDAY, "1f381", "clap"), mul("all", "clap our hands", BDAY, "1f44f", "clap")],
         lead_col="#f59f00", groove=True)
    G("bedroom", "momo", "What do we need for a party?", ["1f388", "1f6c1", "1f9e6"], 0, "pip", "Balloons! Lots of balloons!")
    T("bedroom", ("pip", "Wait! Tuck is still asleep!", "1f4a4", "ask"),
      ("momo", "Let's sing and wake him up!", "23f0", "jump"))
    SONG("Are You Sleeping, Tuck?", "bedroom", 104, FRERE, FRERE_CH,
         [sleeping("momo", "Are you sleep-ing", "Tuck-y Tuck", "birth-day bells are ring-ing", "dong"),
          sleeping("pip", "Wake up wake up", "sleep-y head", "time to start the par-ty", "pop")],
         lead_col="#f08c00")
    T("bedroom", ("tuck", "I'm awake! Happy birthday, Bubbs! Now... cake?", "1f382", "laugh"))
    G("bedroom", "bubbs", "Whose birthday is it today?", ["1f425", "1fae7", "1f430"], 1, "momo", "Bubbs! Happy birthday, Bubbs!")

    # ================================================================ 2. Balloons and colours (party room)
    T("party", ("bubbs", "Wow! Look at all the balloons!", "1f388", "jump"),
      ("tuck", "Pop! Oops. That was me.", "1f388", "pop"),
      ("pip", "Ha ha! Silly Tuck!", "1f923", "laugh"))
    SONG("Party Colours", "party", 112, MARY, MARY_CH,
         [colour("pip", "red", "a big red bal-loon", "1f388"), colour("momo", "blue", "a big blue heart shape", "1f499"),
          colour("tuck", "green", "a big green heart shape", "1f49a"), colour("bubbs", "yel-low", "a yel-low heart shape", "1f49b", True),
          colour("all", "pur-ple", "a pur-ple heart shape", "1f49c", True)],
         lead_col="#f06595", groove=True)
    G("party", "tuck", "Which one is red?", ["b:#4dabf7", "b:#ff4d4d", "b:#51cf66"], 1, "momo", "Red! Like the red balloon!")
    G("party", "pip", "Which one is blue?", ["b:#ffd43b", "b:#4dabf7", "b:#ff4d4d"], 1, "bubbs", "Blue! Like the sky!")
    G("party", "momo", "Which one is green?", ["b:#51cf66", "b:#ae3ec9", "b:#ffd43b"], 0, "tuck", "Green. Like me.")
    G("party", "bubbs", "Which one is yellow?", ["b:#ff4d4d", "b:#51cf66", "b:#ffd43b"], 2, "pip", "Yellow! Like me! Yellow Pip!")
    G("party", "pip", "Which one is purple?", ["b:#ae3ec9", "b:#4dabf7", "b:#51cf66"], 0, "momo", "Purple! Pretty purple!")
    T("party", ("bubbs", "A balloon for everyone! What colour is yours?", "1f388", "jump"))
    SONG("The Balloon Song", "party", 108, MARY, MARY_CH,
         [balverse("bubbs", "Pip", "has got", "red", "#ff4d4d"), balverse("pip", "Mo-mo", "has", "blue", "#4dabf7"),
          balverse("momo", "Tuck", "has got", "green", "#51cf66"), balverse("tuck", "Bubbs", "has got", "pink", "#ff8cc6")],
         lead_col="#e64980", soft=True)
    G("party", "momo", "What colour is Tuck's balloon?", ["b:#ff8cc6", "b:#51cf66", "b:#4dabf7"], 1, "tuck", "Green! My balloon is green.")
    G("party", "tuck", "Which one is orange?", ["b:#ff922b", "b:#4dabf7", "b:#ae3ec9"], 0, "pip", "Orange! Like an orange!")
    G("party", "bubbs", "Which one is pink?", ["b:#51cf66", "b:#ffd43b", "b:#ff8cc6"], 2, "momo", "Pink! Pretty pink!")
    SONG("Ten Little Balloons", "party", 108, TEN, TEN_CH,
         [tenverse("pip", "bal-loons", "pop", "1f388"), tenverse("momo", "pres-ents", "yay", "1f381"), tenverse("all", "bal-loons", "pop", "1f388")],
         tr=5, lead_col="#e03131")
    G("party", "bubbs", "How many balloons?", ["t:7", "t:4", "t:9"], 0, "pip", "Seven balloons! Pop, pop, pop!", ("1f388", 7))
    G("party", "tuck", "How many presents?", ["t:2", "t:5", "t:8"], 1, "momo", "Five presents! One, two, three, four, five!", ("1f381", 5))

    # ================================================================ 3. Bake the cake (kitchen)
    T("kitchen", ("momo", "Now let's bake the birthday cake!", "1f382", "jump"),
      ("tuck", "Can I eat it now?", "1f382", "ask"),
      ("pip", "Not yet, Tuck! First we bake it!", "1f95a", "laugh"))
    SONG("Bake a Cake", "kitchen", 108, BUNS, BUNS_CH,
         [buns("bubbs", "Stir stir stir", "flour and sug-ar eggs and but-ter", "1f95a"),
          buns("pip", "Mix mix mix", "round and round and round and round now", "1f963"),
          buns("momo", "Bake bake bake", "in the o-ven nice and warm now", "1f382"),
          buns("tuck", "Yum yum yum", "Tuck-y wants to lick the spoon now", "1f944")],
         tr=5, lead_col="#f08c00", groove=True)
    G("kitchen", "bubbs", "What do we need to bake a cake?", ["1f95a", "1f45f", "26bd"], 0, "momo", "Eggs! Crack, crack!")
    G("kitchen", "pip", "Which one is a spoon?", ["1f9e6", "1f944", "1f4d6"], 1, "tuck", "The spoon. For licking. Yum.")
    SONG("Cluck Cluck Red Hen", "kitchen", 104, BAA, BAA_CH,
         [baa("bubbs", "Cluck cluck red hen", "have you an-y eggs", "yes sir yes sir three nests full",
              "one for the cake mix", "and one for the pan", "one for the birth-day cake", "as fast as you can", "1f414"),
          baa("momo", "Moo moo brown cow", "have you an-y milk", "yes sir yes sir three jugs full",
              "one for the ic-ing", "and one for the tea", "one for the lit-tle Pip", "who drinks it like that", "1f404")],
         lead_col="#2f9e44", groove=True)
    G("kitchen", "tuck", "Who gives us eggs?", ["1f414", "1f404", "1f436"], 0, "pip", "The hen! Cluck, cluck!")
    G("kitchen", "momo", "Who gives us milk?", ["1f437", "1f404", "1f414"], 1, "bubbs", "The cow! Moo!")
    SONG("Ten Little Cupcakes", "kitchen", 108, TEN, TEN_CH,
         [tenverse("momo", "cup-cakes", "yum", "1f9c1"), tenverse("all", "cup-cakes", "yum", "1f9c1")], tr=5, lead_col="#c2255c")
    G("kitchen", "pip", "How many cupcakes?", ["t:3", "t:6", "t:9"], 1, "tuck", "Six cupcakes. I want all six.", ("1f9c1", 6))
    T("kitchen", ("momo", "Now the icing! Stir it gently.", "1f944", "ask"))
    SONG("Stir the Icing", "kitchen", 104, ROW, ROW_CH,
         [rowv("momo", "Stir stir stir the cream", "gent-ly in the bowl", "mer-ri-ly mer-ri-ly mer-ri-ly mer-ri-ly",
               "ic-ing for the cake", "1f944", "wiggle"),
          rowv("tuck", "Lick lick lick the spoon", "Tuck-y likes the cream", "yum-my yum-my yum-my yum-my yum-my yum-my",
               "ic-ing on his nose", "1f370", "jump")],
         lead_col="#f06595", groove=True)
    G("kitchen", "pip", "Where is the icing? On Tuck's...?", ["1f9b6", "1f443", "1f442"], 1, "bubbs", "His nose! Silly Tuck!")
    SONG("Shapes at the Party", "kitchen", 112, MARY, MARY_CH,
         [colour("pip", "round", "a round birth-day cake", "1f382"), colour("momo", "square", "a big pres-ent box", "1f381"),
          colour("tuck", "point-y", "a red tri-an-gle", "1f53a", True), colour("bubbs", "star-ry", "a shin-y gold star", "2b50", True)],
         lead_col="#4263eb", groove=True)
    G("kitchen", "momo", "Which one is a circle?", ["1f7e5", "1f7e2", "1f53a"], 1, "pip", "The circle! Round like the cake!")
    G("kitchen", "tuck", "Which one is a triangle?", ["1f53a", "1f7e2", "1f7e5"], 0, "bubbs", "The triangle! Three pointy corners!")
    G("kitchen", "pip", "Which one is a star?", ["1f7e2", "2b50", "1f7e5"], 1, "momo", "The star! Twinkle, twinkle!")

    # ================================================================ 4. The guests arrive (party room)
    T("party", ("pip", "Ding dong! The guests are here!", "1f514", "dong"),
      ("bubbs", "It's the farm animals! Hello, everybody!", "1f404", "jump"))
    SONG("The Party Bus", "party", 120, WHEELS, WHEELS_CH,
         [busverse("pip", "friends", "say", ("hi", "hi", "hi")), busverse("momo", "cow", "says", ("moo", "moo", "moo"), "1f404"),
          busverse("tuck", "pig", "says", ("oink", "oink", "oink"), "1f437")],
         lead_col="#f59f00", groove=True)
    SONG("Old MacDonald Had a Farm", "party", 116, OLDMAC, OLDMAC_CH,
         [macverse("bubbs", "cow", "moo", "1f404"), macverse("pip", "duck", "quack", "1f986"), macverse("momo", "pig", "oink", "1f437"),
          macverse("tuck", "dog", "woof", "1f436"), macverse("all", "cat", "mew", "1f431")],
         lead_col="#e8590c", groove=True)
    G("party", "bubbs", "Who says moo?", ["1f437", "1f404", "1f986"], 1, "tuck", "The cow. Moo.")
    G("party", "momo", "Who says quack?", ["1f986", "1f431", "1f436"], 0, "pip", "The duck! Quack, quack!")
    G("party", "pip", "Who says oink?", ["1f404", "1f436", "1f437"], 2, "momo", "The pig! Oink, oink!")
    T("party", ("momo", "Bingo the dog came too! Let's sing his song!", "1f436", "jump"))
    SONG("Bingo", "party", 120, BINGO, BINGO_CH,
         [bingo("momo", 0), bingo("pip", 1), bingo("tuck", 2), bingo("bubbs", 3), bingo("all", 4), bingo("all", 5)],
         lead_col="#f08c00", groove=True)
    G("party", "tuck", "What is the dog's name?", ["t:Spot", "t:Bingo", "t:Max"], 1, "pip", "Bingo! B, I, N, G, O!")
    T("party", ("pip", "And a little lamb! Baa!", "1f411", "laugh"))
    SONG("Mary Had a Little Lamb", "party", 96, MARY, MARY_CH,
         [dict(feat="1f411", lines=[("momo", "Ma-ry had a lit-tle lamb"), ("all", "lit-tle lamb"), ("all", "lit-tle lamb"),
                                    ("momo", "Ma-ry had a lit-tle lamb its"), ("all", "fleece was white as snow")]),
          dict(feat="1f411", lines=[("pip", "Ev-ery-where that Ma-ry went"), ("all", "Ma-ry went"), ("all", "Ma-ry went"),
                                    ("pip", "ev-ery-where that Ma-ry went the"), ("all", "lamb was sure to go")])],
         lead_col="#f06595", soft=True)
    SONG("Baa Baa Black Sheep", "party", 104, BAA, BAA_CH,
         [baa("bubbs", "Baa baa black sheep", "have you an-y wool", "yes sir yes sir three bags full",
              "one for the mas-ter", "and one for the dame", "one for the lit-tle boy", "who lives down the lane", "1f411"),
          baa("tuck", "Baa baa white sheep", "have you an-y wool", "yes sir yes sir three bags full",
              "one for a blan-ket", "and one for a hat", "one for the birth-day Bubbs", "a pres-ent to wrap", "1f381")],
         lead_col="#2f9e44", groove=True)
    G("party", "bubbs", "What colour is the little lamb?", ["b:#ffffff", "b:#ff4d4d", "b:#4dabf7"], 0, "momo", "White! White as snow!")

    # ================================================================ 5. Party games (party room)
    T("party", ("bubbs", "Party games! First, a dance! Clap if you're happy!", "1f44f", "jump"))
    SONG("If You're Happy and You Know It", "party", 126, HAPPY, HAPPY_CH,
         [happy("bubbs", "clap your hands", "clap", "clap"), happy("pip", "wave your arms", "pop", "reach"),
          happy("momo", "spin a-round", "slide", "wiggle"), happy("tuck", "stomp your feet", "stomp", "jump"), happy("all", "shout hoo-ray", "pop", "jump")],
         lead_col="#f08c00", groove=True)
    SONG("The Silly Noodle Dance", "party", 130, NOODLE, NOODLE_CH, [NOOD(), NOOD()], lead_col="#f76707", groove=True)
    T("party", ("pip", "Hide and seek! Close your eyes and count!", "1f648", "ask"))
    SONG("Where Is Pip?", "party", 100, FRERE, FRERE_CH, [where("pip", "Pip-py"), where("momo", "Mo-mo"), where("tuck", "Tuck-y")],
         lead_col="#2b8a3e")
    G("party", "bubbs", "Who hid first?", ["1f425", "1f422", "1f430"], 0, "momo", "Pip! Peekaboo, Pip!")
    T("party", ("tuck", "Pass the present! When the music stops, open it!", "1f381", "ask"))
    SONG("Pass the Present", "party", 116, MULBERRY, MULBERRY_CH,
         [mul("momo", "pass it round", "and round and round the cir-cle", "1f381", "sway"),
          mul("pip", "stop the song", "and o-pen up the pres-ent", "1f381", "jump"),
          mul("tuck", "what's in-side", "a big sur-prise for our Bubbs", "1f381", "clap")],
         lead_col="#1c7ed6", groove=True)
    G("party", "momo", "What's inside? It's round and it bounces!", ["26bd", "1f9f8", "1f4d6"], 0, "bubbs", "A ball! Thank you, Momo!")
    G("party", "pip", "What's inside? It's soft and cuddly!", ["1f9f1", "1f9f8", "1f697"], 1, "bubbs", "A teddy bear! I love him!")
    G("party", "tuck", "What's inside? It goes vroom, vroom!", ["1f697", "1f34e", "1f986"], 0, "bubbs", "A little car! Vroom!")
    G("party", "bubbs", "What's inside? You read it at bedtime!", ["1f45f", "1f4d6", "1f388"], 1, "pip", "A book! A story book!")
    T("party", ("momo", "Oh no! Monkeys jumping on the sofa!", "1f412", "laugh"))
    SONG("Five Little Monkeys", "party", 122, MONKEYS, MONKEYS_CH,
         [monkeys(5, "Five"), monkeys(4, "Four"), monkeys(3, "Three"), monkeys(2, "Two"), monkeys(1, "One")], lead_col="#e8590c", groove=True)
    G("party", "pip", "How many monkeys at the start?", ["t:5", "t:2", "t:8"], 0, "tuck", "Five little monkeys.", ("1f412", 5))
    SONG("Head, Shoulders, Knees and Toes", "party", 108, HEAD, HEAD_CH, [head("momo"), head()], lead_col="#2f9e44", groove=True)
    G("party", "momo", "Touch your nose! Which one is a nose?", ["1f9b6", "1f443", "1f442"], 1, "pip", "The nose! Boop!")
    G("party", "tuck", "Wiggle your toes! Which one is a foot?", ["1f9b6", "1f44b", "1f442"], 0, "momo", "The foot! Wiggle wiggle!")
    T("party", ("tuck", "Let's build a bridge with my new blocks.", "1f9f1", "ask"))
    SONG("London Bridge", "party", 112, LONDON, LONDON_CH,
         [bridge("pip", "Lon-don Bridge is", "fall-ing down", "1f309"), bridge("bubbs", "Build it up with", "birth-day blocks", "1f9f1"),
          bridge("tuck", "Tuck-y knocked it", "down a-gain", "1f422", "sil-ly Tuck-y"), bridge("all", "Now the bridge is", "big and strong", "1f44d")],
         tr=3, lead_col="#e8590c", groove=True)
    G("party", "bubbs", "Who knocked the bridge down?", ["1f422", "1f412", "1f436"], 0, "pip", "Tuck! Silly Tuck!")
    T("party", ("momo", "Silly Tuck game! Is Tuck right, or silly?", "1f923", "ask"))
    G("party", "tuck", "I eat my cake with a... sock?", ["1f9e6", "1f944", "1f45f"], 1, "pip", "No, silly! With a spoon!")
    G("party", "tuck", "The duck says... moo?", ["1f404", "1f986", "1f437"], 0, "momo", "Moo is the cow! The duck says quack!")
    G("party", "tuck", "I blow out the candles with my... ears?", ["1f442", "1f443", "1f60a"], 2, "bubbs", "No, Tuck! With your mouth! Whoosh!")
    G("party", "tuck", "A present goes in the... bath?", ["1f6c1", "1f381", "1f9e6"], 1, "momo", "No! We wrap it up in paper!")
    T("party", ("pip", "Letter game! Say it before Bubbs!", "1f524", "ask"))
    G("party", "bubbs", "Which one starts with B? B, b, balloon!", ["1f388", "1f436", "1f382"], 0, "pip", "The balloon! B for balloon!")
    G("party", "pip", "Which one starts with C? C, c, cake!", ["1f431", "1f382", "2b50"], 1, "momo", "The cake! C for cake!")
    G("party", "momo", "Which one starts with P? P, p, present!", ["1f381", "1f986", "1f404"], 0, "tuck", "The present. P for present.")
    G("party", "tuck", "Which one starts with D? D, d, dog!", ["1f437", "1f436", "1f388"], 1, "bubbs", "The dog! D for dog!")
    G("party", "bubbs", "Which one starts with S? S, s, star!", ["2b50", "1f382", "1f412"], 0, "pip", "The star! S for star!")
    G("party", "pip", "Which one starts with M? M, m, monkey!", ["1f436", "1f381", "1f412"], 2, "momo", "The monkey! M for monkey!")
    T("party", ("tuck", "More silly Tuck! Am I right, or silly?", "1f923", "laugh"))
    G("party", "tuck", "I wear my party hat on my... foot?", ["1f9b6", "1f60a", "1f44b"], 1, "pip", "No, Tuck! On your head!")
    G("party", "tuck", "The cat says... woof?", ["1f436", "1f431", "1f986"], 0, "momo", "Woof is the dog! The cat says meow!")
    G("party", "tuck", "A pig says... tweet, tweet?", ["1f426", "1f437", "1f404"], 0, "bubbs", "Tweet is the bird! The pig says oink!")
    G("party", "tuck", "We blow up balloons with our... ears?", ["1f442", "1f60a", "1f9b6"], 1, "pip", "No! With our mouth! Puff, puff!")
    T("party", ("bubbs", "Hold up your fingers! Let's count to five!", "1f44b", "ask"))
    SONG("This Old Man", "party", 116, OLDMAN, OLDMAN_CH,
         [oldman("bubbs", "one", 1, "thumb", "1f44d"), oldman("pip", "two", 2, "shoe", "1f45f"), oldman("momo", "three", 3, "knee", "1f9b5"),
          oldman("tuck", "four", 4, "door", "1f6aa"), oldman("all", "five", 5, "hive", "1f41d")],
         tr=4, lead_col="#ae3ec9", groove=True)
    G("party", "momo", "He played three on my...?", ["1f9b5", "1f6aa", "1f41d"], 0, "tuck", "Knee. Three on my knee.")
    T("party", ("pip", "Look who's here! Itsy the spider came to the party!", "1f577", "jump"))
    SONG("The Itsy Bitsy Spider", "party", 108, ITSY, ITSY_CH,
         [itsy("bubbs", "The it-sy bit-sy spi-der climbed up the wa-ter spout", "Down came the rain and washed the spi-der out",
               "Out came the sun and dried up all the rain", "And the it-sy bit-sy spi-der climbed up the spout a-gain"),
          itsy("momo", "The it-sy bit-sy spi-der climbed up the birth-day cake", "Down came the cream and cov-ered him all white",
               "Out came the friends and cleaned him with a smile", "And the it-sy bit-sy spi-der had a big piece of cake")],
         lead_col="#7048e8", groove=True)
    G("party", "tuck", "Who climbed up the birthday cake?", ["1f41d", "1f577", "1f412"], 1, "pip", "Itsy the spider!")

    # ================================================================ 6. Candles and cake (party room)
    T("party", ("bubbs", "It's cake time! Let's count the candles!", "1f56f", "jump"))
    G("party", "pip", "How many candles?", ["t:3", "t:5", "t:1"], 1, "momo", "Five candles! Bubbs is five!", ("1f56f", 5))
    T("party", ("tuck", "Five is not many. Let's sing about ten candles!", "1f56f", "laugh"))
    SONG("Ten Little Candles", "party", 104, TEN, TEN_CH,
         [tenverse("pip", "can-dles", "pop", "1f56f"), tenverse("all", "can-dles", "pop", "1f56f")], tr=5, lead_col="#f08c00")
    G("party", "bubbs", "How many candles now?", ["t:10", "t:6", "t:3"], 0, "pip", "Ten candles! Ten!", ("1f56f", 10))
    SONG("Birthday Song", "party", 104, FRERE, FRERE_CH,
         [tidy("all", "Hap-py birth-day", "to our Bubbs", "you are our best friend Bubbs", "pop", "hip hoo-ray"),
          tidy("momo", "Blow the can-dles", "make a wish", "one two three and blow now", "pop", "hip hoo-ray"),
          tidy("pip", "Cut the cake now", "one for you", "one for me and one more", "clap", "yum yum yum")],
         lead_col="#f06595")
    SONG("Cake Time", "party", 112, MULBERRY, MULBERRY_CH,
         [mul("momo", "blow them out", "and make a wish for Bubbs now", "1f56f", "sway"),
          mul("pip", "cut the cake", "and share it with our friends now", "1f370", "clap"),
          mul("tuck", "eat it up", "yum yum yum yum yum yum yum", "1f370", "jump")],
         lead_col="#e64980", groove=True)
    G("party", "momo", "How many slices?", ["t:4", "t:8", "t:2"], 0, "tuck", "Four slices. One for each of us.", ("1f370", 4))
    G("party", "bubbs", "Which one is a birthday cake?", ["1f34c", "1f95a", "1f382"], 2, "pip", "The birthday cake! Yum!")
    SONG("If You're Happy... Extra Fast!", "party", 144, HAPPY, HAPPY_CH,
         [happy("pip", "clap your hands", "clap", "clap"), happy("tuck", "stomp your feet", "stomp", "jump"), happy("all", "shout hoo-ray", "pop", "jump")],
         lead_col="#f08c00", groove=True)
    SONG("Head, Shoulders... Faster!", "party", 140, HEAD, HEAD_CH, [head("pip"), head()], lead_col="#e03131", groove=True)
    T("party", ("tuck", "Monkeys again? At a birthday party?", "1f412", "laugh"))
    SONG("Five Little Monkeys, Again!", "party", 130, MONKEYS, MONKEYS_CH, [monkeys(3, "Three"), monkeys(2, "Two"), monkeys(1, "One")],
         lead_col="#e8590c", groove=True)
    G("party", "pip", "How many monkeys now?", ["t:0", "t:3", "t:5"], 0, "momo", "None! No more monkeys!")
    T("party", ("pip", "Tick tock! The clock says the party is nearly over.", "1f570", "tick"))
    SONG("Hickory Dickory Dock", "party", 116, HICKORY, HICKORY_CH,
         [hickory("momo", "one", "ran down", "slide"), hickory("tuck", "two", "said boo", "boing"), hickory("pip", "three", "said whee", "slide"),
          hickory("bubbs", "four", "said more", "honk")], lead_col="#c2255c")
    G("party", "bubbs", "Who ran up the clock?", ["1f42d", "1f422", "1f425"], 0, "momo", "The mouse! Squeak, squeak!")

    # ================================================================ 7. Guests go home (road)
    T("road", ("momo", "Bye bye, guests! The bus is taking everyone home.", "1f68c", "dong"))
    SONG("The Wheels on the Bus", "road", 120, WHEELS, WHEELS_CH,
         [busverse("bubbs", "wheels", "go", ("round", "and", "round")), busverse("pip", "horn", "goes", ("beep", "beep", "beep")),
          busverse("momo", "cow", "says", ("moo", "moo", "moo"), "1f404"), busverse("tuck", "duck", "says", ("quack", "quack", "quack"), "1f986"),
          busverse("all", "friends", "wave", ("bye", "bye", "bye"))],
         lead_col="#f59f00", groove=True)
    G("road", "pip", "What goes round and round?", ["1f6de", "1f381", "1f382"], 0, "tuck", "The wheels. Round and round.")
    G("road", "tuck", "What does the horn say?", ["t:Moo", "t:Beep", "t:Quack"], 1, "bubbs", "Beep, beep, beep!")

    # ================================================================ 8. Bath and bedtime
    T("bathroom", ("momo", "Sticky icing everywhere! Bath time!", "1f6c1", "jump"),
      ("tuck", "Can I bring my new duck?", "1f986", "ask"))
    SONG("Bath Time Song", "bathroom", 108, ROW, ROW_CH,
         [rowv("bubbs", "Splash splash in the bath", "wash the cake a-way", "rub-a-dub rub-a-dub rub-a-dub rub-a-dub",
               "now we're nice and clean", "1f6c1", "wiggle"),
          rowv("pip", "Bub-bles on my head", "bub-bles on my nose", "pop-a pop-a pop-a pop-a pop-a pop-a",
               "bub-bles ev-ery-where", "1fae7", "jump")],
         lead_col="#1c7ed6", groove=True)
    G("bathroom", "bubbs", "How many bubbles?", ["t:6", "t:2", "t:9"], 0, "momo", "Six bubbles! Pop, pop, pop!", ("1fae7", 6))
    T("bedroom", ("bubbs", "What a happy birthday. Thank you, friends.", "1f319", "dong"))
    SONG("Bedtime Song", "bedroom", 100, MULBERRY, MULBERRY_CH,
         [mul("momo", "brush our teeth", "and then it's time for bed now", "1faa5", "sway"),
          mul("pip", "hug our friends", "and then it's time for bed now", "1f9f8", "sway")],
         lead_col="#7048e8", soft=True)
    SONG("Twinkle, Twinkle, Little Star", "night", 84, TWINKLE, TWINKLE_CH,
         [dict(mode="twinkle", lines=[("all", "Twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are"),
                                      ("momo", "up a-bove the world so high"), ("momo", "like a dia-mond in the sky"),
                                      ("all", "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")])],
         lead_col="#5f3dc4", soft=True)
    SONG("Goodnight, Friends", "night", 88, MARY, MARY_CH,
         [night("bubbs", "Pip"), night("pip", "Tuck"), night("tuck", "Mo"), night("all", "friend", "sweet dreams see you soon")],
         lead_col="#5f3dc4", soft=True)
    G("night", "pip", "What did Bubbs have on his birthday?", ["1f382", "1f6c1", "1f45f"], 0, "tuck", "A big birthday cake. Yum.")
    T("night", ("tuck", "Happy birthday, Bubbs. Goodnight, everybody.", "1f4a4", "dong"))
    S.append(show.Card("night", "See You Next Time!", "More Bubbs & Friends songs coming soon",
                       ("bubbs", "Bye bye! Thank you for coming to my party!")))
    return bfx.same_place_cuts(list(S))
