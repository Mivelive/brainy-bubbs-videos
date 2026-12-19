"""Bubbs & Friends, Episode 1: Sunny Day Sing-Along."""
from show import Talk, Song, Game, Title, Card

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep1-sunny-day-sing-along"
EMOJI = ["1f42e", "1f437", "1f986", "1f411", "1f436", "1f431", "1f68c", "1f697", "1f682", "1f327", "1f514", "1f3ba",
         "1f424", "1f34e", "1fae7", "1f33c", "1f319", "1f31e", "1f69c", "1f438", "1f308", "1f98b", "1f44b", "1f634", "1f4d6", "1f388"]

FRERE = "C4 D4 E4 C4 C4 D4 E4 C4 E4 F4 G4:2 E4 F4 G4:2 G4:.5 A4:.5 G4:.5 F4:.5 E4 C4 G4:.5 A4:.5 G4:.5 F4:.5 E4 C4 C4 G3 C4:2 C4 G3 C4:2"
FRERE_CH = ["C", "C", "C", "C", "C", "C", "G/C", "G/C"]
OLDMAC = ("G4 G4 G4 D4 E4 E4 D4:2 B4 B4 A4 A4 G4:3 D4 G4 G4 G4 D4 E4 E4 D4:2 B4 B4 A4 A4 G4:3 D4:.5 D4:.5 "
          "G4 G4 G4 D4:.5 D4:.5 G4 G4 G4:2 G4:.5 G4:.5 G4 G4:.5 G4:.5 G4 G4:.5 G4:.5 G4:.5 G4:.5 G4 G4 "
          "G4 G4 G4 D4 E4 E4 D4:2 B4 B4 A4 A4 G4:4")
OLDMAC_CH = ["G", "C/G", "G/D", "G", "G", "C/G", "G/D", "G", "G", "G", "G", "G", "G", "C/G", "G/D", "G"]
WHEELS = "r:3 C4 F4 F4:.5 F4:.5 F4 A4 C5 A4 F4:2 G4 E4 C4:2 C5 A4 F4 C4 F4 F4:.5 F4:.5 F4 A4 C5 A4 F4 r G4:2 C4 C4 F4:3 r"
WHEELS_CH = ["F", "F", "F", "C", "F", "F", "F", "C", "F"]
TEN = ("C4 C4:.5 C4:.5 C4 C4:.5 C4:.5 E4 G4:.5 G4:.5 E4 C4 D4 D4:.5 D4:.5 D4 D4:.5 D4:.5 B3 D4:.5 D4:.5 B3 G3 "
       "C4:.5 C4:.5 C4:.5 C4:.5 C4 C4:.5 C4:.5 E4 G4:.5 G4:.5 E4 C4 G4 F4:.5 F4:.5 E4 D4 C4:2 r:2")
TEN_CH = ["C", "C", "G", "G", "C", "C", "C/G", "C"]
MARY = "E4 D4 C4 D4 E4 E4 E4:2 D4 D4 D4:2 E4 G4 G4:2 E4 D4 C4 D4 E4 E4 E4 E4 D4 D4 E4 D4 C4:4"
MARY_CH = ["C", "C", "G", "C", "C", "C", "G", "C"]
LONDON = "G4:1.5 A4:.5 G4 F4 E4 F4 G4:2 D4 E4 F4:2 E4 F4 G4:2 G4:1.5 A4:.5 G4 F4 E4 F4 G4:2 D4:2 G4:2 E4 C4:3"
LONDON_CH = ["C", "C", "G", "C", "C", "C", "G", "C"]
ABC = ("C4 C4 G4 G4 A4 A4 G4:2 F4 F4 E4 E4 D4:.5 D4:.5 D4:.5 D4:.5 C4:2 G4 G4 F4:2 E4 E4 D4:2 G4:.5 G4:.5 G4 F4:2 E4 E4 D4:2 "
       "C4 C4 G4 G4 A4 A4 G4:2 F4 F4 E4 E4 D4 D4 C4:2")
