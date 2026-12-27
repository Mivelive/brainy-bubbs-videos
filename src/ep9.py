"""Bubbs & Friends, Episode 9: Rainbow Rescue! (1 hour, fast paced, research-led).
Drizzle the little cloud sneezes and the rainbow breaks: every colour is gone and the world turns grey.
The friends visit six places, find three things of each colour, sing, and each colour comes back, so the
world fills with colour step by step (backgrounds stay calmer than the bright characters and props).
Learning: the six rainbow colours, colour sorting, counting, feelings (it's okay to make mistakes, saying
sorry, sharing, helping). Built to the retention brief: 5-second hook before the title, 2-4 minute
segments that switch format, quizzes with 3 big choices and the answer said three times, songs of 2-3 verses,
a calm goodbye at the end."""
from PIL import ImageEnhance
import show
from show import Song
import bfx
from bfx import FastTalk, FastGame, QuickTitle
import ep7  # noqa: F401  (zoo places incl. aquarium; patches show.bg)
from ep7 import colour, train, sea
from ep1 import (balverse, busverse, FRERE, FRERE_CH, THEME, THEME_CH, WHEELS, WHEELS_CH, TEN, TEN_CH, LONDON, LONDON_CH, OLDMAC, OLDMAC_CH, MARY, MARY_CH,
                 TWINKLE, TWINKLE_CH, tenverse, actverse)
from ep3 import (HAPPY, HAPPY_CH, MONKEYS, MONKEYS_CH, HEAD, HEAD_CH, ROW, ROW_CH, NOODLE, NOODLE_CH, monkeys, head, row, noodle)

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep9-rainbow-rescue"
EMOJI = sorted(set(ep7.EMOJI + [
    "2601", "1f325", "1f927", "1f308", "1f34e", "1f353", "1f41e", "1f692", "2764", "1f34a", "1f383", "1f955", "1f98a",
    "1f9e1", "1f34c", "2600", "1f424", "1f33b", "1f9c0", "1f49b", "1f438", "1f966", "1f340", "1f40a", "1f34f", "1f49a",
    "1f422", "1f433", "1f499", "1f42c", "1fad0", "1f535", "1f347", "1f346", "1f49c", "1f52e", "1f7e3", "1f534", "1f7e0",
    "1f7e1", "1f7e2", "1f622", "1f600", "1f917", "1f64f", "1f91d", "2b50", "1f3a8", "1f58d", "1f342", "1f341", "1f33d",
    "1f6a8", "1f339", "1f337", "1f99e", "1f420", "1f41f", "1f30a", "1fae7", "1f9e2", "1f45f", "1f392", "1f6d1", "1f4a7",
    "1f3c0", "1f388", "1f9f8", "1f9e9", "1f344", "1f43b", "1f412", "1f98b", "1f427", "1f319", "1f4a4", "1f44b", "1f44f", "1f996", "1f3c0", "1f692", "1f9e9", "1f35c", "1f36e", "1f9b6", "1f343", "1f9f8", "1f58d", "1f342", "1f338", "1f9a9", "1f437", "1f36a", "1f43c", "1f993", "1f427", "1f389", "1f440", "1f426", "1f6a6", "1f7e6", "1f53a", "1f41d", "1f41b", "1f697", "1f699", "1f68c", "1f3c1", "1f455", "1f9e6", "1f327", "1f980", "1f41a", "1f99c", "1f412", "1f40d", "1f343", "1f6d2", "1f345", "1f33d", "1f986", "1f648"]))

# ------------------------------------------------------------------ the grey world: "place@k" = place with k of 6 colours back
_prev_bg = show.bg
_RB = {}


def rb_bg(name):
    if "@" not in name:
        return _prev_bg(name)
    if name not in _RB:
        base, k = name.split("@")
        sat = .08 + .92 * min(6, int(k)) / 6
        im = ImageEnhance.Color(_prev_bg(base)).enhance(sat)
        _RB[name] = ImageEnhance.Brightness(im).enhance(.92 + .08 * min(6, int(k)) / 6)
    return _RB[name]


show.bg = rb_bg

S = []


def T(bg, *ls):
    S.append(FastTalk(bg, list(ls)))


def G(bg, asker, q, opts, ans, who, a, show_=None):
    S.append(FastGame(bg, (asker, q), opts, ans, (who, a), show_))


def SONG(*a, **k):
    k.setdefault("gap", 3)
    S.append(Song(*a, **k))


def farm(lead, animal, snd, code):
    return dict(feat=code, lines=[(lead, "Old Mac-Don-ald had a farm"), ("all", "E I E I O"), (lead, f"and on that farm he had a {animal}"),
                                  ("all", "E I E I O"), ("all", f"with a {snd} {snd} here and a {snd} {snd} there"),
                                  ("all", f"here a {snd} there a {snd} every=eve-ry-where a {snd} {snd}"),
                                  (lead, "Old Mac-Don-ald had a farm"), ("all", "E I E I O")])


def rainbow_verse(lead="all"):
    return dict(mode="twinkle", feat="1f308", lines=[(lead, "Red and or-ange yel-low green"), ("all", "blue and pur-ple in be-tween"),
                                                     ("all", "all the col-ours in the sky"), ("all", "ev-ery col-our way up high"),
                                                     ("all", "red and or-ange yel-low green"), ("all", "blue and pur-ple in be-tween")])


def back(place, k, colname, code, who="bubbs"):
    """The colour returns: the place gets more colourful."""
    T(f"{place}@{k}",
      (who, f"We found all the {colname} things! Look! {colname.capitalize()} is back!", code, "pop"),
      ("pip", f"Hooray! {colname.capitalize()}! {colname.capitalize()}! {colname.capitalize()}!", "1f308", "jump"))


