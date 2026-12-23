"""Bubbs & Friends, Episode 5: Bunny Ears! How to Tie Your Shoes (a how-to episode: Momo teaches the bunny-ears method)."""
from show import Talk, Song, Game, Title, Card
from ep1 import FRERE, FRERE_CH, THEME, THEME_CH
from ep3 import HAPPY, HAPPY_CH, HEAD, HEAD_CH, head
from shoe import Lace

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep5-bunny-ears-how-to-tie-your-shoes"
EMOJI = ["1f45f", "1f9e6", "1f430", "1f422", "1f424", "1f380", "1f45e", "1f97e", "1f462", "1f9e4", "1f9e2", "1f452", "1f3c3", "2b50",
         "1f389", "1f44f", "1f9b6", "1f4ab", "1f60b", "1f36a", "1f634", "2600", "1f308", "1f3c6", "1f49c", "1f973", "1f440", "1f914", "1f327", "1f95e"]


def bunny(slow=False):
    """The Bunny Ears song, to the tune of Frere Jacques: two verses = the seven steps."""
    return [dict(move="clap", feat="1f45f", lines=[("momo", "Cross the la-ces"), ("all", "make an X shape"), ("momo", "tuck and pull"), ("all", "nice and tight"),
                                                   ("momo", "make a lit-tle bun-ny"), ("all", "make an-oth-er bun-ny"), ("all", "bun-ny ears"), ("all", "bun-ny ears")]),
            dict(move="jump", feat="1f430", lines=[("momo", "Cross the bun-nies"), ("all", "cross the bun-nies"), ("momo", "tuck one through"), ("all", "through the hole"),
                                                   ("momo", "pull the bun-ny ears tight"), ("all", "now you tied your shoe-lace"), ("all", "you did it"), ("all", "*clap *clap *clap")])]


def shoes(lead, act, h, move=None, feat=None):
    line = f"If your shoes are tied up tight-ly {act}"
    return dict(move=move, feat=feat, lines=[(lead, f"{line} *{h} *{h}"), ("all", f"{line} *{h} *{h}"),
                                             (lead, "If your shoes are tied up tight-ly then let's run and jump and play now"), ("all", f"{line} *{h} *{h}")])


def G(bg, asker, q, opts, ans, who, a, show=None):
    return Game(bg, (asker, q), opts, ans, (who, a), show)


