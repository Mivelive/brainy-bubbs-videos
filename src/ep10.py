"""Bubbs & Friends, Episode 10: Peekaboo Hunt! (1 hour, fast paced, research-led).
Bubbs starts a giant game of hide and seek. First Bubbs hides, then baby animals hide all over the world (farm, forest,
beach, pond, savanna, jungle, sea, ice), then Momo, Tuck and Pip take turns. The hider is drawn PEEKING out from behind
its hiding spot, so the child at home can see who it is before the friends do and shout the answer (participatory cue).
Every find is a big "Peekaboo!" reveal. Toddler humour from the brief: object misuse (sock on a nose, bucket hat, banana
phone) and wrong labels ("a pig says QUACK!"). Prosocial mini-arcs: waiting for a slow friend, being brave in the dark,
asking for help. Counting, animal names and sounds, prepositions (behind, under, inside). Calm goodbye at the end."""
import math
import show
from show import Song
import bfx
import render as R
import chars
from bfx import FastTalk, FastGame, QuickTitle
import ep9  # noqa: F401  (all places incl. zoo/aquarium)
from ep7 import train, sea, zoo, colour
from ep1 import (balverse, busverse, where, macverse, FRERE, FRERE_CH, THEME, THEME_CH, WHEELS, WHEELS_CH, TEN, TEN_CH,
                 LONDON, LONDON_CH, OLDMAC, OLDMAC_CH, MARY, MARY_CH, TWINKLE, TWINKLE_CH, tenverse, actverse)
from ep3 import (HAPPY, HAPPY_CH, MONKEYS, MONKEYS_CH, HEAD, HEAD_CH, ROW, ROW_CH, NOODLE, NOODLE_CH, happy, monkeys, head, row, noodle, HICKORY, HICKORY_CH, hickory)

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep10-peekaboo-hunt"
SPOTS = ["1f4e6", "1f6cb", "1f33e", "1f333", "1f3f0", "1fab7", "1faa8", "1f334", "1fab8", "1f9ca", "1f6cf", "1f6aa", "1f9fa"]
HIDERS = ["1f437", "1f994", "1f989", "1f980", "1f438", "1f981", "1f412", "1f419", "1f427", "1f425", "1f43f", "1f422", "1f986"]
EMOJI = sorted(set(ep9.EMOJI + SPOTS + HIDERS + [
    "1f648", "1f440", "1f50d", "1f9e6", "1f443", "1f9b6", "1f442", "1f34c", "1f4de", "1f95e", "1f452", "1f42e", "1f411",
    "1f414", "1f416", "1f434", "1f430", "1f98c", "1f43b", "1f418", "1f992", "1f993", "1f40d", "1f99c", "1f988", "1f42c", "1f433",
    "1f43c", "1f319", "2b50", "1f526", "1f4a1", "1f917", "1f91d", "1f622", "1f600", "1f60a", "1f389", "1f4a4", "1f44b", "1f3c3",
    "1f40c", "1f9f8", "1f36a", "1f388", "1f3b5", "1fae7", "1f4a7", "1f9e9", "1f45f", "1f455", "2600", "1f308", "1f4e3", "1f41f",
    "1f420", "1f42d", "1f9c0", "1f41b", "1f98b", "1f41e", "1f345", "1f955", "1f9fd", "1f3a9", "1f386", "1f381", "1f330", "1f96a", "1f431", "1f436", "1f998", "1fab4", "1f98e", "2601", "1f3c0", "1faa3", "1f426", "1f996", "1f35c", "1f36e", "1f343", "1f41d", "1f570", "1f38d", "1f682", "1f353", "1f347", "1f966", "1f327", "1f34e", "1f424", "1f433", "1f6b2", "1f62e", "1f9ad", "1f987", "1f7e6", "1f53a", "1f534", "1f407", "1f7e3", "1f3e0"]))

# ------------------------------------------------------------------ the peeking hider
SPOT_XY = (205, 500)


def peek_overlay(seg, f, t):
    if not seg.hider or (getattr(seg, "use_iris", False) and t < .38):
        return f
    T = seg.t0 + t
    sx, sy = SPOT_XY
    p = .5 + .5 * math.sin(T * 2.2)
    y = sy - 105 - 60 * p
    ang = 10 * math.sin(T * 1.3)
    if seg.hider in chars.CAST:
        R.put(f, chars.sprite(seg.hider, seg.mouth(seg.hider, t), 0, 0), sx + 18 * math.sin(T * .9), y, 210, ang)
    else:
        R.put(f, R.emoji(seg.hider), sx + 18 * math.sin(T * .9), y, 170, ang)
    R.put(f, R.emoji(seg.spot), sx, sy + 40, 330)
    return f


class HideTalk(FastTalk):
    def __init__(self, bgname, lines, hider=None, spot=None):
        super().__init__(bgname, lines)
        self.hider, self.spot = hider, spot
        if hider in chars.CAST:
            self.cast = [w for w in show.ORDER if w != hider]

    def draw(self, t):
        return peek_overlay(self, super().draw(t), t)


class HideGame(FastGame):
    def __init__(self, bgname, q, options, answer, a, show_=None, hider=None, spot=None):
        super().__init__(bgname, q, options, answer, a, show_)
        self.hider, self.spot = hider, spot
        if hider in chars.CAST:
            self.cast = [w for w in show.ORDER if w != hider]

    def draw(self, t):
        f = super().draw(t)
        return peek_overlay(self, f, t) if t < self.rev else f


S = []
HIDE = {"hider": None, "spot": None}


def hide(hider=None, spot=None):
    HIDE.update(hider=hider, spot=spot)


def T(bg, *ls):
    S.append(HideTalk(bg, list(ls), **HIDE))


def G(bg, asker, q, opts, ans, who, a, show_=None):
    S.append(HideGame(bg, (asker, q), opts, ans, (who, a), show_, **HIDE))


def SONG(*a, **k):
    k.setdefault("gap", 3)
    S.append(Song(*a, **k))


def peek(lead, name, code):
    """Where's the ___? Peek-a-boo! (Frere Jacques)."""
    n = f"Where's the {name}"
    return dict(feat=code, lines=[("all", n), ("all", n.lower()), (lead, "Peek-a-boo"), (lead, "peek-a-boo"),
                                  ("all", "hap-py day to see you"), ("all", "hap-py day to see you"), (lead, "wave hel-lo friends"), ("all", "wave hel-lo friends")])


def NOOD(*a):
    return noodle("all", "Wig-gle like a noo-dle", "wig-gle wig-gle *boing *boing", "wob-ble like a jel-ly", "wob-ble wob-ble *bonk", ["1f35c", "1f36e"], "wiggle")


def found(bg, who_found, name, code=None):
    """The big reveal: Peekaboo!"""
    hide()
    T(bg, (who_found, f"Peekaboo! We found you, {name}!", code, "pop"))