def episode():
    S.clear()
    # ---- 5-second hook, before the title
    T("meadow@0",
      ("pip", "Oh no! Where did all the colours go?!", "1f308", "ask"))
    qt = QuickTitle(SHOW, 9, "Rainbow Rescue!")
    qt.bgname = "meadow@0"
    S.append(qt)
    SONG("Bubbs and Friends!", "meadow@0", 124, THEME + " " + THEME, THEME_CH * 2,
         [dict(lines=[("all", "Bubbs and friends hoo-ray"), ("all", "come a-long and play"), ("pip+momo", "Rain-bow res-cue day"),
                      ("all", "sing with us to-day")], move="clap")],
         lead_col="#35b8f0", groove=True)

    # ================================================================ what happened
    T("meadow@0",
      ("momo", "Everything is grey! The grass, the sky, the flowers!", "1f337"),
      ("bubbs", "Look up there. It's Drizzle, the little cloud.", "2601"),
      ("tuck", "Drizzle is crying. Little raindrops. Sniff sniff.", "1f4a7"),
      ("bubbs", "Drizzle sneezed a giant sneeze, and the rainbow broke into pieces!", "1f927", "pop"),
      ("pip", "All the colours flew away! Oh no!", None, "slide"))
    T("meadow@0",
      ("momo", "Drizzle, it's okay. It was an accident.", "1f917"),
      ("bubbs", "Accidents happen. We can fix it together!", "1f91d"),
      ("pip", "We'll find every colour and bring the rainbow back! Will you help us?", None, "ask"),
      ("tuck", "Six colours. Six places. Let's go. Slowly. Okay, fast.", None, "laugh"))
    G("meadow@0", "bubbs", "How many colours are in our rainbow?", ["t:6", "t:2", "t:10"], 0, "momo", "Six! Six colours! Let's find all six!", ("1f308", 6))
    SONG("The Rainbow Song", "meadow@0", 100, TWINKLE, TWINKLE_CH, [rainbow_verse("bubbs")], lead_col="#7048e8", gap=2)

    # ================================================================ 1. RED at the farm
    T("farm@0",
      ("bubbs", "First stop, the farm! We're looking for RED!", "1f534"),
      ("pip", "Red, red, where are you, red?", None, "ask"),
      ("momo", "Everything is grey here too. Even the barn!"))
    G("farm@0", "momo", "Which one is red?", ["1f34e", "1f34c", "1f966"], 0, "pip", "The apple! The apple is red! Red!")
    G("farm@0", "pip", "Which one is red?", ["1f438", "1f353", "1f433"], 1, "bubbs", "The strawberry! The strawberry is red! Red!")
    G("farm@0", "bubbs", "Which one is red?", ["1f41e", "1f424", "1f347"], 0, "tuck", "The ladybug. The ladybug is red. Red.")
    SONG("Can You See Something Red?", "farm@0", 108, MARY, MARY_CH,
         [colour("pip", "red", "a big red ap-ple", "1f34e"), colour("momo", "red", "a red lad-y-bug", "1f41e"),
          colour("all", "red", "a fire en-gine truck", "1f692")],
         tr=4, lead_col="#e03131")
    T("farm@0",
      ("tuck", "I want to carry the apples. But my arms are short.", "1f34e"),
      ("pip", "I'll help you, Tuck! We can carry them together!", "1f91d", "jump"),
      ("tuck", "Thank you, Pip. Helping is nice.", None, "laugh"))
    G("farm@0", "momo", "How many red apples?", ["t:3", "t:5", "t:8"], 1, "pip", "Five apples! One, two, three, four, five! Five!", ("1f34e", 5))
    SONG("Ten Red Apples", "farm@0", 120, TEN, TEN_CH, [tenverse("tuck", "ap-ples", "fall", "1f34e"), tenverse("all", "ap-ples", "crunch", "1f34e")],
         tr=5, lead_col="#e03131", groove=True)
    G("farm@0", "pip", "Which heart is red?", ["2764", "1f49a", "1f499"], 0, "momo", "This one! The red heart! Red!")
    back("farm", 1, "red", "2764")

    # ================================================================ wiggle break
    T("farm@1", ("pip", "Wiggle break! Everybody up!", None, "jump"))
    SONG("The Rainbow Wiggle", "farm@1", 130, NOODLE, NOODLE_CH,
         [noodle("all", "Wig-gle like a noo-dle", "wig-gle wig-gle *boing *boing", "wob-ble like a jel-ly", "wob-ble wob-ble *bonk", ["1f35c", "1f36e"], "wiggle")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ 2. ORANGE in the forest
    T("forest@1",
      ("momo", "Next stop, the forest! We need ORANGE!", "1f7e0"),
      ("tuck", "I see a grey fox. He looks sad.", "1f98a"),
      ("bubbs", "Let's find the orange things and cheer him up!", None, "pop"))
    G("forest@1", "bubbs", "Which one is orange?", ["1f34a", "1f347", "1f340"], 0, "momo", "The orange! The orange is orange! Orange!")
    G("forest@1", "momo", "Which one is orange?", ["1f966", "1f955", "1f433"], 1, "pip", "The carrot! The carrot is orange! Orange!")
    G("forest@1", "pip", "Which one is orange?", ["1f383", "1f34f", "1fad0"], 0, "tuck", "The pumpkin. The big pumpkin is orange. Orange.")
    SONG("Can You See Something Orange?", "forest@1", 108, MARY, MARY_CH,
         [colour("momo", "or-ange", "a big round pump-kin", "1f383", True), colour("tuck", "or-ange", "a crunch-y car-rot", "1f955", True),
          colour("all", "or-ange", "a cute fluff-y fox", "1f98a", True)],
         tr=4, lead_col="#f76707")
    T("forest@1",
      ("pip", "Oops! I stepped on Momo's toe!", None, "bonk"),
      ("pip", "I'm sorry, Momo. Are you okay?", "1f64f"),
      ("momo", "I'm okay. Thank you for saying sorry, Pip!", "1f917"),
      ("bubbs", "Saying sorry makes friends feel better."))
    G("forest@1", "tuck", "How many orange leaves?", ["t:4", "t:7", "t:2"], 1, "bubbs", "Seven leaves! Seven orange leaves! Seven!", ("1f342", 7))
    SONG("The Fox on the Train", "forest@1", 126, WHEELS, WHEELS_CH,
         [train("pip", "fox", "goes", "yip", "1f98a"), train("momo", "fish", "go", "blub", "1f420"), train("all", "fox", "goes", "yip", "1f98a")],
         lead_col="#f76707", groove=True)
    G("forest@1", "momo", "Which heart is orange?", ["1f9e1", "1f49c", "1f49b"], 0, "tuck", "The orange heart. Orange. Orange.")
    back("forest", 2, "orange", "1f9e1", "momo")

    # ================================================================ 3. YELLOW at the beach
    T("beach@2",
      ("pip", "The beach! We need YELLOW! My favourite! I'm yellow!", "1f7e1", "jump"),
      ("tuck", "Pip is the only yellow thing here.", None, "laugh"),
      ("bubbs", "Let's find more yellow!"))
    G("beach@2", "pip", "Which one is yellow?", ["1f34c", "1f34e", "1f438"], 0, "bubbs", "The banana! The banana is yellow! Yellow!")
    G("beach@2", "bubbs", "Which one is yellow?", ["1f433", "2600", "1f347"], 1, "momo", "The sun! The sun is yellow! Yellow!")
    G("beach@2", "momo", "Which one is yellow?", ["1f98a", "1f966", "1f424"], 2, "pip", "The chick! That's like me! Yellow!")
    SONG("Can You See Something Yellow?", "beach@2", 108, MARY, MARY_CH,
         [colour("pip", "yel-low", "the bright shin-y sun", "2600", True), colour("bubbs", "yel-low", "a ripe ba-na-na", "1f34c", True),
          colour("all", "yel-low", "a peep-y chick-y", "1f424", True)],
         tr=4, lead_col="#f59f00")
    T("beach@2",
      ("momo", "I found a yellow bucket! Can I have a turn?", "1f3c0"),
      ("tuck", "Yes. Let's take turns. You first, then me.", "1f91d"),
      ("bubbs", "Taking turns is fair. Good job, friends!", "2b50"))
    G("beach@2", "bubbs", "How many yellow bananas?", ["t:6", "t:3", "t:9"], 0, "tuck", "Six bananas. Six. Six. Monkeys will be happy.", ("1f34c", 6))
    SONG("Five Little Monkeys", "beach@2", 124, MONKEYS, MONKEYS_CH, [monkeys(3, "Three"), monkeys(2, "Two"), monkeys(1, "One")],
         lead_col="#f59f00", groove=True)
    G("beach@2", "pip", "Which flower is yellow?", ["1f33b", "1f339", "1f337"], 0, "momo", "The sunflower! Yellow! Yellow!")
    back("beach", 3, "yellow", "1f49b", "pip")

    # ================================================================ move break
    T("beach@3", ("bubbs", "Halfway there! Three colours back! Let's move!", "1f308", "jump"))
    SONG("Head, Shoulders, Knees and Toes", "beach@3", 112, HEAD, HEAD_CH, [head("bubbs"), head()], lead_col="#2f9e44", groove=True)
    T("beach@3", ("pip", "Faster!", None, "jump"))
    SONG("Head, Shoulders... Faster!", "beach@3", 140, HEAD, HEAD_CH, [head("all")], lead_col="#e8590c", groove=True)
    G("beach@3", "momo", "Which colours are back? Find the red one!", ["1f534", "1f535", "1f7e3"], 0, "pip", "Red! Red is back! Red!")

    # ================================================================ 4. GREEN at the pond
    T("pond@3",
      ("tuck", "The pond! We need GREEN. Like me. Finally, my colour.", "1f7e2"),
      ("momo", "Ribbit! I hear a frog. But he's grey!", "1f438"),
      ("bubbs", "Let's find the green things!"))
    G("pond@3", "tuck", "Which one is green?", ["1f438", "1f34a", "1f353"], 0, "pip", "The frog! The frog is green! Green!")
    G("pond@3", "pip", "Which one is green?", ["1f34c", "1f966", "1f383"], 1, "momo", "The broccoli! Broccoli is green! Green!")
    G("pond@3", "momo", "Which one is green?", ["1f422", "1f41e", "2600"], 0, "bubbs", "The turtle! Like Tuck! Green! Green!")
    SONG("Can You See Something Green?", "pond@3", 108, MARY, MARY_CH,
         [colour("tuck", "green", "a tur-tle like me", "1f422"), colour("momo", "green", "a jump-y frog-gy", "1f438"),
          colour("all", "green", "a big broc-co-li", "1f966")],
         tr=4, lead_col="#2f9e44")
    T("pond@3",
      ("pip", "Momo, you have two lily pads and I have none.", "1f340"),
      ("momo", "Here, Pip! I'll share one with you!", "1f91d", "pop"),
      ("pip", "Thank you, Momo! Sharing makes me happy!", "1f600", "jump"))
    G("pond@3", "bubbs", "How many green frogs?", ["t:2", "t:4", "t:8"], 1, "tuck", "Four frogs. Four. Four. Ribbit.", ("1f438", 4))
    SONG("Row Row Row to the Pond", "pond@3", 112, ROW, ROW_CH,
         [row("tuck", "to the pond", "if you see a big jump-y jump-y green-y frog", "don't for-get to hop", "1f438"),
          row("all", "to the pond", "if you see a big crunch-y crunch-y green-y leaf", "don't for-get to munch", "1f343")],
         lead_col="#2f9e44", groove=True)
    G("pond@3", "pip", "Which heart is green?", ["1f49a", "2764", "1f49b"], 0, "momo", "The green heart! Green! Green!")
    back("pond", 4, "green", "1f49a", "tuck")

    # ================================================================ 5. BLUE at the aquarium
    T("aquarium@4",
      ("bubbs", "The aquarium! We need BLUE! I'm blue!", "1f535", "jump"),
      ("momo", "The water should be blue. But it's grey!", "1f30a"),
      ("pip", "Let's find blue things! Splash splash!"))
    G("aquarium@4", "bubbs", "Which one is blue?", ["1f433", "1f34e", "1f424"], 0, "momo", "The whale! The whale is blue! Blue!")
    G("aquarium@4", "momo", "Which one is blue?", ["1f966", "1fad0", "1f383"], 1, "tuck", "Blueberries. Blueberries are blue. Blue.")
    G("aquarium@4", "pip", "Which one is blue?", ["1f34a", "1f347", "1f499"], 2, "bubbs", "The blue heart! Blue! Blue!")
    SONG("Can You See Something Blue?", "aquarium@4", 108, MARY, MARY_CH,
         [colour("bubbs", "blue", "a big spout-y whale", "1f433"), colour("pip", "blue", "the splash-y blue sea", "1f30a"),
          colour("all", "blue", "a bub-ble like Bubbs", "1fae7")],
         tr=4, lead_col="#1c7ed6")
    T("aquarium@4",
      ("tuck", "The fish tank is too high. I can't see.", "1f420"),
      ("bubbs", "Stand next to me, Tuck! I'll lift you up! Up you go!", "1f917", "boing"),
      ("tuck", "Wow. Fish! Thank you, Bubbs.", None, "laugh"))
    G("aquarium@4", "momo", "How many blue fish?", ["t:5", "t:8", "t:3"], 1, "pip", "Eight fish! Eight! Eight blue fish!", ("1f41f", 8))
    SONG("The Fish in the Sea", "aquarium@4", 124, WHEELS, WHEELS_CH,
         [sea("pip", "fish", ("swish", "swish", "swish"), "1f41f"), sea("bubbs", "whales", ("splash", "splash", "splash"), "1f433"),
          sea("all", "fish", ("swish", "swish", "swish"), "1f41f")],
         lead_col="#1c7ed6", groove=True)
    G("aquarium@4", "tuck", "Which one lives in the blue sea?", ["1f42c", "1f42e", "1f412"], 0, "bubbs", "The dolphin! In the blue sea! Blue!")
    back("aquarium", 5, "blue", "1f499")

    # ================================================================ 6. PURPLE in the playroom
    T("playroom@5",
      ("momo", "Last colour! PURPLE! In the playroom!", "1f7e3", "pop"),
      ("pip", "One more colour and the rainbow is fixed!", "1f308", "jump"),
      ("tuck", "Purple. Like grapes. I'm hungry.", "1f347", "laugh"))
    G("playroom@5", "momo", "Which one is purple?", ["1f347", "1f34c", "1f438"], 0, "pip", "The grapes! Grapes are purple! Purple!")
    G("playroom@5", "pip", "Which one is purple?", ["1f34a", "1f346", "1f433"], 1, "momo", "The eggplant! The eggplant is purple! Purple!")
    G("playroom@5", "bubbs", "Which one is purple?", ["1f49c", "1f49a", "1f9e1"], 0, "tuck", "The purple heart. Purple. Purple.")
    SONG("Can You See Something Purple?", "playroom@5", 108, MARY, MARY_CH,
         [colour("momo", "pur-ple", "a juic-y grape bunch", "1f347", True), colour("pip", "pur-ple", "a pur-ple cray-on", "1f58d", True),
          colour("all", "pur-ple", "a big pur-ple heart", "1f49c", True)],
         tr=4, lead_col="#ae3ec9")
    T("playroom@5",
      ("pip", "I tried to draw a rainbow, but I made a mistake. I'm sad.", "1f622"),
      ("momo", "Mistakes are okay, Pip! Let's try again together.", "1f917"),
      ("pip", "I did it! A rainbow! I feel happy now!", "1f600", "jump"))
    G("playroom@5", "bubbs", "How many purple grapes?", ["t:9", "t:4", "t:6"], 0, "momo", "Nine grapes! Nine! Nine purple grapes!", ("1f347", 9))
    SONG("The Purple Bounce", "playroom@5", 128, NOODLE, NOODLE_CH,
         [noodle("all", "Bounce like a pur-ple ball", "boun-cy boun-cy *boing *boing", "squish like a pur-ple grape", "squish-y squish-y *pop", ["1f7e3", "1f347"], "jump")],
         lead_col="#ae3ec9", groove=True)
    back("playroom", 6, "purple", "1f49c", "momo")

    # ================================================================ the rainbow comes back
    T("meadow@6",
      ("bubbs", "Look! All six colours are back! The world is colourful again!", "1f308", "pop"),
      ("momo", "Drizzle is smiling! He's a happy cloud now!", "2601"),
      ("tuck", "And he made a brand new rainbow. Pretty.", "1f308"),
      ("pip", "Thank you for helping us, friends at home! You're the best!", "2b50", "jump"))
    SONG("The Rainbow Song", "meadow@6", 104, TWINKLE, TWINKLE_CH, [rainbow_verse("all")], lead_col="#7048e8", gap=2)

    # ================================================================ rainbow review quiz
    T("rainbow", ("bubbs", "Rainbow quiz! Let's see what you remember!", "1f308", "pop"))
    G("rainbow", "bubbs", "What colour is the apple?", ["1f534", "1f535", "1f7e2"], 0, "pip", "Red! The apple is red! Red!")
    G("rainbow", "pip", "What colour is the carrot?", ["1f7e0", "1f7e3", "1f535"], 0, "momo", "Orange! The carrot is orange! Orange!")
    G("rainbow", "momo", "What colour is the sun?", ["1f7e1", "1f7e2", "1f534"], 0, "tuck", "Yellow. The sun is yellow. Yellow.")
    G("rainbow", "tuck", "What colour is the frog?", ["1f7e2", "1f7e0", "1f7e3"], 0, "bubbs", "Green! The frog is green! Green!")
    G("rainbow", "bubbs", "What colour is the whale?", ["1f535", "1f534", "1f7e1"], 0, "momo", "Blue! The whale is blue! Blue!")
    G("rainbow", "momo", "What colour are the grapes?", ["1f7e3", "1f7e2", "1f7e0"], 0, "pip", "Purple! Grapes are purple! Purple!")

    # ================================================================ colour sorting game
    T("playroom@6",
      ("momo", "Tidy-up time! Let's sort the toys by colour!", "1f9f8"),
      ("tuck", "Red toys in the red box. Blue toys in the blue box."))
    G("playroom@6", "momo", "Which toy goes in the RED box?", ["1f3c0", "1f692", "1f9e9"], 1, "pip", "The fire truck! Red! Red!")
    G("playroom@6", "pip", "Which one goes in the GREEN box?", ["1f996", "1f388", "1f9f8"], 0, "tuck", "The dinosaur. Green. Green. Rawr.")
    G("playroom@6", "bubbs", "Which one goes in the YELLOW box?", ["1f424", "1f42c", "1f347"], 0, "momo", "The chick! Yellow! Yellow!")
    T("playroom@6", ("bubbs", "All tidy! Great sorting!", "2b50", "pop"))

    # ================================================================ If you're happy, rainbow style
    T("meadow@6", ("pip", "Let's dance in all the colours!", None, "jump"))
    SONG("If You're Happy and You Know It", "meadow@6", 126, HAPPY, HAPPY_CH,
         [dict(move="clap", feat="1f44f", lines=[("pip", "If you're hap-py and you know it clap your hands *clap *clap"),
                                                ("all", "If you're hap-py and you know it clap your hands *clap *clap"),
                                                ("pip", "If you're hap-py and you know it then your face will sure-ly show it"),
                                                ("all", "If you're hap-py and you know it clap your hands *clap *clap")]),
          dict(move="jump", feat="1f9b6", lines=[("momo", "If you're hap-py and you know it stomp your feet *stomp *stomp"),
                                                 ("all", "If you're hap-py and you know it stomp your feet *stomp *stomp"),
                                                 ("momo", "If you're hap-py and you know it then your face will sure-ly show it"),
                                                 ("all", "If you're hap-py and you know it stomp your feet *stomp *stomp")])],
         lead_col="#f03e8c", groove=True)

    # ================================================================ colour hunt at home: look around you
    T("meadow@6",
      ("bubbs", "Now it's your turn! Look around your room!", None, "ask"),
      ("momo", "Can you find something red? Point to it!", "1f534", "ask"),
      ("pip", "Can you find something blue? Point!", "1f535", "ask"),
      ("tuck", "Can you find something green? Take your time.", "1f7e2", "ask"),
      ("bubbs", "Great job, colour detectives!", "2b50", "pop"))

    # ================================================================ PART 2: COLOUR PLAY TIME
    T("playroom@6",
      ("momo", "The rainbow is back! Now let's PLAY with colours!", "1f3a8", "pop"),
      ("pip", "Colour play time! Hooray!", None, "jump"))

    # ---------------- colour mixing
    T("playroom@6",
      ("bubbs", "Watch this! I have red paint and yellow paint.", "1f3a8"),
      ("bubbs", "Mix, mix, mix... What colour did we make?", None, "ask"),
      ("pip", "ORANGE! Red and yellow make orange! Orange!", "1f7e0", "pop"))
    G("playroom@6", "bubbs", "Red and yellow make...?", ["1f7e0", "1f535", "1f7e2"], 0, "momo", "Orange! Red and yellow make orange! Orange!")
    T("playroom@6",
      ("momo", "My turn! Blue paint and yellow paint. Mix, mix, mix!", "1f3a8"),
      ("tuck", "It turned green. Like me. Magic.", "1f7e2", "laugh"))
    G("playroom@6", "momo", "Blue and yellow make...?", ["1f7e2", "1f534", "1f7e3"], 0, "tuck", "Green. Blue and yellow make green. Green.")
    T("playroom@6",
      ("tuck", "Red and blue. Mix, mix, mix. Slowly.", "1f3a8"),
      ("pip", "Purple! Red and blue make purple! Purple!", "1f7e3", "jump"))
    G("playroom@6", "tuck", "Red and blue make...?", ["1f7e3", "1f7e1", "1f7e0"], 0, "momo", "Purple! Red and blue make purple! Purple!")
    SONG("The Colour Mixing Song", "playroom@6", 112, LONDON, LONDON_CH,
         [actverse("bubbs", "Mix the red and", "yel-low too", "clap"), actverse("momo", "Mix the blue and", "yel-low too", "sway"),
          actverse("tuck", "Mix the red and", "blue paint too", "wiggle")],
         tr=3, lead_col="#ae3ec9", groove=True)
    G("playroom@6", "pip", "Which paint pot is green?", ["1f7e2", "1f7e0", "1f534"], 0, "bubbs", "This one! Green! Green!")

    # ---------------- PINK with Momo
    T("meadow@6",
      ("momo", "Do you know my colour? I'm PINK!", "1f338", "boing"),
      ("pip", "Momo is pink! Let's find more pink things!", None, "jump"))
    G("meadow@6", "momo", "Which one is pink?", ["1f437", "1f438", "1f433"], 0, "pip", "The pig! The pig is pink! Pink!")
    G("meadow@6", "pip", "Which one is pink?", ["1f34c", "1f9a9", "1f966"], 1, "bubbs", "The flamingo! Pink! Pink!")
    G("meadow@6", "bubbs", "Which one is pink?", ["1f338", "1f34a", "1fad0"], 0, "tuck", "The blossom. Pink. Pink. Smells nice.")
    SONG("Can You See Something Pink?", "meadow@6", 108, MARY, MARY_CH,
         [colour("momo", "pink", "a bun-ny like me", "1f430"), colour("pip", "pink", "a pig-gy oink oink", "1f437"),
          colour("all", "pink", "a pret-ty flow-er", "1f338")],
         tr=4, lead_col="#f03e8c")
    G("meadow@6", "tuck", "How many pink flowers?", ["t:7", "t:3", "t:5"], 2, "momo", "Five flowers! Five! Five pink flowers!", ("1f338", 5))

    # ---------------- BROWN in the forest
    T("forest@6",
      ("tuck", "Brown is a colour too. Trees are brown. Bears are brown.", "1f43b"),
      ("bubbs", "Let's find brown things in the forest!"))
    G("forest@6", "bubbs", "Which one is brown?", ["1f43b", "1f438", "1f9a9"], 0, "momo", "The bear! The bear is brown! Brown!")
    G("forest@6", "momo", "Which one is brown?", ["1f34e", "1f36a", "1f433"], 1, "pip", "The cookie! Brown! Brown! Yum!")
    G("forest@6", "pip", "Which one is brown?", ["1f344", "1f412", "1f7e2"], 1, "tuck", "The monkey. Brown. Brown. Ooh ooh.")
    SONG("Can You See Something Brown?", "forest@6", 108, MARY, MARY_CH,
         [colour("tuck", "brown", "a fluff-y ted-dy", "1f9f8"), colour("bubbs", "brown", "a yum-my cook-ie", "1f36a"),
          colour("all", "brown", "a cheek-y mon-key", "1f412")],
         tr=4, lead_col="#8d5524")
    G("forest@6", "bubbs", "How many brown bears?", ["t:3", "t:6", "t:1"], 0, "pip", "Three bears! Three! Three brown bears!", ("1f43b", 3))

    # ---------------- BLACK AND WHITE at the zoo
    T("zoo",
      ("pip", "Black and white are colours too! Look at the zoo!", "1f43c", "pop"),
      ("momo", "The panda is black and white!", "1f43c"),
      ("tuck", "The zebra has black and white stripes. Fancy.", "1f993"))
    G("zoo", "momo", "Which one is black and white?", ["1f43c", "1f981", "1f438"], 0, "pip", "The panda! Black and white! Black and white!")
    G("zoo", "pip", "Which one has black and white stripes?", ["1f993", "1f992", "1f418"], 0, "bubbs", "The zebra! Stripes! Black and white!")
    G("zoo", "bubbs", "Which bird is black and white?", ["1f427", "1f99c", "1f9a9"], 0, "momo", "The penguin! Black and white! Waddle waddle!")
    SONG("Ten Little Pandas", "zoo", 120, TEN, TEN_CH, [tenverse("momo", "pan-das", "munch", "1f43c"), tenverse("all", "pen-guins", "slide", "1f427")],
         tr=5, lead_col="#343a40", groove=True)

    # ---------------- rainbow fruit salad
    T("picnic",
      ("bubbs", "Snack time! Let's make a rainbow fruit salad!", "1f34e", "pop"),
      ("momo", "Eating lots of colours keeps us healthy and strong!", "2b50"),
      ("tuck", "I'll do the eating part. I'm good at that.", None, "laugh"))
    G("picnic", "momo", "Which fruit is red?", ["1f353", "1f34c", "1f347"], 0, "pip", "The strawberry! Red! Red! Yum!")
    G("picnic", "pip", "Which fruit is green?", ["1f34f", "1f34a", "1fad0"], 0, "momo", "The green apple! Green! Crunch!")
    G("picnic", "bubbs", "Which fruit is blue?", ["1fad0", "1f34e", "1f34c"], 0, "tuck", "Blueberries. Blue. Blue. Tiny and yummy.")
    G("picnic", "tuck", "How many fruits in the salad?", ["t:6", "t:2", "t:9"], 0, "bubbs", "Six fruits! A rainbow salad! Six!", ("1f353", 6))
    SONG("Rainbow Fruit Salad", "picnic", 116, MARY, MARY_CH,
         [dict(feat="1f353", lines=[("bubbs", "Red straw-ber-ries in the bowl"), ("all", "in the bowl"), ("all", "in the bowl"),
                                    ("bubbs", "red straw-ber-ries in the bowl it's"), ("all", "a rain-bow fruit treat")]),
          dict(feat="1f34c", lines=[("pip", "Sweet ba-na-nas in the bowl"), ("all", "in the bowl"), ("all", "in the bowl"),
                                    ("pip", "sweet ba-na-nas in the bowl it's"), ("all", "a rain-bow fruit treat")])],
         tr=4, lead_col="#e8590c")

    # ---------------- colour animal parade
    T("road",
      ("pip", "Here comes the colour parade! Beep beep!", "1f389", "honk"),
      ("bubbs", "Every animal is a different colour! Let's sing!"))
    SONG("The Colour Parade", "road", 126, WHEELS, WHEELS_CH,
         [train("momo", "frogs", "go", "hop", "1f438"), train("pip", "chicks", "go", "peep", "1f424"), train("bubbs", "whales", "go", "splash", "1f433")],
         lead_col="#f08c00", groove=True)
    G("road", "momo", "What colour is the chick?", ["1f7e1", "1f7e3", "1f535"], 0, "pip", "Yellow! The chick is yellow! Yellow!")
    G("road", "bubbs", "What colour is the frog?", ["1f7e2", "1f534", "1f7e0"], 0, "momo", "Green! The frog is green! Green!")

    # ---------------- I spy with each friend
    T("rainbow",
      ("tuck", "I spy with my little eye... something red.", "1f440", "ask"))
    G("rainbow", "tuck", "I spy something red!", ["1f692", "1f42c", "1f966"], 0, "pip", "The fire truck! Red! Red! Nee naw!")
    T("rainbow", ("momo", "I spy with my little eye... something yellow!", "1f440", "ask"))
    G("rainbow", "momo", "I spy something yellow!", ["1f33b", "1f347", "1f433"], 0, "bubbs", "The sunflower! Yellow! Yellow!")
    T("rainbow", ("pip", "I spy with my little eye... something blue!", "1f440", "ask"))
    G("rainbow", "pip", "I spy something blue!", ["1f42c", "1f34a", "1f41e"], 0, "tuck", "The dolphin. Blue. Blue. Eee eee.")
    T("rainbow", ("bubbs", "I spy with my little eye... something purple!", "1f440", "ask"))
    G("rainbow", "bubbs", "I spy something purple!", ["1f346", "1f34c", "1f966"], 0, "momo", "The eggplant! Purple! Purple!")

    # ---------------- freeze dance party
    T("seals",
      ("pip", "Colour dance party! When the music stops, FREEZE!", "1f389", "jump"),
      ("tuck", "Freezing is my best move.", None, "laugh"))
    SONG("The Colour Freeze Dance", "seals", 130, NOODLE, NOODLE_CH,
         [noodle("all", "Wig-gle like a noo-dle", "wig-gle wig-gle *boing *boing", "wob-ble like a jel-ly", "wob-ble wob-ble *bonk", ["1f35c", "1f36e"], "wiggle"),
          noodle("all", "Stomp like a di-no-saur", "stomp-y stomp-y *stomp *stomp", "flap like a lit-tle bird", "flap-py flap-py *tweet", ["1f996", "1f426"], "clap")],
         lead_col="#f03e8c", groove=True)
    T("seals", ("momo", "Super fast one!", None, "jump"))
    SONG("Head, Shoulders... SUPER Fast!", "seals", 156, HEAD, HEAD_CH, [head("momo")], lead_col="#f03e8c", groove=True)
    T("seals", ("tuck", "Phew. That was a lot of colours.", None, "laugh"))

    # ---------------- traffic lights
    T("road",
      ("bubbs", "Look! A traffic light! It has three colours!", "1f6a6", "pop"),
      ("momo", "Red means STOP. Yellow means slow down. Green means GO!", "1f6a6"),
      ("tuck", "I like red. Stopping is easy for me.", None, "laugh"))
    G("road", "bubbs", "Which colour means STOP?", ["1f534", "1f7e2", "1f7e1"], 0, "pip", "Red! Red means stop! Stop!")
    G("road", "momo", "Which colour means GO?", ["1f7e2", "1f534", "1f7e3"], 0, "tuck", "Green. Green means go. Go. Go.")
    G("road", "pip", "Which colour means slow down?", ["1f7e1", "1f535", "1f534"], 0, "momo", "Yellow! Yellow means slow down! Slow!")
    SONG("Stop and Go", "road", 116, LONDON, LONDON_CH,
         [actverse("bubbs", "Red light red light", "stop stop stop", "clap"), actverse("pip", "Green light green light", "go go go", "jump"),
          actverse("momo", "Yel-low yel-low", "slow slow slow", "sway")],
         tr=3, lead_col="#e03131", groove=True)
    T("road", ("bubbs", "Remember! We always hold a grown-up's hand when we cross the road.", "1f91d"))

    # ---------------- colour shapes
    T("playroom@6",
      ("pip", "Shapes come in colours too! A red circle!", "1f534"),
      ("momo", "A blue square! A yellow star!", "1f7e6"))
    G("playroom@6", "momo", "Which one is a red circle?", ["1f534", "1f7e6", "2b50"], 0, "pip", "This one! A red circle! Round and red!")
    G("playroom@6", "pip", "Which one is a blue square?", ["1f7e6", "1f534", "1f53a"], 0, "bubbs", "This one! A blue square! Four sides!")
    G("playroom@6", "bubbs", "Which one is a yellow star?", ["2b50", "1f7e6", "1f534"], 0, "tuck", "The star. Yellow. Twinkly.")
    G("playroom@6", "tuck", "Which one is a red triangle?", ["1f53a", "1f7e6", "2b50"], 0, "momo", "This one! A red triangle! Three sides!")

    # ---------------- bugs in the garden
    T("meadow@6",
      ("tuck", "Shh. Tiny bugs in the garden. Very colourful.", "1f41e"),
      ("pip", "A red ladybug! A yellow bee! A green caterpillar!", "1f41d", "jump"))
    G("meadow@6", "pip", "Which bug is red with spots?", ["1f41e", "1f41d", "1f41b"], 0, "tuck", "The ladybug. Red with black spots.")
    G("meadow@6", "tuck", "Which bug is yellow and buzzy?", ["1f41d", "1f41e", "1f98b"], 0, "momo", "The bee! Yellow! Buzz buzz!")
    G("meadow@6", "momo", "Which one is green and wiggly?", ["1f41b", "1f41d", "1f41e"], 0, "pip", "The caterpillar! Green! Wiggle wiggle!")
    G("meadow@6", "bubbs", "How many butterflies?", ["t:4", "t:8", "t:2"], 0, "momo", "Four butterflies! Four! Flutter flutter!", ("1f98b", 4))
    SONG("Row Row to the Garden", "meadow@6", 112, ROW, ROW_CH,
         [row("pip", "through the flowers", "if you see a red spot-ty lit-tle lad-y-bug", "don't for-get to wave", "1f41e"),
          row("all", "through the flowers", "if you see a big buzz-y yel-low hon-ey bee", "don't for-get to buzz", "1f41d")],
         lead_col="#2f9e44", groove=True)

    # ---------------- balloons
    T("rainbow",
      ("momo", "Balloons! Every friend gets a balloon!", "1f388", "pop"),
      ("pip", "Which colour will you choose?", None, "ask"))
    SONG("The Balloon Song", "rainbow", 104, MARY, MARY_CH,
         [balverse("bubbs", "Pip", "has got", "red", "#ff4d4d"), balverse("pip", "Mo-mo", "has", "blue", "#4dabf7"),
          balverse("momo", "Tuck", "has got", "green", "#51cf66")],
         tr=4, lead_col="#ae3ec9")
    G("rainbow", "bubbs", "Which balloon is blue?", ["b:#4dabf7", "b:#ff4d4d", "b:#51cf66"], 0, "momo", "This one! Blue! Blue balloon!")
    G("rainbow", "momo", "Which balloon is red?", ["b:#51cf66", "b:#ff4d4d", "b:#ffd43b"], 1, "pip", "This one! Red! My balloon!")
    G("rainbow", "pip", "How many balloons?", ["t:5", "t:9", "t:3"], 0, "tuck", "Five balloons. Don't let go.", ("1f388", 5))

    # ---------------- colour car race
    T("road",
      ("pip", "Car race! A red car, a blue car and a green car!", "1f697", "honk"),
      ("bubbs", "Ready, set... GO! Vroom vroom!", "1f3c1", "jump"),
      ("tuck", "The green car is slow. I like it.", None, "laugh"))
    G("road", "bubbs", "Which car is red?", ["1f697", "1f699", "1f68c"], 0, "pip", "This one! The red car! Red!")
    G("road", "momo", "Who won? The blue car!", ["1f535", "1f534", "1f7e2"], 0, "momo", "Blue! The blue car won! Blue!")
    SONG("The Wheels on the Bus", "road", 126, WHEELS, WHEELS_CH,
         [busverse("bubbs", "wheels", "go", ("round", "and", "round")), busverse("pip", "horn", "goes", ("beep", "beep", "beep")),
          busverse("all", "friends", "go", ("yay", "yay", "yay"))],
         lead_col="#f08c00", groove=True)

    # ---------------- colourful clothes
    T("playroom@6",
      ("momo", "Dress-up time! I'm wearing a red hat!", "1f9e2"),
      ("pip", "I have blue shoes!", "1f45f"),
      ("tuck", "Green shirt. Matches my shell.", "1f455"))
    G("playroom@6", "momo", "Which one do we wear on our head?", ["1f9e2", "1f45f", "1f9e6"], 0, "pip", "The hat! On our head! Hat!")
    G("playroom@6", "pip", "Which one do we wear on our feet?", ["1f45f", "1f9e2", "1f455"], 0, "bubbs", "Shoes! On our feet! Shoes!")
    SONG("Get Dressed in Colours", "playroom@6", 112, LONDON, LONDON_CH,
         [actverse("momo", "Put your red hat", "on your head", "reach"), actverse("pip", "Put your blue shoes", "on your feet", "jump"),
          actverse("all", "Now we're read-y", "let's go play", "clap")],
         tr=3, lead_col="#ae3ec9", groove=True)

    # ---------------- sun and rain make rainbows
    T("pond@6",
      ("bubbs", "Do you know how rainbows are made?", "1f308", "ask"),
      ("bubbs", "When the sun shines through the rain, we see a rainbow!", "2600"),
      ("momo", "Sun plus rain makes a rainbow!", "1f327"),
      ("tuck", "Drizzle brings the rain. The sun brings the shine. Teamwork.", "2601"))
    G("pond@6", "bubbs", "What do we need to make a rainbow?", ["1f327", "1f319", "1f36a"], 0, "pip", "Sun and rain! Sun and rain!")
    SONG("Rain on the Pond", "pond@6", 104, MARY, MARY_CH,
         [dict(feat="1f327", lines=[("momo", "Rain is fall-ing on the pond"), ("all", "on the pond"), ("all", "on the pond"),
                                    ("momo", "rain is fall-ing on the pond and"), ("all", "splash-ing all a-round")]),
          dict(feat="1f308", lines=[("bubbs", "Now the sun is shin-ing bright"), ("all", "shin-ing bright"), ("all", "shin-ing bright"),
                                    ("bubbs", "now the sun is shin-ing bright and"), ("all", "here's a rain-bow too")])],
         tr=4, lead_col="#1c7ed6")

    # ---------------- bubble count
    T("meadow@6",
      ("bubbs", "Watch me blow rainbow bubbles! Whoosh!", "1fae7", "pop"),
      ("pip", "Pop them! Pop! Pop! Pop!", None, "pop"))
    G("meadow@6", "momo", "How many bubbles?", ["t:10", "t:4", "t:7"], 0, "pip", "Ten bubbles! Ten! Pop pop pop!", ("1fae7", 10))
    SONG("Ten Little Bubbles", "meadow@6", 120, TEN, TEN_CH, [tenverse("bubbs", "bub-bles", "pop", "1fae7"), tenverse("all", "bub-bles", "float", "1fae7")],
         tr=5, lead_col="#1c7ed6", groove=True)

    # ---------------- sea colours
    T("beach@6",
      ("momo", "Back to the beach! The sea is full of colours now!", "1f30a", "pop"),
      ("pip", "An orange crab! A blue whale! A yellow fish!", "1f980", "jump"),
      ("tuck", "And a green turtle. Hello, cousin.", "1f422", "laugh"))
    G("beach@6", "momo", "Which one is the orange crab?", ["1f980", "1f433", "1f420"], 0, "pip", "The crab! Orange! Snap snap!")
    G("beach@6", "pip", "Which one is the blue whale?", ["1f433", "1f980", "1f422"], 0, "momo", "The whale! Blue! Splash!")
    G("beach@6", "bubbs", "Which one is the green turtle?", ["1f422", "1f433", "1f980"], 0, "tuck", "Me. I mean, the turtle. Green.")
    G("beach@6", "tuck", "How many shells?", ["t:6", "t:3", "t:9"], 0, "bubbs", "Six shells! Six! Six shells!", ("1f41a", 6))
    SONG("Down in the Sea", "beach@6", 124, WHEELS, WHEELS_CH,
         [sea("pip", "crabs", ("snap", "snap", "snap"), "1f980"), sea("tuck", "shells", ("shh", "shh", "shh"), "1f41a"),
          sea("all", "whales", ("splash", "splash", "splash"), "1f433")],
         lead_col="#1098ad", groove=True)

    # ---------------- farm animal colours
    T("farm@6",
      ("bubbs", "The farm is colourful too! Let's meet the animals!", "1f42e"),
      ("momo", "The pig is pink! The chick is yellow!", "1f437"),
      ("pip", "And the cow is black and white! Moo!", "1f42e", "honk"))
    G("farm@6", "bubbs", "What colour is the pig?", ["t:pink", "t:blue", "t:green"], 0, "momo", "Pink! The pig is pink! Pink!")
    G("farm@6", "momo", "What colour is the chick?", ["1f7e1", "1f535", "1f534"], 0, "pip", "Yellow! The chick is yellow! Yellow!")
    G("farm@6", "pip", "Which animal is black and white?", ["1f42e", "1f437", "1f424"], 0, "tuck", "The cow. Black and white. Moo.")
    SONG("Old MacDonald's Colour Farm", "farm@6", 118, OLDMAC, OLDMAC_CH,
         [farm("momo", "pig", "oink", "1f437"), farm("pip", "chick", "peep", "1f424"), farm("all", "cow", "moo", "1f42e")],
         lead_col="#2f9e44", groove=True)

    # ---------------- jungle colours with the monkeys
    T("jungle",
      ("pip", "The jungle! Green leaves everywhere!", "1f343"),
      ("bubbs", "The monkeys are brown. The parrot is red, green and blue!", "1f99c"),
      ("tuck", "The monkeys are jumping. Of course they are.", "1f412", "laugh"))
    G("jungle", "bubbs", "Which one is the colourful parrot?", ["1f99c", "1f412", "1f40d"], 0, "momo", "The parrot! So many colours!")
    G("jungle", "momo", "What colour are the jungle leaves?", ["1f7e2", "1f7e3", "1f7e0"], 0, "pip", "Green! The leaves are green! Green!")
    G("jungle", "pip", "How many monkeys?", ["t:5", "t:2", "t:8"], 0, "tuck", "Five monkeys. Bouncy ones.", ("1f412", 5))
    SONG("Five Little Monkeys", "jungle", 124, MONKEYS, MONKEYS_CH, [monkeys(5, "Five"), monkeys(4, "Four"), monkeys(3, "Three")],
         lead_col="#f08c00", groove=True)

    # ---------------- bedtime colours
    T("night",
      ("momo", "At night the sky turns dark blue.", "1f319"),
      ("pip", "The moon is yellow! The stars are yellow too!", "2b50"),
      ("tuck", "And my blanket is green. Cosy.", None, "laugh"))
    G("night", "momo", "What colour is the moon?", ["1f7e1", "1f7e2", "1f534"], 0, "pip", "Yellow! The moon is yellow! Yellow!")
    G("night", "pip", "How many stars?", ["t:7", "t:4", "t:2"], 0, "bubbs", "Seven stars! Seven! Twinkle twinkle!", ("2b50", 7))
    G("night", "bubbs", "What do we see at night?", ["1f319", "2600", "1f308"], 0, "momo", "The moon! Hello, moon!")

    # ---------------- colourful market
    T("road",
      ("momo", "Let's go to the market! So many colourful foods!", "1f6d2", "pop"),
      ("tuck", "Red tomatoes. Orange carrots. Yellow corn. I'm hungry again.", "1f345", "laugh"))
    G("road", "momo", "Which one is the red tomato?", ["1f345", "1f33d", "1f966"], 0, "pip", "The tomato! Red! Red!")
    G("road", "pip", "Which one is the yellow corn?", ["1f33d", "1f345", "1f346"], 0, "bubbs", "The corn! Yellow! Yellow!")
    G("road", "bubbs", "Which one is the green broccoli?", ["1f966", "1f955", "1f345"], 0, "momo", "Broccoli! Green! Little trees!")
    G("road", "tuck", "Which one is the purple eggplant?", ["1f346", "1f33d", "1f34c"], 0, "pip", "The eggplant! Purple! Purple!")
    G("road", "momo", "How many carrots in the basket?", ["t:8", "t:3", "t:5"], 0, "tuck", "Eight carrots. Eight. Crunch crunch.", ("1f955", 8))
    SONG("Ten Little Carrots", "road", 120, TEN, TEN_CH, [tenverse("pip", "car-rots", "crunch", "1f955"), tenverse("all", "toma-toes", "roll", "1f345")],
         tr=5, lead_col="#f76707", groove=True)

    # ---------------- rainbow ducks at the pond
    T("pond@6",
      ("pip", "Look! Rainbow ducks on the pond! Quack quack!", "1f986", "honk"),
      ("bubbs", "Let's count the ducks and say their colours!"))
    G("pond@6", "bubbs", "How many ducks?", ["t:6", "t:9", "t:4"], 0, "momo", "Six ducks! One for every rainbow colour! Six!", ("1f986", 6))
    G("pond@6", "momo", "The first duck is red. What comes next in the rainbow?", ["1f7e0", "1f7e3", "1f535"], 0, "tuck", "Orange. Red, then orange. Orange.")
    G("pond@6", "tuck", "Yellow, then green, then...?", ["1f535", "1f534", "1f7e0"], 0, "pip", "Blue! Then blue! Blue!")
    G("pond@6", "pip", "What is the last colour of the rainbow?", ["1f7e3", "1f7e2", "1f7e1"], 0, "bubbs", "Purple! Purple is last! Purple!")
    SONG("Five Little Ducks", "pond@6", 116, MONKEYS, MONKEYS_CH, [monkeys(5, "Five"), monkeys(4, "Four")], lead_col="#f59f00", groove=True)
    T("pond@6", ("momo", "Silly monkeys, not ducks! Tuck picked the song.", None, "laugh"),
      ("tuck", "Oops. Monkeys are fun too.", None, "boing"))

    # ---------------- peekaboo colours
    T("playroom@6",
      ("pip", "Peekaboo time! Who is hiding behind the colours?", "1f648", "ask"),
      ("momo", "Peeeek... a... BOO!", None, "pop"))
    G("playroom@6", "pip", "Who is hiding behind the red blanket?", ["1f430", "1f438", "1f433"], 0, "momo", "Me! Peekaboo! It's Momo!")
    G("playroom@6", "momo", "Who is hiding behind the green leaf?", ["1f422", "1f424", "1f43b"], 0, "tuck", "Peekaboo. It's me. Tuck. I was napping.")
    G("playroom@6", "tuck", "Who is hiding behind the yellow sun?", ["1f424", "1f42c", "1f98a"], 0, "pip", "Peekaboo! It's me, Pip! Tweet tweet!")
    G("playroom@6", "bubbs", "Who is hiding in the blue bubbles?", ["1fae7", "1f34e", "1f33b"], 0, "bubbs", "Peekaboo! It's Bubbs! Pop!")
    SONG("The Balloon Song", "playroom@6", 104, MARY, MARY_CH,
         [balverse("momo", "Bubbs", "has got", "pink", "#f783ac"), balverse("tuck", "Pip", "has got", "gold", "#ffd43b"),
          balverse("all", "Tuck", "has got", "pink", "#f783ac")],
         tr=4, lead_col="#f03e8c")
    G("playroom@6", "momo", "Which balloon is pink?", ["b:#f783ac", "b:#51cf66", "b:#4dabf7"], 0, "pip", "This one! Pink! Pink balloon!")
    G("playroom@6", "pip", "Which balloon is yellow?", ["b:#ffd43b", "b:#4dabf7", "b:#ff4d4d"], 0, "bubbs", "This one! Yellow! Yellow balloon!")
    SONG("Head, Shoulders, Knees and Toes", "playroom@6", 118, HEAD, HEAD_CH, [head("pip")], lead_col="#2f9e44", groove=True)

    # ---------------- big rainbow quiz 2
    T("meadow@6", ("bubbs", "One more rainbow quiz! Ready?", "1f308", "pop"))
    G("meadow@6", "bubbs", "Which one is pink?", ["1f437", "1f438", "1f433"], 0, "momo", "The pig! Pink! Pink!")
    G("meadow@6", "momo", "Which one is brown?", ["1f43b", "1f34c", "1f347"], 0, "pip", "The bear! Brown! Brown!")
    G("meadow@6", "pip", "Red and yellow make...?", ["1f7e0", "1f7e2", "1f535"], 0, "tuck", "Orange. Orange. Orange.")
    G("meadow@6", "tuck", "Which one is black and white?", ["1f43c", "1f98a", "1f424"], 0, "bubbs", "The panda! Black and white!")
    SONG("The Rainbow Song", "meadow@6", 112, TWINKLE, TWINKLE_CH, [rainbow_verse("all")], lead_col="#7048e8", gap=2)

    # ---------------- last dance
    T("rainbow", ("pip", "One last rainbow dance! Everybody up!", "1f308", "jump"))
    SONG("The Rainbow Wiggle, Again!", "rainbow", 134, NOODLE, NOODLE_CH,
         [noodle("all", "Wig-gle like a noo-dle", "wig-gle wig-gle *boing *boing", "wob-ble like a jel-ly", "wob-ble wob-ble *bonk", ["1f35c", "1f36e"], "wiggle"),
          noodle("all", "Bounce like a pur-ple ball", "boun-cy boun-cy *boing *boing", "squish like a pur-ple grape", "squish-y squish-y *pop", ["1f7e3", "1f347"], "jump")],
         lead_col="#f03e8c", groove=True)
    G("rainbow", "momo", "Which colour did we find FIRST?", ["1f534", "1f7e3", "1f7e2"], 0, "pip", "Red! Red was first! Red!")
    G("rainbow", "tuck", "Which colour did we find LAST?", ["1f7e3", "1f534", "1f7e1"], 0, "bubbs", "Purple! Purple was last! Purple!")

    # ================================================================ goodbye
    T("sunset",
      ("momo", "What a colourful day! We saved the rainbow!", "1f308"),
      ("tuck", "And we helped, shared and said sorry.", "1f917"),
      ("bubbs", "That's what friends do. Time to say goodbye.", "1f44b"))
    SONG("Goodbye, Rainbow Friends!", "sunset", 100, FRERE, FRERE_CH,
         [dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "rain-bow bright"), ("all", "col-ours bright"),
                      ("pip+momo", "thank you for the help-ing"), ("bubbs+tuck", "thank you for the sing-ing"), ("all", "bye bye bye"), ("all", "bye bye bye")],
               move="sway", feat=["1f308", "1f44b"])],
         lead_col="#f08c00")
    T("night", ("pip", "Goodnight, Drizzle! Goodnight, rainbow!", "1f319"))
    SONG("Twinkle, Twinkle, Little Star", "night", 88, TWINKLE, TWINKLE_CH,
         [dict(mode="twinkle", lines=[("all", "Twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are"), ("all", "up a-bove the world so high"),
                                       ("all", "like a dia-mond in the sky"), ("all", "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")])],
         lead_col="#7048e8", soft=True)
    S.append(show.Card("night", "See You Next Time!", "More Bubbs & Friends adventures coming soon",
                       ("bubbs", "Bye bye! See you next time on Bubbs and Friends!")))
    return bfx.same_place_cuts(list(S))
