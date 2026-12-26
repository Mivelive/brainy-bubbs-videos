"""Bubbs & Friends, Episode 8: The Silly Day! (1 hour, fast paced, funny).
Everything is mixed up today: shoes on hands, spaghetti for breakfast, a cow that says quack, bubble sneezes,
a snail race, Pip trying to fly, funny faces, silly jokes. Learning: animal sounds, where things go, counting,
opposites, feelings and faces, body parts, colours. Lots of songs, find-it games and move-along breaks."""
import show
from show import Song
import bfx
from bfx import FastTalk, FastGame, QuickTitle
import ep7  # noqa: F401  (adds the zoo, jungle, picnic, aquarium and seal places)
from ep1 import (FRERE, FRERE_CH, THEME, THEME_CH, WHEELS, WHEELS_CH, TEN, TEN_CH, LONDON, LONDON_CH, OLDMAC, OLDMAC_CH,
                 MARY, MARY_CH, TWINKLE, TWINKLE_CH, busverse, tenverse, actverse)
from ep7 import zoo as zoov, train
from ep3 import (HAPPY, HAPPY_CH, MONKEYS, MONKEYS_CH, HEAD, HEAD_CH, BINGO, BINGO_CH, ROW, ROW_CH, WEASEL, WEASEL_CH,
                 NOODLE, NOODLE_CH, HICKORY, HICKORY_CH, SOUNDS, SOUNDS_CH, monkeys, head, row, weasel, noodle, hickory, sound, bingo)

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep8-the-silly-day"
EMOJI = sorted(set(ep7.EMOJI + [
    "1f45f", "1f9e4", "1f3a9", "1f35d", "1f963", "1f95e", "1f373", "1f95b", "1f9c7", "1f32d", "1f355", "1f36d",
    "1f927", "1fae7", "1f40c", "1f3c1", "1f3c6", "1f426", "1fab6", "1f600", "1f622", "1f62e", "1f61c", "1f620",
    "1f634", "1f602", "1f921", "1f6c1", "1f9fd", "1f986", "1f437", "1f42e", "1f414", "1f411", "1f434", "1f6aa",
    "1f9e6", "1f6cf", "1f9f8", "1f4a7", "2602", "1f343", "1f34c", "1f346", "1f952", "1f3a8", "1f58d", "2b06",
    "2b07", "1f4a8", "1f525", "1f9ca", "1f50a", "1f507", "1f570", "1f42d", "1f388", "1f973", "1f383", "1f9e2", "1f9fb", "1f455", "2753", "1f41a", "1f985", "1f989", "1f43b", "1f412", "1f431", "1f981", "1f40d", "1f430", "1f955", "1f7e6", "1f534", "1f53a", "1f327", "1f308", "1f682", "1f436", "1f438", "1f39f", "2b50"]))

S = []


def T(bg, *ls):
    S.append(FastTalk(bg, list(ls)))


def G(bg, asker, q, opts, ans, who, a, show_=None):
    S.append(FastGame(bg, (asker, q), opts, ans, (who, a), show_))


def SONG(*a, **k):
    k.setdefault("gap", 4)
    S.append(Song(*a, **k))


def silly(lead, act, h, move=None, feat=None):
    line = f"If you're sil-ly and you know it {act}"
    return dict(move=move, feat=feat, lines=[(lead, f"{line} *{h} *{h}"), ("all", f"{line} *{h} *{h}"),
                                             (lead, "If you're sil-ly and you know it then your face will sure-ly show it"), ("all", f"{line} *{h} *{h}")])


def farm(lead, animal, snd, code):
    return dict(feat=code, lines=[(lead, "Old Mac-Don-ald had a farm"), ("all", "E I E I O"), (lead, f"and on that farm he had a {animal}"),
                                  ("all", "E I E I O"), ("all", f"with a {snd} {snd} here and a {snd} {snd} there"),
                                  ("all", f"here a {snd} there a {snd} every=eve-ry-where a {snd} {snd}"),
                                  (lead, "Old Mac-Don-ald had a farm"), ("all", "E I E I O")])


