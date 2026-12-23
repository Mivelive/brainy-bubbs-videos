"""Bubbs & Friends, Episode 6: How To Be a Big Kid! (1 hour of everyday skills: tie shoes, wash hands, brush teeth, get dressed, jacket flip, tidy up)."""
from show import Talk, Song, Game, Title, Card
from ep1 import FRERE, FRERE_CH, THEME, THEME_CH, MARY, MARY_CH, TWINKLE, TWINKLE_CH
from ep3 import HAPPY, HAPPY_CH, ROW, ROW_CH, HEAD, HEAD_CH, head
import ep5
from howto import Steps, I

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep6-how-to-be-a-big-kid"
EMOJI = ep5.EMOJI + ["1f9fc", "1f932", "1f4a7", "1f6b0", "1f9fb", "1f9a0", "1faa5", "1f9b7", "1f601", "1f445", "1fa9e", "1f455", "1f456",
                     "1fa72", "1f9e5", "1f9f8", "1f9e9", "1f697", "1f4da", "1f9fa", "2728", "1f3c0", "1f58d", "2705", "1fae7", "1f590",
                     "1f91a", "1f485", "1f9f4", "1f60a", "1f4e6", "1f4a6", "23f1", "1f450", "1f31e", "1f6bd", "1f9fd", "1f319", "1f35e", "1f9c8", "1f944", "1f353", "1f37d", "1f927", "1f4aa", "1f5d1", "1f6a6", "1f6b8", "1f442", "1f91d", "1f6d1", "1f4d6", "1f6cf", "1f4a4", "1f6c1", "1f964", "1f95b", "1fad7", "1f64f", "1f381", "1f917", "1f4ac"]


def G(bg, asker, q, opts, ans, who, a, show=None):
    return Game(bg, (asker, q), opts, ans, (who, a), show)


def washverse(lead, l1, l2, l3, l4, feat):
    return dict(feat=feat, move="clap", lines=[("all", l1), ("all", l2), (lead, l3), (lead, l4)])


def morning(lead, act, h, move=None, feat=None):
    line = f"If you're read-y for the morn-ing {act}"
    return dict(move=move, feat=feat, lines=[(lead, f"{line} *{h} *{h}"), ("all", f"{line} *{h} *{h}"),
                                             (lead, "If you're read-y for the morn-ing then get dressed and start your day now"), ("all", f"{line} *{h} *{h}")])


def tidy(lead, a, b, end, feat):
    return dict(feat=feat, move="sway", lines=[(lead, a), ("all", b), ("all", b), (lead, a[0].lower() + a[1:] + " and"), ("all", end)])


