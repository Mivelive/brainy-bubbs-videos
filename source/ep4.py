"""Bubbs & Friends, Episode 4: The Great Treasure Hunt (1 hour adventure: explore, talk, learn, sing)."""
from show import Talk, Song, Game, Title, Card
from ep1 import FRERE, FRERE_CH, THEME, THEME_CH, L, OLDMAC, OLDMAC_CH, MARY, MARY_CH, LONDON, LONDON_CH, TEN, TEN_CH, \
    WHEELS, WHEELS_CH, ABC, TWINKLE, TWINKLE_CH, actverse, tenverse
from ep3 import HAPPY, HAPPY_CH, BINGO, BINGO_CH, WEASEL, WEASEL_CH, NOODLE, NOODLE_CH, SOUNDS, SOUNDS_CH, noodle, sound, weasel

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep4-the-great-treasure-hunt"
EMOJI = ["1f5fa", "1f37e", "1f9ed", "1f48e", "1fa99", "1f451", "1f5dd", "1f41e", "1f344", "1f333", "1f989", "1f43f", "1f994", "1f980", "1f41a",
         "1f419", "1f433", "1f41f", "1f420", "1f42c", "1f96a", "1f42e", "1f437", "1f414", "1f434", "1f411", "1f410", "1f986", "1f438", "1f308",
         "2601", "2b50", "1f319", "1f697", "1f355", "1fa9f", "2764", "1f535", "1f53a", "1f7e9", "1f34e", "1f34c", "1f353", "1f955", "1f347",
         "1f34a", "1f30a", "2600", "1f40c", "1f430", "1f422", "1f424", "1f41d", "1f98b", "1f426", "1f418", "1f42d", "1f992", "1f44f", "1f9b6",
         "1f389", "1f381", "1f3d6", "1f36a", "1f382", "1f634", "1f440", "1f45f", "1f33c", "1f327", "1f308", "1f44b", "1f60b", "1f923", "1fae7", "1f35c", "1f36e", "1f3b5"]


def adv(lead, act, h, move=None, feat=None):
    line = f"If you're read-y for ad-ven-ture {act}"
    return dict(move=move, feat=feat, lines=[(lead, f"{line} *{h} *{h}"), ("all", f"{line} *{h} *{h}"),
                                             (lead, "If you're read-y for ad-ven-ture then let's go and find the trea-sure"), ("all", f"{line} *{h} *{h}")])


def colour(lead, c, c2, end, code, two=False):
    a = f"Can you see some-thing {c}" if two else f"Can you see some-thing that's {c}"
    b = f"some {c}" if two else f"some-thing {c}"
    return dict(feat=code, lines=[(lead, a), ("all", b), ("all", b), (lead, a.lower().replace("can", "can", 1) + " like"), ("all", end)])


def hunt(lead, animal, snd, code):
    return dict(feat=code, lines=[(lead, "Bubbs and friends went on a hunt"), ("all", "E I E I O"), (lead, f"and on the hunt they found a {animal}"),
                                  ("all", "E I E I O"), ("all", f"with a {snd} {snd} here and a {snd} {snd} there"),
                                  ("all", f"here a {snd} there a {snd} every=eve-ry-where a {snd} {snd}"),
                                  (lead, "Bubbs and friends went on a hunt"), ("all", "E I E I O")])


def shape(lead, a, b, end, codes):
    return dict(feat=codes, mode="big", lines=[(lead, a), ("all", b), ("all", b), (lead, a[0].lower() + a[1:] + " like"), ("all", end)])


def beach(lead, thing, snd, code):
    a, b, c = snd
    return dict(feat=["1f3d6", code], lines=[(lead, f"The {thing} at the beach go {a} {b} {c}"), ("all", f"{a} {b} {c}"), ("all", f"{a} {b} {c}"),
                                             (lead, f"the {thing} at the beach go {a} {b} {c}"), ("all", "down by the sea")])


def tucky(lead, k, h="clap"):
    letters = ["T", "U", "C", "K", "Y"]
    spell = " ".join(f"*{h}" if i < k else L(c) for i, c in enumerate(letters))
    return dict(mode="big", feat="1f422", lines=[(lead, "There was a tur-tle by the pond and Tuck-y was his name-o"), ("all", spell), ("all", spell),
                                                  ("all", spell), ("all", "and Tuck-y was his name-o")])


def G(bg, asker, q, opts, ans, who, a, show=None):
    return Game(bg, (asker, q), opts, ans, (who, a), show)


