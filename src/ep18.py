"""Bubbs & Friends, Episode 18: Bubbs' Fruit Market Day (about 50 minutes).

An educational story with a goal: make a rainbow fruit salad to share at a picnic. The friends write a shopping list,
go to the market, learn fruit and vegetable names, colours, shapes and tastes, count rolling apples, pick fruit in the
orchard, find out what grows up in trees and down in the ground, wash their hands, and make the salad. Running gags:
Tuck keeps nibbling the shopping, Pip asks "Are we there yet?", and Pip won't try broccoli until a brave tiny bite
(trying new food). Classic rhymes (Apples and Bananas, One Potato, Five Fat Peas, Pat-a-Cake, Hot Cross Buns) sit
beside original songs written like the Good Morning song the user liked: each friend sings a turn with an action and an
everybody chorus comes back between turns, over gentle ukulele, glockenspiel and claps. v4 engine (bfx4)."""
import show
import bfx
import ep13  # noqa: F401  (helpers, emoji and home places)
import bfx4
from bfx4 import MoveTalk, MoveGame, MusicSong, sec

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep18-bubbs-fruit-market-day"
TITLE = "Bubbs' Fruit Market Day"

bfx4.BG4.update({"kitchen4": "kitchen.png", "market4": "market.png", "orchard4": "orchard.png", "veg4": "vegpatch.png",
                 "picnic4": "picnic.png", "night4": "night.png"})
AMB = {"kitchen4": "playroom", "market4": "park", "orchard4": "park", "veg4": "park", "picnic4": "park", "night4": "night"}
_amb = bfx.ambient
bfx.ambient = lambda f, T, bgname, seed=0: _amb(f, T, AMB.get(bgname, bgname), seed)

APPLE, GAPPLE, BANANA, ORANGE, LEMON, PEAR, GRAPES, STRAW = "1f34e", "1f34f", "1f34c", "1f34a", "1f34b", "1f350", "1f347", "1f353"
MELON, CHERRY, BLUE, PINE, KIWI, PEACH, MANGO = "1f349", "1f352", "1fad0", "1f34d", "1f95d", "1f351", "1f96d"
CARROT, BROC, CORN, POTATO, TOMATO, CUKE, PEAS, AUBERG, PEPPER, LETTUCE = ("1f955", "1f966", "1f33d", "1f954", "1f345",
                                                                          "1f952", "1fadb", "1f346", "1fad1", "1f96c")
BASKET, CART, COIN, LIST, BOWL, SOAP, MUSCLE, TREE, SEED = "1f9fa", "1f6d2", "1fa99", "1f4dd", "1f963", "1f9fc", "1f4aa", "1f333", "1f331"
CAKE, BREAD, SUN, MOON, STAR, HEART = "1f370", "1f35e", "2600", "1f319", "2b50", "2764"

EMOJI = sorted(set(["1f36d", "1f91d", "1f4a7"] + ep13.EMOJI + [
    APPLE, GAPPLE, BANANA, ORANGE, LEMON, PEAR, GRAPES, STRAW, MELON, CHERRY, BLUE, PINE, KIWI, PEACH, MANGO, CARROT,
    BROC, CORN, POTATO, TOMATO, CUKE, PEAS, AUBERG, PEPPER, LETTUCE, BASKET, CART, COIN, LIST, BOWL, SOAP, MUSCLE, TREE,
    SEED, CAKE, BREAD, SUN, MOON, STAR, HEART,
    "1f44b", "1f44f", "1f31f", "1f917", "1f44d", "1f44e", "1f4a4", "1f971", "1f634", "1f3b5", "1f442", "1f440", "1f622",
    "1f60a", "1f389", "1f4a7", "1f308", "1f7e5", "1f7e8", "1f7e9", "1f7e6", "1f7e7", "1f7ea", "1f534", "1f7e2", "1f7e1",
    "1f7e0", "1f7e3", "1f7e4", "1f53a", "1f4cf", "1f600", "1f62e", "1f926", "1f928", "1f922", "1f60b", "1f924", "1f633",
    "1f929", "1f91d", "1f64f", "2b06", "2b07", "1f697", "1f6b6", "1f45f", "1f524", "1f36c", "1f36d", "1f418", "1f42d",
    "1f41b", "1f41d", "1f98b", "1f3e0", "1f3ea", "1f4b0", "1f381", "1f95b", "1f9c0", "1f36a", "1f950", "1f96f",
    "0031_20e3", "0032_20e3", "0033_20e3", "0034_20e3", "0035_20e3", "0036_20e3"]))

S = []


def T(bg, *ls):
    S.append(MoveTalk(bg, list(ls)))


def G(bg, asker, q, opts, ans, who, a, show_=None):
    S.append(MoveGame(bg, (asker, q), opts, ans, (who, a), show_))


STYLE = ("Cheerful original preschool children's song for a kids' TV cartoon, {extra}, a bright warm young female lead "
         "singing every word slowly and very clearly in friendly well-spoken English, a small group of happy kids joining "
         "in on the chorus, simple catchy melody, major key, about {bpm} BPM, clean bright studio mix")
GM = "gentle ukulele, glockenspiel and soft hand claps, sunny and warm, call and response"


def SONG(title, bg, sections, extra, bpm, dur, col="#ff5d8f"):
    S.append(MusicSong(title, bg, sections, STYLE.format(extra=extra, bpm=bpm), dur=dur, bpm=bpm, lead_col=col))


def title_card(bg):
    s = bfx.QuickTitle(SHOW, 18, TITLE)
    s.bgname = bg
    S.append(s)


