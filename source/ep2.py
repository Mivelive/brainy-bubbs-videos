"""Bubbs & Friends, Episode 2: A Walk in the Park."""
from show import Talk, Song, Game, Title, Card
from ep1 import (FRERE, FRERE_CH, OLDMAC, OLDMAC_CH, WHEELS, WHEELS_CH, TEN, TEN_CH, MARY, MARY_CH, LONDON, LONDON_CH, ABC, TWINKLE, TWINKLE_CH,
                 THEME, THEME_CH, L, where, tenverse, balverse, actverse)

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep2-a-walk-in-the-park"
EMOJI = ["1f40d", "1f438", "1f43b", "1f989", "1f41d", "1f42d", "1f434", "1f682", "1f514", "1f3ba", "1f4a8", "1f44b", "1f41f", "1f36a", "1f431", "1f436",
         "1f333", "1f31e", "1f309", "1f9f1", "1f426", "1f996", "1f634", "1f4d6", "1f34e", "1f68c", "1f388", "1f308", "1f697", "1f986", "2b50", "1f3e0"]


def walk(lead, animal, snd, code):
    return dict(feat=code, lines=[(lead, "Bubbs and friends went for a walk"), ("all", "E I E I O"), (lead, f"and on their walk they saw a {animal}"), ("all", "E I E I O"),
                                  ("all", f"with a {snd} {snd} here and a {snd} {snd} there"), ("all", f"here a {snd} there a {snd} every=eve-ry-where a {snd} {snd}"),
                                  (lead, "Bubbs and friends went for a walk"), ("all", "E I E I O")])


def train(lead, thing, verb, s, code=None):
    return dict(feat=["1f682"] + ([code] if code else []), mode="drive",
                lines=[(lead, f"The {thing} on the train {verb} {s} {s} {s}"), ("all", f"{s} {s} {s}"), ("all", f"{s} {s} {s}"),
                       (lead, f"the {thing} on the train {verb} {s} {s} {s}"), ("all", "all through the town")])


def bridge(lead, a, b, code):
    return dict(feat=code, lines=[(lead, a + " " + b), ("all", b), ("all", b), (lead, (a + " " + b).lower()), ("all", "my fair la-dy")])