def episode():
    S = []
    T = lambda bg, *ls: S.append(Talk(bg, list(ls)))
    S.append(Title(SHOW, 5, "Bunny Ears! How to Tie Your Shoes"))
    S.append(Song("Bubbs and Friends!", "meadow", 122, THEME + " " + THEME, THEME_CH * 2,
                  [dict(lines=[("all", "Bubbs and friends hoo-ray"), ("all", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="clap"),
                   dict(lines=[("pip+momo", "Shoe-lace day hoo-ray"), ("bubbs+tuck", "come and learn to-day"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="jump")],
                  lead_col="#35b8f0", groove=True))

    # ---------- the problem
    T("playroom",
      ("momo", "Hi friends! Look, look, look! I got brand new shoes!", "1f45f", "jump"),
      ("pip", "Ooh! They're yellow! And they have a smiley face!"),
      ("bubbs", "And they have laces. A pink lace and a blue lace. Bubbly brilliant!"),
      ("tuck", "I have shoes with laces too. But my laces are always... floppy."),
      ("tuck", "Watch. I take one step... and...", None),
      ("tuck", "Whoops! Bonk!", None, "bonk"),
      ("pip", "Tuck fell over! Are you okay?", None, "laugh"),
      ("tuck", "I'm okay. My shell is very bouncy."),
      ("bubbs", "Your laces are untied, Tuck. If we don't tie our laces, we can trip."),
      ("pip", "I can't tie mine either! I just stuff them in my shoes. Peep!", None, "laugh"),
      ("momo", "Don't worry! My mummy taught me a special way. It's called bunny ears!", "1f430"),
      ("momo", "And I'm a bunny, so I'm extra good at it. Hop hop hooray!", None, "boing"),
      ("bubbs", "Today we're going to learn how to tie our shoes. Will you learn with us? Yay!"))
    S.append(G("playroom", "bubbs", "First, what do we wear on our feet? Find the shoe!", ["1f9e2", "1f45f", "1f9e4"], 1, "momo", "The shoe! Good job!"))
    S.append(G("playroom", "pip", "And what goes on our feet before our shoes?", ["1f9e6", "1f452", "1f36a"], 0, "tuck", "Socks. Socks first. Then shoes."))
    T("playroom",
      ("momo", "Socks on. Shoes on. Now, the laces!", "1f9e6"),
      ("momo", "Here's my shoe, nice and big, so everyone can see."),
      ("bubbs", "Watch Momo, and if you have shoes with laces, you can try too!"))

    # ---------- the lesson, slowly
    S.append(Lace("playroom", [
        dict(lines=[("momo", "See my laces? A pink one on this side, and a blue one on that side."),
                    ("pip", "Pink and blue! Like Momo and Bubbs!")]),
        dict(key="x", label="Step 1: Make an X", lines=[("momo", "Step one. Hold one lace in each hand, and cross them over. Make an X!"),
                                                        ("bubbs", "X marks the spot! Can you make an X with your fingers?")]),
        dict(key=["x_under", "knot"], label="Step 2: Tuck and pull", lines=[("momo", "Step two. Tuck the pink lace under, and through the hole. Then pull! Nice and tight."),
                                                                            ("tuck", "Tuck and pull. I like that one. It has my name in it.", "laugh")]),
        dict(key="ear1", label="Step 3: One bunny ear", lines=[("momo", "Step three. Fold the pink lace into a loop. That's a bunny ear!"),
                                                               ("pip", "Boing! A bunny ear! Peep peep!", "boing")]),
        dict(key="ears", label="Step 4: Two bunny ears", lines=[("momo", "Step four. Now make a loop with the blue lace. Two bunny ears!"),
                                                                ("bubbs", "Two ears, just like Momo!")]),
        dict(key="cross_ears", label="Step 5: Cross the ears", lines=[("momo", "Step five. Cross the bunny ears over each other. Another X!")]),
        dict(key="ear_under", label="Step 6: Tuck one through", lines=[("momo", "Step six. Tuck one bunny ear under, and through the hole.")]),
        dict(key="bow", label="Step 7: Pull tight!", lines=[("momo", "Step seven. Hold both bunny ears, and pull them tight! Ta da! A bow!", "pop"),
                                                            ("tuck", "Ooh. It looks like a butterfly.")]),
    ], col="#ff6fa5"))
    T("playroom",
      ("pip", "Momo, you did it! Your shoe is tied!", "1f380", "jump"),
      ("momo", "Thank you! Let's sing the bunny ears song, so we remember every step."),
      ("bubbs", "Clap along with us!"))
    S.append(Song("The Bunny Ears Song", "playroom", 96, FRERE, FRERE_CH, bunny(), tr=5, gap=4, lead_col="#ff6fa5",
                  intro_say=("momo", "The bunny ears song!"), groove=True))

    # ---------- what comes next?
    T("playroom",
      ("bubbs", "Let's play a game. Can you remember the steps?", "1f914"),
      ("momo", "Look at the shoes and find the right one."))
    S.append(G("playroom", "momo", "What do we make first? Find the X!", ["lace:ears", "lace:x", "lace:bow"], 1, "pip", "The X! Cross the laces!"))
    S.append(G("playroom", "bubbs", "Which shoe has one bunny ear?", ["lace:ear1", "lace:loose", "lace:knot"], 0, "momo", "One bunny ear! Boing!"))
    S.append(G("playroom", "pip", "Which shoe has two bunny ears?", ["lace:x", "lace:ears", "lace:ear1"], 1, "tuck", "Two bunny ears. Like Momo's head."))
    S.append(G("playroom", "tuck", "And which shoe is all done? Find the bow!", ["lace:bow", "lace:loose", "lace:cross_ears"], 0, "bubbs", "The bow! Bubbly brilliant!"))

    # ---------- Pip tries, too fast
    T("playroom",
      ("pip", "My turn! My turn! I'm super fast, so I'll tie my shoe super fast!", None, "jump"),
      ("momo", "Okay Pip, but remember: one step at a time."),
      ("pip", "Ready? Go! Zoom zoom zoom!", None, "slide"))
    S.append(Lace("playroom", [
        dict(key=["x", "tangle"], label="Pip goes super fast!", speed=.6, lines=[("pip", "Cross, tuck, loop, zoom, whoosh, zoom!", "slide"),
                                                                              ("pip", "Uh oh. Is it supposed to look like spaghetti?", "honk")]),
        dict(lines=[("bubbs", "Oh Pip! It's all tangled up!", "laugh"),
                    ("tuck", "It looks like my lunch.", "laugh")]),
        dict(key="loose", label="Let's start again", lines=[("momo", "That's okay, Pip. Everyone gets tangled sometimes. Let's untangle it and start again."),
                                                            ("momo", "Slowly this time. One step at a time.")]),
    ], col="#f5a800", teacher="pip"))
    S.append(G("playroom", "momo", "What happened to Pip's laces?", ["lace:bow", "lace:tangle", "lace:x"], 1, "pip", "A big tangle! Peep! I went too fast!"))

    # ---------- Tuck tries, slow and steady
    T("playroom",
      ("tuck", "Can I try? I'm not fast. I'm slow."),
      ("bubbs", "Slow is perfect for tying shoes, Tuck."),
      ("tuck", "Slow... and steady. That's my way."))
    S.append(Lace("playroom", [
        dict(key="x", label="Step 1: Make an X", lines=[("tuck", "Cross... the... laces. An X.")]),
        dict(key=["x_under", "knot"], label="Step 2: Tuck and pull", lines=[("tuck", "Tuck it under... and pull. Tight."), ("momo", "Good job, Tuck!")]),
        dict(key="ear1", label="Step 3: One bunny ear", lines=[("tuck", "One... bunny... ear.")]),
        dict(key="ears", label="Step 4: Two bunny ears", lines=[("tuck", "Two... bunny... ears."), ("pip", "Keep going, Tuck! You can do it!")]),
        dict(key="cross_ears", label="Step 5: Cross the ears", lines=[("tuck", "Cross the ears... over.")]),
        dict(key="ear_under", label="Step 6: Tuck one through", lines=[("tuck", "Tuck one through... the hole.")]),
        dict(key="bow", label="Step 7: Pull tight!", lines=[("tuck", "And pull... tight.", "pop"), ("tuck", "I did it. I tied my shoe!", "jump"),
                                                            ("all", "Hooray, Tuck!", "laugh")]),
    ], col="#3fae4a", teacher="tuck"))
    T("playroom",
      ("pip", "Tuck! You did it! And you didn't get tangled at all!", "1f3c6", "jump"),
      ("tuck", "Slow and steady. And now I won't go bonk."),
      ("momo", "When you're learning something new, it's okay to go slowly."),
      ("bubbs", "And if it doesn't work the first time, try again! Every try makes you better."),
      ("pip", "Let me try again, slowly this time. Cross, tuck, one ear, two ears, cross, tuck, pull!"),
      ("pip", "I did it! Peep peep hooray!", "1f380", "jump"),
      ("momo", "Now everybody's shoes are tied. Let's stomp and jump and play!"))
    S.append(Song("If Your Shoes Are Tied Up Tightly", "meadow", 124, HAPPY, HAPPY_CH,
                  [shoes("momo", "stomp your feet", "stomp", "jump", "1f9b6"), shoes("pip", "clap your hands", "clap", "clap", "1f44f"),
                   shoes("bubbs", "jump up high", "boing", "jump", "1f430"), shoes("tuck", "shout hoo-ray", "pop", "wiggle", "1f389")],
                  gap=4, lead_col="#f03e8c", intro_say=("momo", "If your shoes are tied up tightly!"), groove=True))

    # ---------- left foot, right foot
    T("meadow",
      ("pip", "Wait! Before we tie our shoes, how do we know which shoe goes on which foot?", "1f914"),
      ("bubbs", "Great question, Pip! We have a left foot and a right foot."),
      ("momo", "Here's a trick. Put your shoes side by side. If the toes point away from each other, like they're not friends, swap them!", "1f45f"),
      ("momo", "If the toes point the same way, like they're giving each other a kiss, that's right!", "1f49c"),
      ("tuck", "Kissing shoes. I like that.", None, "laugh"),
      ("bubbs", "Let's march! Left foot, right foot!"))
    S.append(Song("Left Foot, Right Foot", "meadow", 112, FRERE, FRERE_CH,
                  [dict(move="jump", feat="1f9b6", lines=[("pip", "Left foot right foot"), ("all", "left foot right foot"), ("pip", "stomp stomp stomp"), ("all", "*stomp *stomp *stomp"),
                                                         ("momo", "walk-ing in my new shoes"), ("all", "march-ing in my new shoes"), ("all", "left right left"), ("all", "left right left")]),
                   dict(move="clap", feat="1f45f", lines=[("tuck", "Toes are kiss-ing"), ("all", "toes are kiss-ing"), ("tuck", "on the right"), ("all", "feet just right"),
                                                         ("bubbs", "now we tie the la-ces"), ("all", "bun-ny ears and la-ces"), ("all", "off we go"), ("all", "off we go")]),
                   dict(move="jump", feat="1f3c3", lines=[("all", "Left foot right foot"), ("all", "left foot right foot"), ("all", "jump jump jump"), ("all", "*boing *boing *boing"),
                                                         ("all", "run-ning in my new shoes"), ("all", "danc-ing in my new shoes"), ("all", "left right left"), ("all", "left right left")])],
                  tr=5, gap=4, lead_col="#f5a800", intro_say=("pip", "Left foot, right foot!"), groove=True))
    S.append(G("meadow", "momo", "Which one do we wear on our feet when it's cold?", ["1f9e6", "1f9e2", "1f36a"], 0, "tuck", "Socks. Warm and cosy socks."))
    S.append(G("meadow", "pip", "Which one is a shoe with laces?", ["1f452", "1f45f", "1f380"], 1, "bubbs", "The sneaker! It has laces!"))
    S.append(G("meadow", "tuck", "Which one is a big boot for stomping in puddles?", ["1f97e", "1f9e4", "1f95e"], 0, "momo", "The boot! Stomp stomp splash!"))

    # ---------- practice with the viewer
    T("meadow",
      ("bubbs", "Now it's your turn! Get your shoe, and let's tie it together.", "1f45f"),
      ("momo", "You can pause the video any time if you need more time. Ready?"))
    S.append(Lace("meadow", [
        dict(key="x", label="Step 1: Make an X", lines=[("momo", "Cross the laces. Make an X."), ("bubbs", "Did you make an X? Great!")]),
        dict(key=["x_under", "knot"], label="Step 2: Tuck and pull", lines=[("momo", "Tuck one lace under, through the hole, and pull tight.")]),
        dict(key="ear1", label="Step 3: One bunny ear", lines=[("momo", "Make a loop. One bunny ear."), ("pip", "Hold it with your fingers!")]),
        dict(key="ears", label="Step 4: Two bunny ears", lines=[("momo", "Make another loop. Two bunny ears.")]),
        dict(key="cross_ears", label="Step 5: Cross the ears", lines=[("momo", "Cross the bunny ears.")]),
        dict(key="ear_under", label="Step 6: Tuck one through", lines=[("momo", "Tuck one bunny ear under and through the hole.")]),
        dict(key="bow", label="Step 7: Pull tight!", lines=[("momo", "Pull both ears tight. You tied your shoe!", "pop"),
                                                            ("bubbs", "If yours is a bit wobbly, that's okay! Keep practising. You'll get it!")]),
    ], col="#35b8f0"))
    T("meadow",
      ("tuck", "Did you do it? Give yourself a big clap!", None, "clap"),
      ("pip", "Let's sing the bunny ears song again. A little bit faster!", None, "jump"))
    S.append(Song("The Bunny Ears Song (Faster!)", "meadow", 116, FRERE, FRERE_CH, bunny(), tr=5, gap=4, lead_col="#ff6fa5", groove=True))

    T("meadow",
      ("tuck", "All this shoe tying is good for my toes. Let's wiggle them!", "1f9b6"),
      ("momo", "Head, shoulders, knees and toes! Touch each one!"))
    S.append(Song("Head, Shoulders, Knees and Toes", "meadow", 104, HEAD, HEAD_CH, [head("bubbs"), head()], lead_col="#2f9e44", groove=True))
    S.append(Song("Head, Shoulders... Faster!", "meadow", 132, HEAD, HEAD_CH, [head("pip"), head()], lead_col="#f08c00", groove=True))

    # ---------- recap quiz
    T("meadow",
      ("bubbs", "Last game! Let's see if you're a shoe tying superstar.", "2b50"))
    S.append(G("meadow", "pip", "What do we do with the laces first?", ["lace:cross_ears", "lace:x", "lace:ears"], 1, "momo", "Cross them! Make an X!"))
    S.append(G("meadow", "momo", "After the knot, what do we make?", ["lace:ear1", "lace:tangle", "lace:loose"], 0, "pip", "A bunny ear!"))
    S.append(G("meadow", "bubbs", "Then we cross the two bunny ears. Which one is that?", ["lace:knot", "lace:bow", "lace:cross_ears"], 2, "tuck", "Crossed bunny ears. Like a big X."))
    S.append(G("meadow", "tuck", "And what do we get at the very end?", ["lace:tangle", "lace:bow", "lace:x"], 1, "momo", "A beautiful bow! You did it!"))
    S.append(Lace("meadow", [
        dict(lines=[("bubbs", "One more time, all together, super quick! Say it with us!")]),
        dict(key="x", label="Make an X", speed=.8, lines=[("all", "Cross!")]),
        dict(key=["x_under", "knot"], label="Tuck and pull", speed=.8, lines=[("all", "Tuck and pull!")]),
        dict(key="ear1", label="One bunny ear", speed=.8, lines=[("all", "One bunny ear!")]),
        dict(key="ears", label="Two bunny ears", speed=.8, lines=[("all", "Two bunny ears!")]),
        dict(key="cross_ears", label="Cross the ears", speed=.8, lines=[("all", "Cross!")]),
        dict(key="ear_under", label="Tuck one through", speed=.8, lines=[("all", "Tuck it through!")]),
        dict(key="bow", label="Pull tight!", speed=.8, lines=[("all", "Pull tight! Hooray!", "pop")]),
    ], col="#35b8f0", teacher="bubbs"))

    # ---------- Pip helps Momo
    T("meadow",
      ("momo", "Let's play tag! You're it, Pip! Hop hop hop!", None, "boing"),
      ("momo", "Oh no! My lace came undone!", None, "bonk"),
      ("pip", "Don't worry, Momo! I know how to fix it now. Slowly, one step at a time!", None, "jump"))
    S.append(Lace("meadow", [
        dict(key="x", label="Step 1: Make an X", lines=[("pip", "Cross the laces. An X!")]),
        dict(key=["x_under", "knot"], label="Step 2: Tuck and pull", lines=[("pip", "Tuck it under, and pull. Nice and tight!")]),
        dict(key=["ear1", "ears"], label="Steps 3 and 4: Bunny ears", lines=[("pip", "One bunny ear, two bunny ears!")]),
        dict(key=["cross_ears", "ear_under"], label="Steps 5 and 6: Cross and tuck", lines=[("pip", "Cross the ears, and tuck one through the hole.")]),
        dict(key="bow", label="Step 7: Pull tight!", lines=[("pip", "And pull tight! Peep peep hooray!", "pop"), ("momo", "Thank you, Pip! You're a great helper!")]),
    ], col="#f5a800", teacher="pip"))
    T("meadow",
      ("bubbs", "Pip learned it, and then Pip helped a friend. That's bubbly brilliant!"),
      ("pip", "One more stomping song! Super fast this time!", None, "jump"))
    S.append(Song("If Your Shoes Are Tied... Super Fast!", "meadow", 140, HAPPY, HAPPY_CH,
                  [shoes("all", "stomp your feet", "stomp", "jump", "1f9b6"), shoes("all", "jump up high", "boing", "jump", "1f430"),
                   shoes("all", "shout hoo-ray", "pop", "wiggle", "1f389")], gap=4, lead_col="#f03e8c", groove=True))

    # ---------- goodbye
    T("sunset",
      ("momo", "What a fun day. We learned how to tie our shoes!", "1f380"),
      ("pip", "And I learned to go slow. Sometimes. Peep!", None, "laugh"),
      ("tuck", "And I didn't go bonk. Not once.", None, "laugh"),
      ("bubbs", "Keep practising every day, and soon you'll tie your shoes all by yourself. We're so proud of you!"),
      ("momo", "Let's sing goodbye."))
    S.append(Song("The Goodbye Song", "sunset", 104, FRERE, FRERE_CH,
                  [dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("pip+momo", "thank you for the learn-ing"),
                               ("bubbs+tuck", "thank you for the sing-ing"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="clap"),
                   dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("all", "keep on ty-ing la-ces"),
                               ("all", "make those bun-ny ears now"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="wiggle")],
                  tr=5, lead_col="#f59f00", groove=True))
    S.append(Card("sunset", "See You Next Time!", "Next time: more things to learn with Bubbs & Friends", ("momo", "Bye bye! Keep making those bunny ears!")))
    return S