TWINKLE = ("C4 C4 G4 G4 A4 A4 G4:2 F4 F4 E4 E4 D4 D4 C4:2 G4 G4 F4 F4 E4 E4 D4:2 G4 G4 F4 F4 E4 E4 D4:2 "
           "C4 C4 G4 G4 A4 A4 G4:2 F4 F4 E4 E4 D4 D4 C4:2")
TWINKLE_CH = ["C", "F/C", "F/C", "G/C", "C/F", "C/G", "C/F", "C/G", "C", "F/C", "F/C", "G/C"]
THEME = "C4 E4 G4 C5 C5:2 r:2 A4 G4 E4 G4 C5:3 r"
THEME_CH = ["C", "C", "F/C", "C"]

LET = {"A": "ay", "B": "bee", "C": "see", "D": "dee", "E": "ee", "F": "eff", "G": "jee", "H": "aitch", "I": "eye", "J": "jay",
       "K": "kay", "L": "el", "M": "em", "N": "en", "O": "oh", "P": "pee", "Q": "cue", "R": "are", "S": "ess", "T": "tee",
       "U": "you", "V": "vee", "X": "ex", "Y": "why", "Z": "zee"}
L = lambda s: " ".join(f"{c}={LET[c]}" if c in LET else c for c in s.split())


def where(who, name):
    n = f"Where is {name}"
    return dict(star=who, lines=[("all", n), ("all", n.lower()), (who, "Here I am"), (who, "here I am"),
                                 ("all", "hap-py day to see you"), ("all", "hap-py day to see you"), (who, "wave hel-lo"), ("all", "wave hel-lo")])


def macverse(lead, animal, snd, code):
    return dict(feat=code, lines=[(lead, "Old Mac-Don-ald had a farm"), ("all", "E I E I O"), (lead, f"and on his farm he had a {animal}"), ("all", "E I E I O"),
                                  ("all", f"with a {snd} {snd} here and a {snd} {snd} there"), ("all", f"here a {snd} there a {snd} every=eve-ry-where a {snd} {snd}"),
                                  (lead, "Old Mac-Don-ald had a farm"), ("all", "E I E I O")])


def busverse(lead, thing, verb, snd, code=None):
    a, b, c = snd
    return dict(feat=["1f68c"] + ([code] if code else []), mode="drive",
                lines=[(lead, f"The {thing} on the bus {verb} {a} {b} {c}"), ("all", f"{a} {b} {c}"), ("all", f"{a} {b} {c}"),
                       (lead, f"the {thing} on the bus {verb} {a} {b} {c}"), ("all", "all through the town")])


def tenverse(lead, thing, end, code):
    return dict(feat=code, mode="count", lines=[(lead, f"One lit-tle two lit-tle three lit-tle {thing}"), (lead, f"four lit-tle five lit-tle six lit-tle {thing}"),
                                                (lead, f"sev-en lit-tle eight lit-tle nine lit-tle {thing}"), ("all", f"ten lit-tle {thing} {end}")])


def balverse(lead, who, has, colour, hexc):
    ln = f"{who} {has} a {colour} bal-loon"
    return dict(feat="b:" + hexc, mode="rise", lines=[(lead, ln), ("all", f"{colour} bal-loon"), ("all", f"{colour} bal-loon"), (lead, ln + " it"), ("all", "floats up in the sky")])


def actverse(lead, a, b, move):
    return dict(move=move, lines=[(lead, a + " " + b), ("all", b), ("all", b), (lead, (a + " " + b).lower()), ("all", "all to-geth-er")])