def episode():
    S.clear()
    S.append(QuickTitle(SHOW, 8, "The Silly Day!"))
    SONG("Bubbs and Friends!", "meadow", 124, THEME + " " + THEME, THEME_CH * 2,
         [dict(lines=[("all", "Bubbs and friends hoo-ray"), ("all", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="clap"),
          dict(lines=[("pip+momo", "Sil-ly sil-ly day"), ("bubbs+tuck", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="jump")],
         lead_col="#35b8f0", groove=True)

    # ================================================================ waking up silly
    T("playroom",
      ("pip", "Good morning everybody! Wait... something is very silly today!", "2600", "jump"),
      ("momo", "Tuck! Why are your shoes on your hands?", "1f45f", "laugh"),
      ("tuck", "These are my hand shoes. Very warm.", None, "laugh"),
      ("bubbs", "And my hat is on my feet! Ha ha! It's a silly day!", "1f3a9", "boing"),
      ("pip", "Where do shoes really go? Point to your feet!", None, "ask"))
    G("playroom", "momo", "Where do shoes go?", ["1f9b6", "1f44b", "1f443"], 0, "pip", "On our feet! Not our hands, Tuck!")
    G("playroom", "pip", "Where does a hat go?", ["1f9b6", "1f3a9", "1f45f"], 1, "bubbs", "On our head! Hat on head. Phew!")
    G("playroom", "bubbs", "Where do socks go?", ["1f9e6", "1f443", "1f442"], 0, "tuck", "On my feet. Fine. Hand shoes off.")
    G("playroom", "tuck", "Where do mittens go?", ["1f9e4", "1f9b6", "1f3a9"], 0, "momo", "On our hands! Mittens on hands!")
    T("playroom",
      ("momo", "Today is a silly day. Let's sing the silly song!", "1f3b5", "pop"))
    SONG("If You're Silly and You Know It", "playroom", 126, HAPPY, HAPPY_CH,
         [silly("pip", "honk your nose", "honk", "wiggle", "1f443"), silly("momo", "go boing boing", "boing", "jump", "1f430"),
          silly("tuck", "go pop pop", "pop", "clap", "1fae7"), silly("bubbs", "stomp your feet", "stomp", "jump", "1f9b6"),
          silly("all", "clap your hands", "clap", "clap", "1f44f")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ silly breakfast
    T("picnic",
      ("bubbs", "Breakfast time! What's for breakfast?", "1f963"),
      ("pip", "Spaghetti! On my head! Ha ha!", "1f35d", "laugh"),
      ("momo", "Pip! Spaghetti goes in your tummy, not on your head!"),
      ("tuck", "I'm having ice cream with ketchup. Hmm. Not yummy.", "1f366", "laugh"),
      ("bubbs", "Silly! Let's pick a real breakfast!", None, "pop"))
    G("picnic", "bubbs", "Which one is a breakfast food?", ["1f95e", "1f6bd", "1f45f"], 0, "momo", "Pancakes! Yum yum!")
    G("picnic", "momo", "What do we pour on cereal?", ["1f95b", "1f525", "1f9ca"], 0, "pip", "Milk! Glug glug!")
    G("picnic", "pip", "Which one is a fruit?", ["1f34c", "1f355", "1f36d"], 0, "tuck", "Banana. Not ketchup. Got it.")
    G("picnic", "tuck", "How many pancakes in the stack?", ["t:3", "t:5", "t:7"], 1, "bubbs", "Five pancakes! One, two, three, four, five!", ("1f95e", 5))
    T("picnic",
      ("pip", "Wait for it... wait for it... POP!", None, "pop"))
    SONG("Pop Goes the Spaghetti", "picnic", 120, WEASEL, WEASEL_CH,
         [weasel("pip", "All a-round the kit-chen floor", "the pup chased the spa-ghet-ti", "the pup-py thought 'twas all in fun", "goes spa-ghet-ti", "1f35d"),
          weasel("momo", "All a-round the ta-ble top", "the kit-ty chased a pan-cake", "the kit-ty thought 'twas all in fun", "goes the pan-cake", "1f95e"),
          weasel("tuck", "Up and down the din-ner plate", "the pea rolled a-way from Tuck", "the pea it thought 'twas all in fun", "goes the pea-sy", "1f7e2")],
         lead_col="#e8590c", groove=True)

    # ================================================================ the mixed-up farm
    T("farm",
      ("momo", "Let's visit the farm! Hello cow!", "1f42e"),
      ("bubbs", "The cow says... QUACK!", "1f986", "honk"),
      ("pip", "Quack?! Cows don't say quack! Ha ha ha!", None, "laugh"),
      ("tuck", "And the duck just said moo. Everything is mixed up.", "1f986", "laugh"),
      ("bubbs", "Can you help fix the animal sounds?", None, "ask"))
    G("farm", "bubbs", "What does the cow really say?", ["t:moo", "t:quack", "t:tweet"], 0, "momo", "Moo! Moo moo! That's right!")
    G("farm", "momo", "What does the duck really say?", ["t:oink", "t:quack", "t:moo"], 1, "pip", "Quack quack! Silly duck!")
    G("farm", "pip", "Who says oink oink?", ["1f437", "1f414", "1f42e"], 0, "tuck", "The pig. Oink. I knew that one.")
    G("farm", "tuck", "Who says baa?", ["1f434", "1f411", "1f986"], 1, "bubbs", "The sheep! Baa baa!")
    T("farm",
      ("pip", "Let's sing the farm song the silly way first!", "1f3b5", "jump"),
      ("momo", "Then the right way!"))
    SONG("Old MacDonald, All Mixed Up!", "farm", 118, OLDMAC, OLDMAC_CH,
         [farm("bubbs", "cow", "quack", "1f42e"), farm("pip", "duck", "moo", "1f986"), farm("momo", "pig", "tweet", "1f437"),
          farm("tuck", "sheep", "oink", "1f411"), farm("all", "cow", "moo", "1f42e"), farm("all", "duck", "quack", "1f986"),
          farm("all", "pig", "oink", "1f437")],
         lead_col="#2f9e44", groove=True)
    G("farm", "momo", "Who says neigh?", ["1f434", "1f437", "1f411"], 0, "pip", "The horse! Neigh! Gallop gallop!")
    G("farm", "bubbs", "Who says cluck cluck?", ["1f414", "1f42e", "1f434"], 0, "momo", "The hen! Cluck cluck! Here's an egg!")

    # ================================================================ bubble sneezes
    T("meadow",
      ("bubbs", "Ah... ah... ah... CHOO!", "1f927", "pop"),
      ("pip", "Bubbles! Bubbs sneezed bubbles everywhere!", "1fae7", "jump"),
      ("momo", "Pop them! Pop pop pop!", None, "pop"),
      ("tuck", "One landed on my nose. Pop. Ha.", None, "laugh"),
      ("bubbs", "Excuse me! When we sneeze, we cover our nose!", "1f927"))
    G("meadow", "pip", "How many bubbles?", ["t:4", "t:6", "t:8"], 1, "momo", "Six bubbles! Pop pop pop pop pop pop!", ("1fae7", 6))
    G("meadow", "momo", "What do we use when we sneeze?", ["1f9fb", "1f355", "1f45f"], 0, "bubbs", "A tissue! Ah-choo! Bless you!")
    G("meadow", "bubbs", "How many bubbles now?", ["t:9", "t:3", "t:10"], 2, "pip", "Ten bubbles! That was a big sneeze!", ("1fae7", 10))
    SONG("Ten Little Bubbles", "meadow", 120, TEN, TEN_CH,
         [tenverse("bubbs", "bub-bles", "pop", "1fae7"), tenverse("pip", "bub-bles", "float", "1fae7"), tenverse("all", "bub-bles", "pop", "1fae7")],
         tr=5, lead_col="#1c7ed6", groove=True)

    # ================================================================ the great snail race
    T("road",
      ("tuck", "I challenge the snail to a race!", "1f40c"),
      ("momo", "Tuck versus the snail! Ready... set... GO!", "1f3c1", "jump"),
      ("pip", "Go Tuck go! Go snail go!", None, "jump"),
      ("bubbs", "They're both sooooo slow! Ha ha!", None, "laugh"),
      ("tuck", "This is my fastest. Very... fast...", None, "laugh"),
      ("momo", "Look! The snail went to sleep!", "1f4a4"),
      ("tuck", "Tuck wins! Slow and steady!", "1f3c6", "pop"))
    G("road", "momo", "Who is slower, the snail or the cheetah?", ["1f40c", "1f406"], 0, "pip", "The snail! Slow slow slow!")
    G("road", "pip", "Who won the race?", ["1f422", "1f40c", "1f430"], 0, "momo", "Tuck! Hooray for Tuck!")
    SONG("Fast and Slow", "road", 116, LONDON, LONDON_CH,
         [actverse("pip", "Run real fast like", "chee-tahs do", "jump"), actverse("tuck", "Walk real slow like", "snails can do", "sway"),
          actverse("momo", "Hop real fast like", "bun-nies do", "jump"), actverse("bubbs", "Float real slow like", "bub-bles do", "sway"),
          actverse("all", "Run real fast like", "chee-tahs do", "jump")],
         tr=3, lead_col="#e8590c", groove=True)

    # ================================================================ Pip tries to fly
    T("meadow",
      ("pip", "I'm going to fly like a bird! Flap flap flap!", "1f426", "jump"),
      ("pip", "Whoa! Flop! Ha ha! I'm on the grass!", None, "slide"),
      ("momo", "Are you okay, Pip?", None, "ask"),
      ("pip", "I'm okay! I'm a hopping bird! Boing boing!", None, "boing"),
      ("bubbs", "Little chicks can't fly very high. But they can hop!"),
      ("tuck", "I can't fly either. Shells are heavy.", None, "laugh"))
    G("meadow", "bubbs", "Which one can fly high?", ["1f426", "1f422", "1f40c"], 0, "pip", "The bird! Up, up in the sky!")
    G("meadow", "pip", "Which one hops?", ["1f430", "1f40c", "1f41f"], 0, "momo", "The bunny! Boing boing! Like me!")
    T("meadow",
      ("momo", "Let's sing the silly sound song! Make all the noises!", "1f50a", "pop"))
    SONG("The Silly Sound Song", "rainbow", 126, SOUNDS, SOUNDS_CH,
         [sound("tuck", "Tuck", "honk"), sound("pip", "Pip", "boing"), sound("momo", "Mo-mo", "pop"), sound("bubbs", "Bubbs", "bonk"),
          sound("tuck", "Tuck", "slide"), sound("pip", "Pip", "tweet"), sound("all", "", "honk", "Tuck goes *honk Pip goes *boing")],
         lead_col="#ae3ec9", groove=True)

    # ================================================================ funny faces
    T("playroom",
      ("bubbs", "Can you make a funny face? Watch me!", "1f61c", "boing"),
      ("pip", "Bubbs! You look like a squishy jelly! Ha ha!", None, "laugh"),
      ("momo", "Faces show how we feel. Happy, sad, surprised!", "1f600"),
      ("tuck", "This is my surprised face. Oh!", "1f62e"))
    G("playroom", "momo", "Which face is happy?", ["1f622", "1f600", "1f620"], 1, "pip", "The happy face! Big smile!")
    G("playroom", "pip", "Which face is sad?", ["1f622", "1f602", "1f62e"], 0, "momo", "The sad face. Aww. A big hug helps!")
    G("playroom", "bubbs", "Which face is surprised?", ["1f62e", "1f634", "1f600"], 0, "tuck", "The surprised face. Oh! Like mine.")
    G("playroom", "tuck", "Which face is sleepy?", ["1f634", "1f61c", "1f620"], 0, "bubbs", "The sleepy face. Yawn! Zzz.")
    G("playroom", "momo", "Which face is silly?", ["1f61c", "1f622", "1f634"], 0, "pip", "The silly face! Tongue out! Bleh!")
    SONG("Make a Funny Face", "playroom", 112, LONDON, LONDON_CH,
         [actverse("bubbs", "Make a fun-ny", "fun-ny face", "wiggle"), actverse("pip", "Stick your tongue out", "bleh bleh bleh", "wiggle"),
          actverse("momo", "Puff your cheeks up", "big and round", "clap"), actverse("tuck", "Make a sleep-y", "sleep-y face", "sway"),
          actverse("all", "Make a hap-py", "hap-py face", "jump")],
         tr=2, lead_col="#f59f00", groove=True)

    # ================================================================ the silly bus
    T("road",
      ("pip", "Beep beep! The silly bus is here!", "1f68c", "honk"),
      ("momo", "Who is driving? It's a cow!", "1f42e", "laugh"),
      ("tuck", "Cows can drive? Today they can.", None, "laugh"))
    SONG("The Wheels on the Silly Bus", "road", 128, WHEELS, WHEELS_CH,
         [busverse("bubbs", "wheels", "go", ("round", "and", "round")), busverse("pip", "cows", "go", ("quack", "quack", "quack"), "1f42e"),
          busverse("momo", "ducks", "go", ("moo", "moo", "moo"), "1f986"), busverse("tuck", "pigs", "go", ("tweet", "tweet", "tweet"), "1f437"),
          busverse("all", "horn", "goes", ("honk", "honk", "honk")), busverse("all", "friends", "go", ("ha", "ha", "ha"))],
         lead_col="#f08c00", groove=True)
    G("road", "momo", "What does the cow on the bus say? The REAL sound!", ["t:moo", "t:quack", "t:honk"], 0, "pip", "Moo! The real sound is moo!")

    # ================================================================ bingo boing
    T("farm",
      ("bubbs", "Here's Bingo the dog! Bingo, sit!", "1f436"),
      ("pip", "He rolled over instead! Silly Bingo!", None, "laugh"),
      ("momo", "Let's spell Bingo! B, I, N, G, O!"))
    SONG("Bingo, Boing Boing!", "farm", 124, BINGO, BINGO_CH,
         [bingo("all", 0), bingo("all", 1, "boing"), bingo("all", 2, "boing"), bingo("all", 3, "honk"), bingo("all", 4, "honk"), bingo("all", 5, "pop")],
         lead_col="#e03131", groove=True)

    # ================================================================ silly opposites
    T("forest",
      ("momo", "Opposite game! I say up, you say...", "2b06", "ask"),
      ("pip", "DOWN! Ha ha! I fell down!", "2b07", "slide"),
      ("bubbs", "I say big! You say...", None, "ask"),
      ("tuck", "Small. Like the snail. Who is still asleep.", "1f40c", "laugh"))
    G("forest", "bubbs", "What is the opposite of hot?", ["1f9ca", "1f525"], 0, "momo", "Cold! Brrr! Ice is cold!")
    G("forest", "momo", "What is the opposite of up?", ["2b07", "2b06"], 0, "pip", "Down! Flop! Ha ha!")
    G("forest", "pip", "Which one is big?", ["1f418", "1f42d"], 0, "tuck", "The elephant. Very big. Stomp.")
    G("forest", "tuck", "Which one is loud?", ["1f50a", "1f507"], 0, "bubbs", "Loud! BOOM! The quiet one says shh.")
    G("forest", "bubbs", "Which one is wet?", ["1f4a7", "2600"], 0, "momo", "The water drop! Splash! Wet wet wet!")
    SONG("The Opposites Song", "forest", 112, LONDON, LONDON_CH,
         [actverse("pip", "Reach up high and", "touch the sky", "reach"), actverse("tuck", "Crouch down low and", "touch the ground", "reach"),
          actverse("momo", "Make your-self so", "big and tall", "jump"), actverse("bubbs", "Make your-self so", "small and small", "sway"),
          actverse("all", "Reach up high and", "touch the sky", "reach")],
         tr=3, lead_col="#2f9e44", groove=True)

    # ================================================================ monkeys on the bed
    T("playroom",
      ("pip", "Bedtime? No way! Let's jump on the bed!", "1f6cf", "boing"),
      ("bubbs", "Careful! Remember the five little monkeys!", "1f412"),
      ("tuck", "They always bump their heads. Every time.", None, "laugh"))
    SONG("Five Little Monkeys", "playroom", 122, MONKEYS, MONKEYS_CH,
         [monkeys(5, "Five"), monkeys(4, "Four"), monkeys(3, "Three"), monkeys(2, "Two"),
          monkeys(1, "One")],
         lead_col="#f08c00", groove=True)
    G("playroom", "momo", "How many monkeys are jumping?", ["t:5", "t:2", "t:8"], 0, "pip", "Five monkeys! Boing boing boing!", ("1f412", 5))
    G("playroom", "pip", "Where do we sleep?", ["1f6cf", "1f6c1", "1f6bd"], 0, "bubbs", "In a bed! Not jumping, sleeping!")

    # ================================================================ silly jokes
    T("rainbow",
      ("momo", "Joke time! Who has a joke?", "1f602", "pop"),
      ("pip", "Knock knock!", "1f6aa"),
      ("bubbs", "Who's there?", None, "ask"),
      ("pip", "Cow says!"),
      ("bubbs", "Cow says who?", None, "ask"),
      ("pip", "No silly! Cow says MOO! Ha ha ha!", "1f42e", "laugh"),
      ("tuck", "My turn. Why did the banana go to the doctor?", "1f34c", "ask"),
      ("momo", "Why?", None, "ask"),
      ("tuck", "Because it wasn't peeling well.", None, "laugh"),
      ("bubbs", "Ha ha! Peeling! Like banana peel!", None, "laugh"),
      ("momo", "What do you call a sleeping dinosaur?", "1f996", "ask"),
      ("pip", "What?", None, "ask"),
      ("momo", "A dino-snore! Zzzz!", "1f4a4", "laugh"))
    G("rainbow", "bubbs", "Who says moo in the joke?", ["1f42e", "1f986", "1f437"], 0, "pip", "The cow! Moo! Ha ha!")
    G("rainbow", "pip", "What fruit has a peel?", ["1f34c", "1f347", "1f353"], 0, "tuck", "Banana. It was peeling well today.")

    # ================================================================ hickory dickory
    T("playroom",
      ("bubbs", "Tick tock! Look at the clock! A mouse is climbing it!", "1f570"),
      ("pip", "A mouse on a clock? That's silly!", "1f42d", "laugh"))
    SONG("Hickory Dickory Dock", "playroom", 116, HICKORY, HICKORY_CH,
         [hickory("momo", "one", "ran down", "slide"), hickory("tuck", "two", "said boo", "boing"), hickory("pip", "three", "said whee", "slide"),
          hickory("bubbs", "four", "said more", "honk"), hickory("all", "five", "did jive", "boing")],
         lead_col="#7048e8", groove=True)
    G("playroom", "momo", "How many times did the clock go dong?", ["t:5", "t:3", "t:1"], 0, "pip", "Five! Dong dong dong dong dong!", ("1f570", 5))

    # ================================================================ silly beach
    T("beach",
      ("momo", "Beach time! Sand and waves!", "1f30a", "pop"),
      ("tuck", "A crab pinched my toe. Ow. Snap snap.", "1f980", "laugh"),
      ("pip", "Look! A wiggly jellyfish! Wibble wobble!", None, "jump"),
      ("bubbs", "Jellyfish can sting, so we look but don't touch!"))
    G("beach", "bubbs", "Which one pinches?", ["1f980", "1f41f", "1f42c"], 0, "tuck", "The crab. Snap snap. My poor toe.")
    G("beach", "momo", "How many shells?", ["t:2", "t:4", "t:6"], 1, "pip", "Four shells! One, two, three, four!", ("1f41a", 4))
    G("beach", "pip", "What do we wear in the sun?", ["1f9e2", "1f9e4", "1f9e5"], 0, "momo", "A sun hat! And sunscreen!")
    SONG("Row Your Boat, Silly!", "beach", 112, ROW, ROW_CH,
         [row("pip", "down the stream", "if you see a big sil-ly sil-ly jel-ly-fish", "don't for-get to laugh", "1f30a"),
          row("tuck", "down the stream", "if you see a big snap-py snap-py crab-by crab", "don't for-get to laugh", "1f980"),
          row("momo", "down the stream", "if you see a big splash-y splash-y dol-phin friend", "don't for-get to wave", "1f42c"),
          row("all", "down the stream", "look there is a big snap-py snap-py croc-o-dile", "don't for-get to scream", "1f40a")],
         lead_col="#1098ad", groove=True)

    # ================================================================ jelly noodle dance
    T("seals",
      ("pip", "Silly dance party! Everybody up!", "1f389", "jump"),
      ("momo", "Wiggle like a jelly! Flop like spaghetti!", None, "boing"))
    SONG("The Silly Jelly Dance", "seals", 128, NOODLE, NOODLE_CH,
         [noodle("all", "Jig-gle like a jel-ly", "jig-gle jig-gle *boing *boing", "flop like a spa-ghet-ti", "flop-py flop-py *bonk", ["1f36e", "1f35d"], "wiggle"),
          noodle("all", "Wig-gle like a noo-dle", "wig-gle wig-gle *boing *boing", "wob-ble like a jel-ly", "wob-ble wob-ble *bonk", ["1f35c", "1f36e"], "wiggle"),
          noodle("all", "Stomp like a di-no-saur", "stomp-y stomp-y *stomp *stomp", "flap like a lit-tle bird", "flap-py flap-py *tweet", ["1f996", "1f426"], "clap")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ peekaboo
    T("forest",
      ("bubbs", "Let's play peekaboo! Cover your eyes!", "1f440", "ask"),
      ("momo", "Where's Pip? Where did Pip go?"),
      ("pip", "PEEKABOO! Here I am!", None, "boing"),
      ("tuck", "Peekaboo. I'm in my shell. Can't see me.", "1f422", "laugh"))
    G("forest", "momo", "Who is peeking from behind the tree?", ["1f43b", "1f40c", "1f41f"], 0, "pip", "The bear! Peekaboo, bear!")
    G("forest", "pip", "Who is hiding in a shell?", ["1f422", "1f430", "1f426"], 0, "bubbs", "Tuck! Peekaboo, Tuck!")
    G("forest", "bubbs", "Who is hiding in the leaves?", ["1f98b", "1f418", "1f42e"], 0, "momo", "The butterfly! Flutter flutter!")
    G("forest", "tuck", "How many owls are peeking?", ["t:3", "t:1", "t:5"], 0, "pip", "Three owls! Hoot hoot hoot!", ("1f989", 3))

    # ================================================================ silly colours
    T("rainbow",
      ("momo", "Pip painted everything silly colours!", "1f3a8"),
      ("bubbs", "A blue banana! A purple cow! Ha ha!", None, "laugh"),
      ("pip", "Oops! Let's find the real colours!", "1f58d"))
    G("rainbow", "momo", "What colour is a real banana?", ["1f7e1", "1f535", "1f7e3"], 0, "pip", "Yellow! Yellow banana!")
    G("rainbow", "pip", "What colour is the grass?", ["1f7e2", "1f534", "1f7e3"], 0, "tuck", "Green. Like me. Grass and turtles.")
    G("rainbow", "bubbs", "What colour is a strawberry?", ["1f534", "1f535", "1f7e1"], 0, "momo", "Red! Red and juicy!")
    G("rainbow", "tuck", "What colour is the sky?", ["1f535", "1f7e4", "1f7e2"], 0, "bubbs", "Blue! Like me! Blue blue blue!")
    SONG("The Colour Song", "rainbow", 108, MARY, MARY_CH,
         [dict(feat="1f34c", lines=[("pip", "Ba-na-nas are yel-low ones"), ("all", "yel-low ones"), ("all", "yel-low ones"),
                                    ("pip", "ba-na-nas are yel-low ones not"), ("all", "pur-ple blue or pink")]),
          dict(feat="1f353", lines=[("momo", "Straw-ber-ries are red and sweet"), ("all", "red and sweet"), ("all", "red and sweet"),
                                    ("momo", "straw-ber-ries are red and sweet so"), ("all", "yum-my yum-my yum")]),
          dict(feat="1f438", lines=[("tuck", "Frog-gies are a green-y green"), ("all", "green-y green"), ("all", "green-y green"),
                                    ("tuck", "frog-gies are a green-y green just"), ("all", "like a tur-tle too")])],
         tr=4, lead_col="#ae3ec9")

    # ================================================================ head shoulders, faster and faster
    T("meadow",
      ("bubbs", "Body time! Where's your head? Where are your toes?", None, "ask"),
      ("pip", "My toes are on my head! No wait! Ha ha!", None, "laugh"))
    SONG("Head, Shoulders, Knees and Toes", "meadow", 104, HEAD, HEAD_CH, [head("bubbs"), head()], lead_col="#2f9e44", groove=True)
    T("meadow", ("momo", "Faster!", None, "jump"))
    SONG("Head, Shoulders... Faster!", "meadow", 132, HEAD, HEAD_CH, [head("pip"), head()], lead_col="#e8590c", groove=True)
    T("meadow", ("tuck", "Faster? Oh no.", None, "laugh"))
    SONG("Head, Shoulders... SUPER Fast!", "meadow", 156, HEAD, HEAD_CH, [head("momo"), head()], lead_col="#f03e8c", groove=True)
    T("meadow", ("tuck", "Phew. My knees are tired. Do turtles have knees?", None, "laugh"))
    G("meadow", "momo", "Which one do we see with?", ["1f440", "1f442", "1f443"], 0, "pip", "Our eyes! Blink blink!")
    G("meadow", "pip", "Which one do we smell with?", ["1f443", "1f9b6", "1f442"], 0, "bubbs", "Our nose! Sniff sniff! Honk!")
    G("meadow", "bubbs", "Which one do we hear with?", ["1f442", "1f440", "1f9b6"], 0, "tuck", "Our ears. What? I said EARS.")

    # ================================================================ silly bath time
    T("pond",
      ("momo", "We're all muddy and sticky! Bath time!", "1f6c1"),
      ("pip", "Splash splash! Bubbles on my head! I have a bubble hat!", "1fae7", "jump"),
      ("tuck", "I brought my rubber duck. He says moo. Silly duck.", "1f986", "laugh"),
      ("bubbs", "Wash your hands, your feet, your tummy, scrub scrub scrub!"))
    G("pond", "bubbs", "What do we use to get clean?", ["1f9fc", "1f36d", "1f45f"], 0, "momo", "Soap! Scrub scrub, bubbles!")
    G("pond", "momo", "After the bath, what do we put on?", ["1f455", "1f525", "1f9ca"], 0, "pip", "Clean clothes! Not spaghetti! Ha ha!")
    SONG("Bath Time Song", "pond", 108, MARY, MARY_CH,
         [dict(feat="1f6c1", lines=[("momo", "This is the way we wash our hands"), ("all", "wash our hands"), ("all", "wash our hands"),
                                    ("momo", "this is the way we wash our hands"), ("all", "scrub scrub scrub scrub")]),
          dict(feat="1fae7", lines=[("pip", "This is the way we blow bub-bles"), ("all", "blow bub-bles"), ("all", "blow bub-bles"),
                                    ("pip", "this is the way we blow bub-bles"), ("all", "pop pop pop pop")])],
         tr=4, lead_col="#1c7ed6")


    # ================================================================ silly dress-up
    T("playroom",
      ("momo", "Dress-up time! Let's put on our clothes!", "1f455", "pop"),
      ("pip", "Pants on my head! I'm a pants hat! Ha ha!", None, "laugh"),
      ("tuck", "Socks on my ears. I can't hear anything. What?", "1f9e6", "laugh"),
      ("bubbs", "Silly! Let's put everything in the right place!"))
    G("playroom", "bubbs", "What do we wear on our feet first, before shoes?", ["1f9e6", "1f3a9", "1f9e4"], 0, "pip", "Socks! Then shoes!")
    G("playroom", "pip", "What do we wear when it's cold?", ["1f9e5", "1fa73", "1f9e2"], 0, "momo", "A warm jacket! Zip it up!")
    G("playroom", "momo", "What do we wear when it rains?", ["2602", "1f525", "1f366"], 0, "tuck", "An umbrella. Not socks on ears.")
    G("playroom", "tuck", "How many socks? Count them!", ["t:4", "t:6", "t:2"], 0, "bubbs", "Four socks! Two for Pip and two for... Tuck's ears!", ("1f9e6", 4))
    SONG("Get Dressed with Bubbs", "playroom", 112, LONDON, LONDON_CH,
         [actverse("momo", "Put your socks on", "both your feet", "reach"), actverse("pip", "Pull your shirt on", "head pops out", "reach"),
          actverse("tuck", "Put your shoes on", "not your hands", "clap"), actverse("bubbs", "Put your hat up", "on your head", "jump"),
          actverse("all", "Now we're read-y", "let's go play", "jump")],
         tr=3, lead_col="#ae3ec9", groove=True)

    # ================================================================ the silly zoo
    T("zoo",
      ("bubbs", "Let's visit the zoo! But today is silly, so...", "1f39f"),
      ("pip", "The lion said MEOW! Ha ha! Like a little kitty!", "1f981", "laugh"),
      ("momo", "And the snake said moo!", "1f40d", "laugh"),
      ("tuck", "And the owl said quack. Nobody is doing it right.", "1f989", "laugh"),
      ("bubbs", "What do they really say? Let's find out!", None, "ask"))
    G("zoo", "bubbs", "What does the lion really say?", ["t:ROAR", "t:meow", "t:moo"], 0, "momo", "ROAR! A big lion roar!")
    G("zoo", "momo", "What does the snake really say?", ["t:hiss", "t:moo", "t:baa"], 0, "pip", "Hiss! Ssss!")
    G("zoo", "pip", "What does the owl really say?", ["t:hoot", "t:quack", "t:oink"], 0, "tuck", "Hoot. Thank you, owl.")
    SONG("Bubbs and Friends Went to the Zoo", "zoo", 118, OLDMAC, OLDMAC_CH,
         [zoov("pip", "lion", "meow", "1f981"), zoov("momo", "snake", "moo", "1f40d"), zoov("bubbs", "lion", "roar", "1f981"),
          zoov("all", "snake", "hiss", "1f40d"), zoov("all", "owl", "hoot", "1f989")],
         lead_col="#2f9e44", groove=True)

    # ================================================================ Tuck's magic show
    T("rainbow",
      ("tuck", "Ladies and gentlemen. Tuck's magic show!", "1f3a9", "pop"),
      ("pip", "Ooh! Magic! What will he do?", None, "ask"),
      ("tuck", "I will pull a rabbit out of my hat. Abracadabra!", "1f3a9"),
      ("momo", "It's me! Ha ha! I was in the hat!", "1f430", "boing"),
      ("tuck", "Abracadabra again! Now... a carrot!", "1f955", "pop"),
      ("bubbs", "Wow! Now lots of bunnies! Let's count them!", "1f430", "jump"))
    G("rainbow", "bubbs", "How many bunnies came out of the hat?", ["t:7", "t:3", "t:5"], 0, "momo", "Seven bunnies! Boing boing boing!", ("1f430", 7))
    G("rainbow", "momo", "What did Tuck pull out of the hat?", ["1f955", "1f34c", "1f45f"], 0, "pip", "A carrot! Crunch crunch!")
    G("rainbow", "pip", "How many carrots now?", ["t:8", "t:2", "t:6"], 0, "tuck", "Eight. I'm very good at magic.", ("1f955", 8))
    SONG("Ten Little Bunnies", "rainbow", 120, TEN, TEN_CH,
         [tenverse("momo", "bun-nies", "hop", "1f430"), tenverse("tuck", "car-rots", "crunch", "1f955"), tenverse("all", "bun-nies", "hop", "1f430")],
         tr=5, lead_col="#f59f00", groove=True)

    # ================================================================ square wheels
    T("road",
      ("pip", "Bubbs built a bike! But the wheels are squares!", "1f7e6", "laugh"),
      ("bubbs", "Bump, bump, bump! Ow! Ha ha!", None, "bonk"),
      ("momo", "Wheels need to be circles so they roll!", "1f534"),
      ("tuck", "Triangle wheels would be even worse. Ouch.", "1f53a", "laugh"))
    G("road", "momo", "Which shape rolls?", ["1f534", "1f7e6", "1f53a"], 0, "pip", "The circle! Round and round!")
    G("road", "pip", "Which one is a square?", ["1f7e6", "1f534", "1f53a"], 0, "bubbs", "The square! Four sides! Bumpy wheels!")
    G("road", "bubbs", "Which one is a triangle?", ["1f53a", "1f7e6", "1f534"], 0, "momo", "The triangle! Three pointy corners!")
    G("road", "tuck", "Which shape is a star?", ["2b50", "1f534", "1f7e6"], 0, "pip", "The star! Twinkle twinkle!")
    SONG("The Shape Song", "road", 108, MARY, MARY_CH,
         [dict(feat="1f534", lines=[("bubbs", "Cir-cles are so round and round"), ("all", "round and round"), ("all", "round and round"),
                                    ("bubbs", "cir-cles are so round and round they"), ("all", "roll a-long the ground")]),
          dict(feat="1f7e6", lines=[("pip", "Squares have four sides all the same"), ("all", "all the same"), ("all", "all the same"),
                                    ("pip", "squares have four sides all the same so"), ("all", "bump bump bump bump bump")]),
          dict(feat="1f53a", lines=[("momo", "Tri-an-gles have three sides too"), ("all", "three sides too"), ("all", "three sides too"),
                                    ("momo", "tri-an-gles have three sides too and"), ("all", "three poin-ty cor-ners")])],
         tr=4, lead_col="#1c7ed6")

    # ================================================================ silly weather
    T("pond",
      ("momo", "Uh oh! Look at the sky! It's raining...", "1f327", "ask"),
      ("pip", "Spaghetti! It's raining spaghetti! Ha ha!", "1f35d", "laugh"),
      ("bubbs", "That's too silly! Real rain is water!", "1f4a7"),
      ("tuck", "I'll take spaghetti rain. With a fork.", None, "laugh"))
    G("pond", "bubbs", "What falls from the sky when it rains?", ["1f4a7", "1f35d", "1f36a"], 0, "momo", "Water drops! Pitter patter!")
    G("pond", "momo", "What comes out after the rain?", ["1f308", "1f319", "1f327"], 0, "pip", "A rainbow! So many colours!")
    G("pond", "pip", "What do we do in puddles?", ["t:splash", "t:sleep", "t:eat"], 0, "tuck", "Splash. Big splash. Everybody's wet.")
    SONG("Rain Rain on the Pond", "pond", 104, MARY, MARY_CH,
         [dict(feat="1f327", lines=[("momo", "Rain is fall-ing on the pond"), ("all", "on the pond"), ("all", "on the pond"),
                                    ("momo", "rain is fall-ing on the pond and"), ("all", "splash-ing all a-round")]),
          dict(feat="1f308", lines=[("bubbs", "Now the sun is shin-ing bright"), ("all", "shin-ing bright"), ("all", "shin-ing bright"),
                                    ("bubbs", "now the sun is shin-ing bright and"), ("all", "here's a rain-bow too")])],
         tr=4, lead_col="#1c7ed6")

    # ================================================================ the silly train
    T("road",
      ("bubbs", "Choo choo! All aboard the silly train!", "1f682", "honk"),
      ("momo", "The animals are making the wrong sounds again!", None, "laugh"))
    SONG("The Silly Train", "road", 128, WHEELS, WHEELS_CH,
         [train("pip", "cats", "go", "woof", "1f431"), train("momo", "dogs", "go", "meow", "1f436"), train("tuck", "frogs", "go", "moo", "1f438"),
          train("all", "cats", "go", "meow", "1f431"), train("all", "dogs", "go", "woof", "1f436")],
         lead_col="#f08c00", groove=True)
    G("road", "pip", "Who says woof woof?", ["1f436", "1f431", "1f438"], 0, "momo", "The dog! Woof woof!")
    G("road", "momo", "Who says ribbit?", ["1f438", "1f436", "1f42e"], 0, "bubbs", "The frog! Ribbit ribbit, jump!")

    # ================================================================ hiccups
    T("meadow",
      ("pip", "Hic! Oh no! Hic! I have the hiccups! Hic!", None, "boing"),
      ("momo", "Every hiccup makes Pip jump! Ha ha!", None, "laugh"),
      ("tuck", "Try holding your breath. Like me. In my shell.", None, "laugh"),
      ("bubbs", "Let's count Pip's hiccups!", None, "ask"))
    G("meadow", "momo", "How many hiccups?", ["t:3", "t:6", "t:9"], 1, "bubbs", "Six hiccups! Hic hic hic hic hic hic!", ("1f424", 6))
    G("meadow", "bubbs", "What helps the hiccups? A sip of...", ["1f4a7", "1f35d", "1f9e6"], 0, "pip", "Water! Glug glug... they're gone! Hooray!")
    T("meadow",
      ("pip", "No more hiccups! Let's do the silly sounds again!", None, "jump"))
    SONG("The Silly Sound Song, Again!", "meadow", 134, SOUNDS, SOUNDS_CH,
         [sound("pip", "Pip", "boing"), sound("tuck", "Tuck", "honk"), sound("momo", "Mo-mo", "pop"),
          sound("all", "", "honk", "Tuck goes *honk Pip goes *boing")],
         lead_col="#ae3ec9", groove=True)
    T("seals",
      ("momo", "And one more wiggle!", None, "boing"))
    SONG("The Silly Jelly Dance, Again!", "seals", 136, NOODLE, NOODLE_CH,
         [noodle("all", "Jig-gle like a jel-ly", "jig-gle jig-gle *boing *boing", "flop like a spa-ghet-ti", "flop-py flop-py *bonk", ["1f36e", "1f35d"], "wiggle")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ the big silly quiz
    T("playroom",
      ("bubbs", "Silly day quiz! Are you ready?", "2753", "pop"),
      ("pip", "Ready! Ready! Super ready!", None, "jump"))
    G("playroom", "bubbs", "Where do shoes go?", ["1f9b6", "1f3a9", "1f44b"], 0, "momo", "On our feet! Not hands!")
    G("playroom", "momo", "What does the cow say?", ["t:moo", "t:quack", "t:baa"], 0, "pip", "Moo! Not quack!")
    G("playroom", "pip", "Who won the slow race?", ["1f422", "1f40c", "1f406"], 0, "tuck", "Me. Tuck. Slow and steady.")
    G("playroom", "tuck", "What did Bubbs sneeze?", ["1fae7", "1f35d", "1f34c"], 0, "bubbs", "Bubbles! Ah-choo!")
    G("playroom", "bubbs", "Which face is happy?", ["1f600", "1f622", "1f634"], 0, "momo", "The happy face! Smile!")
    G("playroom", "momo", "How many monkeys jumped on the bed?", ["t:5", "t:10", "t:1"], 0, "pip", "Five little monkeys!", ("1f412", 5))
    G("playroom", "pip", "What colour is a banana really?", ["1f7e1", "1f535", "1f7e3"], 0, "bubbs", "Yellow! Not blue!")
    T("playroom",
      ("momo", "You got them all! You're super smart AND super silly!", "2b50", "pop"))

    # ================================================================ if you're silly, super fast
    T("playroom",
      ("pip", "One more silly song, super fast!", None, "jump"),
      ("tuck", "Super fast again? I'll do my best.", None, "laugh"))
    SONG("If You're Silly... Super Fast!", "playroom", 144, HAPPY, HAPPY_CH,
         [silly("all", "honk your nose", "honk", "wiggle", "1f443"), silly("all", "go boing boing", "boing", "jump", "1f430"),
          silly("all", "clap your hands", "clap", "clap", "1f44f")], lead_col="#f03e8c", groove=True)
    T("playroom", ("tuck", "Done. I need a nap now.", "1f634", "laugh"))

    # ================================================================ wheels again / ten again: reprise
    SONG("Ten Little Monkeys", "jungle", 124, TEN, TEN_CH,
         [tenverse("pip", "mon-keys", "swing", "1f412"), tenverse("momo", "bun-nies", "hop", "1f430"), tenverse("all", "frog-gies", "jump", "1f438")],
         tr=5, lead_col="#1c7ed6", groove=True)
    G("jungle", "bubbs", "How many froggies?", ["t:10", "t:4", "t:7"], 0, "momo", "Ten froggies! Ribbit!", ("1f438", 10))

    # ================================================================ goodnight
    T("sunset",
      ("bubbs", "What a silly, silly day!", "2600"),
      ("momo", "Shoes on hands, quacking cows, bubble sneezes!", None, "laugh"),
      ("pip", "And Tuck beat the snail!", "1f40c"),
      ("tuck", "Best day ever. Now, bedtime.", "1f634"))
    SONG("Bubbs and Friends!", "sunset", 124, THEME + " " + THEME, THEME_CH * 2,
         [dict(lines=[("all", "Bubbs and friends hoo-ray"), ("all", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="clap"),
          dict(lines=[("pip+momo", "Sil-ly sil-ly day"), ("bubbs+tuck", "what a hap-py day"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="jump")],
         lead_col="#35b8f0", groove=True)
    SONG("Goodbye, Silly Day!", "sunset", 104, FRERE, FRERE_CH,
         [dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "sil-ly you"), ("all", "sil-ly me"), ("pip+momo", "thank you for the fun day"),
                      ("bubbs+tuck", "thank you for the laugh-ing"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="clap", feat=["1f602", "1f61c"]),
          dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("pip+momo", "thank you for the sing-ing"),
                      ("bubbs+tuck", "we will play to-mor-row"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="sway", feat=["1f44b", "2764"])],
         lead_col="#f08c00")
    T("night",
      ("momo", "Look, the stars are out. Time to sleep.", "1f319"),
      ("pip", "Goodnight, everyone! Yawn...", "1f4a4"))
    SONG("Twinkle, Twinkle, Silly Star", "night", 92, TWINKLE, TWINKLE_CH,
         [dict(mode="twinkle", lines=[("all", "Twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are"), ("all", "up a-bove the world so high"),
                                       ("all", "like a dia-mond in the sky"), ("all", "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")]),
          dict(mode="twinkle", lines=[("bubbs", "Sil-ly Bubbs and sil-ly Pip"), ("momo", "Mo-mo Tuck they flip and flip"), ("all", "now it's time to close our eyes"),
                                       ("all", "sleep un-til the sun will rise"), ("all", "sil-ly friends we love you so"), ("all", "now it's time for bed let's go")])],
         tr=4, lead_col="#7048e8", soft=True)
    S.append(show.Card("night", "See You Next Time!", "More Bubbs & Friends adventures coming soon",
                       ("bubbs", "Bye bye! See you next time on Bubbs and Friends!")))
    return bfx.same_place_cuts(list(S))