def episode():
    S = []
    T = lambda bg, *ls: S.append(Talk(bg, list(ls)))
    S.append(Title(SHOW, 4, "The Great Treasure Hunt"))
    S.append(Song("Bubbs and Friends!", "meadow", 122, THEME + " " + THEME, THEME_CH * 2,
                  [dict(lines=[("all", "Bubbs and friends hoo-ray"), ("all", "come a-long and play"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="clap"),
                   dict(lines=[("pip+momo", "Trea-sure hunt hoo-ray"), ("bubbs+tuck", "come and hunt to-day"), ("all", "Bubbs and friends hoo-ray"), ("all", "sing with us to-day")], move="jump")],
                  lead_col="#35b8f0", groove=True))

    # ---------- meet the friends
    T("meadow",
      ("bubbs", "Hello, hello! It's me, Bubbs! I'm round and blue and bouncy, just like a bubble.", None, "boing"),
      ("bubbs", "And I love finding out new things. Today is going to be bubbly brilliant!"),
      ("pip", "Peep peep! And I'm Pip! I'm small, but I'm super duper fast!", None, "jump"),
      ("pip", "Watch this. Zoom! Zoom! Zoom! Did you see me? Peep peep hooray!", None, "slide"),
      ("momo", "Hi friends! I'm Momo. I love hopping, and giggling, and big warm hugs.", None, "boing"),
      ("momo", "Hop hop hooray! Can you hop with me? Hop, hop, hop!"),
      ("tuck", "Hello... I'm... Tuck."),
      ("tuck", "I'm a turtle. I like naps. And snacks. And more snacks."),
      ("pip", "Tuck! You say everything so slowly!"),
      ("tuck", "Slow... and steady. That's my way.", None, "laugh"),
      ("momo", "We love you, Tuck. Even when you take a hundred years to say hello!", None, "laugh"))
    T("meadow",
      ("pip", "Hey! What's that shiny thing in the grass?", "1f37e"),
      ("momo", "It's a bottle! And there's something inside it!"),
      ("bubbs", "Let me pop it open. One, two, three...", None, "pop"),
      ("bubbs", "It's a map! A treasure map!", "1f5fa"),
      ("pip", "Treasure? Real treasure? Peep peep hooray!", None, "jump"),
      ("tuck", "Is the treasure a sandwich?", "1f96a"),
      ("momo", "Tuck! You're always hungry!", None, "laugh"),
      ("bubbs", "The map says: follow the path through the farm, the forest, the pond, the road and the beach."),
      ("bubbs", "And at the end of the rainbow... the treasure chest!", "1f308"),
      ("momo", "Will you come on the hunt with us? Yay! Let's get ready!"))
    S.append(Song("If You're Ready for Adventure", "meadow", 124, HAPPY, HAPPY_CH,
                  [adv("bubbs", "clap your hands", "clap", "clap", "1f44f"), adv("pip", "stomp your feet", "stomp", "jump", "1f9b6"),
                   adv("momo", "jump up high", "boing", "jump", "1f430"), adv("tuck", "shout hoo-ray", "pop", "wiggle", "1f389"),
                   adv("all", "clap your hands", "clap", "clap", "1f44f")],
                  gap=4, lead_col="#f03e8c", intro_say=("pip", "If you're ready for adventure!"), groove=True))
    T("meadow",
      ("pip", "I'm ready! Let's go! Run, run, run!", None, "slide"),
      ("tuck", "Wait for me... I'm coming..."),
      ("momo", "Pip, slow down! Tuck has little legs."),
      ("tuck", "Short legs. Big heart.", None, "laugh"),
      ("bubbs", "Before we go, let's check our backpack. What do explorers need?", "1f9ed"))
    S.append(G("meadow", "bubbs", "Which one helps us find the way? Find the map!", ["1f36a", "1f5fa", "1f45f"], 1, "pip", "The map! Peep peep! Good job!"))
    S.append(G("meadow", "momo", "Which one do we wear on our feet for walking?", ["1f45f", "1f451", "1f96a"], 0, "tuck", "Shoes. Good for walking... slowly."))
    S.append(G("meadow", "tuck", "And which one is my snack? Find the sandwich!", ["1f9ed", "1f96a", "1f5fa"], 1, "momo", "The sandwich! Of course, Tuck!"))

    # ---------- colour hunt in the meadow
    T("meadow",
      ("bubbs", "Look at the meadow. It's full of colours!", "1f33c"),
      ("momo", "The map says: find a colour for every step."),
      ("pip", "I see red! Red, red, red! Over there!", "1f34e"),
      ("tuck", "I see... green. Lots of green. It's grass.", None, "laugh"),
      ("momo", "Let's sing the colour hunt song. Look all around you!"))
    S.append(Song("The Colour Hunt Song", "meadow", 108, MARY, MARY_CH,
                  [colour("pip", "red", "", "a big red ap-ple", "1f34e"), colour("bubbs", "blue", "", "the big blue o-cean", "1f30a"),
                   colour("momo", "yel-low", "", "the yel-low sun-shine", "2600", True), colour("tuck", "green", "", "a green frog-gy hop", "1f438"),
                   colour("pip", "or-ange", "", "a juic-y or-ange", "1f34a", True), colour("momo", "pur-ple", "", "pur-ple grapes to munch", "1f347", True)],
                  tr=4, gap=4, lead_col="#e64980", intro_say=("momo", "The colour hunt song!"), groove=True))
    for asker, col, opts, ans, who, a in [
            ("pip", "red", ["1f34c", "1f34e", "1f966" if False else "1f438"], 1, "momo", "Red! A red apple. Crunch!"),
            ("momo", "yellow", ["1f34c", "1f347", "1f30a"], 0, "pip", "Yellow! A yellow banana!"),
            ("tuck", "green", ["1f34a", "1f353", "1f438"], 2, "bubbs", "Green! The green froggy. Ribbit!"),
            ("bubbs", "orange", ["1f955", "1f347", "1f30a"], 0, "tuck", "Orange. A crunchy orange carrot."),
            ("momo", "purple", ["1f34e", "1f347", "1f34c"], 1, "pip", "Purple grapes! Yummy!"),
            ("pip", "blue", ["1f34e", "1f955", "1f30a"], 2, "momo", "Blue! The big blue ocean!")]:
        S.append(G("meadow", asker, f"Which one is {col}?", opts, ans, who, a))
    T("meadow",
      ("tuck", "All this colour finding made me hungry.", "1f60b"),
      ("pip", "Tuck! We only just started!", None, "laugh"),
      ("bubbs", "Come on, friends. The map says the next stop is... the farm!", "1f5fa"),
      ("pip", "Are we there yet?"),
      ("momo", "Pip, we only took two steps!", None, "laugh"))

    # ---------- are we there yet (walking song)
    S.append(Song("Are We There Yet?", "road", 118, FRERE, FRERE_CH,
                  [dict(move="jump", lines=[("pip", "Are we there yet"), ("pip", "are we there yet"), ("all", "not yet Pip"), ("all", "not yet Pip"),
                                            ("bubbs", "o-ver hills and val-leys"), ("momo", "through the woods and mead-ows"), ("all", "al-most there"), ("all", "al-most there")]),
                   dict(move="sway", lines=[("tuck", "Is it snack time"), ("tuck", "is it snack time"), ("all", "not yet Tuck"), ("all", "not yet Tuck"),
                                            ("momo", "first we find the trea-sure"), ("pip", "then we'll have a sand-wich"), ("all", "yum yum yum"), ("all", "yum yum yum")]),
                   dict(move="clap", lines=[("pip", "Are we there yet"), ("pip", "are we there yet"), ("all", "not yet Pip"), ("all", "not yet Pip"),
                                            ("all", "march a-long to-geth-er"), ("all", "left and right and left foot"), ("all", "here we go"), ("all", "here we go")])],
                  tr=5, gap=4, lead_col="#f08c00", intro_say=("pip", "Are we there yet?"), groove=True))

    # ---------- farm
    T("farm",
      ("bubbs", "We made it to the farm! Look at all the animals!", "1f42e"),
      ("pip", "Moo! Oink! Cluck! Neigh! So many sounds!", None, "honk"),
      ("momo", "The map says: on the farm, find the animal who knows the next clue."),
      ("tuck", "I'll ask the cow. Hello, cow. Quack quack!", "1f42e"),
      ("momo", "Tuck! Cows don't say quack!", None, "laugh"),
      ("tuck", "Oh. What do cows say?"),
      ("pip", "Everybody tell Tuck! Cows say... moo!", None, "jump"),
      ("tuck", "Moo. Ah. That makes more sense.", None, "laugh"),
      ("bubbs", "Let's sing about all the animals we find."))
    S.append(Song("On the Hunt We Found a Cow", "farm", 116, OLDMAC, OLDMAC_CH,
                  [hunt("bubbs", "cow", "moo", "1f42e"), hunt("pip", "pig", "oink", "1f437"), hunt("momo", "hen", "cluck", "1f414"),
                   hunt("tuck", "duck", "quack", "1f986"), hunt("pip", "horse", "neigh", "1f434"), hunt("momo", "sheep", "baa", "1f411"),
                   hunt("all", "goat", "maa", "1f410")],
                  gap=8, lead_col="#e03131", intro_say=("bubbs", "On the hunt we found a cow!"), groove=True))
    T("farm",
      ("tuck", "See? The duck says quack. I was just early.", "1f986", "laugh"),
      ("momo", "Ha ha! Silly Tuck."),
      ("bubbs", "Now let's play the animal sound game!"))
    for asker, q, opts, ans, who, a in [
            ("pip", "Who says moo?", ["1f437", "1f42e", "1f414"], 1, "tuck", "Moo! The cow. Not quack. Moo."),
            ("momo", "Who says oink?", ["1f437", "1f434", "1f411"], 0, "pip", "Oink oink! The pink pig!"),
            ("tuck", "Who says cluck cluck?", ["1f986", "1f410", "1f414"], 2, "momo", "Cluck cluck! The hen!"),
            ("bubbs", "Who says neigh?", ["1f42e", "1f434", "1f437"], 1, "pip", "Neigh! The horse. Giddy up!"),
            ("pip", "Who says baa?", ["1f411", "1f414", "1f986"], 0, "bubbs", "Baa baa! The fluffy sheep!"),
            ("momo", "Who says quack?", ["1f410", "1f42e", "1f986"], 2, "tuck", "Quack! The duck. Finally, it's my turn!")]:
        S.append(G("farm", asker, q, opts, ans, who, a))
    T("farm",
      ("pip", "The hen laid some eggs! Let's count them!", "1f414"),
      ("momo", "Count with us, nice and slow."))
    for n, opts, ans in [(3, ["t:2", "t:3", "t:5"], 1), (5, ["t:5", "t:4", "t:1"], 0), (4, ["t:6", "t:3", "t:4"], 2)]:
        S.append(G("farm", "bubbs", "How many chicks can you see?", opts, ans, "momo",
                   f"{['', '', '', 'Three', 'Four', 'Five'][n]}! " + ", ".join(["One", "two", "three", "four", "five"][:n]) + "!", show=("1f424", n)))
    T("farm",
      ("momo", "Look! The goat is chewing something. It's a clue!", "1f410"),
      ("bubbs", "The clue says: go to the forest, where the tall trees grow.", "1f333"),
      ("pip", "Forest! Let's go! Zoom!", None, "slide"),
      ("tuck", "Is it far?"),
      ("pip", "Are we there yet?"),
      ("momo", "Pip! We haven't even left the farm!", None, "laugh"))

    # ---------- forest: opposites
    T("forest",
      ("bubbs", "Wow. The forest. Look how tall the trees are!", "1f333"),
      ("momo", "It's a little bit dark in here. And a little bit spooky."),
      ("pip", "I'm not scared. Peep! What was that?", None, "jump"),
      ("tuck", "It's just an owl. Hello, owl.", "1f989"),
      ("momo", "Okay. I'm brave. I'm a brave bunny. I'm not scared of anything."),
      ("bubbs", "Momo, look. A tiny ladybug.", "1f41e"),
      ("momo", "Aaah! A bug! Help!", None, "jump"),
      ("pip", "Momo! It's this big. It's teeny tiny!", None, "laugh"),
      ("momo", "Oh. Hello, little ladybug. You're actually very cute.", "1f41e"),
      ("tuck", "The ladybug says hello. In a very small voice.", None, "laugh"),
      ("bubbs", "The forest is full of opposites. Big trees and tiny bugs! High branches and low mushrooms!", "1f344"),
      ("momo", "Let's do the opposites song. Stand up!"))
    S.append(Song("The Opposites Song", "forest", 112, LONDON, LONDON_CH,
                  [actverse("bubbs", "Reach up high and", "touch the sky", "reach"), actverse("momo", "Crouch down low and", "touch the ground", "sway"),
                   actverse("pip", "Make your-self so", "big and tall", "reach"), actverse("tuck", "Make your-self so", "ti-ny small", "sway"),
                   actverse("pip", "Tuck goes ve-ry", "slow slow slow", "sway"), actverse("tuck", "Pip goes ve-ry", "fast fast fast", "jump"),
                   actverse("all", "Reach up high and", "touch the sky", "reach")],
                  tr=2, gap=6, lead_col="#2f9e44", intro_say=("momo", "The opposites song!"), groove=True))
    T("forest",
      ("tuck", "I was very good at slow.", None, "laugh"),
      ("pip", "And I was very good at fast!", None, "slide"),
      ("bubbs", "Let's play opposites. I say one, you find the other!"))
    for asker, q, opts, ans, who, a in [
            ("bubbs", "The elephant is big. Which one is small?", ["1f418", "1f42d", "1f992"], 1, "momo", "The mouse! The mouse is small. Squeak!"),
            ("pip", "The snail is slow. Which one is fast?", ["1f40c", "1f422", "1f697"], 2, "pip", "The car! Fast like me! Vroom!"),
            ("momo", "The sun is in the day. What do we see at night?", ["2600", "1f319", "1f308"], 1, "bubbs", "The moon! We see the moon at night."),
            ("tuck", "The giraffe is tall. Which one is short?", ["1f992", "1f422", "1f333"], 1, "tuck", "The turtle. Short. And handsome.")]:
        S.append(G("forest", asker, q, opts, ans, who, a))
    T("forest",
      ("momo", "Look at the squirrel! He's carrying acorns.", "1f43f"),
      ("pip", "And a hedgehog! He's so spiky!", "1f994"),
      ("bubbs", "Forest animals are very busy. Let's count them!"))
    for code, n, opts, ans, name in [("1f344", 4, ["t:4", "t:2", "t:6"], 0, "mushrooms"), ("1f41e", 6, ["t:3", "t:6", "t:5"], 1, "ladybugs"),
                                     ("1f43f", 2, ["t:1", "t:3", "t:2"], 2, "squirrels")]:
        S.append(G("forest", "momo", f"How many {name} can you see?", opts, ans, "pip",
                   f"{['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six'][n]} {name}! Peep peep hooray!", show=(code, n)))
    T("forest",
      ("momo", "Six ladybugs! And I'm not even scared now.", "1f41e"),
      ("tuck", "Proud of you, Momo."),
      ("bubbs", "The owl has a clue for us! Owl, what does it say?", "1f989"),
      ("bubbs", "Who-who. Go to the pond, and count the friends who swim and hop."),
      ("pip", "That was a good owl voice, Bubbs!", None, "laugh"),
      ("tuck", "The pond... I love the pond. That's where I grew up."))

    # ---------- pond
    T("pond",
      ("tuck", "Welcome... to my pond. This is my favourite place in the whole world.", "1f422"),
      ("momo", "It's so pretty, Tuck! Look at the lily pads!"),
      ("pip", "And the froggies! Ribbit, ribbit!", "1f438"),
      ("tuck", "Froggies hop. Duckies swim. Fishies splash. And turtles... nap.", None, "laugh"),
      ("bubbs", "Let's count all the pond friends, all the way to ten!"))
    S.append(Song("Ten Little Pond Friends", "pond", 112, TEN, TEN_CH,
                  [tenverse("pip", "frog-gies", "hop", "1f438"), tenverse("momo", "duck-ies", "swim", "1f986"),
                   tenverse("tuck", "fish-ies", "splash", "1f41f"), tenverse("bubbs", "bub-bles", "pop", "1fae7"), tenverse("all", "frog-gies", "hop", "1f438")],
                  tr=5, gap=4, lead_col="#1c7ed6", intro_say=("tuck", "Ten little pond friends."), groove=True))
    T("pond",
      ("pip", "I counted all the way to ten! Peep peep hooray!", None, "jump"),
      ("tuck", "I counted to three. Then I had a nap.", "1f634", "laugh"),
      ("momo", "Tuck! Let's play a counting game."))
    for code, n, opts, ans in [("1f438", 3, ["t:3", "t:7", "t:1"], 0), ("1f986", 7, ["t:5", "t:8", "t:7"], 2), ("1f41f", 5, ["t:4", "t:5", "t:9"], 1),
                               ("1f422", 1, ["t:1", "t:2", "t:10"], 0)]:
        word = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten'][n]
        S.append(G("pond", "bubbs", "How many can you count?", opts, ans, "tuck" if code == "1f422" else "momo",
                   "One turtle. That's me!" if code == "1f422" else f"{word}! Great counting!", show=(code, n)))
    T("pond",
      ("momo", "Tuck, I know a song about a turtle. And his name is... Tucky!", "1f422"),
      ("tuck", "A song? About me? Oh... I'm blushing."),
      ("pip", "Let's spell your name, Tuck! T, U, C, K, Y!"),
      ("bubbs", "And each time, we swap a letter for a clap!", "1f44f"))
    S.append(Song("Tucky Was His Name-O", "pond", 118, BINGO, BINGO_CH,
                  [tucky("momo", 0), tucky("pip", 1), tucky("bubbs", 2), tucky("momo", 3), tucky("pip", 4), tucky("all", 5), tucky("all", 5, "boing")],
                  gap=4, lead_col="#2f9e44", intro_say=("momo", "Tucky was his name-o!"), groove=True))
    T("pond",
      ("tuck", "That was the best song ever. I might cry a little.", None, "laugh"),
      ("momo", "Aww. Group hug!"),
      ("pip", "Squeeze! Hug! Peep!", None, "pop"))
    S.append(G("pond", "pip", "Tucky starts with which letter?", ["t:T", "t:B", "t:M"], 0, "tuck", "T. T is for Tuck. And turtle. And tummy."))
    S.append(G("pond", "momo", "Which letter is at the end of Tucky?", ["t:K", "t:Y", "t:U"], 1, "bubbs", "Y! T, U, C, K, Y!"))
    T("pond",
      ("bubbs", "Look! A message in the water. Ripples are making letters!"),
      ("bubbs", "It says: next, go down the road. Look for shapes along the way."),
      ("pip", "Shapes! I love shapes! Are we there yet?"),
      ("tuck", "Pip... we haven't even started walking.", None, "laugh"))

    # ---------- road: shapes
    T("road",
      ("bubbs", "Here's the long, long road. Shapes are everywhere!", "1f697"),
      ("pip", "The wheels on that car are circles! Round and round!", "1f535"),
      ("momo", "And that pizza is a triangle! Pointy!", "1f355"),
      ("tuck", "Pizza... where?", "1f60b"),
      ("momo", "Tuck! It's just a picture!", None, "laugh"),
      ("bubbs", "Let's sing about shapes!"))
    S.append(Song("The Shape Song", "road", 108, MARY, MARY_CH,
                  [shape("bubbs", "A cir-cle goes round and round", "round and round", "a wheel on a car", ["1f535", "1f697"]),
                   shape("momo", "A tri-an-gle has three sides", "three flat sides", "a slice of piz-za", ["1f53a", "1f355"]),
                   shape("pip", "A square has four sides the same", "four flat sides", "a big win-dow pane", ["1f7e9", "1fa9f"]),
                   shape("tuck", "A star has five point-y points", "point-y points", "a star in the sky", ["2b50", "1f319"]),
                   shape("momo", "A heart is for love and hugs", "love and hugs", "a hug for my friends", ["2764", "1f917" if False else "1f44b"])],
                  tr=4, gap=4, lead_col="#ae3ec9", intro_say=("bubbs", "The shape song!"), groove=True))
    for asker, q, opts, ans, who, a in [
            ("pip", "Which one is a circle?", ["1f53a", "1f535", "2b50"], 1, "bubbs", "The circle! Round and round!"),
            ("momo", "Which one is a triangle?", ["1f53a", "1f7e9", "2764"], 0, "pip", "Triangle! One, two, three sides!"),
            ("tuck", "Which one is a star?", ["1f535", "2764", "2b50"], 2, "momo", "The star! Twinkle twinkle!"),
            ("bubbs", "Which one is a heart?", ["2764", "1f53a", "1f7e9"], 0, "tuck", "The heart. Love and hugs."),
            ("momo", "Which one is a square?", ["2b50", "1f7e9", "1f535"], 1, "pip", "The square! Four sides the same!"),
            ("pip", "Pizza is shaped like a...?", ["t:circle", "t:triangle", "t:square"], 1, "tuck", "A triangle. A delicious triangle.")]:
        S.append(G("road", asker, q, opts, ans, who, a))
    T("road",
      ("pip", "Beep beep! Let's ride the bus to the beach!", "1f697"),
      ("momo", "The beach! I can smell the sea!", "1f30a"),
      ("tuck", "Are we there yet?"),
      ("pip", "Tuck! That's my line!", None, "laugh"),
      ("tuck", "I wanted to try it. It's fun.", None, "laugh"))

    # ---------- beach
    T("beach",
      ("momo", "We're at the beach! Look at the waves!", "1f30a"),
      ("pip", "Splash! Splash! The water's cold! Peep!", None, "jump"),
      ("bubbs", "The sand is warm and the sea is so blue."),
      ("tuck", "I'm going to have a little nap in the sun.", "2600"),
      ("momo", "Tuck! Watch out for the crab!", "1f980"),
      ("tuck", "Ow! Snap snap! That crab pinched my tail!", None, "bonk"),
      ("pip", "Ha ha! Tuck jumped! Tuck never jumps!", None, "laugh"),
      ("tuck", "It was a very small jump.", None, "laugh"),
      ("bubbs", "Let's sing about all the sounds at the beach!"))
    S.append(Song("At the Beach", "beach", 116, WHEELS, WHEELS_CH,
                  [beach("bubbs", "waves", ("splash", "splash", "splash"), "1f30a"), beach("pip", "crabs", ("snap", "snap", "snap"), "1f980"),
                   beach("momo", "fish", ("swish", "swish", "swish"), "1f420"), beach("tuck", "birds", ("squawk", "squawk", "squawk"), "1f426"),
                   beach("pip", "friends", ("dig", "dig", "dig"), "1f41a"), beach("all", "waves", ("splash", "splash", "splash"), "1f30a")],
                  gap=8, lead_col="#1098ad", intro_say=("momo", "At the beach!"), groove=True))
    T("beach",
      ("bubbs", "Look in the sea! So many sea animals!", "1f419"),
      ("momo", "An octopus has eight wiggly arms!", "1f419"),
      ("pip", "And a whale! A great big whale! Splash!", "1f433"),
      ("tuck", "And a dolphin. Dolphins are clever. Like me.", "1f42c", "laugh"))
    for asker, q, opts, ans, who, a in [
            ("momo", "Which one has eight arms?", ["1f419", "1f980", "1f433"], 0, "pip", "The octopus! Wiggle wiggle!"),
            ("pip", "Which one goes snap snap?", ["1f42c", "1f980", "1f41f"], 1, "tuck", "The crab. I know. I remember.", ),
            ("tuck", "Which one is the biggest?", ["1f41f", "1f41a", "1f433"], 2, "bubbs", "The whale! The biggest animal in the sea!"),
            ("bubbs", "Which one is a shell?", ["1f41a", "1f420", "1f419"], 0, "momo", "A shell! Hold it to your ear and listen!")]:
        S.append(G("beach", asker, q, opts, ans, who, a))
    for code, n, opts, ans in [("1f41a", 4, ["t:4", "t:3", "t:8"], 0), ("1f980", 2, ["t:5", "t:2", "t:6"], 1), ("1f420", 6, ["t:7", "t:4", "t:6"], 2)]:
        word = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six'][n]
        S.append(G("beach", "momo", "How many can you count?", opts, ans, "pip", f"{word}! Peep peep hooray!", show=(code, n)))
    T("beach",
      ("pip", "I found something in the sand! A golden key!", "1f5dd", "pop"),
      ("bubbs", "Bubbly brilliant, Pip! That must open the treasure chest!"),
      ("momo", "The map says: now look up, and follow the rainbow!", "1f308"),
      ("tuck", "But there's no rainbow. Just clouds.", "2601"),
      ("bubbs", "Oh! Feel that? A little rain...", "1f327"),
      ("pip", "Rain? Then the sun? That makes a rainbow!", "1f308", "jump"))

    # ---------- rainbow
    T("rainbow",
      ("momo", "Wow! Look at the rainbow! It's beautiful!", "1f308"),
      ("bubbs", "A rainbow has so many colours. Red, orange, yellow, green, blue and purple!"),
      ("tuck", "And at the end of the rainbow... a sandwich?", "1f96a"),
      ("pip", "The treasure, Tuck! The treasure!", None, "laugh"),
      ("momo", "Let's sing the rainbow song!"))
    S.append(Song("The Rainbow Song", "rainbow", 104, TWINKLE, TWINKLE_CH,
                  [dict(mode="rise", feat="1f308", lines=[("momo", "Red and or-ange yel-low green"), ("momo", "blue and pur-ple in the sky"), ("all", "rain-bow col-ours shin-ing bright"),
                                                          ("all", "af-ter rain the sun comes out"), ("momo", "red and or-ange yel-low green"), ("all", "blue and pur-ple hip hoo-ray")]),
                   dict(mode="rise", feat="1f308", lines=[("all", "Red and or-ange yel-low green"), ("all", "blue and pur-ple in the sky"), ("all", "rain-bow col-ours shin-ing bright"),
                                                          ("all", "af-ter rain the sun comes out"), ("all", "red and or-ange yel-low green"), ("all", "blue and pur-ple hip hoo-ray")])],
                  lead_col="#7048e8", intro_say=("momo", "The rainbow song!"), groove=True))
    for asker, q, opts, ans, who, a in [
            ("pip", "What comes after rain and sun?", ["2601", "1f308", "1f319"], 1, "momo", "A rainbow! Hooray!"),
            ("tuck", "What colour is the sun?", ["t:blue", "t:yellow", "t:green"], 1, "bubbs", "Yellow! The yellow sunshine!"),
            ("bubbs", "What colour is the grass?", ["t:green", "t:red", "t:purple"], 0, "pip", "Green! Green grass!"),
            ("momo", "What colour is a strawberry?", ["t:blue", "t:orange", "t:red"], 2, "tuck", "Red. Red and yummy.")]:
        S.append(G("rainbow", asker, q, opts, ans, who, a))

    # ---------- the treasure
    T("rainbow",
      ("bubbs", "Look! At the end of the rainbow! The treasure chest!", "1f381"),
      ("pip", "We found it! We found it! Peep peep hooray!", None, "jump"),
      ("momo", "Hop hop hooray!", None, "boing"),
      ("tuck", "We... found... it. Slow and steady wins!", None, "laugh"),
      ("bubbs", "Pip, you have the golden key. Let's open it together!", "1f5dd"),
      ("momo", "Sing with us while we open it!"))
    S.append(Song("Round the Treasure Chest", "rainbow", 120, WEASEL, WEASEL_CH,
                  [weasel("bubbs", "Round and round the trea-sure chest", "the friends all looked in-side it", "they turned the key and o-pened it",
                          "goes the trea-sure", "1f381"),
                   weasel("pip", "Pip was hop-ping up and down", "Tuck was hop-ing for a snack", "Mo-mo gave the lid a push and", "goes the trea-sure", "1f5dd"),
                   weasel("momo", "In the chest a shin-y thing", "a gold-en star that's spark-ly", "the trea-sure is our friend-ship and", "goes a big hug", "2b50"),
                   weasel("tuck", "Gold-en coins and spark-ly gems", "a crown for lit-tle Pip-py", "and Tuck-y found a sand-wich so", "goes his tum-my", "1f96a"),
                   weasel("all", "Round and round the trea-sure chest", "the friends all looked in-side it", "they turned the key and o-pened it",
                          "goes the trea-sure", "1f48e")],
                  gap=4, lead_col="#f59f00", intro_say=("pip", "Round the treasure chest!"), groove=True))
    T("rainbow",
      ("momo", "Look inside! Gold coins! And sparkly gems! And a crown!", "1f48e"),
      ("pip", "A crown! I'm the king! Peep!", "1f451", "jump"),
      ("bubbs", "And a golden star. It says: the best treasure is good friends.", "2b50"),
      ("momo", "Aww. That's true. You're my treasure, Bubbs. And Pip. And Tuck."),
      ("tuck", "And look at the bottom of the chest..."),
      ("tuck", "A sandwich! I knew it! I knew there was a sandwich!", "1f96a", "laugh"),
      ("pip", "Ha ha ha! Tuck was right all along!", None, "laugh"),
      ("tuck", "Slow and steady... and hungry. Nom nom nom."))
    for code, n, opts, ans, name in [("1fa99", 5, ["t:5", "t:3", "t:4"], 0, "gold coins"), ("1f48e", 3, ["t:6", "t:3", "t:2"], 1, "gems"),
                                     ("2b50", 8, ["t:6", "t:7", "t:8"], 2, "stars")]:
        word = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight'][n]
        S.append(G("rainbow", "bubbs", f"How many {name} are in the treasure?", opts, ans, "momo", f"{word} {name}! We're rich in friends!", show=(code, n)))

    # ---------- party: letters, dance, silly sounds
    T("playroom",
      ("bubbs", "Back home with our treasure. Let's have a treasure party!", "1f389"),
      ("pip", "A party! Can we sing the ABC song?"),
      ("momo", "Every word on our map was made with letters. Let's sing them all!"))
    S.append(Song("The ABC Song", "playroom", 104, ABC, TWINKLE_CH,
                  [dict(mode="big", lines=[(w, L(t)) for w, t in [("bubbs", "A B C D E F G"), ("pip", "H I J K L M N O P"), ("momo", "Q R S"), ("tuck", "T U V"),
                                                                    ("pip", "W=dou-ble-you X"), ("momo", "Y and Z")]] +
                        [("all", "now I know my " + L("A B") + " Cs=sees"), ("all", "next time won't you sing with me")]),
                   dict(mode="big", lines=[("all", L(t)) for t in ["A B C D E F G", "H I J K L M N O P", "Q R S", "T U V", "W=dou-ble-you X", "Y and Z"]] +
                        [("all", "now I know my " + L("A B") + " Cs=sees"), ("all", "next time won't you sing with me")])],
                  lead_col="#2f9e44", intro_say=("bubbs", "The A B C Song!"), groove=True))
    for asker, q, opts, ans, who, a in [
            ("momo", "M is for Momo. Which letter is M?", ["t:W", "t:M", "t:N"], 1, "momo", "M! M is for me, Momo!"),
            ("pip", "P is for Pip. Which letter is P?", ["t:P", "t:B", "t:R"], 0, "pip", "P! P is for Pip! Peep!"),
            ("bubbs", "B is for Bubbs. Which letter is B?", ["t:D", "t:P", "t:B"], 2, "bubbs", "B! B is for Bubbs, and bubbles!"),
            ("tuck", "S is for sandwich. Which letter is S?", ["t:S", "t:Z", "t:C"], 0, "tuck", "S. My favourite letter. Sandwich.")]:
        S.append(G("playroom", asker, q, opts, ans, who, a))
    T("playroom",
      ("pip", "Freeze dance! Freeze dance! Please!", "1f3b5", "jump"),
      ("tuck", "Freezing is my best move. I'm great at standing still."),
      ("momo", "Move like the animals we met. And when we say freeze... stop!"))
    S.append(Song("The Animal Freeze Dance", "playroom", 126, NOODLE, NOODLE_CH,
                  [noodle("momo", "Hop just like a bun-ny", "hop-py hop-py *boing *boing", "swim just like a fish-y", "swish-y swish-y *pop", ["1f430", "1f41f"], "jump"),
                   noodle("tuck", "Crawl just like a tur-tle", "slow-ly slow-ly *bonk *bonk", "run just like a chick-en", "peep-y peep-y *tweet", ["1f422", "1f424"], "sway"),
                   noodle("pip", "Wig-gle like a noo-dle", "wig-gle wig-gle *boing *boing", "wob-ble like a jel-ly", "wob-ble wob-ble *bonk", ["1f35c", "1f36e"], "wiggle"),
                   noodle("all", "Hop just like a bun-ny", "hop-py hop-py *boing *boing", "swim just like a fish-y", "swish-y swish-y *pop", ["1f430", "1f41f"], "jump")],
                  gap=8, lead_col="#f76707", intro_say=("pip", "The animal freeze dance!"), groove=True))
    T("playroom",
      ("momo", "Pip! You moved! I saw your feather wiggle!", None, "laugh"),
      ("pip", "That was the wind!"),
      ("tuck", "I didn't move at all. I was asleep.", "1f634", "laugh"))
    for asker, q, opts, ans, who, a in [
            ("tuck", "Which one hops?", ["1f430", "1f41f", "1f422"], 0, "momo", "The bunny! Hop hop hooray! Just like me!"),
            ("momo", "Which one crawls slowly?", ["1f424", "1f422", "1f430"], 1, "tuck", "The turtle. Slow and steady."),
            ("bubbs", "Which one says peep peep?", ["1f424", "1f41f", "1f418"], 0, "pip", "The chick! Peep peep! That's me!")]:
        S.append(G("playroom", asker, q, opts, ans, who, a))
    T("playroom",
      ("tuck", "Time for the silly sound song. I've been practising.", None, "honk"),
      ("pip", "Copy our sounds, okay? Ready?"))
    S.append(Song("The Silly Sound Song", "playroom", 126, SOUNDS, SOUNDS_CH,
                  [sound("tuck", "Tuck", "honk"), sound("pip", "Pip", "tweet"), sound("momo", "Mo-mo", "boing"), sound("bubbs", "Bubbs", "pop"),
                   sound("all", "", "honk", "Tuck goes *honk Pip goes *tweet")],
                  gap=4, lead_col="#7048e8", intro_say=("tuck", "The silly sound song!"), groove=True))

    # ---------- favourites again
    T("playroom",
      ("momo", "That was so much fun. Can we sing our favourite songs again?"),
      ("pip", "Yes! Yes! Faster this time!", None, "jump"),
      ("tuck", "Can we start with my song? Tucky?"),
      ("bubbs", "Of course, Tuck. This time every missing letter goes boing!", None, "boing"))
    S.append(Song("Tucky, Boing Boing!", "pond", 130, BINGO, BINGO_CH, [tucky("all", 2, "boing"), tucky("all", 3, "boing"), tucky("all", 4, "boing"), tucky("all", 5, "boing")],
                  gap=4, lead_col="#2f9e44", groove=True))
    S.append(G("pond", "pip", "Which one is Tucky?", ["1f438", "1f422", "1f986"], 1, "tuck", "Me. The famous Tucky."))
    T("forest",
      ("momo", "Now opposites! But super fast!"),
      ("tuck", "Fast? I only do slow."),
      ("pip", "You can do it, Tuck! I believe in you!", None, "laugh"))
    S.append(Song("The Opposites Song... Faster!", "forest", 132, LONDON, LONDON_CH,
                  [actverse("all", "Reach up high and", "touch the sky", "reach"), actverse("all", "Crouch down low and", "touch the ground", "sway"),
                   actverse("all", "Make your-self so", "big and tall", "reach"), actverse("all", "Make your-self so", "ti-ny small", "sway")],
                  tr=2, gap=4, lead_col="#2f9e44", groove=True))
    T("forest",
      ("tuck", "Phew. That was the fastest I have ever been.", None, "laugh"),
      ("pip", "Tuck! You were amazing!"))
    S.append(G("forest", "momo", "Which one is up high in the sky?", ["1f344", "1f426", "1f40c"], 1, "bubbs", "The bird! Up high in the sky!"))
    S.append(G("forest", "bubbs", "Which one is down low on the ground?", ["2601", "1f319", "1f344"], 2, "momo", "The mushroom! Down low!"))
    T("farm",
      ("bubbs", "Let's visit the farm animals one more time!", "1f42e"),
      ("tuck", "I promise I won't say quack to the cow.", None, "laugh"))
    S.append(Song("On the Hunt, Again!", "farm", 124, OLDMAC, OLDMAC_CH,
                  [hunt("all", "cow", "moo", "1f42e"), hunt("all", "pig", "oink", "1f437"), hunt("all", "sheep", "baa", "1f411")],
                  gap=4, lead_col="#e03131", groove=True))
    S.append(G("farm", "pip", "Which one says baa?", ["1f42e", "1f411", "1f437"], 1, "momo", "Baa baa! The fluffy sheep!"))
    T("meadow",
      ("pip", "Colour hunt! Colour hunt! Look around your room. What colours can you see?", "1f308"),
      ("momo", "Point to something red. Now something blue!"))
    S.append(Song("The Colour Hunt, Again!", "meadow", 116, MARY, MARY_CH,
                  [colour("all", "red", "", "a big red ap-ple", "1f34e"), colour("all", "blue", "", "the big blue o-cean", "1f30a"),
                   colour("all", "green", "", "a green frog-gy hop", "1f438")],
                  tr=4, gap=4, lead_col="#e64980", groove=True))
    S.append(G("meadow", "tuck", "Which one is red? Find the strawberry!", ["1f353", "1f34c", "1f347"], 0, "pip", "The red strawberry! Yum!"))
    T("pond",
      ("tuck", "Back to my pond. Let's count to ten again.", "1f422"),
      ("bubbs", "Hold up your fingers! Ready?"))
    S.append(Song("Ten Little Pond Friends, Again!", "pond", 122, TEN, TEN_CH,
                  [tenverse("all", "frog-gies", "hop", "1f438"), tenverse("all", "fish-ies", "splash", "1f41f"), tenverse("all", "duck-ies", "swim", "1f986")],
                  tr=5, gap=4, lead_col="#1c7ed6", groove=True))
    S.append(G("pond", "momo", "How many froggies can you see?", ["t:9", "t:10", "t:8"], 1, "pip", "Ten! Ten little froggies!", show=("1f438", 10)))
    T("beach",
      ("momo", "And the beach! I want to splash again!", "1f30a"),
      ("tuck", "I'll keep my tail away from the crab this time.", "1f980", "laugh"))
    S.append(Song("At the Beach, Again!", "beach", 124, WHEELS, WHEELS_CH,
                  [beach("all", "waves", ("splash", "splash", "splash"), "1f30a"), beach("all", "crabs", ("snap", "snap", "snap"), "1f980"),
                   beach("all", "fish", ("swish", "swish", "swish"), "1f420")], gap=4, lead_col="#1098ad", groove=True))
    S.append(G("beach", "bubbs", "Which one lives in the sea?", ["1f42e", "1f42c", "1f43f"], 1, "momo", "The dolphin! Splash splash!"))

    # ---------- reprise and goodnight
    T("meadow",
      ("bubbs", "What an adventure! Let's remember everywhere we went."),
      ("momo", "The farm! With the cow who doesn't say quack.", "1f42e", "laugh"),
      ("pip", "The forest! With Momo's scary teeny tiny ladybug!", "1f41e", "laugh"),
      ("tuck", "My pond. And my song. Tucky."),
      ("momo", "The road with all the shapes, and the beach with the snappy crab!", "1f980"),
      ("bubbs", "And the rainbow, and the treasure. Bubbly brilliant!", "1f308"),
      ("pip", "One more adventure song! Super fast!", None, "jump"))
    S.append(Song("If You're Ready... Super Fast!", "meadow", 140, HAPPY, HAPPY_CH,
                  [adv("all", "clap your hands", "clap", "clap", "1f44f"), adv("all", "jump up high", "boing", "jump", "1f430"),
                   adv("all", "shout hoo-ray", "pop", "wiggle", "1f389")], gap=4, lead_col="#f03e8c", groove=True))
    S.append(G("meadow", "pip", "What did we find at the end of the rainbow?", ["1f381", "1f344", "1f697"], 0, "bubbs", "The treasure chest!"))
    S.append(G("meadow", "momo", "Who pinched Tuck's tail at the beach?", ["1f433", "1f980", "1f41e"], 1, "tuck", "The crab. We're friends now. Mostly."))
    S.append(G("meadow", "tuck", "And what was at the bottom of the chest?", ["1f96a", "1f451", "1f48e"], 0, "pip", "A sandwich for Tuck! Ha ha!"))
    T("sunset",
      ("momo", "The sun is going down. What a lovely day.", "2600"),
      ("pip", "I'm not tired. I'm not tired at all. Yawn...", None, "laugh"),
      ("tuck", "I am tired. I'm always tired. It's nice.", "1f634"),
      ("bubbs", "Thank you for coming on the treasure hunt with us. You're our treasure too."),
      ("momo", "Let's sing goodbye."))
    S.append(Song("The Goodbye Song", "sunset", 104, FRERE, FRERE_CH,
                  [dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("pip+momo", "thank you for the hunt-ing"),
                               ("bubbs+tuck", "thank you for the sing-ing"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="clap"),
                   dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "see you soon"), ("all", "see you soon"), ("all", "we will sing to-mor-row"),
                               ("all", "we will dance to-mor-row"), ("all", "bye bye bye"), ("all", "bye bye bye")], move="wiggle")],
                  tr=5, lead_col="#f59f00", groove=True))
    T("night",
      ("bubbs", "Look at the stars. Twinkle, twinkle.", "2b50"),
      ("tuck", "Goodnight, Pip. Goodnight, Momo. Goodnight, Bubbs."),
      ("pip", "Goodnight, Tuck. Thanks for sharing your sandwich."),
      ("tuck", "I didn't share it."),
      ("momo", "Ha ha! Goodnight, everyone.", None, "laugh"))
    S.append(Song("Twinkle, Twinkle, Little Star", "night", 84, TWINKLE, TWINKLE_CH,
                  [dict(mode="twinkle", lines=[("momo", "Twin-kle twin-kle lit-tle star"), ("momo", "how I won-der what you are"), ("all", "up a-bove the world so high"),
                                               ("all", "like a dia-mond in the sky"), ("momo", "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")]),
                   dict(mode="twinkle", lines=[("bubbs", "Twin-kle twin-kle moon so bright"), ("bubbs", "shin-ing soft-ly through the night"), ("all", "close your eyes and have a rest"),
                                               ("all", "dream of all you love the best"), ("bubbs", "twin-kle twin-kle lit-tle star"), ("all", "night night friends from near and far")])],
                  soft=True, lead_col="#f59f00", intro_say=("momo", "Twinkle, twinkle, little star.")))
    S.append(Card("night", "See You Next Time!", "More Bubbs & Friends adventures coming soon", ("bubbs", "Bye bye! See you next time on Bubbs and Friends!")))
    return S