def episode():
    S.clear()
    hide()
    # ================================================================ 5-second hook: Bubbs is already hiding
    hide("bubbs", "1f4e6")
    T("playroom", ("pip", "Where's Bubbs? Can you see him? Shh!", "1f648", "ask"))
    hide()
    qt = QuickTitle(SHOW, 10, "Peekaboo Hunt!")
    qt.bgname = "playroom"
    S.append(qt)

    # ================================================================ 1. Bubbs hides in the playroom
    hide("bubbs", "1f4e6")
    T("playroom",
      ("momo", "We're playing hide and seek! Bubbs is hiding!", "1f648"),
      ("tuck", "Pip counted to ten. Now we look."),
      ("bubbs", "Hee hee! I'm in the box! Don't tell them!", None, "laugh"))
    G("playroom", "pip", "Is Bubbs under the couch?", ["t:Yes", "t:No"], 1, "momo", "No! Not under the couch! Keep looking!")
    T("playroom",
      ("tuck", "I'll look under the rug. Nope. Just a cookie.", "1f36a", "laugh"),
      ("pip", "Can you see Bubbs? Where is he? Point!", None, "ask"))
    G("playroom", "momo", "Where is Bubbs hiding?", ["1f4e6", "1f6cb", "1f6cf"], 0, "pip", "In the box! In the box! Let's look!")
    T("playroom", ("pip", "One, two, three...", "1f4e6"))
    found("playroom", "pip", "Bubbs", "1f4e6")
    T("playroom",
      ("bubbs", "You found me! Peekaboo! Now let's play peekaboo with EVERYONE!", "1f648", "jump"),
      ("momo", "The baby animals want to play too! Let's go find them!", "1f425"))
    SONG("Where Is Bubbs?", "playroom", 104, FRERE, FRERE_CH, [where("bubbs", "Bubbs now"), where("pip", "Pip now")], tr=5, lead_col="#ff8a00")

    # ================================================================ 2. farm: piglet behind the haystack
    hide("1f437", "1f33e")
    T("farm",
      ("bubbs", "First stop, the farm! Who's hiding behind the haystack?", "1f33e", "ask"),
      ("momo", "I hear a little sound... oink! Oink!"),
      ("tuck", "Can you see who it is? Look closely."))
    G("farm", "bubbs", "Who is hiding behind the haystack?", ["1f437", "1f42e", "1f414"], 0, "pip", "Peekaboo! It's the piglet! Oink oink!")
    hide()
    T("farm",
      ("tuck", "Hello, piggy. Does a pig say... QUACK?", "1f986", "laugh"),
      ("pip", "No, Tuck! Silly! A pig says OINK!", None, "boing"))
    G("farm", "momo", "What does a pig say?", ["t:Oink", "t:Moo", "t:Quack"], 0, "tuck", "Oink. Oink oink. I knew that.")
    hide("1f42e", "1f6aa")
    T("farm", ("pip", "Somebody big is behind the barn door! Moo!", "1f6aa", "ask"))
    G("farm", "pip", "Who is behind the barn door?", ["1f42e", "1f437", "1f425"], 0, "momo", "Peekaboo! The cow! Moo moo!")
    hide()
    G("farm", "bubbs", "How many little piglets?", ["t:3", "t:6", "t:9"], 1, "momo", "Six! Six little piglets! Six!", ("1f437", 6))
    SONG("Old MacDonald Had a Farm", "farm", 118, OLDMAC, OLDMAC_CH,
         [macverse("pip", "pig", "oink", "1f437"), macverse("momo", "cow", "moo", "1f42e"), macverse("all", "duck", "quack", "1f986")],
         lead_col="#2f9e44", groove=True)
    hide("1f425", "1f9fa")
    T("farm", ("momo", "Peep peep! Somebody tiny is in the basket!", "1f9fa", "ask"))
    G("farm", "momo", "Who is in the basket?", ["1f425", "1f434", "1f411"], 0, "bubbs", "Peekaboo! A baby chick! Peep peep!")
    hide()
    SONG("Where's the Baby?", "farm", 104, FRERE, FRERE_CH, [peek("pip", "chick", "1f425"), peek("momo", "lamb", "1f411")], tr=5, lead_col="#f59f00")

    # ================================================================ silly gag: sock on a nose
    T("farm",
      ("tuck", "Look at me! I found a sock. I'm wearing it on my nose.", "1f9e6", "laugh"),
      ("momo", "Tuck! Socks don't go on noses!", None, "boing"))
    G("farm", "pip", "Where do socks go?", ["1f9b6", "1f443", "1f442"], 0, "momo", "On your feet! Socks go on feet! Feet!")

    # ================================================================ 3. forest: hedgehog behind the tree
    hide("1f994", "1f333")
    T("forest",
      ("pip", "The forest! Shh. Somebody is behind the big tree!", "1f333", "ask"),
      ("tuck", "Something spiky. Sniff sniff."))
    G("forest", "momo", "Who is hiding behind the tree?", ["1f994", "1f98c", "1f43b"], 0, "tuck", "Peekaboo. A hedgehog. Spiky and cute.")
    hide("1f989", "1f333")
    T("forest", ("bubbs", "Whoo! Whoo! Somebody is up in the tree!", "1f333", "ask"))
    G("forest", "bubbs", "Who says whoo whoo?", ["1f989", "1f437", "1f42e"], 0, "pip", "Peekaboo! The owl! Whoo whoo!")
    hide()
    T("forest",
      ("momo", "Oh no, Tuck is far behind. He walks slowly.", "1f422"),
      ("pip", "Let's wait for Tuck! Friends wait for friends!", "1f91d", "jump"),
      ("tuck", "Thank you for waiting. That made me happy.", "1f60a"))
    G("forest", "tuck", "How many acorns?", ["t:4", "t:7", "t:2"], 1, "pip", "Seven acorns! Seven! Seven!", ("1f330", 7))
    hide("1f43f", "1faa8")
    T("forest", ("pip", "Somebody fluffy is behind the rock! It has acorns!", "1faa8", "ask"))
    G("forest", "pip", "Who is behind the rock?", ["1f43f", "1f994", "1f989"], 0, "bubbs", "Peekaboo! The squirrel! Nibble nibble!")
    hide()
    SONG("Ten Little Acorns", "forest", 120, TEN, TEN_CH, [tenverse("tuck", "a-corns", "fall", "1f330"), tenverse("all", "squir-rels", "jump", "1f43f")],
         tr=5, lead_col="#8d5524", groove=True)

    # ================================================================ wiggle break
    T("forest", ("pip", "Wiggle break! Everybody up!", None, "jump"))
    SONG("The Peekaboo Wiggle", "forest", 130, NOODLE, NOODLE_CH, [NOOD()], lead_col="#f03e8c", groove=True)

    # ================================================================ 4. beach: crab behind the sandcastle
    hide("1f980", "1f3f0")
    T("beach",
      ("momo", "The beach! Somebody is behind the sandcastle!", "1f3f0", "ask"),
      ("pip", "I hear snap snap! Snap snap!"))
    G("beach", "bubbs", "Who is hiding behind the sandcastle?", ["1f980", "1f433", "1f42c"], 0, "momo", "Peekaboo! The crab! Snap snap!")
    hide()
    T("beach",
      ("tuck", "I'm wearing a bucket hat. It's a real bucket.", "1faa3", "laugh"),
      ("bubbs", "Silly Tuck! Buckets are for sand, not heads!", None, "boing"),
      ("tuck", "It's dark in here. I like it.", None, "laugh"))
    G("beach", "momo", "Which one do we wear on our head?", ["1f452", "1faa3", "1f45f"], 0, "pip", "The hat! Hats go on heads! Hat!")
    G("beach", "pip", "How many crabs?", ["t:5", "t:8", "t:3"], 0, "tuck", "Five crabs. Snap snap. Five.", ("1f980", 5))
    SONG("Down in the Sea", "beach", 124, WHEELS, WHEELS_CH,
         [sea("pip", "crabs", ("snap", "snap", "snap"), "1f980"), sea("bubbs", "fish", ("swish", "swish", "swish"), "1f41f"),
          sea("all", "whales", ("splash", "splash", "splash"), "1f433")],
         lead_col="#1098ad", groove=True)

    # ================================================================ 5. pond: frog behind the lotus
    hide("1f438", "1fab7")
    T("pond",
      ("bubbs", "The pond! Ribbit! Somebody is behind the flower!", "1fab7", "ask"),
      ("momo", "Something green and jumpy!"))
    G("pond", "pip", "Who is hiding behind the flower?", ["1f438", "1f986", "1f41f"], 0, "tuck", "Peekaboo. A frog. Ribbit. Ribbit.")
    hide("1f986", "1fab7")
    T("pond", ("pip", "Quack quack! Who's that? Peeking out!", "1fab7", "ask"))
    G("pond", "momo", "Who says quack quack?", ["1f986", "1f438", "1f42e"], 0, "pip", "Peekaboo! The duck! Quack quack!")
    hide()
    T("pond",
      ("tuck", "Does a frog say... MOO?", "1f42e", "laugh"),
      ("momo", "No! A frog says RIBBIT!", None, "boing"))
    G("pond", "bubbs", "How many frogs?", ["t:4", "t:9", "t:6"], 0, "momo", "Four frogs! Four! Ribbit!", ("1f438", 4))
    SONG("Row Row Row to the Pond", "pond", 112, ROW, ROW_CH,
         [row("tuck", "to the pond", "if you see a big jump-y jump-y green-y frog", "don't for-get to hop", "1f438"),
          row("all", "to the pond", "if you see a big crunch-y crunch-y green-y leaf", "don't for-get to munch", "1f343")],
         lead_col="#2f9e44", groove=True)

    # ================================================================ 6. savanna: lion cub behind the rock
    hide("1f981", "1faa8")
    T("savanna",
      ("pip", "The savanna! Something is behind the big rock!", "1faa8", "ask"),
      ("tuck", "I hear a tiny roar. Rawr."))
    G("savanna", "momo", "Who is hiding behind the rock?", ["1f981", "1f418", "1f992"], 0, "bubbs", "Peekaboo! A lion cub! Rawr!")
    hide()
    T("savanna",
      ("momo", "The giraffe is too tall to hide! I can see her!", "1f992", "laugh"),
      ("tuck", "Giraffes are bad at hiding. Their necks stick out."))
    G("savanna", "bubbs", "Who is too tall to hide?", ["1f992", "1f981", "1f425"], 0, "pip", "The giraffe! So tall! Peekaboo, giraffe!")
    G("savanna", "pip", "How many elephants?", ["t:3", "t:7", "t:5"], 0, "momo", "Three elephants! Three! Toot toot!", ("1f418", 3))
    SONG("Bubbs and Friends Went to the Zoo", "savanna", 118, OLDMAC, OLDMAC_CH,
         [zoo("pip", "lion", "roar", "1f981"), zoo("all", "snake", "hiss", "1f40d")], lead_col="#e8590c", groove=True)

    # ================================================================ dance break
    T("savanna", ("bubbs", "Dance break! Let's move like animals!", None, "jump"))
    SONG("Head, Shoulders, Knees and Toes", "savanna", 112, HEAD, HEAD_CH, [head("bubbs"), head()], lead_col="#2f9e44", groove=True)
    T("savanna", ("pip", "Faster!", None, "jump"))
    SONG("Head, Shoulders... Faster!", "savanna", 140, HEAD, HEAD_CH, [head("all")], lead_col="#e8590c", groove=True)

    # ================================================================ 7. jungle: monkey behind the palm
    hide("1f412", "1f334")
    T("jungle",
      ("momo", "The jungle! Ooh ooh ah ah! Behind the palm tree!", "1f334", "ask"),
      ("pip", "It's swinging! It's cheeky!"))
    G("jungle", "tuck", "Who is hiding behind the palm tree?", ["1f412", "1f40d", "1f99c"], 0, "momo", "Peekaboo! The monkey! Ooh ooh ah ah!")
    hide()
    T("jungle",
      ("tuck", "Hello? Hello? I'm talking on my banana phone.", "1f34c", "laugh"),
      ("pip", "Tuck! A banana isn't a phone! It's a snack!", None, "boing"))
    G("jungle", "momo", "Which one is a phone?", ["1f4de", "1f34c", "1f95e"], 0, "bubbs", "This one! The phone! Ring ring!")
    G("jungle", "bubbs", "How many monkeys?", ["t:5", "t:2", "t:8"], 0, "tuck", "Five monkeys. Bouncy ones.", ("1f412", 5))
    SONG("Five Little Monkeys", "jungle", 124, MONKEYS, MONKEYS_CH, [monkeys(5, "Five"), monkeys(4, "Four"), monkeys(3, "Three")],
         lead_col="#f08c00", groove=True)

    # ================================================================ 8. aquarium: octopus behind the coral
    hide("1f419", "1fab8")
    T("aquarium",
      ("bubbs", "Under the sea! Who's behind the coral?", "1fab8", "ask"),
      ("momo", "It has lots and lots of wiggly arms!"))
    G("aquarium", "pip", "Who is hiding behind the coral?", ["1f419", "1f988", "1f420"], 0, "bubbs", "Peekaboo! The octopus! Wiggle wiggle!")
    G("aquarium", "momo", "How many arms does an octopus have?", ["t:8", "t:2", "t:4"], 0, "pip", "Eight arms! Eight! Eight wiggly arms!", ("1f419", 1))
    hide("1f42c", "1fab8")
    T("aquarium", ("tuck", "Eee eee! Someone is splashing behind the coral.", "1fab8", "ask"))
    G("aquarium", "tuck", "Who says eee eee?", ["1f42c", "1f419", "1f980"], 0, "momo", "Peekaboo! The dolphin! Eee eee!")
    hide()
    SONG("The Fish in the Sea", "aquarium", 124, WHEELS, WHEELS_CH,
         [sea("pip", "fish", ("swish", "swish", "swish"), "1f41f"), sea("bubbs", "whales", ("splash", "splash", "splash"), "1f433")],
         lead_col="#1c7ed6", groove=True)

    # ================================================================ 9. ice: penguin behind the ice
    hide("1f427", "1f9ca")
    T("ice",
      ("pip", "Brrr! It's cold! Somebody is behind the ice!", "1f9ca", "ask"),
      ("tuck", "Waddle waddle. I hear waddling."))
    G("ice", "bubbs", "Who is hiding behind the ice?", ["1f427", "1f43b", "1f43c"], 0, "pip", "Peekaboo! The penguin! Waddle waddle!")
    hide()
    G("ice", "pip", "How many penguins?", ["t:6", "t:3", "t:9"], 0, "momo", "Six penguins! Six! Waddle waddle!", ("1f427", 6))
    SONG("Ten Little Penguins", "ice", 120, TEN, TEN_CH, [tenverse("momo", "pen-guins", "slide", "1f427"), tenverse("all", "pen-guins", "dance", "1f427")],
         tr=5, lead_col="#1c7ed6", groove=True)

    # ================================================================ big peekaboo quiz
    T("rainbow", ("bubbs", "Peekaboo quiz! Who did we find?", "1f648", "pop"))
    G("rainbow", "bubbs", "Who was behind the haystack?", ["1f437", "1f427", "1f419"], 0, "momo", "The piglet! Oink oink! The piglet!")
    G("rainbow", "momo", "Who was behind the sandcastle?", ["1f980", "1f412", "1f438"], 0, "pip", "The crab! Snap snap! The crab!")
    G("rainbow", "pip", "Who was behind the palm tree?", ["1f412", "1f981", "1f427"], 0, "tuck", "The monkey. Ooh ooh. The monkey.")
    G("rainbow", "tuck", "Who was behind the ice?", ["1f427", "1f437", "1f994"], 0, "bubbs", "The penguin! Waddle waddle! The penguin!")
    SONG("Where's the Baby?", "rainbow", 104, FRERE, FRERE_CH, [peek("bubbs", "cub", "1f981"), peek("all", "pup", "1f436")], tr=5, lead_col="#7048e8")

    # ================================================================ 10. Momo hides (too well, asks for help)
    T("meadow", ("momo", "My turn to hide! Close your eyes and count!", "1f648", "jump"))
    T("meadow", ("pip", "One, two, three, four, five, six, seven, eight, nine, ten! Ready or not!", None, "jump"))
    G("meadow", "pip", "What number did Pip count to?", ["t:10", "t:3", "t:5"], 0, "bubbs", "Ten! Pip counted to ten! Ten!")
    hide("momo", "1f333")
    T("meadow",
      ("bubbs", "Where's Momo? Can you see her? Shh!", None, "ask"),
      ("momo", "Hee hee. I see pink ears. Oh no, they're mine!", None, "laugh"))
    G("meadow", "tuck", "Where is Momo hiding?", ["1f333", "1f4e6", "1faa8"], 0, "pip", "Behind the tree! Her ears are sticking out!")
    T("meadow",
      ("momo", "Hmm. They're taking a long time. I feel a little lonely.", "1f622"),
      ("momo", "It's okay to ask for help. Friends! I'm over here!", None, "boing"))
    found("meadow", "pip", "Momo", "1f333")
    T("meadow",
      ("bubbs", "We missed you, Momo! Group hug!", "1f917", "jump"),
      ("momo", "Asking for help made me feel better!", "1f60a"))
    SONG("Where Is Momo?", "meadow", 104, FRERE, FRERE_CH, [where("momo", "Mo-mo"), where("tuck", "Tuck now")], tr=5, lead_col="#f03e8c")

    # ================================================================ 11. Tuck hides (in his shell)
    T("picnic", ("tuck", "My turn. I'm the best hider. Watch.", "1f422"))
    hide("tuck", "1f9fa")
    T("picnic",
      ("pip", "Where's Tuck? He was right here!", None, "ask"),
      ("tuck", "I'm in the picnic basket. With the sandwiches.", None, "laugh"))
    G("picnic", "momo", "Where is Tuck hiding?", ["1f9fa", "1f333", "1f6aa"], 0, "bubbs", "In the picnic basket! Peekaboo, Tuck!")
    found("picnic", "momo", "Tuck", "1f9fa")
    T("picnic",
      ("tuck", "How did you find me?", None, "ask"),
      ("pip", "You were eating! Crunch crunch! We heard you!", None, "laugh"),
      ("tuck", "Worth it.", "1f36a", "laugh"))
    G("picnic", "pip", "How many sandwiches did Tuck eat?", ["t:3", "t:1", "t:7"], 0, "tuck", "Three. Three sandwiches. Oops.", ("1f96a", 3))
    SONG("Ten Little Cookies", "picnic", 120, TEN, TEN_CH, [tenverse("tuck", "cook-ies", "crunch", "1f36a"), tenverse("all", "cook-ies", "gone", "1f36a")],
         tr=5, lead_col="#8d5524", groove=True)

    # ================================================================ 12. Pip hides (giggles, brave in the dark)
    T("playroom", ("pip", "My turn! My turn! I'll be super quiet!", None, "jump"))
    hide("pip", "1f6cf")
    T("playroom",
      ("momo", "Where's Pip? Shh. Listen.", None, "ask"),
      ("pip", "Hee hee hee! Oops! Shh!", None, "laugh"),
      ("pip", "It's dark under the bed. I feel a bit scared.", "1f622"))
    G("playroom", "bubbs", "Where is Pip hiding?", ["1f6cf", "1f4e6", "1f6cb"], 0, "tuck", "Under the bed. I heard giggles.")
    T("playroom",
      ("bubbs", "Pip, we're here! You're brave, and we're right next to you.", "1f526"),
      ("pip", "I'm brave! Here I come!", None, "jump"))
    found("playroom", "momo", "Pip", "1f6cf")
    T("playroom", ("pip", "Being brave is easier with friends!", "1f91d", "jump"))
    SONG("Where Is Pip?", "playroom", 104, FRERE, FRERE_CH, [where("pip", "Pip now"), where("bubbs", "Bubbs now")], tr=5, lead_col="#f59f00")

    # ================================================================ 13. under, behind, inside
    T("playroom",
      ("bubbs", "Hiding words! Under. Behind. Inside!", "1f4e6"),
      ("momo", "The teddy is UNDER the bed!", "1f9f8"),
      ("pip", "The ball is INSIDE the box!", "1f3c0"),
      ("tuck", "And the cookie is inside my tummy.", "1f36a", "laugh"))
    G("playroom", "momo", "Where is the teddy?", ["t:Under", "t:Inside", "t:On top"], 0, "pip", "Under! The teddy is under the bed! Under!")
    G("playroom", "pip", "Where is the ball?", ["t:Inside", "t:Under", "t:Behind"], 0, "bubbs", "Inside! The ball is inside the box! Inside!")
    G("playroom", "bubbs", "Where is Tuck's cookie?", ["t:Tummy", "t:Box", "t:Bed"], 0, "tuck", "In my tummy. Yum. Tummy.")
    SONG("Peekaboo, Up and Down", "playroom", 112, LONDON, LONDON_CH,
         [actverse("bubbs", "Hide be-hind your", "hands like this", "clap"), actverse("pip", "Peek-a-boo now", "here I am", "jump"),
          actverse("all", "Up and down and", "round we go", "wiggle")],
         tr=3, lead_col="#f03e8c", groove=True)

    # ================================================================ 14. animal sound peekaboo
    T("farm", ("momo", "Close your eyes! Who makes this sound?", "1f442", "ask"))
    G("farm", "momo", "Baa baa! Who says baa?", ["1f411", "1f437", "1f414"], 0, "pip", "Peekaboo! The sheep! Baa baa!")
    G("farm", "pip", "Neigh! Who says neigh?", ["1f434", "1f42e", "1f986"], 0, "bubbs", "Peekaboo! The horse! Neigh!")
    G("farm", "bubbs", "Cluck cluck! Who says cluck?", ["1f414", "1f411", "1f437"], 0, "tuck", "Peekaboo. The hen. Cluck cluck.")
    G("farm", "tuck", "Woof woof! Who says woof?", ["1f436", "1f431", "1f42e"], 0, "momo", "Peekaboo! The puppy! Woof woof!")
    SONG("The Wheels on the Bus", "road", 126, WHEELS, WHEELS_CH,
         [busverse("bubbs", "wheels", "go", ("round", "and", "round")), busverse("pip", "horn", "goes", ("beep", "beep", "beep")),
          busverse("all", "friends", "go", ("peek", "a", "boo"))],
         lead_col="#f08c00", groove=True)

    # ================================================================ 15. garden bugs
    hide("1f41b", "1fab4")
    T("meadow",
      ("tuck", "Tiny friends hide in the garden. Shh.", "1fab4", "ask"))
    G("meadow", "pip", "Who is hiding behind the plant?", ["1f41b", "1f41d", "1f98b"], 0, "momo", "Peekaboo! The caterpillar! Wiggle wiggle!")
    hide("1f41e", "1fab4")
    T("meadow", ("momo", "Red with black spots! Who's that?", "1fab4", "ask"))
    G("meadow", "momo", "Who is red with black spots?", ["1f41e", "1f41b", "1f40c"], 0, "bubbs", "Peekaboo! The ladybug! Hello!")
    hide()
    G("meadow", "bubbs", "How many butterflies?", ["t:4", "t:8", "t:2"], 0, "pip", "Four butterflies! Four! Flutter flutter!", ("1f98b", 4))
    SONG("Row Row to the Garden", "meadow", 112, ROW, ROW_CH,
         [row("pip", "through the flowers", "if you see a red spot-ty lit-tle lad-y-bug", "don't for-get to wave", "1f41e"),
          row("all", "through the flowers", "if you see a big buzz-y yel-low hon-ey bee", "don't for-get to buzz", "1f41d")],
         lead_col="#2f9e44", groove=True)

    # ================================================================ 16. balloons
    T("rainbow", ("pip", "Balloons! Peekaboo balloons!", "1f388", "pop"))
    SONG("The Balloon Song", "rainbow", 104, MARY, MARY_CH,
         [balverse("bubbs", "Pip", "has got", "red", "#ff4d4d"), balverse("pip", "Mo-mo", "has", "blue", "#4dabf7"),
          balverse("momo", "Tuck", "has got", "green", "#51cf66")],
         tr=4, lead_col="#ae3ec9")
    G("rainbow", "bubbs", "Which balloon is blue?", ["b:#4dabf7", "b:#ff4d4d", "b:#51cf66"], 0, "momo", "This one! Blue! Blue balloon!")
    G("rainbow", "momo", "How many balloons?", ["t:5", "t:9", "t:3"], 0, "tuck", "Five balloons. Don't let go.", ("1f388", 5))

    # ================================================================ 17. reptile house: snake & turtle
    hide("1f40d", "1faa8")
    T("reptile",
      ("bubbs", "The reptile house! Hiss hiss! Behind the rock!", "1faa8", "ask"),
      ("tuck", "Reptiles. My cousins. Hello, cousins."))
    G("reptile", "pip", "Who says hiss?", ["1f40d", "1f422", "1f986"], 0, "momo", "Peekaboo! The snake! Hiss hiss!")
    hide("1f422", "1faa8")
    T("reptile", ("pip", "Somebody slow is peeking out! With a shell!", "1faa8", "ask"))
    G("reptile", "momo", "Who has a shell?", ["1f422", "1f40d", "1f98e"], 0, "tuck", "A turtle. Like me. Handsome.")
    hide()
    SONG("The Silly Train", "road", 126, WHEELS, WHEELS_CH,
         [train("pip", "snake", "goes", "hiss", "1f40d"), train("momo", "frog", "goes", "hop", "1f438"), train("all", "duck", "goes", "quack", "1f986")],
         lead_col="#f08c00", groove=True)

    # ================================================================ 18. If you're happy
    T("meadow", ("momo", "If you found a friend, clap your hands!", None, "jump"))
    SONG("If You're Happy and You Know It", "meadow", 126, HAPPY, HAPPY_CH,
         [happy("pip", "clap your hands", "clap", "clap", "1f44f"), happy("momo", "stomp your feet", "stomp", "jump", "1f9b6")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ 19. aviary: parrot behind the leaves
    hide("1f99c", "1f334")
    T("aviary",
      ("pip", "Birds! Tweet tweet! Who's behind the tree?", "1f334", "ask"),
      ("momo", "Red, green and blue feathers!"))
    G("aviary", "bubbs", "Who is the colourful bird?", ["1f99c", "1f989", "1f427"], 0, "pip", "Peekaboo! The parrot! Hello! Hello!")
    hide()
    T("aviary",
      ("tuck", "The parrot copies me. Hello.", "1f99c", "laugh"),
      ("pip", "Hello! Hello! Silly parrot!", None, "boing"))
    G("aviary", "momo", "How many birds?", ["t:7", "t:4", "t:2"], 0, "bubbs", "Seven birds! Seven! Tweet tweet!", ("1f426", 7))

    # ================================================================ 20. outback
    hide("1f998", "1faa8")
    T("outback",
      ("bubbs", "The outback! Boing boing! Behind the rock!", "1faa8", "ask"))
    G("outback", "momo", "Who goes boing boing?", ["1f998", "1f437", "1f40c"], 0, "tuck", "Peekaboo. The kangaroo. Boing.")
    hide()
    T("outback",
      ("pip", "The baby kangaroo hides in mum's pouch!", "1f998", "jump"),
      ("momo", "Peekaboo, little joey!"))
    G("outback", "pip", "Where does the baby kangaroo hide?", ["t:Pouch", "t:Tree", "t:Box"], 0, "bubbs", "In the pouch! Peekaboo, joey! Pouch!")
    SONG("Bubbs and Friends Went to the Zoo", "outback", 118, OLDMAC, OLDMAC_CH,
         [zoo("bubbs", "roo", "boing", "1f998"), zoo("all", "bird", "tweet", "1f426")], lead_col="#e8590c", groove=True)

    # ================================================================ 21. peekaboo with your hands at home
    T("meadow",
      ("bubbs", "Now play peekaboo with us! Cover your eyes!", "1f648", "ask"),
      ("momo", "Ready? Peek... a... BOO!", None, "pop"),
      ("pip", "Again! Cover your eyes! Peek... a... BOO!", None, "pop"),
      ("tuck", "One more. Slowly. Peeeek... a... boo.", None, "laugh"))
    SONG("Peekaboo, Up and Down", "meadow", 116, LONDON, LONDON_CH,
         [actverse("pip", "Peek-a-boo now", "here I am", "jump"), actverse("all", "Hide be-hind your", "hands like this", "clap")],
         tr=3, lead_col="#f03e8c", groove=True)

    # ================================================================ 23. the toy box
    hide("1f9f8", "1f4e6")
    T("playroom",
      ("momo", "The toys are playing hide and seek too! Who's in the toy box?", "1f4e6", "ask"),
      ("tuck", "Something soft and cuddly."))
    G("playroom", "pip", "Who is hiding in the toy box?", ["1f9f8", "1f3c0", "1f682"], 0, "momo", "Peekaboo! The teddy bear! Cuddle!")
    hide("1f3c0", "1f6cb")
    T("playroom", ("pip", "Something round is behind the couch! Bounce bounce!", "1f6cb", "ask"))
    G("playroom", "momo", "What is behind the couch?", ["1f3c0", "1f9f8", "1f9e9"], 0, "bubbs", "Peekaboo! The ball! Bounce bounce!")
    hide()
    T("playroom",
      ("tuck", "I'm wearing a pancake as a hat.", "1f95e", "laugh"),
      ("momo", "Tuck! Pancakes are for eating, not wearing!", None, "boing"),
      ("tuck", "Then I'll eat my hat. Yum.", None, "laugh"))
    G("playroom", "bubbs", "How many teddies?", ["t:6", "t:2", "t:9"], 0, "pip", "Six teddies! Six! Cuddle cuddle!", ("1f9f8", 6))
    SONG("Ten Little Teddies", "playroom", 120, TEN, TEN_CH, [tenverse("momo", "ted-dies", "hug", "1f9f8"), tenverse("all", "ted-dies", "hide", "1f9f8")],
         tr=5, lead_col="#8d5524", groove=True)

    # ================================================================ 24. picnic food peekaboo
    hide("1f34e", "1f9fa")
    T("picnic",
      ("bubbs", "Snack time! But the food is hiding! What's in the basket?", "1f9fa", "ask"))
    G("picnic", "momo", "What is in the basket?", ["1f34e", "1f34c", "1f347"], 0, "pip", "Peekaboo! A red apple! Crunch!")
    hide("1f34c", "1f9fa")
    T("picnic", ("pip", "Something yellow and long is peeking out!", "1f9fa", "ask"))
    G("picnic", "pip", "What is yellow and long?", ["1f34c", "1f34e", "1f966"], 0, "tuck", "A banana. Not a phone. A banana.")
    hide()
    G("picnic", "tuck", "How many strawberries?", ["t:8", "t:3", "t:5"], 0, "bubbs", "Eight strawberries! Eight! Yum!", ("1f353", 8))
    SONG("Rainbow Fruit Salad", "picnic", 116, MARY, MARY_CH,
         [dict(feat="1f353", lines=[("bubbs", "Red straw-ber-ries in the bowl"), ("all", "in the bowl"), ("all", "in the bowl"),
                                    ("bubbs", "red straw-ber-ries in the bowl it's"), ("all", "a rain-bow fruit treat")]),
          dict(feat="1f34c", lines=[("pip", "Sweet ba-na-nas in the bowl"), ("all", "in the bowl"), ("all", "in the bowl"),
                                    ("pip", "sweet ba-na-nas in the bowl it's"), ("all", "a rain-bow fruit treat")])],
         tr=4, lead_col="#e8590c")

    # ================================================================ 25. weather peekaboo
    hide("2600", "2601")
    T("pond",
      ("momo", "Where did the sun go? It's hiding behind a cloud!", "2601", "ask"),
      ("pip", "Peekaboo, sun! Come out!"))
    G("pond", "tuck", "Who is hiding behind the cloud?", ["2600", "1f319", "2b50"], 0, "momo", "Peekaboo! The sun! Hello, sunshine!")
    hide()
    T("pond",
      ("bubbs", "Rain and sun together make a rainbow!", "1f308"),
      ("tuck", "The rainbow was hiding in the rain. Sneaky."))
    G("pond", "bubbs", "What comes after rain and sun?", ["1f308", "1f319", "1f36a"], 0, "pip", "A rainbow! Peekaboo, rainbow!")
    SONG("Rain on the Pond", "pond", 104, MARY, MARY_CH,
         [dict(feat="1f327", lines=[("momo", "Rain is fall-ing on the pond"), ("all", "on the pond"), ("all", "on the pond"),
                                    ("momo", "rain is fall-ing on the pond and"), ("all", "splash-ing all a-round")]),
          dict(feat="1f308", lines=[("bubbs", "Now the sun is shin-ing bright"), ("all", "shin-ing bright"), ("all", "shin-ing bright"),
                                    ("bubbs", "now the sun is shin-ing bright and"), ("all", "here's a rain-bow too")])],
         tr=4, lead_col="#1c7ed6")

    # ================================================================ 26. colour peekaboo
    T("rainbow", ("pip", "Colour peekaboo! Which colour is hiding?", "1f308", "ask"))
    G("rainbow", "pip", "Which one is red?", ["1f34e", "1f34c", "1f966"], 0, "momo", "The apple! Red! Peekaboo, red!")
    G("rainbow", "momo", "Which one is yellow?", ["1f424", "1f438", "1f433"], 0, "bubbs", "The chick! Yellow! Peekaboo, yellow!")
    G("rainbow", "bubbs", "Which one is green?", ["1f438", "1f34e", "1f424"], 0, "tuck", "The frog. Green. Like me.")
    SONG("Can You See Something Red?", "rainbow", 108, MARY, MARY_CH,
         [colour("pip", "red", "a big red ap-ple", "1f34e"), colour("all", "green", "a tur-tle like me", "1f422")],
         tr=4, lead_col="#e03131")

    # ================================================================ 27. bath time: rubber duck under the bubbles
    hide("1f986", "1fae7")
    T("playroom",
      ("momo", "Bath time! Splash! Who is hiding in the bubbles?", "1fae7", "ask"),
      ("bubbs", "I love bubbles! I AM a bubble!", None, "laugh"))
    G("playroom", "pip", "Who is hiding in the bubbles?", ["1f986", "1f433", "1f41f"], 0, "bubbs", "Peekaboo! The rubber duck! Squeak squeak!")
    hide()
    G("playroom", "momo", "How many bubbles?", ["t:10", "t:4", "t:7"], 0, "pip", "Ten bubbles! Ten! Pop pop pop!", ("1fae7", 10))
    SONG("Ten Little Bubbles", "playroom", 120, TEN, TEN_CH, [tenverse("bubbs", "bub-bles", "pop", "1fae7"), tenverse("all", "bub-bles", "float", "1fae7")],
         tr=5, lead_col="#1c7ed6", groove=True)

    # ================================================================ 28. the mouse in the clock
    hide("1f42d", "1f570")
    T("playroom",
      ("tuck", "Tick tock. Somebody tiny is in the clock.", "1f570", "ask"),
      ("pip", "Squeak squeak!"))
    G("playroom", "bubbs", "Who is hiding in the clock?", ["1f42d", "1f418", "1f992"], 0, "momo", "Peekaboo! The mouse! Squeak squeak!")
    hide()
    T("playroom", ("tuck", "An elephant can't hide in a clock. Too big.", "1f418", "laugh"))
    SONG("Hickory Dickory Dock", "playroom", 112, HICKORY, HICKORY_CH,
         [hickory("momo", "one", "ran down", "slide"), hickory("tuck", "two", "said boo", "boing"), hickory("all", "three", "said whee", "slide")],
         lead_col="#ae3ec9", groove=True)

    # ================================================================ 29. zoo babies
    hide("1f43c", "1f38d")
    T("zoo",
      ("bubbs", "The zoo! Somebody black and white is behind the bamboo!", "1f38d", "ask"))
    G("zoo", "momo", "Who is behind the bamboo?", ["1f43c", "1f993", "1f427"], 0, "pip", "Peekaboo! The panda! Munch munch!")
    hide("1f993", "1f333")
    T("zoo", ("pip", "Stripes! Stripes behind the tree!", "1f333", "ask"))
    G("zoo", "pip", "Who has black and white stripes?", ["1f993", "1f43c", "1f418"], 0, "tuck", "Peekaboo. The zebra. Stripy.")
    hide()
    G("zoo", "bubbs", "How many pandas?", ["t:3", "t:6", "t:9"], 0, "momo", "Three pandas! Three! Munch munch!", ("1f43c", 3))
    SONG("Where's the Baby?", "zoo", 104, FRERE, FRERE_CH, [peek("momo", "calf", "1f418"), peek("tuck", "cub", "1f43c"), peek("all", "foal", "1f993")],
         tr=5, lead_col="#e8590c")

    # ================================================================ 30. Bubbs hides one more time
    T("meadow", ("bubbs", "One more time! I'll hide! Count to five!", None, "jump"))
    T("meadow", ("pip", "One, two, three, four, five! Ready or not!", None, "jump"))
    hide("bubbs", "1fae7")
    T("meadow",
      ("pip", "Where's Bubbs? There are bubbles everywhere!", None, "ask"),
      ("bubbs", "Hee hee! I'm hiding with the bubbles! Shh!", None, "laugh"))
    G("meadow", "momo", "Which one is Bubbs?", ["t:Blue", "t:Pink", "t:Green"], 0, "tuck", "The blue one with the hat. That's Bubbs.")
    found("meadow", "pip", "Bubbs", "1fae7")
    SONG("Where Is Bubbs?", "meadow", 108, FRERE, FRERE_CH, [where("bubbs", "Bubbs now"), where("momo", "Mo-mo"), where("tuck", "Tuck now")],
         tr=5, lead_col="#1c7ed6")
    T("meadow", ("momo", "Super fast one!", None, "jump"))
    SONG("Head, Shoulders... SUPER Fast!", "meadow", 156, HEAD, HEAD_CH, [head("momo")], lead_col="#f03e8c", groove=True)

    # ================================================================ 31. shape peekaboo
    hide("1f534", "1f4e6")
    T("playroom", ("bubbs", "Shapes are hiding! Something round is peeking out!", "1f4e6", "ask"))
    G("playroom", "bubbs", "Which shape is peeking out?", ["1f534", "1f7e6", "1f53a"], 0, "pip", "Peekaboo! A circle! Round and round!")
    hide("2b50", "1f4e6")
    T("playroom", ("momo", "Something pointy and twinkly!", "1f4e6", "ask"))
    G("playroom", "momo", "Which shape is twinkly?", ["2b50", "1f534", "1f7e6"], 0, "tuck", "Peekaboo. A star. Twinkle.")
    hide()
    G("playroom", "pip", "Which shape has four sides?", ["1f7e6", "1f53a", "1f534"], 0, "momo", "The square! Four sides! Square!")
    G("playroom", "tuck", "Which shape has three sides?", ["1f53a", "1f7e6", "2b50"], 0, "bubbs", "The triangle! Three sides! Triangle!")
    SONG("The Shape Song", "playroom", 112, LONDON, LONDON_CH,
         [actverse("pip", "Draw a cir-cle", "round and round", "wiggle"), actverse("momo", "Draw a square with", "four straight sides", "clap"),
          actverse("all", "Draw a twink-ly", "star up high", "reach")],
         tr=3, lead_col="#7048e8", groove=True)

    # ================================================================ 32. clothes hide and seek
    hide("1f45f", "1f6cf")
    T("playroom",
      ("pip", "I can't find my shoes! Are they hiding?", "1f6cf", "ask"))
    G("playroom", "momo", "Where are Pip's shoes?", ["t:Under the bed", "t:In the bath", "t:On the moon"], 0, "pip", "Under the bed! Peekaboo, shoes!")
    hide("1f452", "1f6aa")
    T("playroom", ("momo", "And my hat is behind the door!", "1f6aa", "ask"))
    G("playroom", "tuck", "What is behind the door?", ["1f452", "1f45f", "1f9e6"], 0, "bubbs", "The hat! Peekaboo, hat!")
    hide()
    T("playroom",
      ("tuck", "I'm wearing my shoes on my hands.", "1f45f", "laugh"),
      ("pip", "Tuck! Shoes go on feet! Feet!", None, "boing"))
    SONG("Get Dressed with Bubbs", "playroom", 112, LONDON, LONDON_CH,
         [actverse("momo", "Put your red hat", "on your head", "reach"), actverse("pip", "Put your blue shoes", "on your feet", "jump"),
          actverse("all", "Now we're read-y", "let's go play", "clap")],
         tr=3, lead_col="#ae3ec9", groove=True)

    # ================================================================ 33. vehicles in the tunnel
    hide("1f682", "1f6aa")
    T("road",
      ("bubbs", "Choo choo! Something is coming out of the tunnel!", "1f6aa", "ask"))
    G("road", "momo", "What says choo choo?", ["1f682", "1f697", "1f68c"], 0, "pip", "Peekaboo! The train! Choo choo!")
    hide("1f68c", "1f333")
    T("road", ("pip", "Beep beep! Something big and yellow behind the tree!", "1f333", "ask"))
    G("road", "pip", "What is big and yellow?", ["1f68c", "1f682", "1f6b2"], 0, "tuck", "Peekaboo. The bus. Beep beep.")
    hide()
    G("road", "bubbs", "How many cars?", ["t:5", "t:2", "t:8"], 0, "momo", "Five cars! Five! Vroom vroom!", ("1f697", 5))
    SONG("The Silly Train", "road", 126, WHEELS, WHEELS_CH,
         [train("tuck", "cow", "goes", "moo", "1f42e"), train("pip", "pig", "goes", "oink", "1f437"), train("all", "train", "goes", "choo", "1f682")],
         lead_col="#f08c00", groove=True)

    # ================================================================ 34. feelings peekaboo
    T("meadow",
      ("momo", "Faces are hiding behind hands! Peekaboo faces!", "1f648", "ask"))
    G("meadow", "momo", "Which face is happy?", ["1f600", "1f622", "1f62e"], 0, "pip", "Peekaboo! A happy face! Big smile!")
    G("meadow", "pip", "Which face is sad?", ["1f622", "1f600", "1f62e"], 0, "bubbs", "Peekaboo! A sad face. Let's give a hug.")
    G("meadow", "bubbs", "Which face is surprised?", ["1f62e", "1f622", "1f600"], 0, "tuck", "Peekaboo. Surprised. Oh!")
    T("meadow", ("bubbs", "Show me your happy face! Now your surprised face! Oh!", "1f600", "ask"))
    SONG("If You're Happy and You Know It", "meadow", 126, HAPPY, HAPPY_CH,
         [happy("bubbs", "shout hoo-ray", "clap", "jump", "1f389")], lead_col="#f03e8c", groove=True)

    # ================================================================ 35. seals
    hide("1f9ad", "1f9ca")
    T("seals",
      ("pip", "Arf arf! Somebody is behind the ice block!", "1f9ca", "ask"))
    G("seals", "momo", "Who says arf arf?", ["1f9ad", "1f427", "1f433"], 0, "bubbs", "Peekaboo! The seal! Arf arf! Clap clap!")
    hide()
    G("seals", "bubbs", "How many fish for the seal?", ["t:9", "t:4", "t:6"], 0, "pip", "Nine fish! Nine! Yum yum!", ("1f41f", 9))

    # ================================================================ 36. night animals
    hide("1f987", "1f333")
    T("night",
      ("tuck", "At night, some animals wake up. Who's that?", "1f333", "ask"))
    G("night", "pip", "Who is awake at night?", ["1f987", "1f414", "1f437"], 0, "momo", "Peekaboo! The bat! Flap flap!")
    hide("1f989", "1f333")
    T("night", ("momo", "Whoo whoo! Big eyes in the tree!", "1f333", "ask"))
    G("night", "momo", "Who has big eyes at night?", ["1f989", "1f42e", "1f425"], 0, "tuck", "Peekaboo. The owl. Whoo.")
    hide()
    SONG("Five Little Monkeys", "jungle", 120, MONKEYS, MONKEYS_CH, [monkeys(2, "Two"), monkeys(1, "One")], lead_col="#f08c00", groove=True)

    # ================================================================ 37. bunny family in the forest
    hide("1f407", "1f333")
    T("forest",
      ("momo", "My bunny cousins are hiding! Hop hop! Behind the tree!", "1f333", "ask"),
      ("pip", "Long ears! I see long ears!"))
    G("forest", "pip", "Who is hiding behind the tree?", ["1f407", "1f994", "1f98a"], 0, "momo", "Peekaboo! The bunnies! Hop hop!")
    hide()
    T("forest",
      ("tuck", "Does a bunny say... ROAR?", "1f981", "laugh"),
      ("momo", "No! Bunnies are quiet! Twitch twitch!", None, "boing"))
    G("forest", "bubbs", "How many bunnies?", ["t:7", "t:3", "t:5"], 0, "momo", "Seven bunnies! Seven! Hop hop!", ("1f407", 7))
    SONG("Ten Little Bunnies", "forest", 120, TEN, TEN_CH, [tenverse("momo", "bun-nies", "hop", "1f407"), tenverse("all", "bun-nies", "hide", "1f407")],
         tr=5, lead_col="#f03e8c", groove=True)
    SONG("Where's the Baby?", "forest", 104, FRERE, FRERE_CH, [peek("pip", "duck", "1f986"), peek("momo", "pig", "1f437")], tr=5, lead_col="#f59f00")

    # ================================================================ 38. freeze dance
    T("seals",
      ("pip", "Peekaboo freeze dance! When the music stops, FREEZE!", "1f389", "jump"),
      ("tuck", "Freezing is my best move."))
    SONG("The Freeze Dance", "seals", 130, NOODLE, NOODLE_CH,
         [noodle("all", "Stomp like a di-no-saur", "stomp-y stomp-y *stomp *stomp", "flap like a lit-tle bird", "flap-py flap-py *tweet", ["1f996", "1f426"], "clap"),
          noodle("all", "Bounce like a pur-ple ball", "boun-cy boun-cy *boing *boing", "squish like a pur-ple grape", "squish-y squish-y *pop", ["1f7e3", "1f347"], "jump")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ 39. puppy and kitten
    hide("1f436", "1f3e0")
    T("farm",
      ("bubbs", "Woof woof! Somebody is peeking out of the doghouse!", "1f3e0", "ask"))
    G("farm", "momo", "Who says woof woof?", ["1f436", "1f431", "1f414"], 0, "pip", "Peekaboo! The puppy! Woof woof!")
    hide("1f431", "1f9fa")
    T("farm", ("pip", "Meow! Somebody fluffy is in the basket!", "1f9fa", "ask"))
    G("farm", "pip", "Who says meow?", ["1f431", "1f436", "1f986"], 0, "tuck", "Peekaboo. The kitten. Meow.")
    hide()
    T("farm",
      ("tuck", "Does a kitten say... OINK?", "1f437", "laugh"),
      ("pip", "No! A kitten says MEOW!", None, "boing"))
    SONG("Old MacDonald Had a Farm", "farm", 120, OLDMAC, OLDMAC_CH,
         [macverse("bubbs", "dog", "woof", "1f436"), macverse("all", "cat", "meow", "1f431")], lead_col="#2f9e44", groove=True)

    # ================================================================ 22. final peekaboo quiz
    T("rainbow", ("bubbs", "Last peekaboo quiz! Ready?", "1f648", "pop"))
    G("rainbow", "bubbs", "Who hid in the picnic basket?", ["1f422", "1f430", "1f425"], 0, "pip", "Tuck! With the sandwiches! Tuck!")
    G("rainbow", "momo", "Who hid under the bed?", ["1f425", "1f422", "1f437"], 0, "tuck", "Pip. The giggly one. Pip.")
    G("rainbow", "pip", "Who says ribbit?", ["1f438", "1f986", "1f40d"], 0, "momo", "The frog! Ribbit ribbit! The frog!")
    G("rainbow", "tuck", "How many arms does an octopus have?", ["t:8", "t:3", "t:10"], 0, "bubbs", "Eight! Eight wiggly arms! Eight!")

    # ================================================================ last dance
    T("seals", ("pip", "One last peekaboo dance! Everybody up!", None, "jump"))
    SONG("The Peekaboo Wiggle, Again!", "seals", 134, NOODLE, NOODLE_CH,
         [NOOD(), noodle("all", "Stomp like a di-no-saur", "stomp-y stomp-y *stomp *stomp", "flap like a lit-tle bird", "flap-py flap-py *tweet", ["1f996", "1f426"], "clap")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ bedtime peekaboo and goodbye
    T("sunset",
      ("momo", "What a fun peekaboo day! We found everyone!", "1f648"),
      ("tuck", "And we waited, we were brave, and we asked for help.", "1f917"),
      ("bubbs", "The sun is hiding now too. Peekaboo, sun!", "2600"))
    hide("1f319", "2601")
    T("night",
      ("pip", "Look! Somebody is peeking from behind the cloud!", "2601", "ask"))
    G("night", "pip", "Who is peeking at night?", ["1f319", "2600", "1f308"], 0, "momo", "The moon! Peekaboo, moon! Goodnight!")
    hide()
    G("night", "bubbs", "How many stars?", ["t:7", "t:4", "t:2"], 0, "momo", "Seven stars! Twinkle twinkle! Seven!", ("2b50", 7))
    SONG("Goodbye, Peekaboo Friends!", "sunset", 100, FRERE, FRERE_CH,
         [dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "peek-a-boo"), ("all", "peek-a-boo"),
                      ("pip+momo", "thank you for the find-ing"), ("bubbs+tuck", "thank you for the sing-ing"), ("all", "bye bye bye"), ("all", "bye bye bye")],
               move="sway", feat=["1f648", "1f44b"])],
         lead_col="#f08c00")
    SONG("Twinkle, Twinkle, Little Star", "night", 88, TWINKLE, TWINKLE_CH,
         [dict(mode="twinkle", lines=[("all", "Twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are"), ("all", "up a-bove the world so high"),
                                       ("all", "like a dia-mond in the sky"), ("all", "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")])],
         lead_col="#7048e8", soft=True)
    S.append(show.Card("night", "See You Next Time!", "More Bubbs & Friends adventures coming soon",
                       ("bubbs", "Bye bye! See you next time on Bubbs and Friends!")))
    return bfx.same_place_cuts(list(S))