def episode():
    S = []
    S.append(Title(SHOW, 2, "A Walk in the Park"))
    S.append(Song("Bubbs and Friends!", "meadow", 112, THEME + " " + THEME, THEME_CH * 2,
                  [dict(lines=[("all", "Bubbs and friends hoo-ray"), ("all", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="clap"),
                   dict(lines=[("bubbs+tuck", "Stomp your feet hoo-ray"), ("pip+momo", "wave your hands and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="jump")], lead_col="#35b8f0"))
    S.append(Talk("meadow", [("pip", "Good morning! Wake up, sleepy heads!"), ("tuck", "Yawn... good morning, Pip."), ("momo", "The sun is up! Let's stretch our arms up high.", "1f31e"),
                             ("bubbs", "Today we are going for a walk in the park.", "1f333"), ("pip", "Hooray! First, let's sing good morning!")]))
    S.append(Song("The Good Morning Song", "meadow", 104, FRERE, FRERE_CH,
                  [dict(lines=[("all", "Good morn-ing all"), ("all", "good morn-ing all"), ("all", "rise and shine"), ("all", "rise and shine"), ("pip+momo", "stretch up to the sun-shine"),
                               ("bubbs+tuck", "stretch up to the sun-shine"), ("all", "feel-ing fine"), ("all", "feel-ing fine")], move="reach"),
                   where("tuck", "Tuck now"), where("momo", "Mo-mo"), where("bubbs", "Bubbs now"), where("pip", "Pip now")], tr=5, lead_col="#ff8a00", intro_say=("pip", "The Good Morning Song!")))
    S.append(Talk("pond", [("momo", "Shh... listen. What can you hear in the park?"), ("tuck", "I hear a buzz. It is a little bee!", "1f41d"), ("pip", "And I hear a croak! Croak, croak!", "1f438"),
                           ("bubbs", "So many animals live here. Let's sing about them!")]))
    S.append(Song("Bubbs Went for a Walk", "pond", 112, OLDMAC, OLDMAC_CH,
                  [walk("bubbs", "bee", "buzz", "1f41d"), walk("pip", "frog", "croak", "1f438"), walk("momo", "mouse", "squeak", "1f42d"),
                   walk("tuck", "snake", "hiss", "1f40d"), walk("pip", "owl", "hoot", "1f989"), walk("momo", "bear", "growl", "1f43b")],
                  gap=8, lead_col="#2f9e44", intro_say=("tuck", "Bubbs went for a walk!")))
    S.append(Game("pond", ("bubbs", "Which animal says buzz?"), ["1f438", "1f41d", "1f42d"], 1, ("pip", "Buzz buzz! That is the bee!")))
    S.append(Game("pond", ("momo", "Which animal says hoot hoot?"), ["1f989", "1f40d", "1f43b"], 0, ("tuck", "Hoot hoot! That is the owl!")))
    S.append(Game("pond", ("tuck", "Which animal says squeak squeak?"), ["1f43b", "1f438", "1f42d"], 2, ("bubbs", "Squeak! That is the little mouse!")))
    S.append(Game("pond", ("pip", "Which animal says croak?"), ["1f438", "1f989", "1f41d"], 0, ("momo", "Croak! That is the frog!")))
    S.append(Talk("road", [("tuck", "Look! There is a bridge over the river.", "1f309"), ("pip", "Can we walk across it?"), ("bubbs", "Yes! Hold hands and walk slowly."),
                           ("momo", "I know a song about a bridge!")]))
    S.append(Song("London Bridge", "road", 108, LONDON, LONDON_CH,
                  [bridge("momo", "Lon-don Bridge is", "fall-ing down", "1f309"), bridge("tuck", "Build it up with", "sticks and stones", "1f9f1"),
                   bridge("pip", "Build it up with", "blocks so tall", "1f9f1"), bridge("bubbs", "Build it up with", "love and care", "1f9f1"), bridge("all", "Lon-don Bridge is", "stand-ing up", "1f309")], tr=2, lead_col="#e64980", intro_say=("momo", "London Bridge!")))
    S.append(Talk("road", [("pip", "Choo choo! What is that sound?"), ("momo", "It is a train! A long, long train.", "1f682"), ("tuck", "The train goes clack... clack... clack."),
                           ("bubbs", "All aboard the park train! Let's ride.")]))
    S.append(Song("The Wheels on the Train", "road", 116, WHEELS, WHEELS_CH,
                  [train("pip", "wheels", "go", "clack"), train("momo", "horn", "goes", "toot", "1f3ba"), train("tuck", "smoke", "goes", "puff", "1f4a8"),
                   train("bubbs", "bell", "goes", "ding", "1f514"), train("pip", "friends", "go", "wave", "1f44b"), train("all", "wheels", "go", "clack")],
                  gap=8, lead_col="#f08c00", intro_say=("pip", "The Wheels on the Train!")))
    S.append(Game("road", ("pip", "Which one is the train?"), ["1f68c", "1f682", "1f697"], 1, ("tuck", "Choo choo! That is the train!")))
    S.append(Game("road", ("bubbs", "Which one is the car?"), ["1f697", "1f682", "1f68c"], 0, ("momo", "Beep beep! That is the car!")))
    S.append(Talk("pond", [("momo", "Look in the water! Little fish are swimming.", "1f41f"), ("tuck", "How many fish? Let's count."), ("bubbs", "Hold up your fingers and count with us!")]))
    S.append(Song("Ten Little Fishies", "pond", 104, TEN, TEN_CH,
                  [tenverse("tuck", "fish-ies", "splash", "1f41f"), tenverse("momo", "kit-ties", "purr", "1f431"), tenverse("pip", "cook-ies", "crunch", "1f36a"),
                   tenverse("bubbs", "pup-pies", "woof", "1f436"), tenverse("momo", "duck-ies", "swim", "1f986"), tenverse("all", "fish-ies", "splash", "1f41f")], tr=5, lead_col="#1c7ed6", intro_say=("tuck", "Ten Little Fishies!")))
    S.append(Game("pond", ("bubbs", "How many fish can you see?"), ["t:4", "t:2", "t:1"], 1, ("pip", "Two! One, two fish!"), show=("1f41f", 2)))
    S.append(Game("pond", ("tuck", "How many cookies can you see?"), ["t:3", "t:5", "t:4"], 2, ("momo", "Four! One, two, three, four cookies!"), show=("1f36a", 4)))
    S.append(Game("pond", ("momo", "How many puppies can you see?"), ["t:5", "t:3", "t:2"], 0, ("bubbs", "Five! One, two, three, four, five puppies!"), show=("1f436", 5)))
    S.append(Talk("rainbow", [("pip", "Look! A man is selling balloons in the park!", "1f388"), ("momo", "Can we have one each, please?"), ("bubbs", "Yes! One balloon for everybody."),
                              ("tuck", "I wonder what colour I will get.")]))
    S.append(Song("The Balloon Song", "rainbow", 104, MARY, MARY_CH,
                  [balverse("bubbs", "Pip", "has got", "gold", "#ffd43b"), balverse("pip", "Mo-mo", "has", "red", "#ff4d4d"),
                   balverse("momo", "Tuck", "has got", "blue", "#4dabf7"), balverse("tuck", "Bubbs", "has got", "green", "#51cf66"),
                   dict(feat=["b:#ffd43b", "b:#ff4d4d", "b:#4dabf7", "b:#51cf66"], mode="rise",
                        lines=[("all", "Look at all the bright bal-loons"), ("all", "bright bal-loons"), ("all", "bright bal-loons"),
                               ("all", "look at all the bright bal-loons they"), ("all", "float up in the sky")])], tr=4, lead_col="#ae3ec9", intro_say=("momo", "The Balloon Song!")))
    S.append(Game("rainbow", ("momo", "Which balloon is blue?"), ["b:#ff4d4d", "b:#4dabf7", "b:#ffd43b"], 1, ("tuck", "Blue! That one is mine!")))
    S.append(Game("rainbow", ("pip", "Which balloon is gold?"), ["b:#ffd43b", "b:#51cf66", "b:#4dabf7"], 0, ("pip", "Gold! Shiny, just like me!")))
    S.append(Game("rainbow", ("bubbs", "Which balloon is green?"), ["b:#ff4d4d", "b:#ffd43b", "b:#51cf66"], 2, ("bubbs", "Green! That is my balloon!")))
    S.append(Talk("meadow", [("bubbs", "The grass is soft. Let's play a moving game!"), ("pip", "I can flap my wings like a bird! Flap, flap!", "1f426"),
                             ("momo", "I can stomp like a dinosaur! Stomp, stomp!", "1f996"), ("tuck", "And I can tiptoe... very quietly."), ("bubbs", "Stand up, everybody!")]))
    S.append(Song("Move Like Me", "meadow", 112, LONDON, LONDON_CH,
                  [actverse("tuck", "Stretch your arms and", "touch your toes", "reach"), actverse("pip", "Flap your wings just", "like a bird", "clap"),
                   actverse("momo", "Stomp a-round like", "di-no-saurs", "jump"), actverse("tuck", "Tip-toe tip-toe", "qui-et-ly", "sway"),
                   actverse("bubbs", "Wig-gle wig-gle", "to the ground", "wiggle"), actverse("momo", "Jump up high and", "touch the sky", "jump"), actverse("all", "Flap your wings just", "like a bird", "clap")],
                  tr=2, gap=8, lead_col="#f76707", intro_say=("pip", "Move like me!")))
    S.append(Game("meadow", ("pip", "Which one flaps its wings? Which one is the bird?"), ["1f436", "1f41f", "1f426"], 2, ("momo", "Flap flap! That is the bird!")))
    S.append(Talk("playroom", [("tuck", "Phew! I am tired. Let's go inside and rest."), ("momo", "I will read my letter book.", "1f4d6"), ("bubbs", "C is for cookie! Yum!", "1f36a"),
                               ("pip", "D is for dog! Woof woof!", "1f436"), ("momo", "Let's sing the alphabet together.")]))
    abc_lines = lambda who: [(who if who else w, L(t)) for w, t in [("pip", "A B C D E F G"), ("momo", "H I J K L M N O P"), ("tuck", "Q R S"), ("bubbs", "T U V"),
                                                                    ("momo", "W=dou-ble-you X"), ("pip", "Y and Z")]] + \
        [("all", "now I know my " + L("A B") + " Cs=sees"), ("all", "next time won't you sing with me")]
    S.append(Song("The ABC Song", "playroom", 100, ABC, TWINKLE_CH, [dict(mode="big", lines=abc_lines(None)), dict(mode="big", lines=abc_lines("all"))],
                  lead_col="#2f9e44", intro_say=("bubbs", "The A B C Song!")))
    S.append(Game("playroom", ("bubbs", "Which one is the letter C?"), ["t:C", "t:O", "t:D"], 0, ("pip", "C! C is for cookie and cat!")))
    S.append(Game("playroom", ("momo", "Which one is the letter D?"), ["t:B", "t:D", "t:A"], 1, ("tuck", "D! D is for dog and duck!")))
    S.append(Talk("pond", [("pip", "Can we sing the walking song one more time?"), ("bubbs", "Yes! This time you make the animal sounds."), ("momo", "Ready, steady, sing!")]))
    S.append(Song("Bubbs Went for a Walk, Again!", "pond", 116, OLDMAC, OLDMAC_CH,
                  [walk("all", "frog", "croak", "1f438"), walk("all", "bee", "buzz", "1f41d"), walk("all", "horse", "neigh", "1f434")], lead_col="#2f9e44"))
    S.append(Talk("road", [("tuck", "I hear the train again!", "1f682"), ("pip", "One more ride, please!"), ("bubbs", "All aboard! Sing along with us.")]))
    S.append(Song("Wheels on the Train, Again!", "road", 120, WHEELS, WHEELS_CH,
                  [train("all", "wheels", "go", "clack"), train("all", "horn", "goes", "toot", "1f3ba"), train("all", "friends", "go", "wave", "1f44b"), train("all", "wheels", "go", "clack")], lead_col="#f08c00"))
    S.append(Talk("sunset", [("tuck", "The sky is turning orange."), ("momo", "It is time to walk home.", "1f3e0"), ("bubbs", "What a lovely walk we had in the park."), ("pip", "I am getting sleepy.", "1f634")]))
    S.append(Song("Are You Sleeping?", "sunset", 92, FRERE, FRERE_CH,
                  [dict(lines=[("bubbs", "Are you sleep-ing"), ("bubbs", "are you sleep-ing"), ("all", "lit-tle Pip"), ("all", "lit-tle Pip"), ("momo", "eve-ning stars are shin-ing"),
                               ("tuck", "eve-ning stars are shin-ing"), ("all", "time for bed"), ("all", "time for bed")]),
                   dict(lines=[("pip", "Are you sleep-ing"), ("pip", "are you sleep-ing"), ("all", "Mo-mo dear"), ("all", "Mo-mo dear"), ("tuck", "eve-ning stars are shin-ing"),
                               ("bubbs", "eve-ning stars are shin-ing"), ("all", "time for bed"), ("all", "time for bed")])], tr=5, soft=True, lead_col="#e8590c", intro_say=("bubbs", "Are you sleeping?")))
    S.append(Talk("night", [("momo", "Look! The first star is out.", "2b50"), ("tuck", "Make a wish... and sing with me.")]))
    tw = lambda a, b: [(a, "Twin-kle twin-kle lit-tle star"), (a, "how I won-der what you are"), ("all", "up a-bove the world so high"),
                       ("all", "like a dia-mond in the sky"), (b, "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")]
    S.append(Song("Twinkle, Twinkle, Little Star", "night", 84, TWINKLE, TWINKLE_CH,
                  [dict(mode="twinkle", lines=tw("tuck", "pip")),
                   dict(mode="twinkle", lines=[("momo", "Twin-kle twin-kle stars a-bove"), ("momo", "shine on eve-ry-one we love"), ("all", "when the day has gone a-way"),
                                               ("all", "we will dream of games to play"), ("bubbs", "twin-kle twin-kle lit-tle star"), ("all", "night night friends from near and far")]),
                   dict(mode="twinkle", lines=tw("all", "all"))], soft=True, lead_col="#f59f00", intro_say=("tuck", "Twinkle, twinkle, little star.")))
    S.append(Talk("night", [("bubbs", "Thank you for walking with us today."), ("pip", "We saw a bee, a frog and a train!"), ("momo", "And we counted to ten."),
                            ("tuck", "Goodnight... see you next time."), ("bubbs", "Wave goodbye, everyone!", "1f44b")]))
    S.append(Song("The Goodbye Song", "night", 100, FRERE, FRERE_CH,
                  [dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("pip+momo", "thank you for the walk-ing"),
                               ("bubbs+tuck", "thank you for the sing-ing"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="clap"),
                   dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("all", "we will sing to-mor-row"),
                               ("all", "we will play to-mor-row"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="clap")], tr=5, soft=True, lead_col="#f59f00"))
    S.append(Card("night", "See You Next Time!", "More Bubbs & Friends songs coming soon", ("bubbs", "Bye bye! See you next time on Bubbs and Friends!")))
    return S