def episode():
    S = []
    S.append(Title(SHOW, 1, "Sunny Day Sing-Along"))
    S.append(Song("Bubbs and Friends!", "meadow", 112, THEME + " " + THEME, THEME_CH * 2,
                  [dict(lines=[("all", "Bubbs and friends hoo-ray"), ("all", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="clap"),
                   dict(lines=[("pip+momo", "Clap your hands hoo-ray"), ("bubbs+tuck", "jump a-round and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="jump")], lead_col="#35b8f0"))
    # ---- hello
    S.append(Talk("meadow", [("bubbs", "Good morning, friends! The sun is shining today.", "1f31e"), ("pip", "Cheep cheep! I love sunny days!"),
                             ("momo", "Me too! Let's say hello to everyone."), ("tuck", "Hello... hello... I am ready to sing."),
                             ("bubbs", "Can you wave hello too? Wave your hand!", "1f44b"), ("pip", "Let's play hide and seek while we sing!")]))
    S.append(Song("The Hello Song", "meadow", 104, FRERE, FRERE_CH,
                  [dict(lines=[("all", "Hel-lo hel-lo"), ("all", "hel-lo hel-lo"), ("all", "how are you"), ("all", "how are you"), ("all", "we are here to-geth-er"),
                               ("all", "we are here to-geth-er"), ("all", "me and you"), ("all", "me and you")]),
                   where("pip", "Pip now"), where("momo", "Mo-mo"), where("tuck", "Tuck now"), where("bubbs", "Bubbs now")], tr=5, lead_col="#ff8a00",
                  intro_say=("momo", "The Hello Song!")))
    # ---- farm
    S.append(Talk("farm", [("tuck", "Look! We are at the farm.", "1f69c"), ("bubbs", "Who lives on a farm? Animals do!"),
                           ("pip", "I hear a cow! The cow says moo.", "1f42e"), ("momo", "Can you say moo? Moooo!"),
                           ("bubbs", "Great job! Let's sing about all the animals on the farm.")]))
    S.append(Song("Old MacDonald Had a Farm", "farm", 112, OLDMAC, OLDMAC_CH,
                  [macverse("bubbs", "cow", "moo", "1f42e"), macverse("pip", "pig", "oink", "1f437"), macverse("momo", "duck", "quack", "1f986"),
                   macverse("tuck", "sheep", "baa", "1f411"), macverse("pip", "dog", "woof", "1f436"), macverse("momo", "cat", "meow", "1f431")],
                  gap=8, lead_col="#e03131", intro_say=("pip", "Old MacDonald had a farm!")))
    S.append(Game("farm", ("bubbs", "Which animal says moo?"), ["1f437", "1f42e", "1f986"], 1, ("pip", "Yes! The cow says moo!")))
    S.append(Game("farm", ("momo", "Which animal says quack quack?"), ["1f986", "1f411", "1f436"], 0, ("tuck", "You found it! The duck says quack!")))
    S.append(Game("farm", ("tuck", "Which animal says woof woof?"), ["1f431", "1f437", "1f436"], 2, ("bubbs", "Well done! The dog says woof!")))
    S.append(Game("farm", ("pip", "Which animal says oink oink?"), ["1f411", "1f431", "1f437"], 2, ("momo", "Oink oink! That is the pig!")))
    S.append(Talk("farm", [("momo", "Look over there! A little white lamb.", "1f411"), ("tuck", "It is so soft and fluffy."),
                           ("pip", "The lamb says baa! Can you say baa?"), ("bubbs", "I know a song about a little lamb.")]))
    S.append(Song("Mary Had a Little Lamb", "farm", 104, MARY, MARY_CH,
                  [dict(feat="1f411", lines=[("momo", "Ma-ry had a lit-tle lamb"), ("all", "lit-tle lamb"), ("all", "lit-tle lamb"), ("momo", "Ma-ry had a lit-tle lamb its"), ("all", "fleece was white as snow")]),
                   dict(feat="1f411", lines=[("bubbs", "Everywhere=eve-ry-where that Ma-ry went"), ("all", "Ma-ry went"), ("all", "Ma-ry went"), ("bubbs", "everywhere=eve-ry-where that Ma-ry went the"), ("all", "lamb was sure to go")]),
                   dict(feat="1f411", lines=[("pip", "Lit-tle lamb says baa baa baa"), ("all", "baa baa baa"), ("all", "baa baa baa"), ("pip", "lit-tle lamb says baa baa baa and"), ("all", "hops a-round the farm")]),
                   dict(feat="1f411", lines=[("all", "Ma-ry had a lit-tle lamb"), ("all", "lit-tle lamb"), ("all", "lit-tle lamb"), ("all", "Ma-ry had a lit-tle lamb its"), ("all", "fleece was white as snow")])],
                  tr=4, lead_col="#e64980", intro_say=("momo", "Mary had a little lamb!")))
    # ---- bus
    S.append(Talk("road", [("pip", "Beep beep! What is that sound?"), ("momo", "It is a big yellow bus!", "1f68c"),
                           ("tuck", "A bus has wheels. The wheels go round... and round."), ("bubbs", "Can you roll your hands round and round?"),
                           ("pip", "All aboard! Let's ride the bus!")]))
    S.append(Song("The Wheels on the Bus", "road", 116, WHEELS, WHEELS_CH,
                  [busverse("pip", "wheels", "go", ("round", "and", "round")), busverse("momo", "horn", "goes", ("beep", "beep", "beep"), "1f3ba"),
                   busverse("tuck", "rain", "goes", ("drip", "drip", "drip"), "1f327"), busverse("bubbs", "bell", "goes", ("ding", "ding", "ding"), "1f514"),
                   busverse("pip", "chick", "goes", ("cheep", "cheep", "cheep"), "1f424"), busverse("momo", "friends", "go", ("up", "and", "down")),
                   busverse("all", "wheels", "go", ("round", "and", "round"))], gap=8, lead_col="#f08c00", intro_say=("tuck", "The Wheels on the Bus!")))
    S.append(Game("road", ("pip", "Which one is the bus?"), ["1f697", "1f682", "1f68c"], 2, ("momo", "That's right! The bus is big and yellow!")))
    S.append(Game("road", ("bubbs", "Which one is the train?"), ["1f682", "1f68c", "1f697"], 0, ("tuck", "Choo choo! That is the train!")))
    # ---- counting
    S.append(Talk("pond", [("momo", "Look at the pond! I see little ducks.", "1f986"), ("tuck", "How many ducks are there? Let's count them."),
                           ("bubbs", "Counting is fun! Hold up your fingers and count with us."), ("pip", "One, two, three... here we go!")]))
    S.append(Song("Ten Little Duckies", "pond", 104, TEN, TEN_CH,
                  [tenverse("pip", "duck-ies", "swim", "1f986"), tenverse("momo", "ap-ples", "yum", "1f34e"),
                   tenverse("tuck", "flow-ers", "bloom", "1f33c"), tenverse("bubbs", "bub-bles", "pop", "1fae7"), tenverse("all", "duck-ies", "swim", "1f986")],
                  tr=5, lead_col="#1c7ed6", intro_say=("bubbs", "Ten Little Duckies!")))
    S.append(Game("pond", ("bubbs", "How many ducks can you see?"), ["t:2", "t:3", "t:5"], 1, ("pip", "Three! One, two, three ducks!"), show=("1f986", 3)))
    S.append(Game("pond", ("tuck", "How many apples can you see?"), ["t:5", "t:2", "t:4"], 0, ("momo", "Five! One, two, three, four, five apples!"), show=("1f34e", 5)))
    S.append(Game("pond", ("momo", "How many flowers can you see?"), ["t:1", "t:4", "t:3"], 1, ("bubbs", "Four! One, two, three, four flowers!"), show=("1f33c", 4)))
    # ---- colours
    S.append(Talk("rainbow", [("pip", "Wow! Look at the rainbow!", "1f308"), ("momo", "So many colours! Red, blue, green and pink."),
                              ("bubbs", "I have a surprise. Balloons for everyone!", "1f388"), ("tuck", "Thank you, Bubbs. What colour is my balloon?"),
                              ("bubbs", "Let's sing and find out!")]))
    S.append(Song("The Balloon Song", "rainbow", 104, MARY, MARY_CH,
                  [balverse("bubbs", "Pip", "has got", "red", "#ff4d4d"), balverse("pip", "Mo-mo", "has", "blue", "#4dabf7"),
                   balverse("momo", "Tuck", "has got", "green", "#51cf66"), balverse("tuck", "Bubbs", "has got", "pink", "#ff8cc6"),
                   dict(feat=["b:#ff4d4d", "b:#4dabf7", "b:#51cf66", "b:#ff8cc6"], mode="rise",
                        lines=[("all", "Look at all the bright bal-loons"), ("all", "bright bal-loons"), ("all", "bright bal-loons"),
                               ("all", "look at all the bright bal-loons they"), ("all", "float up in the sky")])],
                  tr=4, lead_col="#ae3ec9", intro_say=("momo", "The Balloon Song!")))
    S.append(Game("rainbow", ("momo", "Which balloon is red?"), ["b:#4dabf7", "b:#ff4d4d", "b:#51cf66"], 1, ("pip", "Yes! That is my red balloon!")))
    S.append(Game("rainbow", ("tuck", "Which balloon is green?"), ["b:#51cf66", "b:#ff8cc6", "b:#4dabf7"], 0, ("tuck", "Green! Just like me!")))
    S.append(Game("rainbow", ("pip", "Which balloon is blue?"), ["b:#ff4d4d", "b:#ff8cc6", "b:#4dabf7"], 2, ("momo", "Blue! That one is mine!")))
    # ---- action
    S.append(Talk("playroom", [("bubbs", "Now it is time to move our bodies!"), ("pip", "I can clap my hands! Clap, clap, clap!"),
                               ("momo", "I can jump like a frog! Hop, hop, hop!", "1f438"), ("tuck", "I can reach up... very... high."),
                               ("bubbs", "Stand up, everybody! Let's move together.")]))
    S.append(Song("Clap and Stomp", "playroom", 112, LONDON, LONDON_CH,
                  [actverse("pip", "Clap your hands and", "stomp your feet", "clap"), actverse("tuck", "Reach up high and", "touch the sky", "reach"),
                   actverse("momo", "Wig-gle wig-gle", "like a worm", "wiggle"), actverse("pip", "Jump and jump just", "like a frog", "jump"),
                   actverse("bubbs", "Sway a-round from", "side to side", "sway"), actverse("all", "Clap your hands and", "stomp your feet", "clap")],
                  tr=2, gap=8, lead_col="#f76707", intro_say=("pip", "Clap and Stomp!")))
    S.append(Game("playroom", ("pip", "Which one hops like me? Which one is the frog?"), ["1f986", "1f438", "1f431"], 1, ("momo", "Hop hop! That is the frog!")))
    S.append(Talk("road", [("tuck", "Listen... I hear the bus again!", "1f68c"), ("pip", "Can we ride one more time? Please, please!"),
                           ("bubbs", "All aboard! Roll your hands and sing along.")]))
    S.append(Song("Wheels on the Bus, Again!", "road", 120, WHEELS, WHEELS_CH,
                  [busverse("all", "wheels", "go", ("round", "and", "round")), busverse("all", "horn", "goes", ("beep", "beep", "beep"), "1f3ba"),
                   busverse("all", "friends", "go", ("up", "and", "down")), busverse("all", "wheels", "go", ("round", "and", "round"))], lead_col="#f08c00"))
    # ---- abc
    S.append(Talk("playroom", [("tuck", "Phew! That was fun. Now let's sit down and rest."), ("momo", "I have a book full of letters!", "1f4d6"),
                               ("bubbs", "Letters make words. A is for apple!", "1f34e"), ("pip", "B is for bus! Beep beep!", "1f68c"),
                               ("momo", "Let's sing the alphabet from A to Z.")]))
    S.append(Song("The ABC Song", "playroom", 100, ABC, TWINKLE_CH,
                  [dict(mode="big", lines=[(w, L(t)) for w, t in [("bubbs", "A B C D E F G"), ("pip", "H I J K L M N O P"), ("momo", "Q R S"), ("tuck", "T U V"),
                                                                    ("pip", "W=dou-ble-you X"), ("momo", "Y and Z")]] +
                        [("all", "now I know my " + L("A B") + " Cs=sees"), ("all", "next time won't you sing with me")]),
                   dict(mode="big", lines=[("all", L(t)) for t in ["A B C D E F G", "H I J K L M N O P", "Q R S", "T U V", "W=dou-ble-you X", "Y and Z"]] +
                        [("all", "now I know my " + L("A B") + " Cs=sees"), ("all", "next time won't you sing with me")])],
                  lead_col="#2f9e44", intro_say=("bubbs", "The A B C Song!")))
    S.append(Game("playroom", ("bubbs", "Which one is the letter B?"), ["t:A", "t:B", "t:C"], 1, ("pip", "B! B is for bus, ball and Bubbs!")))
    S.append(Game("playroom", ("momo", "Which one is the letter A?"), ["t:C", "t:D", "t:A"], 2, ("tuck", "A! A is for apple!")))
    # ---- reprise
    S.append(Talk("farm", [("pip", "That was so much fun! Can we sing the farm song one more time?"), ("bubbs", "Yes! This time, you sing the animal sounds with us."),
                           ("momo", "Ready? Here come the animals!")]))
    S.append(Song("Old MacDonald, Again!", "farm", 116, OLDMAC, OLDMAC_CH,
                  [macverse("all", "duck", "quack", "1f986"), macverse("all", "cow", "moo", "1f42e"), macverse("all", "dog", "woof", "1f436")], lead_col="#e03131"))
    # ---- bedtime
    S.append(Talk("sunset", [("tuck", "Look. The sun is going down."), ("momo", "I feel a little sleepy.", "1f634"),
                             ("bubbs", "It was a wonderful day. Soon the stars will come out."), ("pip", "I love the stars! They twinkle up in the sky.")]))
    S.append(Song("Are You Sleeping?", "sunset", 92, FRERE, FRERE_CH,
                  [dict(lines=[("bubbs", "Are you sleep-ing"), ("bubbs", "are you sleep-ing"), ("all", "lit-tle Tuck"), ("all", "lit-tle Tuck"), ("momo", "eve-ning stars are shin-ing"),
                               ("pip", "eve-ning stars are shin-ing"), ("all", "time for bed"), ("all", "time for bed")]),
                   dict(lines=[("tuck", "Are you sleep-ing"), ("tuck", "are you sleep-ing"), ("all", "lit-tle Pip"), ("all", "lit-tle Pip"), ("momo", "eve-ning stars are shin-ing"),
                               ("bubbs", "eve-ning stars are shin-ing"), ("all", "time for bed"), ("all", "time for bed")])],
                  tr=5, soft=True, lead_col="#e8590c", intro_say=("tuck", "Are you sleeping?")))
    S.append(Talk("night", [("pip", "Look up! The stars are out!", "2b50"), ("momo", "So many stars. Let's sing them a lullaby.")]))
    S.append(Song("Twinkle, Twinkle, Little Star", "night", 84, TWINKLE, TWINKLE_CH,
                  [dict(mode="twinkle", lines=[("momo", "Twin-kle twin-kle lit-tle star"), ("momo", "how I won-der what you are"), ("all", "up a-bove the world so high"),
                                               ("all", "like a dia-mond in the sky"), ("momo", "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")]),
                   dict(mode="twinkle", lines=[("bubbs", "Twin-kle twin-kle moon so bright"), ("bubbs", "shin-ing soft-ly through the night"), ("all", "close your eyes and have a rest"),
                                               ("all", "dream of all you love the best"), ("bubbs", "twin-kle twin-kle lit-tle star"), ("all", "night night friends from near and far")]),
                   dict(mode="twinkle", lines=[("all", "Twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are"), ("all", "up a-bove the world so high"),
                                               ("all", "like a dia-mond in the sky"), ("all", "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")])],
                  soft=True, lead_col="#f59f00", intro_say=("momo", "Twinkle, twinkle, little star.")))
    S.append(Talk("night", [("bubbs", "What a lovely day we had together."), ("pip", "We sang, we counted, and we played!"),
                            ("momo", "Thank you for singing with us."), ("tuck", "Goodbye... see you next time."), ("bubbs", "Wave goodbye, everyone!", "1f44b")]))
    S.append(Song("The Goodbye Song", "night", 100, FRERE, FRERE_CH,
                  [dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("pip+momo", "thank you for the sing-ing"),
                               ("bubbs+tuck", "thank you for the play-ing"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="clap"),
                   dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("all", "we will sing to-mor-row"),
                               ("all", "we will play to-mor-row"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="clap")], tr=5, soft=True, lead_col="#f59f00"))
    S.append(Card("night", "See You Next Time!", "More Bubbs & Friends songs coming soon", ("bubbs", "Bye bye! See you next time on Bubbs and Friends!")))
    return S