def episode():
    S = []
    T = lambda bg, *ls: S.append(Talk(bg, list(ls)))
    S.append(Title(SHOW, 6, "How To Be a Big Kid!"))
    S.append(Song("Bubbs and Friends!", "meadow", 122, THEME + " " + THEME, THEME_CH * 2,
                  [dict(lines=[("all", "Bubbs and friends hoo-ray"), ("all", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="clap"),
                   dict(lines=[("pip+momo", "Big kid day hoo-ray"), ("bubbs+tuck", "come and learn to-day"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="jump")],
                  lead_col="#35b8f0", groove=True))
    T("meadow",
      ("bubbs", "Hello friends! Today is a very special day. It's big kid day!", "2b50", "boing"),
      ("pip", "Big kid day? Does that mean I get bigger? Peep!", None, "jump"),
      ("momo", "No Pip! It means we learn to do big kid things, all by ourselves!"),
      ("tuck", "Like making my own sandwich?", "1f96a", "laugh"),
      ("bubbs", "Ha ha! Maybe one day, Tuck. Today we'll learn to tie our shoes, wash our hands, brush our teeth, get dressed, put on a jacket, and tidy up!"),
      ("momo", "That's a lot of big kid things! Let's start with shoes!", "1f45f"))

    # ---------- chapter 1: tie your shoes (the whole lesson from episode 5)
    S += ep5.episode()[2:43]

    # ---------- chapter 2: wash your hands (Bubbs loves bubbles!)
    T("meadow",
      ("tuck", "Phew. All that shoe tying made my hands sticky. And I'm hungry.", "1f60b"),
      ("bubbs", "Before we eat, we always wash our hands! And I love washing hands, because... bubbles!", "1fae7", "pop"),
      ("pip", "Bubbs is a bubble! Bubbs loves bubbles! Peep peep!", None, "laugh"),
      ("bubbs", "Washing hands gets rid of germs. Germs are teeny tiny, and they can make us sick.", "1f9a0"),
      ("momo", "Germs! Yuck! Let's wash them away!"))
    S.append(G("meadow", "bubbs", "What do we use to wash our hands? Find the soap!", ["1f9fc", "1f36a", "1f9e6"], 0, "momo", "The soap! Bubble bubble!"))
    S.append(Steps("playroom", [
        dict(items=[I("1f6b0", 620, 240, 260, "bob"), I("fx:drops1", 620, 240, 200, "drops"), I("1f932", 620, 610, 280, "bob")],
             label="Step 1: Wet your hands", lines=[("bubbs", "Step one. Turn on the tap, and wet your hands with water."), ("pip", "Splish splash!", "pop")]),
        dict(items=[I("1f9fc", 430, 410, 260, "wiggle"), I("1f932", 790, 450, 280, "bob")],
             label="Step 2: Add soap", lines=[("bubbs", "Step two. Squish some soap onto your hands.")]),
        dict(items=[I("fx:bub1", 620, 420, 320, "bubbles"), I("1f932", 620, 420, 330, "scrub")],
             label="Step 3: Rub your palms", lines=[("bubbs", "Step three. Rub your palms together. Rub, rub, rub! Make lots of bubbles!"), ("momo", "So many bubbles!")]),
        dict(items=[I("fx:bub2", 620, 420, 320, "bubbles"), I("1f91a", 620, 420, 320, "side")],
             label="Step 4: Scrub the backs", lines=[("bubbs", "Step four. Scrub the backs of your hands too.")]),
        dict(items=[I("fx:bub3", 620, 420, 320, "bubbles"), I("1f590", 620, 420, 330, "wiggle")],
             label="Step 5: Between your fingers", lines=[("bubbs", "Step five. Wiggle your fingers together, to clean in between.", "boing")]),
        dict(items=[I("fx:bub4", 620, 420, 320, "bubbles"), I("1f485", 620, 420, 300, "scrub")],
             label="Step 6: Thumbs and nails", lines=[("bubbs", "Step six. Don't forget your thumbs, and your fingernails!")]),
        dict(items=[I("23f1", 620, 420, 240, "wiggle"), I("1f9a0", 380, 260, 170, "away", .3), I("1f9a0", 870, 300, 150, "away", .5),
                    I("1f9a0", 420, 620, 140, "away", .7), I("1f9a0", 840, 600, 160, "away", .9)],
             label="Scrub for 20 seconds!", lines=[("bubbs", "Keep scrubbing while we count to twenty. That's how long it takes to wash the germs away!"),
                                                   ("all", "One, two, three, four, five, six, seven, eight, nine, ten!"),
                                                   ("all", "Eleven, twelve, thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, nineteen, twenty!", "pop")]),
        dict(items=[I("1f6b0", 620, 230, 240, "bob"), I("fx:drops2", 620, 230, 200, "drops"), I("1f932", 620, 610, 280, "side")],
             label="Step 7: Rinse", lines=[("bubbs", "Step seven. Rinse off all the bubbles with water. Bye bye, germs!")]),
        dict(items=[I("1f9fb", 450, 420, 250, "wiggle"), I("1f932", 800, 430, 270, "updown"), I("fx:sp1", 620, 420, 300, "sparkle")],
             label="Step 8: Dry your hands", lines=[("bubbs", "Step eight. Dry your hands with a towel. Pat, pat, pat. All clean!", "pop"),
                                                    ("tuck", "Now can I have my sandwich?", "laugh")]),
    ], teacher="bubbs", col="#35b8f0"))
    T("playroom",
      ("bubbs", "Let's sing the hand washing song! Rub your hands while we sing.", "1f9fc"),
      ("pip", "Scrub a dub dub!", None, "jump"))
    S.append(Song("Wash Wash Wash Your Hands", "playroom", 104, ROW, ROW_CH,
                  [washverse("bubbs", "Wash wash wash your hands", "with the soap and foam", "scrub-a-dub scrub-a-dub scrub-a-dub scrub-a-dub", "germs go down the drain", ["1f9fc", "1fae7"]),
                   washverse("momo", "Wash wash wash your hands", "fin-gers and thumbs too", "wig-gle wig-gle wig-gle wig-gle wig-gle wig-gle", "rinse them nice and clean", ["1f590", "1f4a7"]),
                   washverse("pip", "Dry dry dry your hands", "with a tow-el now", "pat-a-pat pat-a-pat pat-a-pat pat-a-pat", "now they're nice and clean", ["1f9fb", "2728"]),
                   washverse("all", "Wash wash wash your hands", "with the soap and foam", "scrub-a-dub scrub-a-dub scrub-a-dub scrub-a-dub", "germs go down the drain", ["1f9fc", "1fae7"])],
                  tr=2, gap=4, lead_col="#35b8f0", groove=True))
    S.append(G("playroom", "momo", "When do we wash our hands? Before we eat! Find the food!", ["1f9e6", "1f96a", "1f697"], 1, "tuck", "The sandwich! Finally!"))
    S.append(G("playroom", "pip", "What do we wash away? Find the germ!", ["1f9a0", "1f9f8", "2b50"], 0, "bubbs", "The germ! Bye bye, germs!"))
    S.append(G("playroom", "tuck", "And what do we use to dry our hands?", ["1f9fb", "1f4da", "1f3c0"], 0, "momo", "A towel! Pat, pat, pat!"))
    T("playroom",
      ("momo", "Always wash your hands before you eat, after you go to the toilet, and after you play outside.", "1f6bd"),
      ("tuck", "And after you touch a turtle. Just saying.", None, "laugh"))

    # ---------- chapter 3: brush your teeth (Momo has big bunny teeth!)
    T("playroom",
      ("pip", "Momo, why are your teeth so big and shiny?", "1f9b7"),
      ("momo", "Because I brush them every morning and every night! Bunnies need super strong teeth for crunching carrots!", "1f955"),
      ("tuck", "I'm a turtle. I don't have teeth. I just have a smile.", None, "laugh"),
      ("momo", "Then you can brush your smile, Tuck! Come on everyone, grab your toothbrush!", "1faa5"))
    S.append(G("playroom", "pip", "Which one is a toothbrush?", ["1f58d", "1faa5", "1f9fc"], 1, "momo", "The toothbrush! Brush brush brush!"))
    S.append(Steps("playroom", [
        dict(items=[I("1faa5", 620, 440, 300, "bob"), I("fx:dr3", 620, 200, 160, "drops")],
             label="Step 1: Wet your toothbrush", lines=[("momo", "Step one. Wet your toothbrush with a little water.")]),
        dict(items=[I("1f9f4", 840, 330, 220, "wiggle"), I("1faa5", 520, 470, 300, "bob")],
             label="Step 2: A little toothpaste", lines=[("momo", "Step two. Put a tiny bit of toothpaste on. Just a little blob, as small as a pea!"),
                                                         ("pip", "A tiny blob! Not a giant mountain!", "laugh")]),
        dict(items=[I("1f9b7", 620, 300, 240, "bob"), I("1faa5", 620, 480, 260, "side")],
             label="Step 3: Brush the top teeth", lines=[("momo", "Step three. Brush your top teeth. Swish, swish, swish!")]),
        dict(items=[I("1f9b7", 620, 540, 240, "bob"), I("1faa5", 620, 330, 260, "side")],
             label="Step 4: Brush the bottom teeth", lines=[("momo", "Step four. Now brush your bottom teeth.")]),
        dict(items=[I("1f601", 620, 400, 330, "bob"), I("1faa5", 620, 470, 220, "scrub")],
             label="Step 5: Little circles", lines=[("momo", "Step five. Make little circles on your front teeth. Round and round, like a tiny car!")]),
        dict(items=[I("1f9b7", 430, 420, 210, "bob"), I("1f9b7", 810, 420, 210, "bob"), I("1faa5", 620, 420, 240, "side")],
             label="Step 6: The back teeth", lines=[("momo", "Step six. Brush the big teeth at the back too. They do all the chewing!")]),
        dict(items=[I("1f445", 620, 450, 300, "wiggle"), I("1faa5", 620, 300, 220, "updown")],
             label="Step 7: Brush your tongue", lines=[("momo", "Step seven. Give your tongue a gentle brush. It tickles!", "laugh")]),
        dict(items=[I("1f4a6", 620, 420, 260, "bob"), I("1f6b0", 620, 210, 190, "bob"), I("fx:dr4", 620, 210, 160, "drops")],
             label="Step 8: Spit and rinse", lines=[("momo", "Step eight. Spit out the toothpaste, and rinse your toothbrush.")]),
        dict(items=[I("1f601", 620, 420, 340, "bob"), I("fx:sp2", 620, 420, 320, "sparkle")],
             label="Sparkly smile!", lines=[("momo", "Ta da! A sparkly clean smile! Brush for two minutes, every morning and every night.", "pop"),
                                            ("pip", "Peep! My beak is sparkly too!", "laugh")]),
    ], teacher="momo", col="#ff6fa5"))
    T("playroom", ("momo", "Let's sing the tooth brushing song! Brush along with us!", "1faa5"))
    S.append(Song("Brush Your Teeth", "playroom", 104, FRERE, FRERE_CH,
                  [dict(move="clap", feat=["1faa5", "1f9b7"], lines=[("momo", "Brush your teeth now"), ("all", "brush your teeth now"), ("momo", "up and down"), ("all", "round and round"),
                                                                    ("momo", "brush-ing all the top teeth"), ("all", "brush the ones at bot-tom"), ("all", "spit and rinse"), ("all", "spar-kly smile")]),
                   dict(move="jump", feat=["1f31e", "1f319"], lines=[("momo", "Ev-ery mor-ning"), ("all", "ev-ery night time"), ("momo", "two min-utes"), ("all", "twice a day"),
                                                                    ("momo", "brush the front and back teeth"), ("all", "brush your tongue and gums too"), ("all", "spit and rinse"), ("all", "*clap *clap *clap")])],
                  tr=5, gap=4, lead_col="#ff6fa5", intro_say=("momo", "Brush your teeth!"), groove=True))
    S.append(G("playroom", "bubbs", "How much toothpaste do we use? A tiny bit or a big mountain?", ["t:tiny", "t:BIG"], 0, "momo", "Just a tiny bit! As small as a pea!"))
    S.append(G("playroom", "momo", "Which one shows a sparkly clean smile?", ["1f9a0", "1f601", "1f634"], 1, "pip", "The big smile! Sparkly!"))
    S.append(G("playroom", "tuck", "When do we brush our teeth? In the morning, and at...", ["1f319", "1f3c0", "1f697"], 0, "bubbs", "Night time! Before bed!"))

    # ---------- chapter 4: get dressed (Pip gets it all mixed up)
    T("meadow",
      ("pip", "Good morning! Time to get dressed! I'll go super fast!", "1f31e", "jump"),
      ("momo", "Uh oh. Pip, wait!"))
    S.append(Steps("meadow", [
        dict(items=[I("1f45f", 620, 470, 330, "bob")], label="Pip's super fast way", lines=[("pip", "Shoes first! Zoom!", "slide")]),
        dict(items=[I("1f45f", 620, 470, 330, "bob"), I("1f9e6", 620, 300, 260, "in")], lines=[("pip", "Then socks... on top of my shoes!", "honk")]),
        dict(items=[I("1f45f", 620, 470, 330, "bob"), I("1f9e6", 620, 300, 260, "bob"), I("1fa72", 620, 160, 220, "in")],
             lines=[("pip", "And my undies... on my head!", "bonk"), ("tuck", "Pip. That's not where undies go.", "laugh"), ("momo", "Ha ha ha! Silly Pip!", "laugh")]),
    ], teacher="pip", col="#f5a800"))
    T("meadow",
      ("bubbs", "Getting dressed has an order, Pip. Some things go on first, and some things go on last."),
      ("pip", "Oh! Can you show me the right way?"),
      ("bubbs", "Of course! Let's do it together, step by step."))
    S.append(Steps("meadow", [
        dict(items=[I("1fa72", 620, 420, 300, "bob")], label="Step 1: Undies", lines=[("bubbs", "Step one. Undies first! One leg in, then the other leg in.")]),
        dict(items=[I("1f456", 620, 420, 340, "in")], label="Step 2: Pants or shorts", lines=[("bubbs", "Step two. Pants or shorts. Sit down, put one leg in, then the other, and pull them up!")]),
        dict(items=[I("1f455", 620, 420, 340, "bob")], label="Step 3: T-shirt", lines=[("bubbs", "Step three. Your t-shirt. The tag goes at the back. Head through the big hole, then arms through the little holes!"),
                                                                                    ("momo", "Peekaboo! There's your head!", "pop")]),
        dict(items=[I("1f9e6", 620, 420, 300, "wiggle")], label="Step 4: Socks", lines=[("bubbs", "Step four. Socks! Scrunch them up, put your toes in, and pull up to your heel.")]),
        dict(items=[I("1f45f", 470, 430, 250, "bob"), I("1f45f", 780, 430, 250, "bob")], label="Step 5: Shoes", lines=[("bubbs", "Step five. Shoes on last! Remember, the toes are kissing."),
                                                                                                                   ("tuck", "Kissing shoes. My favourite.")]),
        dict(items=[I("1fa9e", 620, 420, 300, "bob"), I("fx:sp3", 620, 420, 300, "sparkle")], label="All dressed!",
             lines=[("bubbs", "Look in the mirror. You're all dressed! Bubbly brilliant!", "pop"), ("pip", "And my undies aren't on my head! Peep peep hooray!", "jump")]),
    ], teacher="bubbs", col="#35b8f0"))
    S.append(Song("If You're Ready for the Morning", "meadow", 124, HAPPY, HAPPY_CH,
                  [morning("pip", "pants go on", "clap", "clap", "1f456"), morning("momo", "shirt goes on", "pop", "jump", "1f455"),
                   morning("bubbs", "socks go on", "boing", "wiggle", "1f9e6"), morning("tuck", "shoes go on", "stomp", "jump", "1f45f")],
                  gap=4, lead_col="#f5a800", intro_say=("pip", "If you're ready for the morning!"), groove=True))
    S.append(G("meadow", "momo", "What goes on first? Undies or shoes?", ["1f45f", "1fa72"], 1, "pip", "Undies first! Not on my head!"))
    S.append(G("meadow", "bubbs", "What goes on our feet before our shoes?", ["1f9e6", "1f455", "1f456"], 0, "tuck", "Socks. Always socks first."))
    S.append(G("meadow", "pip", "Which one has a tag at the back?", ["1f455", "1f9e6", "1f3c0"], 0, "momo", "The t-shirt! Tag at the back!"))

    # ---------- chapter 5: the jacket flip trick (Tuck's favourite)
    T("sunset",
      ("tuck", "Brrr. It's getting cold. I want my jacket. But jackets are tricky.", "1f9e5"),
      ("momo", "I know a magic trick! It's called the jacket flip!"),
      ("pip", "A magic trick? Peep! Show me show me show me!", None, "jump"))
    S.append(Steps("sunset", [
        dict(items=[I("1f9e5", 620, 450, 380, "bob")], label="Step 1: Jacket on the floor", lines=[("momo", "Step one. Lay your jacket on the floor, open, with the inside facing up.")]),
        dict(items=[I("1f9e5", 620, 500, 340, "bob"), I("1f9b6", 620, 170, 170, "bob")], label="Step 2: Hood by your toes",
             lines=[("momo", "Step two. Stand at the top, so the hood is by your toes. It looks upside down. That's okay!"), ("tuck", "Upside down. Like me when I fall over.", "laugh")]),
        dict(items=[I("1f9e5", 620, 470, 340, "bob"), I("1f450", 620, 230, 210, "updown")], label="Step 3: Arms in the sleeves",
             lines=[("momo", "Step three. Bend down, and push your arms into the sleeves.")]),
        dict(items=[I("1f9e5", 620, 420, 360, "flip")], label="Step 4: Flip it over your head!",
             lines=[("momo", "Step four. Lift your arms up, and flip it over your head. Whoosh!", "slide"), ("pip", "Wow! Magic!", "jump")]),
        dict(items=[I("1f9e5", 620, 420, 360, "bob"), I("fx:sp4", 620, 420, 320, "sparkle")], label="Step 5: Zip it up!",
             lines=[("momo", "Step five. Your jacket is on! Now zip it up. Zzzzip!", "pop"), ("tuck", "I did it. Warm and snug. Like a shell.")]),
    ], teacher="momo", col="#ff6fa5"))
    S.append(Song("The Jacket Flip Song", "sunset", 100, FRERE, FRERE_CH,
                  [dict(move="sway", feat="1f9e5", lines=[("momo", "Jack-et down now"), ("all", "on the floor now"), ("momo", "hood by toes"), ("all", "arms go in"),
                                                          ("momo", "lift it up and o-ver"), ("all", "flip it on your back now"), ("all", "zip it up"), ("all", "warm and snug")]),
                   dict(move="jump", feat="1f9e5", lines=[("tuck", "Jack-et down now"), ("all", "on the floor now"), ("tuck", "hood by toes"), ("all", "arms go in"),
                                                          ("tuck", "lift it up and o-ver"), ("all", "flip it on your back now"), ("all", "zip it up"), ("all", "*clap *clap *clap")])],
                  tr=5, gap=4, lead_col="#ff6fa5", intro_say=("momo", "The jacket flip song!"), groove=True))
    S.append(G("sunset", "pip", "Which one do we wear when it's cold outside?", ["1f9e5", "1fa72", "1f31e"], 0, "momo", "A warm jacket!"))
    S.append(G("sunset", "bubbs", "Where does the hood go when the jacket is on the floor?", ["1f9b6", "1f3c0", "1f4da"], 0, "tuck", "By your toes. Then flip!"))

    # ---------- chapter 6: tidy up (slow and steady Tuck)
    T("playroom",
      ("bubbs", "Oh my! Look at the playroom! Toys everywhere!", "1f9f8"),
      ("pip", "I played with everything. All at once. Peep!", None, "laugh"),
      ("tuck", "I'll help. Slow and steady. One toy at a time."))
    S.append(Steps("playroom", [
        dict(items=[I("1f9f8", 380, 240, 170, "bob"), I("1f9e9", 860, 260, 150, "bob"), I("1f697", 420, 600, 160, "bob"), I("1f4da", 850, 600, 160, "bob"),
                    I("1f58d", 620, 220, 130, "bob"), I("1f3c0", 620, 640, 140, "bob")],
             label="What a mess!", lines=[("tuck", "First, we find a basket and a box for our toys.")]),
        dict(items=[I("1f9fa", 620, 470, 300, "bob"), I("1f9f8", 380, 240, 170, "away"), I("1f3c0", 860, 260, 150, "away", .4)],
             label="Step 1: Soft toys in the basket", lines=[("tuck", "Step one. Teddies and balls go in the basket. Plop. Plop."), ("momo", "Bye bye, teddy!")]),
        dict(items=[I("1f4e6", 620, 470, 300, "bob"), I("1f697", 380, 260, 170, "away"), I("1f9e9", 860, 260, 150, "away", .4), I("1f58d", 620, 200, 130, "away", .8)],
             label="Step 2: Cars, puzzles and crayons", lines=[("tuck", "Step two. Cars, puzzles and crayons go in the box.")]),
        dict(items=[I("1f4da", 620, 420, 320, "in")], label="Step 3: Books on the shelf", lines=[("tuck", "Step three. Books go back on the shelf, nice and neat.")]),
        dict(items=[I("1f60a", 620, 420, 300, "bob"), I("fx:sp5", 620, 420, 320, "sparkle")], label="All tidy!",
             lines=[("tuck", "All tidy. Slow and steady.", "pop"), ("pip", "Tuck! That's the tidiest room ever!", "jump")]),
    ], teacher="tuck", col="#3fae4a"))
    S.append(Song("Let's All Tidy Up", "playroom", 112, MARY, MARY_CH,
                  [tidy("tuck", "Let's all tid-y up our toys", "up our toys", "put them all a-way", "1f9fa"),
                   tidy("momo", "Put the ted-dy in the box", "in the box", "now it's nice and neat", "1f9f8"),
                   tidy("pip", "Books go back up on the shelf", "on the shelf", "now our room is clean", "1f4da")],
                  tr=4, gap=4, lead_col="#3fae4a", intro_say=("tuck", "Let's all tidy up."), groove=True))
    S.append(G("playroom", "momo", "Where does the teddy go?", ["1f9fa", "1f6b0", "1f9e5"], 0, "pip", "In the basket!"))
    S.append(G("playroom", "tuck", "Where do the books go?", ["t:shelf", "t:floor"], 0, "bubbs", "On the shelf! Nice and neat!"))

    # ---------- chapter 7: Tuck makes a sandwich (finally!)
    T("playroom",
      ("tuck", "All this tidying... made me very hungry. Can I please learn to make a sandwich?", "1f96a"),
      ("momo", "Yes, Tuck! You've waited all day! First, wash your hands!", "1f9fc"),
      ("tuck", "Already done. Twenty seconds. Bye bye, germs."),
      ("bubbs", "And always ask a grown-up to help you in the kitchen.", "1f37d"))
    S.append(Steps("playroom", [
        dict(items=[I("1f37d", 620, 470, 360, "bob"), I("1f35e", 450, 330, 200, "in"), I("1f35e", 790, 330, 200, "in", .3)], label="Step 1: Two slices of bread",
             lines=[("tuck", "Step one. Put two slices of bread on a plate. One... two.")]),
        dict(items=[I("1f35e", 620, 430, 300, "bob"), I("1f9c8", 850, 280, 180, "wiggle"), I("1f944", 620, 330, 200, "side")], label="Step 2: Spread the butter",
             lines=[("tuck", "Step two. Spread some butter on the bread. Smooth... and slow."), ("pip", "Spread it everywhere, Tuck!")]),
        dict(items=[I("1f35e", 620, 430, 300, "bob"), I("1f353", 860, 280, 170, "wiggle"), I("1f944", 620, 330, 200, "scrub")], label="Step 3: Add the jam",
             lines=[("tuck", "Step three. Add some yummy strawberry jam.", "pop")]),
        dict(items=[I("1f96a", 620, 420, 340, "in")], label="Step 4: Bread on top", lines=[("tuck", "Step four. Put the other slice of bread on top. Squish!", "pop")]),
        dict(items=[I("1f96a", 620, 420, 340, "bob"), I("fx:sp6", 620, 420, 320, "sparkle")], label="Ta da! A sandwich!",
             lines=[("tuck", "I made a sandwich. All by myself. This is the best day of my life.", "jump"), ("all", "Hooray, Tuck!", "laugh"),
                    ("tuck", "Would anyone like some? No? Good. Munch munch munch.", "laugh")]),
    ], teacher="tuck", col="#3fae4a"))
    S.append(Song("The Sandwich Song", "playroom", 112, MARY, MARY_CH,
                  [tidy("tuck", "Spread the but-ter on the bread", "on the bread", "nice and smooth-ly now", "1f9c8"),
                   tidy("momo", "Add the yum-my stick-y jam", "stick-y jam", "yum-my yum-my yum", "1f353"),
                   tidy("all", "Put the oth-er bread on top", "bread on top", "time to have a bite", "1f96a")],
                  tr=4, gap=4, lead_col="#3fae4a", intro_say=("tuck", "The sandwich song."), groove=True))
    S.append(G("playroom", "pip", "What do we put on the bread first?", ["1f9c8", "1f45f", "1f9e6"], 0, "tuck", "Butter. Smooth and slow."))
    S.append(G("playroom", "momo", "What did Tuck make?", ["1f96a", "1f9e5", "1f697"], 0, "tuck", "A sandwich. My sandwich."))

    # ---------- chapter 8: sneezes and noses
    T("meadow",
      ("pip", "Ah... ah... ah... CHOO!", "1f927", "honk"),
      ("momo", "Bless you, Pip! But when we sneeze, germs fly everywhere!", "1f9a0"),
      ("bubbs", "Let's learn what to do when we sneeze or cough, and how to blow our nose."))
    S.append(Steps("meadow", [
        dict(items=[I("1f927", 620, 420, 320, "wiggle")], label="Uh oh, a sneeze is coming!", lines=[("bubbs", "When you feel a sneeze or a cough coming...")]),
        dict(items=[I("1f4aa", 620, 420, 320, "bob")], label="Step 1: Use your elbow", lines=[("bubbs", "Step one. Sneeze or cough into your elbow, like a vampire! Ah choo!", "honk"),
                                                                                           ("pip", "Ha ha! Like a vampire!", "laugh")]),
        dict(items=[I("1f9fb", 620, 420, 300, "bob")], label="Step 2: Get a tissue", lines=[("bubbs", "Step two. For a runny nose, get a tissue.")]),
        dict(items=[I("1f9fb", 620, 420, 300, "wiggle"), I("1f4a8" if False else "fx:bub7", 620, 380, 200, "bubbles")], label="Step 3: Blow gently",
             lines=[("bubbs", "Step three. Hold the tissue on your nose, and blow gently. Honk!", "honk")]),
        dict(items=[I("1f5d1", 620, 440, 300, "bob"), I("1f9fb", 620, 200, 160, "away")], label="Step 4: In the bin", lines=[("bubbs", "Step four. Throw the tissue in the bin.")]),
        dict(items=[I("1f9fc", 620, 420, 280, "wiggle"), I("fx:bub8", 620, 420, 300, "bubbles")], label="Step 5: Wash your hands!",
             lines=[("bubbs", "Step five. Wash your hands! You know how. Bubbles!", "pop")]),
    ], teacher="bubbs", col="#35b8f0"))
    S.append(Song("Ah Choo! Use Your Elbow", "meadow", 108, FRERE, FRERE_CH,
                  [dict(move="clap", feat=["1f927", "1f4aa"], lines=[("pip", "If you sneeze now"), ("all", "if you cough now"), ("pip", "use your arm"), ("all", "el-bow up"),
                                                                    ("bubbs", "catch it in a tis-sue"), ("all", "throw it in the bin now"), ("all", "wash your hands"), ("all", "*pop *pop *pop")]),
                   dict(move="jump", feat=["1f9fb", "1f9fc"], lines=[("momo", "Blow your nose now"), ("all", "gen-tly gen-tly"), ("momo", "blow it out"), ("all", "nice and soft"),
                                                                    ("bubbs", "tis-sue in the rub-bish"), ("all", "wash your hands with bub-bles"), ("all", "all clean now"), ("all", "*clap *clap *clap")])],
                  tr=5, gap=4, lead_col="#35b8f0", intro_say=("pip", "Ah choo!"), groove=True))
    S.append(G("meadow", "momo", "Where do we sneeze? Into our...", ["1f4aa", "1f45f", "1f9f8"], 0, "pip", "Our elbow! Ah choo!"))
    S.append(G("meadow", "tuck", "Where does the used tissue go?", ["1f5d1", "1f9fa", "1f6cf"], 0, "bubbs", "In the bin!"))

    # ---------- chapter 9: crossing the road safely
    T("road",
      ("momo", "Let's go to the park! But first, we have to cross the road.", "1f6a6"),
      ("pip", "I'll run across super fast! Peep!", None, "jump"),
      ("bubbs", "Stop, Pip! Never run across the road. Cars are big and fast. Let's learn to cross safely.", "1f6d1"))
    S.append(Steps("road", [
        dict(items=[I("1f91d", 620, 420, 300, "bob")], label="Step 1: Hold a grown-up's hand", lines=[("bubbs", "Step one. Always hold a grown-up's hand.")]),
        dict(items=[I("1f6d1", 620, 420, 300, "bob")], label="Step 2: Stop at the edge", lines=[("bubbs", "Step two. Stop at the edge of the footpath.")]),
        dict(items=[I("1f440", 620, 420, 280, "side")], label="Step 3: Look both ways", lines=[("bubbs", "Step three. Look one way, look the other way, and look again!")]),
        dict(items=[I("1f442", 620, 420, 280, "wiggle")], label="Step 4: Listen for cars", lines=[("bubbs", "Step four. Listen. Can you hear any cars? Shh...")]),
        dict(items=[I("1f6a6", 620, 420, 300, "bob")], label="Step 5: Wait for the green man", lines=[("bubbs", "Step five. If there's a crossing, wait for the green man.")]),
        dict(items=[I("1f6b8", 620, 420, 300, "in"), I("fx:sp7", 620, 420, 300, "sparkle")], label="Step 6: Walk, don't run!",
             lines=[("bubbs", "Step six. When it's all clear, walk across. Don't run!", "pop"), ("pip", "Walk, walk, walk. We made it! Safe!", "jump")]),
    ], teacher="bubbs", col="#35b8f0"))
    S.append(Song("Stop, Look and Listen", "road", 108, MARY, MARY_CH,
                  [tidy("bubbs", "Stop and look and lis-ten too", "lis-ten too", "hold a grown-up's hand", "1f6d1"),
                   tidy("momo", "Look one way then look a-gain", "look a-gain", "is the road all clear", "1f440"),
                   tidy("all", "Walk a-cross don't run a-cross", "walk don't run", "safe-ly cross the street", "1f6b8")],
                  tr=4, gap=4, lead_col="#1c7ed6", intro_say=("bubbs", "Stop, look and listen!"), groove=True))
    S.append(G("road", "pip", "Whose hand do we hold when we cross the road?", ["t:grown-up", "t:nobody"], 0, "momo", "A grown-up's hand!"))
    S.append(G("road", "tuck", "Do we run or walk across the road?", ["1f6b8", "1f3c3"], 0, "pip", "We walk! I learned my lesson. Peep."))

    # ---------- practice round: hands and teeth
    T("meadow",
      ("momo", "Practice time! Let's do hand washing and tooth brushing one more time, super quick!", "1f9fc"),
      ("pip", "I know all the steps! Peep!", None, "jump"))
    S.append(Steps("playroom", [
        dict(items=[I("1f6b0", 620, 240, 240, "bob"), I("fx:drops5", 620, 240, 200, "drops"), I("1f932", 620, 610, 260, "bob")], label="Wet", lines=[("all", "Wet your hands!")]),
        dict(items=[I("1f9fc", 620, 420, 280, "wiggle")], label="Soap", lines=[("all", "Add some soap!")]),
        dict(items=[I("fx:bub9", 620, 420, 320, "bubbles"), I("1f932", 620, 420, 330, "scrub")], label="Scrub for 20 seconds", lines=[("all", "Scrub, scrub, scrub! Fronts, backs, fingers, thumbs!")]),
        dict(items=[I("1f6b0", 620, 230, 240, "bob"), I("fx:drops6", 620, 230, 200, "drops"), I("1f932", 620, 610, 260, "side")], label="Rinse", lines=[("all", "Rinse!")]),
        dict(items=[I("1f9fb", 620, 420, 280, "wiggle"), I("fx:sp8", 620, 420, 300, "sparkle")], label="Dry", lines=[("all", "Dry! All clean!", "pop")]),
        dict(items=[I("1faa5", 620, 420, 300, "side"), I("1f9b7", 620, 250, 180, "bob")], label="Brush top and bottom", lines=[("all", "Brush your teeth! Top and bottom!")]),
        dict(items=[I("1f601", 620, 420, 300, "bob"), I("1faa5", 620, 460, 200, "scrub")], label="Little circles", lines=[("all", "Little circles on the front!")]),
        dict(items=[I("1f601", 620, 420, 340, "bob"), I("fx:sp9", 620, 420, 320, "sparkle")], label="Spit, rinse, smile!", lines=[("all", "Spit, rinse, and smile!", "pop")]),
    ], teacher="pip", col="#f5a800"))
    S.append(Song("Wash Your Hands... Faster!", "playroom", 124, ROW, ROW_CH,
                  [washverse("all", "Wash wash wash your hands", "with the soap and foam", "scrub-a-dub scrub-a-dub scrub-a-dub scrub-a-dub", "germs go down the drain", ["1f9fc", "1fae7"]),
                   washverse("all", "Dry dry dry your hands", "with a tow-el now", "pat-a-pat pat-a-pat pat-a-pat pat-a-pat", "now they're nice and clean", ["1f9fb", "2728"])],
                  tr=2, gap=4, lead_col="#35b8f0", groove=True))
    S.append(Song("Brush Your Teeth... Faster!", "playroom", 124, FRERE, FRERE_CH,
                  [dict(move="clap", feat=["1faa5", "1f9b7"], lines=[("all", "Brush your teeth now"), ("all", "brush your teeth now"), ("all", "up and down"), ("all", "round and round"),
                                                                    ("all", "brush-ing all the top teeth"), ("all", "brush the ones at bot-tom"), ("all", "spit and rinse"), ("all", "spar-kly smile")])],
                  tr=5, gap=4, lead_col="#ff6fa5", groove=True))

    # ---------- chapter 10: bedtime routine
    T("night",
      ("bubbs", "Look, the moon is out. It's almost bedtime.", "1f319"),
      ("tuck", "Bedtime. My favourite time. After sandwich time.", None, "laugh"),
      ("momo", "Big kids have a bedtime routine. Let's do it together!"))
    S.append(Steps("night", [
        dict(items=[I("1f6c1", 620, 430, 330, "bob"), I("fx:bub10", 620, 380, 300, "bubbles")], label="Step 1: Bath time", lines=[("momo", "Step one. Bath time! Splish splash, wash away the day.")]),
        dict(items=[I("1f455", 620, 420, 320, "bob")], label="Step 2: Pyjamas on", lines=[("momo", "Step two. Put on your cosy pyjamas.")]),
        dict(items=[I("1faa5", 620, 420, 300, "side"), I("1f9b7", 620, 250, 180, "bob")], label="Step 3: Brush your teeth", lines=[("momo", "Step three. Brush your teeth. You know how!")]),
        dict(items=[I("1f6bd", 620, 420, 280, "bob")], label="Step 4: Toilet and wash hands", lines=[("momo", "Step four. Go to the toilet, and wash your hands.")]),
        dict(items=[I("1f4d6", 620, 420, 320, "bob")], label="Step 5: A bedtime story", lines=[("momo", "Step five. Pick a book, and snuggle up for a story.")]),
        dict(items=[I("1f6cf", 620, 470, 340, "bob"), I("1f9f8", 760, 330, 160, "bob"), I("1f4a4", 450, 250, 160, "wiggle")], label="Step 6: Snuggle and sleep",
             lines=[("momo", "Step six. Hug your teddy, close your eyes, and sleep tight."), ("tuck", "Zzz... Zzz...", "laugh")]),
    ], teacher="momo", col="#7a5cff"))
    S.append(Song("The Bedtime Song", "night", 84, TWINKLE, TWINKLE_CH,
                  [dict(mode="twinkle", lines=[("momo", "Bath-time splash-y bub-bles pop"), ("momo", "pyj-a-mas on soft and warm"), ("all", "brush your teeth and wash your face"),
                                               ("all", "pick a sto-ry find your place"), ("momo", "snug-gle ted-dy close your eyes"), ("all", "sleep un-til the sun-ny skies")]),
                   dict(mode="twinkle", lines=[("bubbs", "Twin-kle twin-kle moon so bright"), ("bubbs", "shin-ing soft-ly through the night"), ("all", "close your eyes and have a rest"),
                                               ("all", "dream of all you love the best"), ("bubbs", "twin-kle twin-kle lit-tle star"), ("all", "night night friends from near and far")])],
                  soft=True, lead_col="#7a5cff", intro_say=("momo", "The bedtime song.")))
    S.append(G("night", "pip", "What do we read before bed?", ["1f4d6", "1f3c0", "1f45f"], 0, "momo", "A bedtime story!"))
    S.append(G("night", "bubbs", "What do we hug when we go to sleep?", ["1f9f8", "1f9fc", "1f6a6"], 0, "tuck", "My teddy. Zzz."))

    # ---------- chapter 11: using the toilet
    T("playroom",
      ("pip", "Uh oh. I need to go to the toilet! Peep!", "1f6bd", "jump"),
      ("bubbs", "Big kids can use the toilet all by themselves. Let's learn the steps!"),
      ("tuck", "Don't wait too long, Pip. Go when you feel it.", None, "laugh"))
    S.append(Steps("playroom", [
        dict(items=[I("1f6bd", 620, 430, 320, "bob")], label="Step 1: Go when you feel it", lines=[("bubbs", "Step one. When you feel like you need to go, go to the toilet straight away.")]),
        dict(items=[I("1f456", 620, 420, 300, "updown")], label="Step 2: Pants down", lines=[("bubbs", "Step two. Pull your pants and undies down.")]),
        dict(items=[I("1f6bd", 620, 430, 320, "bob")], label="Step 3: Sit and go", lines=[("bubbs", "Step three. Sit on the toilet, and do your wee or poo. Take your time.")]),
        dict(items=[I("1f9fb", 620, 420, 280, "wiggle")], label="Step 4: Wipe front to back", lines=[("bubbs", "Step four. Wipe with toilet paper, from front to back.")]),
        dict(items=[I("1f6bd", 620, 430, 300, "wiggle"), I("fx:bub11", 620, 380, 240, "bubbles")], label="Step 5: Flush!", lines=[("bubbs", "Step five. Close the lid and flush! Whoosh!", "slide")]),
        dict(items=[I("1f456", 620, 420, 300, "updown")], label="Step 6: Pants up", lines=[("bubbs", "Step six. Pull your undies and pants back up.")]),
        dict(items=[I("1f9fc", 620, 420, 280, "wiggle"), I("fx:bub12", 620, 420, 300, "bubbles")], label="Step 7: Wash your hands!",
             lines=[("bubbs", "Step seven. And always wash your hands!", "pop"), ("pip", "I did it! I'm a big kid! Peep peep hooray!", "jump")]),
    ], teacher="bubbs", col="#35b8f0"))
    S.append(Song("The Toilet Song", "playroom", 108, FRERE, FRERE_CH,
                  [dict(move="clap", feat="1f6bd", lines=[("pip", "Need the toi-let"), ("all", "need the toi-let"), ("pip", "go right now"), ("all", "go right now"),
                                                          ("bubbs", "pants down sit and go now"), ("all", "wipe and flush the toi-let"), ("all", "pants back up"), ("all", "wash your hands")]),
                   dict(move="jump", feat="1f9fc", lines=[("all", "Need the toi-let"), ("all", "need the toi-let"), ("all", "go right now"), ("all", "go right now"),
                                                          ("all", "pants down sit and go now"), ("all", "wipe and flush the toi-let"), ("all", "pants back up"), ("all", "*clap *clap *clap")])],
                  tr=5, gap=4, lead_col="#35b8f0", intro_say=("pip", "The toilet song!"), groove=True))
    S.append(G("playroom", "momo", "What do we do after we flush?", ["1f9fc", "1f3c0", "1f4da"], 0, "pip", "Wash our hands!"))

    # ---------- chapter 12: pour a drink of water
    T("playroom",
      ("momo", "Phew, I'm thirsty! Let's learn to pour our own drink of water.", "1f964"),
      ("tuck", "Carefully. Slow and steady. So it doesn't spill."))
    S.append(Steps("playroom", [
        dict(items=[I("1f964", 620, 430, 300, "bob")], label="Step 1: Cup on the table", lines=[("momo", "Step one. Put your cup on the table. Not in the air!")]),
        dict(items=[I("1fad7", 450, 330, 260, "bob"), I("1f964", 760, 470, 250, "bob")], label="Step 2: Hold with two hands", lines=[("momo", "Step two. Hold the jug with two hands.")]),
        dict(items=[I("1fad7", 520, 300, 260, "wiggle"), I("fx:dr7", 640, 330, 140, "drops"), I("1f964", 700, 520, 250, "bob")], label="Step 3: Pour slowly",
             lines=[("momo", "Step three. Tip it slowly, slowly. Glug glug glug.")]),
        dict(items=[I("1f964", 620, 430, 300, "bob"), I("1f6d1", 860, 250, 150, "bob")], label="Step 4: Stop before the top", lines=[("momo", "Step four. Stop before it gets to the top!")]),
        dict(items=[I("1f964", 620, 430, 300, "bob"), I("fx:sp10", 620, 420, 300, "sparkle")], label="Cheers!", lines=[("momo", "Now drink up. Cheers!", "pop"), ("pip", "Cheers! Slurp!", "laugh")]),
    ], teacher="momo", col="#ff6fa5"))
    S.append(G("playroom", "pip", "How many hands do we use to hold the jug?", ["t:2", "t:0"], 0, "tuck", "Two hands. No spills."))

    # ---------- chapter 13: please, thank you and sharing
    T("meadow",
      ("bubbs", "One more big kid thing. Being kind! Big kids use magic words.", "2728"),
      ("pip", "Magic words? Like abracadabra?", None, "laugh"),
      ("momo", "Even better! Please, and thank you!", "1f64f"))
    S.append(Steps("meadow", [
        dict(items=[I("1f64f", 620, 420, 300, "bob")], label="Say please", lines=[("momo", "When you want something, say please. Can I have a turn, please?"), ("pip", "Can I have a cookie, please?")]),
        dict(items=[I("1f381", 620, 420, 300, "wiggle")], label="Say thank you", lines=[("bubbs", "When someone gives you something, say thank you!"), ("pip", "Thank you, Bubbs!")]),
        dict(items=[I("1f9f8", 470, 420, 240, "bob"), I("1f91d", 780, 420, 240, "bob")], label="Take turns and share", lines=[("tuck", "And we share our toys, and take turns. Your turn, then my turn.")]),
        dict(items=[I("1f917", 620, 420, 300, "bob"), I("fx:sp11", 620, 420, 300, "sparkle")], label="Be kind!", lines=[("momo", "And give your friends a big hug! Being kind is the biggest big kid thing of all.", "pop")]),
    ], teacher="momo", col="#ff6fa5"))
    S.append(Song("Please and Thank You", "meadow", 112, MARY, MARY_CH,
                  [tidy("momo", "When I want a turn I say", "please please please", "may I have a turn", "1f64f"),
                   tidy("pip", "When you give me some-thing nice", "some-thing nice", "I say thank you friend", "1f381"),
                   tidy("all", "We can share and take our turns", "take our turns", "that's the big kid way", "1f91d")],
                  tr=4, gap=4, lead_col="#e64980", intro_say=("momo", "Please and thank you!"), groove=True))
    S.append(G("meadow", "tuck", "What do we say when someone gives us a present?", ["t:thank you", "t:mine!"], 0, "pip", "Thank you!"))

    # ---------- practice round: getting dressed and the jacket flip
    T("meadow", ("pip", "Let's practise getting dressed and the jacket flip one more time!", "1f455", "jump"))
    S.append(Steps("meadow", [
        dict(items=[I("1fa72", 620, 420, 300, "bob")], label="Undies", lines=[("all", "Undies!")]),
        dict(items=[I("1f456", 620, 420, 320, "in")], label="Pants", lines=[("all", "Pants!")]),
        dict(items=[I("1f455", 620, 420, 320, "bob")], label="T-shirt", lines=[("all", "T-shirt! Tag at the back!")]),
        dict(items=[I("1f9e6", 620, 420, 300, "wiggle")], label="Socks", lines=[("all", "Socks!")]),
        dict(items=[I("1f45f", 470, 430, 240, "bob"), I("1f45f", 780, 430, 240, "bob")], label="Shoes", lines=[("all", "Shoes! Toes are kissing!")]),
        dict(items=[I("1f9e5", 620, 470, 340, "bob"), I("1f9b6", 620, 170, 160, "bob")], label="Jacket on the floor", lines=[("all", "Jacket on the floor, hood by our toes!")]),
        dict(items=[I("1f9e5", 620, 420, 360, "flip")], label="Flip!", lines=[("all", "Arms in, and flip! Whoosh!", "slide")]),
        dict(items=[I("1f9e5", 620, 420, 340, "bob"), I("fx:sp12", 620, 420, 320, "sparkle")], label="Zip!", lines=[("all", "Zip it up! Ready to go!", "pop")]),
    ], teacher="pip", col="#f5a800"))
    S.append(Song("The Jacket Flip... Faster!", "meadow", 124, FRERE, FRERE_CH,
                  [dict(move="jump", feat="1f9e5", lines=[("all", "Jack-et down now"), ("all", "on the floor now"), ("all", "hood by toes"), ("all", "arms go in"),
                                                          ("all", "lift it up and o-ver"), ("all", "flip it on your back now"), ("all", "zip it up"), ("all", "*clap *clap *clap")])],
                  tr=5, gap=4, lead_col="#ff6fa5", groove=True))
    S.append(Song("Let's All Tidy Up, Again!", "playroom", 124, MARY, MARY_CH,
                  [tidy("all", "Let's all tid-y up our toys", "up our toys", "put them all a-way", "1f9fa"),
                   tidy("all", "Books go back up on the shelf", "on the shelf", "now our room is clean", "1f4da")],
                  tr=4, gap=4, lead_col="#3fae4a", groove=True))

    # ---------- brush along: a real two-minute brushing timer
    T("playroom",
      ("momo", "Now let's brush our teeth for two whole minutes, together! Get your toothbrush!", "1faa5"),
      ("bubbs", "We'll brush four parts of our mouth, thirty seconds each. Ready? Go!"))
    S.append(Steps("playroom", [
        dict(items=[I("1f9b7", 470, 300, 200, "bob"), I("1faa5", 470, 470, 230, "side"), I("23f1", 900, 250, 160, "wiggle")], label="Top left teeth", pause=22,
             lines=[("momo", "Brush the top teeth on this side. Swish, swish, swish. Keep going!")]),
        dict(items=[I("1f9b7", 770, 300, 200, "bob"), I("1faa5", 770, 470, 230, "side"), I("23f1", 340, 250, 160, "wiggle")], label="Top right teeth", pause=22,
             lines=[("momo", "Now the top teeth on the other side. Little circles!")]),
        dict(items=[I("1f9b7", 470, 560, 200, "bob"), I("1faa5", 470, 380, 230, "side"), I("23f1", 900, 250, 160, "wiggle")], label="Bottom left teeth", pause=22,
             lines=[("momo", "Now the bottom teeth on this side. Brush, brush, brush!")]),
        dict(items=[I("1f9b7", 770, 560, 200, "bob"), I("1faa5", 770, 380, 230, "side"), I("23f1", 340, 250, 160, "wiggle")], label="Bottom right teeth", pause=22,
             lines=[("momo", "Last part! The bottom teeth on the other side. Almost done!")]),
        dict(items=[I("1f601", 620, 420, 340, "bob"), I("fx:sp13", 620, 420, 320, "sparkle")], label="Two minutes! All done!",
             lines=[("momo", "Two minutes! You did it! Spit, rinse, and show me your sparkly smile!", "pop"), ("all", "Hooray!", "laugh")]),
    ], teacher="momo", col="#ff6fa5"))

    # ---------- big kid song medley
    T("meadow",
      ("pip", "Let's sing all our big kid songs, super fast! Peep peep!", "1f3b5", "jump"),
      ("tuck", "Super fast? Oh no.", None, "laugh"))
    S.append(Song("The Bunny Ears Song (Super Fast!)", "meadow", 132, FRERE, FRERE_CH, ep5.bunny(), tr=5, gap=4, lead_col="#ff6fa5", groove=True))
    S.append(Song("Brush Your Teeth (Super Fast!)", "playroom", 136, FRERE, FRERE_CH,
                  [dict(move="jump", feat=["1f31e", "1f319"], lines=[("all", "Ev-ery mor-ning"), ("all", "ev-ery night time"), ("all", "two min-utes"), ("all", "twice a day"),
                                                                    ("all", "brush the front and back teeth"), ("all", "brush your tongue and gums too"), ("all", "spit and rinse"), ("all", "*clap *clap *clap")])],
                  tr=5, gap=4, lead_col="#ff6fa5", groove=True))
    S.append(Song("Stop, Look and Listen (Again!)", "road", 120, MARY, MARY_CH,
                  [tidy("all", "Stop and look and lis-ten too", "lis-ten too", "hold a grown-up's hand", "1f6d1"),
                   tidy("all", "Walk a-cross don't run a-cross", "walk don't run", "safe-ly cross the street", "1f6b8")],
                  tr=4, gap=4, lead_col="#1c7ed6", groove=True))
    S.append(Song("The Sandwich Song (Again!)", "playroom", 124, MARY, MARY_CH,
                  [tidy("all", "Spread the but-ter on the bread", "on the bread", "nice and smooth-ly now", "1f9c8"),
                   tidy("all", "Put the oth-er bread on top", "bread on top", "time to have a bite", "1f96a")],
                  tr=4, gap=4, lead_col="#3fae4a", groove=True))
    S.append(Song("Please and Thank You (Again!)", "meadow", 124, MARY, MARY_CH,
                  [tidy("all", "We can share and take our turns", "take our turns", "that's the big kid way", "1f91d")],
                  tr=4, gap=4, lead_col="#e64980", groove=True))
    S.append(Song("Head, Shoulders... Super Fast!", "meadow", 156, HEAD, HEAD_CH, [head("momo"), head()], lead_col="#e03131", groove=True))

    # ---------- the big kid morning routine
    T("meadow",
      ("bubbs", "Now let's put it all together! The big kid morning routine!", "1f31e"),
      ("momo", "From waking up, all the way to going outside to play!"))
    S.append(Steps("meadow", [
        dict(items=[I("1f31e", 620, 420, 300, "bob")], label="1. Wake up and stretch!", lines=[("bubbs", "Wake up, and give a big stretch! Good morning!", "boing")]),
        dict(items=[I("1f6bd", 620, 420, 280, "bob")], label="2. Toilet", lines=[("pip", "Go to the toilet!")]),
        dict(items=[I("1f9fc", 620, 420, 280, "wiggle"), I("fx:bub13", 620, 420, 300, "bubbles")], label="3. Wash hands", lines=[("momo", "Wash your hands with bubbles!")]),
        dict(items=[I("1f455", 470, 420, 240, "bob"), I("1f456", 780, 420, 240, "bob")], label="4. Get dressed", lines=[("pip", "Get dressed. Undies first, not on your head!", "laugh")]),
        dict(items=[I("1f95e", 620, 420, 300, "bob")], label="5. Breakfast", lines=[("tuck", "Eat a yummy breakfast. My favourite part.")]),
        dict(items=[I("1faa5", 620, 420, 300, "side")], label="6. Brush teeth", lines=[("momo", "Brush your teeth for two minutes!")]),
        dict(items=[I("1f45f", 470, 430, 240, "bob"), I("1f45f", 780, 430, 240, "bob")], label="7. Shoes on", lines=[("momo", "Shoes on, and tie them with bunny ears!")]),
        dict(items=[I("1f9e5", 620, 420, 340, "flip")], label="8. Jacket flip!", lines=[("tuck", "Jacket flip, if it's cold. Whoosh.", "slide")]),
        dict(items=[I("1f3c3", 620, 420, 320, "in"), I("fx:sp14", 620, 420, 300, "sparkle")], label="9. Ready to go!", lines=[("all", "Ready to go! Hooray!", "pop")]),
    ], teacher="bubbs", col="#35b8f0"))
    S.append(G("meadow", "pip", "What do we do first in the morning?", ["1f31e", "1f6cf", "1f4d6"], 0, "momo", "Wake up and stretch!"))
    S.append(G("meadow", "momo", "What do we eat in the morning?", ["1f95e", "1f6c1", "1f9e5"], 0, "tuck", "Breakfast. Pancakes, please."))
    S.append(G("meadow", "tuck", "What goes on last, before we go outside?", ["1f9e5", "1fa72", "1f9e6"], 0, "pip", "The jacket! Flip!"))
    S.append(Song("If You're Ready for the Morning (Again!)", "meadow", 130, HAPPY, HAPPY_CH,
                  [morning("all", "pants go on", "clap", "clap", "1f456"), morning("all", "shirt goes on", "pop", "jump", "1f455"),
                   morning("all", "socks go on", "boing", "wiggle", "1f9e6"), morning("all", "shoes go on", "stomp", "jump", "1f45f")],
                  gap=4, lead_col="#f5a800", groove=True))
    S += ep5.episode()[27:31]

    # ---------- big kid recap
    T("meadow",
      ("bubbs", "Wow! Look at all the big kid things we learned today!", "2b50"),
      ("momo", "We tied our shoes with bunny ears!", "1f45f"),
      ("pip", "We washed our hands with bubbles!", "1fae7"),
      ("tuck", "We brushed our teeth. And my smile.", "1faa5", "laugh"),
      ("pip", "We got dressed, and my undies weren't on my head!", "1f455", "laugh"),
      ("momo", "We did the jacket flip, and we tidied up the playroom!", "1f9e5"),
      ("tuck", "I made a sandwich. Best day ever.", "1f96a", "laugh"),
      ("bubbs", "And we learned to sneeze into our elbow, cross the road safely, and get ready for bed!"),
      ("bubbs", "Let's play the big kid quiz!"))
    S.append(G("meadow", "pip", "What do we use to tie our shoes? Bunny...", ["t:ears", "t:feet"], 0, "momo", "Bunny ears!"))
    S.append(G("meadow", "momo", "How long do we scrub our hands? Count to...", ["t:20", "t:2"], 0, "bubbs", "Twenty! Bye bye germs!"))
    S.append(G("meadow", "bubbs", "What do we brush every morning and every night?", ["1f9b7", "1f3c0", "1f45f"], 0, "pip", "Our teeth!"))
    S.append(G("meadow", "momo", "What do we do before we cross the road? Stop, look and...", ["1f442", "1f3c3"], 0, "bubbs", "Listen! Stop, look and listen!"))
    S.append(G("meadow", "pip", "Where do we sneeze?", ["1f4aa", "1f932"], 0, "momo", "Into our elbow!"))
    S.append(G("meadow", "tuck", "Which one do we flip over our heads?", ["1f9e5", "1f9e6", "1f4da"], 0, "momo", "The jacket! Whoosh!"))
    S.append(Song("If You're Ready... Super Fast!", "meadow", 140, HAPPY, HAPPY_CH,
                  [morning("all", "pants go on", "clap", "clap", "1f456"), morning("all", "shoes go on", "stomp", "jump", "1f45f"),
                   morning("all", "jack-et on", "boing", "jump", "1f9e5")], gap=4, lead_col="#f03e8c", groove=True))
    T("sunset",
      ("bubbs", "You did so well today. Every day, try one big kid thing all by yourself."),
      ("momo", "And if it's tricky, that's okay. Ask for help, and keep practising!"),
      ("tuck", "Slow and steady. That's the big kid way."),
      ("pip", "Let's sing goodbye! Peep!"))
    S.append(Song("The Goodbye Song", "sunset", 104, FRERE, FRERE_CH,
                  [dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("pip+momo", "thank you for the learn-ing"),
                               ("bubbs+tuck", "thank you for the sing-ing"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="clap"),
                   dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("all", "you're a big kid now friend"),
                               ("all", "we are proud of you friend"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="wiggle")],
                  tr=5, lead_col="#f59f00", groove=True))
    S.append(Card("sunset", "You're a Big Kid!", "More Bubbs & Friends how-tos coming soon", ("bubbs", "Bye bye, big kids! See you next time on Bubbs and Friends!")))
    return S