def episode():
    S.clear()
    # ================================================================ 1. Good morning and the big plan
    T("kitchen4", ("bubbs", "Good morning, friends! Today we're going to the fruit market!", APPLE, "jump"),
      ("bubbs", "Let's sing our good morning song!", SUN, "laugh"))
    title_card("kitchen4")
    SONG("Rise and Shine", "kitchen4", [
        sec("bubbs", "Rise and shine, it's a brand new day,", "Open the curtains, the sun's come to play!", feat=SUN, move="reach"),
        sec("all", "Good morning to you, good morning to me,", "Good morning, good morning, as happy as can be!", tag="Chorus", feat="1f44b", move="jump"),
        sec("momo", "Give a big stretch, like a tall, tall tree,", "Touch your toes, one, two, three!", feat=TREE, move="reach"),
        sec("all", "Good morning to you, good morning to me,", "Good morning, good morning, as happy as can be!", tag="Chorus", feat="1f44b", move="jump"),
        sec("tuck", "Rub your tummy, it says rumble, rumble,", "Time for breakfast, don't you grumble!", feat="1f60b", move="wiggle"),
        sec("all", "Good morning to you, good morning to me,", "Good morning, good morning, as happy as can be!", tag="Chorus", feat="1f44b", move="clap"),
    ], GM, 104, 100, "#f59f00")
    T("kitchen4", ("momo", "I have an idea! Let's make a rainbow fruit salad for a picnic!", "1f308", "jump"),
      ("pip", "A rainbow you can eat? Yes, please!", BOWL, "jump"),
      ("tuck", "Can I eat the whole rainbow?", "1f924", "honk"),
      ("bubbs", "We'll share it with everyone, Tuck! First, let's write a shopping list.", LIST, "laugh"))
    SONG("What's on Our List?", "kitchen4", [
        sec("bubbs", "Red apples, one, yellow bananas, two,", "Orange oranges, and green pears too!", feat=LIST, move="clap"),
        sec("all", "What's on our list? Let's check it twice,", "Rainbow food is very nice!", tag="Chorus", feat=LIST, move="jump"),
        sec("momo", "Purple grapes, a bunch for me,", "Blueberries, tiny as can be!", feat=GRAPES, move="sway"),
        sec("all", "What's on our list? Let's check it twice,", "Rainbow food is very nice!", tag="Chorus", feat=LIST, move="jump"),
    ], GM, 106, 80, "#ff922b")
    G("kitchen4", "pip", "What is on our list? Which one is red?", [BANANA, APPLE, PEAR], 1, "momo", "The apple! A red apple!")
    G("kitchen4", "momo", "Which one is yellow?", [GRAPES, BLUE, BANANA], 2, "tuck", "The banana! A yellow banana!")
    G("kitchen4", "bubbs", "Which one is purple?", [GRAPES, ORANGE, APPLE], 0, "pip", "The grapes! Purple grapes!")

    # ================================================================ 2. Off to the market
    T("market4", ("pip", "Are we there yet?", "1f6b6", "ask"),
      ("bubbs", "We just walked out the door, Pip!", None, "laugh"),
      ("pip", "Are we there yet?", "1f6b6", "ask"),
      ("momo", "Yes! Now we are! Look at all the food!", "1f3ea", "jump"))
    SONG("Off to the Market", "market4", [
        sec("bubbs", "Off to the market, skip, skip, skip,", "With a basket on my arm, a hop and a trip!", feat=BASKET, move="jump"),
        sec("all", "Market, market, fruit and veg,", "Piled up high on every ledge!", tag="Chorus", feat="1f3ea", move="clap"),
        sec("pip", "Red and yellow, green and blue,", "So many colours, so much to do!", feat="1f308", move="sway"),
        sec("all", "Market, market, fruit and veg,", "Piled up high on every ledge!", tag="Chorus", feat="1f3ea", move="clap"),
    ], GM, 110, 75, "#20c997")
    T("market4", ("momo", "Hello, market lady! Please may we have six red apples?", APPLE, "ask"),
      ("bubbs", "Here is our money. Thank you very much!", COIN),
      ("pip", "Saying please and thank you is kind!", "1f64f", "jump"))
    SONG("Please and Thank You at the Shop", "market4", [
        sec("momo", "When I want something, what do I say?", "Please, oh please, on a shopping day!", feat="1f64f", move="sway"),
        sec("all", "Please and thank you, thank you and please,", "Kind little words as easy as these!", tag="Chorus", feat=HEART, move="clap"),
        sec("tuck", "When they give me a pear, what do I do?", "I smile and I say, thank you, thank you!", feat=PEAR, move="wiggle"),
        sec("all", "Please and thank you, thank you and please,", "Kind little words as easy as these!", tag="Chorus", feat=HEART, move="clap"),
    ], GM, 104, 75, "#e64980")
    G("market4", "bubbs", "What do we say when we want something?", ["1f64f", "1f926", "1f4a4"], 0, "momo", "Please! Please may I have an apple?")
    G("market4", "tuck", "What do we say after?", ["1f4a4", HEART, "1f44e"], 1, "pip", "Thank you! Thank you very much!")

    # ================================================================ 3. Fruit names and a classic
    T("market4", ("bubbs", "Let's learn the fruit! This is an apple. Crunch!", APPLE, "jump"),
      ("pip", "This is a banana. Peel it first!", BANANA),
      ("momo", "This is an orange. It's round and juicy!", ORANGE),
      ("tuck", "And this is a... hat!", MELON, "honk"),
      ("momo", "Tuck! That's not a hat! It's a big watermelon!", MELON, "laugh"))
    SONG("Apples and Bananas", "market4", [
        sec("all", "I like to eat, eat, eat apples and bananas,", "I like to eat, eat, eat apples and bananas!", feat=APPLE, move="clap"),
        sec("bubbs", "I like to ate, ate, ate ay-ples and ba-nay-nays,", "I like to ate, ate, ate ay-ples and ba-nay-nays!", feat=BANANA, move="jump"),
        sec("pip", "I like to eet, eet, eet ee-ples and bee-nee-nees,", "I like to eet, eet, eet ee-ples and bee-nee-nees!", feat=APPLE, move="wiggle"),
        sec("momo", "I like to oot, oot, oot oo-ples and boo-noo-noos,", "I like to oot, oot, oot oo-ples and boo-noo-noos!", feat=BANANA, move="sway"),
        sec("all", "I like to eat, eat, eat apples and bananas,", "Apples and bananas, yum!", tag="Chorus", feat=APPLE, move="clap"),
    ], "classic silly vowel nursery song, " + GM, 108, 95, "#fab005")
    G("market4", "momo", "Which one is the banana?", [BANANA, APPLE, GRAPES], 0, "pip", "The banana! Peel it and eat it!")
    G("market4", "pip", "Which one is the watermelon?", [LEMON, MELON, PEAR], 1, "tuck", "The watermelon! Not a hat!")
    G("market4", "tuck", "Which one is the orange?", [STRAW, CHERRY, ORANGE], 2, "bubbs", "The orange! Round and juicy!")
    G("market4", "bubbs", "Which one is the strawberry?", [STRAW, KIWI, PINE], 0, "momo", "The strawberry! Red with tiny seeds!")
    SONG("Fruity Colours", "market4", [
        sec("bubbs", "Red is the strawberry, red is the cherry,", "Yellow is the banana, happy and merry!", feat=STRAW, move="clap"),
        sec("all", "Rainbow fruit, rainbow fruit,", "Every colour, isn't it cute!", tag="Chorus", feat="1f308", move="jump"),
        sec("pip", "Orange is the orange, green is the pear,", "Purple are the grapes, they're over there!", feat=ORANGE, move="sway"),
        sec("all", "Rainbow fruit, rainbow fruit,", "Every colour, isn't it cute!", tag="Chorus", feat="1f308", move="jump"),
        sec("momo", "Blue are the berries, small and round,", "The best little colours that I've found!", feat=BLUE, move="wiggle"),
    ], GM, 106, 85, "#f03e3e")
    G("market4", "pip", "What colour is the strawberry?", ["1f7e6", "1f7e5", "1f7e9"], 1, "momo", "Red! The strawberry is red!")
    G("market4", "momo", "What colour is the pear?", ["1f7e9", "1f7ea", "1f7e7"], 0, "bubbs", "Green! The pear is green!")
    G("market4", "tuck", "What colour are the blueberries?", ["1f7e8", "1f7e6", "1f7e5"], 1, "pip", "Blue! Little blue berries!")

    # ================================================================ 4. Vegetables and One Potato
    T("market4", ("bubbs", "Now the vegetables! This is a carrot. It's orange and crunchy!", CARROT, "jump"),
      ("pip", "This is broccoli. It looks like a tiny tree!", BROC),
      ("momo", "This is corn. It's yellow!", CORN),
      ("tuck", "And potatoes! I love potatoes!", POTATO, "jump"),
      ("bubbs", "Let's count the potatoes with the potato song!", POTATO, "ask"))
    SONG("One Potato, Two Potato", "market4", [
        sec("all", "One potato, two potato, three potato, four,", "Five potato, six potato, seven potato, more!", mode="count", feat=POTATO, move="clap"),
        sec("bubbs", "One carrot, two carrots, crunchy and long,", "Three carrots, four carrots, sing along!", mode="count", feat=CARROT, move="jump"),
        sec("all", "One potato, two potato, three potato, four,", "Five potato, six potato, seven potato, more!", mode="count", feat=POTATO, move="clap"),
        sec("tuck", "Eight potatoes in my basket, yum, yum, yum,", "Now they're going in my tum!", feat=BASKET, move="wiggle"),
    ], "classic counting rhyme, " + GM, 110, 75, "#8d5524")
    G("market4", "bubbs", "How many potatoes?", [POTATO], 0, "pip", "Four potatoes! One, two, three, four!", (POTATO, 4))
    G("market4", "momo", "Which one is the carrot?", [CORN, CARROT, BROC], 1, "tuck", "The carrot! Orange and crunchy!")
    G("market4", "pip", "Which one looks like a tiny tree?", [BROC, TOMATO, POTATO], 0, "momo", "Broccoli! A tiny green tree!")
    G("market4", "tuck", "Which one is the corn?", [PEAS, CORN, CUKE], 1, "bubbs", "The corn! Yellow corn!")
    SONG("Veggie Friends", "market4", [
        sec("bubbs", "Carrot is crunchy, crunch, crunch, crunch,", "Perfect for a picnic lunch!", feat=CARROT, move="jump"),
        sec("all", "Veggie friends, veggie friends,", "Help us grow, the fun never ends!", tag="Chorus", feat=LETTUCE, move="clap"),
        sec("pip", "Tomato is red and round and bright,", "Cucumber is green and cool and light!", feat=TOMATO, move="sway"),
        sec("all", "Veggie friends, veggie friends,", "Help us grow, the fun never ends!", tag="Chorus", feat=LETTUCE, move="clap"),
        sec("momo", "Peas in a pod, all in a row,", "Eat your veggies and watch them grow!", feat=PEAS, move="reach"),
    ], GM, 106, 85, "#2f9e44")

    # ================================================================ 5. Tuck's nibbling gag and the rolling apples
    T("market4", ("momo", "Wait a minute. Our basket is getting lighter...", BASKET, "ask"),
      ("pip", "Tuck! Are you eating the shopping?", "1f928", "ask"),
      ("tuck", "Just one grape. And one more. And one more...", GRAPES, "honk"),
      ("bubbs", "Ha ha! Save some for the salad, Tuck!", None, "laugh"),
      ("tuck", "Oops! I dropped the bag! The apples are rolling away!", APPLE, "bonk"),
      ("momo", "Quick! Let's catch them and count them!", APPLE, "jump"))
    SONG("Rolling Apples", "market4", [
        sec("bubbs", "One red apple rolling down the hill,", "Two red apples, they won't keep still!", mode="count", feat=APPLE, move="jump"),
        sec("all", "Roll, roll, roll, catch them if you can,", "Roll, roll, roll, here comes the apple man!", tag="Chorus", feat=APPLE, move="wiggle"),
        sec("pip", "Three red apples, four red apples, quick,", "Five red apples, catch them, tick, tick!", mode="count", feat=APPLE, move="clap"),
        sec("all", "Roll, roll, roll, catch them if you can,", "Roll, roll, roll, here comes the apple man!", tag="Chorus", feat=APPLE, move="wiggle"),
        sec("momo", "Six red apples, safe in the basket,", "We caught them all! Shall we pack it?", mode="count", feat=BASKET, move="reach"),
    ], "funny chase song with ukulele, glockenspiel, claps and rolling drum sounds", 116, 85, "#e03131")
    G("market4", "pip", "How many apples did we catch?", [APPLE], 0, "all", "Six apples! One, two, three, four, five, six!", (APPLE, 6))
    G("market4", "momo", "How many grapes did Tuck eat?", [GRAPES], 0, "tuck", "Three grapes! One, two, three! Sorry!", (GRAPES, 3))

    # ================================================================ 6. Shapes, tastes and textures
    T("market4", ("bubbs", "Fruit comes in different shapes! An orange is round like a ball.", ORANGE),
      ("pip", "A banana is long and curvy, like a smile!", BANANA, "laugh"),
      ("momo", "And a watermelon slice is a triangle!", MELON, "jump"))
    SONG("Fruit Shapes", "market4", [
        sec("bubbs", "An orange is round, round, round,", "Roll it, roll it on the ground!", feat=ORANGE, move="sway"),
        sec("all", "Round and long and triangle too,", "Fruit shapes for me and you!", tag="Chorus", feat="1f53a", move="clap"),
        sec("pip", "A banana is long and curved,", "Like a big smile, well deserved!", feat=BANANA, move="wiggle"),
        sec("all", "Round and long and triangle too,", "Fruit shapes for me and you!", tag="Chorus", feat="1f53a", move="clap"),
        sec("momo", "A watermelon slice has three sides, see,", "A triangle, one, two, three!", feat=MELON, move="jump"),
    ], GM, 106, 85, "#7950f2")
    G("market4", "tuck", "Which one is round?", [BANANA, ORANGE, CORN], 1, "pip", "The orange! Round like a ball!")
    G("market4", "bubbs", "Which one is long?", [BANANA, BLUE, CHERRY], 0, "momo", "The banana! Long and curvy!")
    T("market4", ("momo", "Let's taste! A lemon. Ooh! It's sour!", LEMON, "bonk"),
      ("pip", "A strawberry. Mmm! It's sweet!", STRAW, "laugh"),
      ("tuck", "A carrot. Crunch! It's crunchy!", CARROT, "pop"))
    SONG("Crunchy, Juicy, Sweet and Sour", "market4", [
        sec("tuck", "Carrots go crunch, crunch, crunch,", "Apples go crunch at lunch!", feat=CARROT, move="jump"),
        sec("all", "Crunchy, juicy, sweet and sour,", "Tasting food gives us power!", tag="Chorus", feat="1f60b", move="clap"),
        sec("momo", "Lemons are sour, make a funny face,", "Oranges are juicy, drips all over the place!", feat=LEMON, move="wiggle"),
        sec("all", "Crunchy, juicy, sweet and sour,", "Tasting food gives us power!", tag="Chorus", feat="1f60b", move="clap"),
        sec("pip", "Strawberries are sweet, a yummy treat,", "Bananas are soft and squishy to eat!", feat=STRAW, move="sway"),
    ], GM, 108, 85, "#fcc419")
    G("market4", "pip", "Which one is sour?", [LEMON, STRAW, BANANA], 0, "tuck", "The lemon! Ooh, sour!")
    G("market4", "momo", "Which one is crunchy?", [BANANA, CARROT, GRAPES], 1, "bubbs", "The carrot! Crunch, crunch!")
    T("market4", ("bubbs", "How do we eat a banana? We peel it! Let's do the banana dance!", BANANA, "jump"))
    SONG("Peel the Banana", "market4", [
        sec("bubbs", "Peel banana, peel, peel, peel,", "Peel banana, what a deal!", feat=BANANA, move="reach"),
        sec("all", "Go bananas, go, go bananas,", "Go bananas, go, go bananas!", tag="Chorus", feat=BANANA, move="jump"),
        sec("pip", "Chop banana, chop, chop, chop,", "Mash banana, stop, stop, stop!", feat=BANANA, move="clap"),
        sec("all", "Go bananas, go, go bananas,", "Go bananas, go, go bananas!", tag="Chorus", feat=BANANA, move="jump"),
        sec("tuck", "Eat banana, munch, munch, munch,", "Yummy banana for my lunch!", feat=BANANA, move="wiggle"),
    ], "funny action dance song with ukulele, marimba, claps and a silly slide whistle", 116, 85, "#fab005")

    # ================================================================ 7. Bakery stall classics
    T("market4", ("momo", "Look, a bakery stall! It smells so yummy!", BREAD, "jump"),
      ("tuck", "Can we buy a bun? Just a tiny one?", BREAD, "ask"),
      ("bubbs", "We can sing a bun song! Clap along!", "1f44f", "laugh"))
    SONG("Hot Cross Buns", "market4", [
        sec("all", "Hot cross buns, hot cross buns,", "One a penny, two a penny, hot cross buns!", feat=BREAD, move="clap"),
        sec("bubbs", "If you have no daughters, give them to your sons,", "One a penny, two a penny, hot cross buns!", feat=COIN, move="sway"),
        sec("all", "Hot cross buns, hot cross buns,", "One a penny, two a penny, hot cross buns!", tag="Chorus", feat=BREAD, move="jump"),
    ], "classic nursery rhyme, " + GM, 100, 60, "#d9480f")
    SONG("Pat-a-Cake", "market4", [
        sec("all", "Pat-a-cake, pat-a-cake, baker's man,", "Bake me a cake as fast as you can!", feat=CAKE, move="clap"),
        sec("momo", "Pat it and prick it and mark it with a B,", "And put it in the oven for Bubbs and me!", feat=CAKE, move="sway"),
        sec("all", "Pat-a-cake, pat-a-cake, baker's man,", "Bake me a cake as fast as you can!", tag="Chorus", feat=CAKE, move="clap"),
    ], "classic clapping nursery rhyme, " + GM, 104, 60, "#f08c00")
    G("market4", "pip", "What letter is on the cake?", ["1f524", CAKE], 1, "momo", "B! B for Bubbs!")
    G("market4", "tuck", "How many buns?", [BREAD], 0, "bubbs", "Two buns! One, two!", (BREAD, 2))

    # ================================================================ 7b. Counting oranges
    T("market4", ("pip", "Bubbs, our list says ten oranges! Let's count them into the basket!", ORANGE, "ask"))
    SONG("Ten Juicy Oranges", "market4", [
        sec("bubbs", "One, two, three, into the basket they go,", "Four, five, six, all in a row!", mode="count", feat=ORANGE, move="clap"),
        sec("all", "Juicy, juicy oranges, round and bright,", "Count them with me, left and right!", tag="Chorus", feat=BASKET, move="sway"),
        sec("pip", "Seven, eight, nine, we're nearly done,", "And ten makes ten! Oh, what fun!", mode="count", feat=ORANGE, move="jump"),
        sec("all", "Juicy, juicy oranges, round and bright,", "Count them with me, left and right!", tag="Chorus", feat=BASKET, move="sway"),
        sec("tuck", "Ten juicy oranges, count them again,", "One, two, three, all the way to ten!", mode="count", feat=ORANGE, move="wiggle"),
    ], GM, 108, 80, "#fd7e14")
    G("market4", "momo", "How many oranges?", [ORANGE], 0, "tuck", "Three oranges! One, two, three!", (ORANGE, 3))

    # ================================================================ 8. The orchard: up in trees, down in the ground
    T("orchard4", ("bubbs", "Now let's pick fruit ourselves in the orchard!", TREE, "jump"),
      ("pip", "Are we there yet?", "1f6b6", "ask"),
      ("momo", "Yes, Pip! Look up! The apples grow up in the trees!", APPLE, "laugh"),
      ("tuck", "Do potatoes grow in trees too?", POTATO, "ask"),
      ("bubbs", "No, Tuck! Potatoes and carrots grow down in the ground!", CARROT))
    SONG("Up in the Tree, Down in the Ground", "orchard4", [
        sec("bubbs", "Apples grow up in the tree,", "Oranges and pears for you and me!", feat=TREE, move="reach"),
        sec("all", "Up in the tree, down in the ground,", "Yummy food is all around!", tag="Chorus", feat=SEED, move="jump"),
        sec("pip", "Carrots grow down in the ground,", "Pull them up, a crunchy sound!", feat=CARROT, move="wiggle"),
        sec("all", "Up in the tree, down in the ground,", "Yummy food is all around!", tag="Chorus", feat=SEED, move="jump"),
        sec("momo", "Potatoes hide down in the dirt,", "Dig them up, it doesn't hurt!", feat=POTATO, move="sway"),
    ], GM, 106, 85, "#5c940d")
    G("orchard4", "momo", "Where do apples grow?", ["2b06", "2b07"], 0, "pip", "Up in the tree! Reach up high!")
    G("orchard4", "pip", "Where do carrots grow?", ["2b06", "2b07"], 1, "tuck", "Down in the ground! Pull them up!")
    SONG("Pick an Apple", "orchard4", [
        sec("tuck", "Way up high in the apple tree,", "Two red apples smiled at me!", feat=APPLE, move="reach"),
        sec("all", "Shake the tree, shake the tree,", "Down came an apple, yummy for me!", tag="Chorus", feat=TREE, move="wiggle"),
        sec("momo", "Way up high in the orange tree,", "Three round oranges smiled at me!", feat=ORANGE, move="reach"),
        sec("all", "Shake the tree, shake the tree,", "Down came an orange, yummy for me!", tag="Chorus", feat=TREE, move="wiggle"),
    ], GM, 104, 75, "#c92a2a")
    G("orchard4", "tuck", "How many apples in the basket?", [APPLE], 0, "momo", "Five apples! One, two, three, four, five!", (APPLE, 5))
    G("orchard4", "bubbs", "How many pears?", [PEAR], 0, "pip", "Three pears! One, two, three!", (PEAR, 3))
    T("veg4", ("momo", "In the vegetable patch, look! Peas in a pod!", PEAS, "jump"),
      ("bubbs", "Let's open the pod and count the peas!", PEAS, "ask"))
    SONG("Five Fat Peas", "veg4", [
        sec("bubbs", "Five fat peas in a pea pod pressed,", "One grew, two grew, and so did all the rest!", mode="count", feat=PEAS, move="sway"),
        sec("all", "They grew and grew and did not stop,", "Until one day the pod went... pop!", tag="Chorus", feat=PEAS, move="jump"),
        sec("pip", "Five fat peas in a pea pod green,", "The roundest little peas you've ever seen!", mode="count", feat=PEAS, move="clap"),
        sec("all", "They grew and grew and did not stop,", "Until one day the pod went... pop!", tag="Chorus", feat=PEAS, move="jump"),
    ], "classic action rhyme, " + GM, 100, 70, "#37b24d")
    G("veg4", "momo", "How many peas in the pod?", [PEAS], 0, "tuck", "Five peas! Then... pop!", (PEAS, 5))
    T("veg4", ("pip", "A little caterpillar is eating the lettuce!", "1f41b", "laugh"),
      ("momo", "He's hungry, just like Tuck!", "1f41b", "laugh"),
      ("tuck", "Hey! I'm not THAT hungry. Well... maybe a bit.", "1f924", "boing"))

    # ================================================================ 8b. How plants grow
    T("orchard4", ("momo", "Bubbs, how did the apple tree get so big?", TREE, "ask"),
      ("bubbs", "It started as a tiny seed! Let's sing how a seed grows.", SEED, "jump"))
    SONG("Plant a Little Seed", "orchard4", [
        sec("bubbs", "Plant a little seed, down in the ground,", "Pat the soil gently all around!", feat=SEED, move="clap"),
        sec("all", "Sun and rain, sun and rain,", "Watch it grow and grow again!", tag="Chorus", feat=SUN, move="reach"),
        sec("momo", "Water from the rain, drip, drop, drip,", "Sunshine warms it, tip, tip, tip!", feat="1f4a7", move="sway"),
        sec("all", "Sun and rain, sun and rain,", "Watch it grow and grow again!", tag="Chorus", feat=SUN, move="reach"),
        sec("pip", "Up comes a shoot, then leaves so green,", "The biggest tree you've ever seen!", feat=TREE, move="jump"),
    ], GM, 100, 80, "#2f9e44")
    G("orchard4", "tuck", "What does a seed need to grow?", ["1f4a7", "1f36d"], 0, "bubbs", "Water! And sunshine too!")

    # ================================================================ 9. Home: wash hands and try a new food
    T("kitchen4", ("bubbs", "We're home! Before we touch food, what do we do?", SOAP, "ask"),
      ("momo", "Wash our hands! Scrub, scrub, scrub!", SOAP, "jump"))
    SONG("Wash Our Hands Before We Eat", "kitchen4", [
        sec("bubbs", "Turn on the water, wet, wet, wet,", "Soap on your hands, the bubbles you get!", feat=SOAP, move="wiggle"),
        sec("all", "Scrub, scrub, scrub, count to twenty,", "Clean hands, happy hands, bubbles aplenty!", tag="Chorus", feat="1f4a7", move="clap"),
        sec("pip", "Scrub the backs and between the fingers,", "Rub the thumbs where the dirt still lingers!", feat=SOAP, move="sway"),
        sec("all", "Scrub, scrub, scrub, count to twenty,", "Clean hands, happy hands, bubbles aplenty!", tag="Chorus", feat="1f4a7", move="clap"),
        sec("momo", "Rinse them off and dry them too,", "Now we're ready, me and you!", feat="1f44f", move="jump"),
    ], GM, 108, 85, "#1c7ed6")
    G("kitchen4", "tuck", "What do we wash our hands with?", [SOAP, APPLE, BREAD], 0, "pip", "Soap and water! Scrub, scrub!")
    T("kitchen4", ("momo", "Pip, would you like some broccoli?", BROC, "ask"),
      ("pip", "No thank you. I don't like broccoli.", "1f922"),
      ("bubbs", "Have you ever tried it, Pip?", BROC, "ask"),
      ("pip", "Well... no.", "1f633"),
      ("bubbs", "You could try just one tiny bite. If you don't like it, that's okay.", BROC),
      ("pip", "Okay. One tiny bite. Munch... munch...", BROC, "pop"),
      ("_wait", .8),
      ("pip", "Hey! It's crunchy! I like it!", "1f929", "jump"))
    SONG("Try a Little Bite", "kitchen4", [
        sec("pip", "Something new is on my plate,", "I'm not sure, so I'll just wait...", feat=BROC, move="sway"),
        sec("all", "Try a little bite, just a little bite,", "You might find it tastes just right!", tag="Chorus", feat="1f60b", move="clap"),
        sec("bubbs", "Look at it, smell it, lick it too,", "Take a tiny nibble, that's brave of you!", feat=BROC, move="wiggle"),
        sec("all", "Try a little bite, just a little bite,", "You might find it tastes just right!", tag="Chorus", feat="1f60b", move="clap"),
        sec("pip", "Crunchy broccoli, I like it a lot,", "I'm glad I tried it, let's eat the whole pot!", feat="1f929", move="jump"),
    ], GM, 104, 90, "#40c057")
    G("kitchen4", "momo", "How does Pip feel now?", ["1f922", "1f929", "1f622"], 1, "tuck", "Happy! Pip likes broccoli now!")
    G("kitchen4", "bubbs", "What did Pip try?", [CARROT, BROC, CORN], 1, "momo", "Broccoli! One brave tiny bite!")

    # ================================================================ 10. Make the rainbow fruit salad
    T("kitchen4", ("bubbs", "Now let's make our rainbow fruit salad! A grown-up helps with the cutting.", BOWL, "jump"),
      ("momo", "Red strawberries first!", STRAW),
      ("pip", "Then orange oranges!", ORANGE),
      ("tuck", "Yellow bananas! And I promise I won't eat them all.", BANANA, "laugh"))
    SONG("Rainbow Fruit Salad", "kitchen4", [
        sec("bubbs", "Red strawberries go in the bowl,", "Orange oranges, round and whole!", feat=STRAW, move="clap"),
        sec("all", "Mix it, mix it, stir it round,", "The yummiest rainbow ever found!", tag="Chorus", feat=BOWL, move="wiggle"),
        sec("momo", "Yellow bananas, green kiwi too,", "Blueberries add a splash of blue!", feat=KIWI, move="sway"),
        sec("all", "Mix it, mix it, stir it round,", "The yummiest rainbow ever found!", tag="Chorus", feat=BOWL, move="wiggle"),
        sec("pip", "Purple grapes, the last to go,", "A rainbow salad, look at it glow!", feat=GRAPES, move="jump"),
    ], GM, 106, 90, "#e64980")
    G("kitchen4", "pip", "What goes in first? The red one!", [STRAW, BLUE, KIWI], 0, "momo", "Strawberries! Red goes first!")
    G("kitchen4", "momo", "Which fruit is green?", [KIWI, ORANGE, CHERRY], 0, "tuck", "The kiwi! Green inside!")
    G("kitchen4", "tuck", "Which fruit is blue?", [GRAPES, BLUE, LEMON], 1, "bubbs", "Blueberries! Tiny and blue!")
    SONG("Big Watermelon, Little Grape", "kitchen4", [
        sec("bubbs", "A watermelon is big, big, big,", "A grape is little, do a jig!", feat=MELON, move="reach"),
        sec("all", "Big and little, heavy and light,", "Long and short, left and right!", tag="Chorus", feat="1f4cf", move="clap"),
        sec("momo", "A pineapple is tall and spiky,", "A blueberry is small and tiny!", feat=PINE, move="jump"),
        sec("all", "Big and little, heavy and light,", "Long and short, left and right!", tag="Chorus", feat="1f4cf", move="clap"),
    ], GM, 106, 75, "#0ca678")
    G("kitchen4", "pip", "Which one is big?", [GRAPES, MELON], 1, "momo", "The watermelon! Big, big, big!")
    G("kitchen4", "tuck", "Which one is little?", [BLUE, PINE], 0, "pip", "The blueberry! Tiny!")

    # ================================================================ 10b. Guess the fruit
    T("kitchen4", ("tuck", "Let's play a guessing game! I'll hide a fruit in the basket.", BASKET, "laugh"))
    SONG("Guess the Fruit", "kitchen4", [
        sec("tuck", "I'm long and yellow, I bend like a smile,", "Peel me and eat me, I'm here for a while!", feat=BANANA, move="wiggle"),
        sec("all", "Guess, guess, guess the fruit,", "What's in the basket? Shout it out!", tag="Chorus", feat=BASKET, move="clap"),
        sec("momo", "I'm red and round, I grow up in a tree,", "Crunch, crunch, crunch, can you guess me?", feat=APPLE, move="sway"),
        sec("all", "Guess, guess, guess the fruit,", "What's in the basket? Shout it out!", tag="Chorus", feat=BASKET, move="clap"),
        sec("pip", "I'm big and green with red inside,", "Black seeds hiding, far and wide!", feat=MELON, move="jump"),
    ], "playful guessing game song, " + GM, 108, 85, "#f59f00")
    G("kitchen4", "tuck", "Long and yellow, bends like a smile!", [APPLE, BANANA, GRAPES], 1, "pip", "A banana!")
    G("kitchen4", "momo", "Big and green, red inside!", [MELON, KIWI], 0, "bubbs", "A watermelon!")

    # ================================================================ 11. Picnic: share, healthy, dance, ABC
    T("picnic4", ("bubbs", "Picnic time! Let's share our rainbow salad with everyone!", BOWL, "jump"),
      ("momo", "A bowl for you, and a bowl for you!", BOWL),
      ("tuck", "Sharing makes it taste even better!", HEART, "laugh"))
    SONG("Share With a Friend", "picnic4", [
        sec("momo", "One for you and one for me,", "Sharing is caring, can't you see?", feat=HEART, move="sway"),
        sec("all", "Share with a friend, share with a friend,", "Happy hearts from start to end!", tag="Chorus", feat="1f91d", move="clap"),
        sec("tuck", "I'll give you a grape, you give me a pear,", "We're best friends because we share!", feat=GRAPES, move="wiggle"),
        sec("all", "Share with a friend, share with a friend,", "Happy hearts from start to end!", tag="Chorus", feat="1f91d", move="clap"),
    ], GM, 100, 75, "#f06595")
    G("picnic4", "bubbs", "What do good friends do?", ["1f91d", "1f926", "1f4a4"], 0, "pip", "They share! One for you, one for me!")
    SONG("Healthy Food Makes Me Strong", "picnic4", [
        sec("bubbs", "Fruit and veggies every day,", "Give us energy to play!", feat=MUSCLE, move="jump"),
        sec("all", "Strong, strong, I'm growing strong,", "Eating healthy all day long!", tag="Chorus", feat=MUSCLE, move="reach"),
        sec("pip", "Carrots help my eyes to see,", "Milk makes bones as strong as can be!", feat=CARROT, move="clap"),
        sec("all", "Strong, strong, I'm growing strong,", "Eating healthy all day long!", tag="Chorus", feat=MUSCLE, move="reach"),
        sec("tuck", "Drink your water, glug, glug, glug,", "Then give your friends a great big hug!", feat="1f4a7", move="wiggle"),
    ], GM, 110, 85, "#fd7e14")
    G("picnic4", "momo", "Which food helps us grow strong?", ["1f36d", APPLE, "1f36c"], 1, "tuck", "The apple! Fruit helps us grow strong!")
    T("picnic4", ("pip", "Can we sing the fruit letters? A is for apple!", APPLE, "jump"))
    SONG("Fruit and Veggie ABC", "picnic4", [
        sec("bubbs", "A is for apple, B is for banana,", "C is for carrot, crunch, what a manner!", feat=APPLE, move="clap"),
        sec("pip", "G is for grapes, K is for kiwi,", "L is for lemon, sour and squeaky!", feat=GRAPES, move="jump"),
        sec("momo", "O is for orange, P is for pear,", "S is for strawberry, sweet and rare!", feat=ORANGE, move="sway"),
        sec("all", "A, B, C, fruit and veg with me,", "Sing your letters, one, two, three!", tag="Chorus", feat="1f524", move="jump"),
    ], "bright catchy learning song, " + GM, 108, 75, "#7048e8")
    G("picnic4", "bubbs", "B is for...", [BANANA, APPLE, CARROT], 0, "momo", "Banana! B is for banana!")
    G("picnic4", "pip", "C is for...", [CORN, PEAR, CARROT], 2, "tuck", "Carrot! C is for carrot!")
    T("picnic4", ("tuck", "Now I'm full of energy! Let's dance!", MUSCLE, "jump"))
    SONG("Fruit Salad Dance", "picnic4", [
        sec("pip", "Wiggle like jelly, wobble, wobble, wob,", "Bounce like a berry, bob, bob, bob!", feat=BLUE, move="wiggle"),
        sec("all", "Fruit salad dance, everybody dance,", "Mix it up and take a chance!", tag="Chorus", feat="1f389", move="jump"),
        sec("momo", "Stand tall like a pineapple, tall and proud,", "Roll like an orange, round and round!", feat=PINE, move="reach"),
        sec("all", "Fruit salad dance, everybody dance,", "Mix it up and take a chance!", tag="Chorus", feat="1f389", move="jump"),
        sec("tuck", "Now freeze like a banana, still as can be,", "Hold it, hold it... and now you're free!", feat=BANANA, move="sway"),
    ], "happy upbeat kids dance track with ukulele, marimba, bass and claps", 120, 90, "#d6336c")
    G("picnic4", "momo", "Who stands tall?", [PINE, BLUE, GRAPES], 0, "pip", "The pineapple! Tall and proud!")

    # ================================================================ 11b. Tidy up the picnic
    T("picnic4", ("bubbs", "What a lovely picnic! Now we tidy up together.", BASKET, "jump"),
      ("tuck", "Can I tidy up the leftover fruit? Into my tummy?", HEART, "laugh"))
    SONG("Tidy Up the Picnic", "picnic4", [
        sec("bubbs", "Fold the blanket, one, two, three,", "Corner to corner, help me, please!", mode="count", feat=BASKET, move="reach"),
        sec("all", "Tidy up, tidy up, everybody helps,", "Tidy up, tidy up, all by ourselves!", tag="Chorus", feat="1f91d", move="clap"),
        sec("pip", "Bowls in the basket, cups in too,", "Rubbish in the bin, that's what we do!", feat=BOWL, move="jump"),
        sec("all", "Tidy up, tidy up, everybody helps,", "Tidy up, tidy up, all by ourselves!", tag="Chorus", feat="1f91d", move="clap"),
    ], GM, 104, 75, "#4263eb")
    G("picnic4", "pip", "Where do the bowls go?", [BASKET, TREE], 0, "momo", "In the basket!")

    # ================================================================ 12. Goodnight
    T("night4", ("bubbs", "What a day! We wrote a list and went to the market.", MOON),
      ("pip", "I tried broccoli, and now I love it!", BROC, "laugh"),
      ("momo", "We picked apples and counted peas, and made a rainbow salad.", BOWL),
      ("tuck", "And I only ate a few grapes. Well... quite a few.", GRAPES, "laugh"),
      ("bubbs", "Time for bed. Let's say goodnight to the garden.", STAR))
    SONG("Goodnight, Garden", "night4", [
        sec("bubbs", "Goodnight, apples, up in the tree,", "Goodnight, carrots, sleep peacefully,", feat=APPLE, move="sway"),
        sec("all", "Goodnight, goodnight, the garden's asleep,", "The moon is up, not a single peep.", tag="Chorus", feat=MOON, move="sway"),
        sec("momo", "Goodnight, peas, in your cosy pod,", "Goodnight, flowers, nod, nod, nod,", feat=PEAS, move="sway"),
        sec("all", "Goodnight, goodnight, the garden's asleep,", "The moon is up, not a single peep.", tag="Chorus", feat=MOON, move="sway"),
    ], "soft gentle lullaby with ukulele, warm strings and a music box, calm", 80, 80, "#748ffc")
    SONG("Bye Bye, Fruity Friends", "night4", [
        sec("bubbs", "Bye bye, fruity friends, the day is done,", "We had so much yummy fun,", feat="1f44b", move="sway"),
        sec("all", "Bye bye, bye bye, see you soon,", "Sleep tight under the silver moon.", tag="Chorus", feat=MOON, move="sway"),
        sec("pip", "Wave to the apples, wave to the pears,", "Now it's time to climb the stairs.", feat="1f44b", move="sway"),
        sec("all", "Bye bye, bye bye, see you soon,", "Sleep tight under the silver moon.", tag="Chorus", feat=STAR, move="sway"),
    ], "soft gentle goodbye lullaby with warm ukulele, music box and a hushed choir, very calm", 76, 80, "#9775fa")
    T("night4", ("bubbs", "Thank you for shopping with us today. You were bubbly brilliant!", HEART),
      ("pip", "Try a tiny bite of something new!", BROC),
      ("momo", "Bye bye, friends!", "1f44b"),
      ("tuck", "Goodnight... mmm... rainbow salad...", "1f634"),
      ("bubbs", "Goodnight, friends. Sweet dreams!", STAR))
    return S
