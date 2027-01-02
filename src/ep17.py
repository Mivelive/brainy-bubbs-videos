"""Bubbs & Friends, Episode 17: Bubbs at the Beach (about 50 minutes).

A story with a goal: the friends want to build the best sandcastle for the Sunset Sandcastle Show. On the way they pack
a beach bag, stay sun safe, meet the sea animals, count shells and find shapes in the sand. A big wave knocks the
castle down; they feel sad, then try again together and build an even better one (teamwork and trying again).
Momo is brave but scared of tiny Pinchy the crab, and learns he is friendly. Pip asks "Are we there yet?", Tuck is
always hungry. Songs follow the Good Morning song the user liked: each friend sings a turn with an action, and an
everybody chorus comes back between turns, over gentle ukulele, glockenspiel and claps. v4 engine (bfx4)."""
import show
import bfx
import ep13  # noqa: F401  (helpers, emoji and home places)
import bfx4
from bfx4 import MoveTalk, MoveGame, MusicSong, sec

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep17-bubbs-at-the-beach"
TITLE = "Bubbs at the Beach"

bfx4.BG4.update({"bed4": "bedroom.png", "beach4": "beach.png", "pool4": "rockpool.png", "sunset4": "beachdusk.png",
                 "night4": "night.png"})
AMB = {"bed4": "playroom", "beach4": "park", "pool4": "park", "sunset4": "night", "night4": "night"}
_amb = bfx.ambient
bfx.ambient = lambda f, T, bgname, seed=0: _amb(f, T, AMB.get(bgname, bgname), seed)

SUN, WAVE, SHELL, CRAB, FISH, TFISH, WHALE, DOLPHIN = "2600", "1f30a", "1f41a", "1f980", "1f41f", "1f420", "1f433", "1f42c"
OCTO, TURTLE, SEAL, SHARK, JELLY, BOAT, CASTLE, BUCKET = "1f419", "1f422", "1f9ad", "1f988", "1fabc", "26f5", "1f3f0", "1faa3"
HAT, GLASSES, LOTION, DRINK, ICE, UMB, BIRD, STAR = "1f452", "1f576", "1f9f4", "1f964", "1f366", "26f1", "1f426", "2b50"
MOON, CAR, BALL, ROCK, FEATHER, LEAF, DUCK, APPLE = "1f319", "1f697", "1f3d0", "1faa8", "1fab6", "1f343", "1f986", "1f34e"

EMOJI = sorted(set(ep13.EMOJI + [
    SUN, WAVE, SHELL, CRAB, FISH, TFISH, WHALE, DOLPHIN, OCTO, TURTLE, SEAL, SHARK, JELLY, BOAT, CASTLE, BUCKET, HAT,
    GLASSES, LOTION, DRINK, ICE, UMB, BIRD, STAR, MOON, CAR, BALL, ROCK, FEATHER, LEAF, DUCK, APPLE,
    "1f3d6", "1f305", "1f307", "1f308", "1f44b", "1f44f", "1f31f", "2764", "1f917", "1f44d", "1f4a4", "1f971", "1f634",
    "1f3b5", "1f442", "1f440", "1f622", "1f60a", "1f389", "1f4a7", "1f9fa", "1f96a", "1f349", "1f34c", "1f353",
    "1f7e5", "1f7e8", "1f7e9", "1f7e6", "1f7e7", "1f7ea", "1f534", "1f535", "1f7e1", "1f7e2", "26aa", "1f53a", "1f7e5",
    "1f4aa", "1f91d", "1f600", "1f62e", "1f926", "1f928", "1f4cf", "1f418", "1f42d", "1f9e2", "1f45f", "1f6b6",
    "1f524", "1f3c4", "2693", "1f6a9", "2601", "1f4a8", "1f60e", "1f633", "1f97a", "1f929", "1f31e", "1f4ab",
    "0031_20e3", "0032_20e3", "1f449", "1f621", "1fa77", "2744", "27a1", "2b06", "2b07", "0033_20e3", "0034_20e3", "0035_20e3", "0038_20e3"]))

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
    s = bfx.QuickTitle(SHOW, 17, TITLE)
    s.bgname = bg
    S.append(s)


def episode():
    S.clear()
    # ================================================================ 1. Wake up, beach day!
    T("bed4", ("bubbs", "Good morning, friends! Guess what day it is today?", SUN, "jump"),
      ("bubbs", "It's beach day! Let's wake everybody up!", WAVE, "laugh"))
    title_card("bed4")
    SONG("Good Morning, Sunshine", "bed4", [
        sec("bubbs", "Good morning, sunshine, shining on the sea,", "Good morning, friends, come and play with me!", feat=SUN, move="sway"),
        sec("all", "Good morning to you, good morning to me,", "Good morning, it's a beach day, hooray, yippee!", tag="Chorus", feat="1f44b", move="jump"),
        sec("pip", "Stretch up high like a tall palm tree,", "Wiggle your toes like a fish in the sea!", feat=FISH, move="reach"),
        sec("all", "Good morning to you, good morning to me,", "Good morning, it's a beach day, hooray, yippee!", tag="Chorus", feat="1f44b", move="jump"),
        sec("tuck", "Yawn a big yawn, then rub your eyes,", "Put on a smile, what a sunny surprise!", feat="1f971", move="wiggle"),
        sec("all", "Good morning to you, good morning to me,", "Good morning, it's a beach day, hooray, yippee!", tag="Chorus", feat="1f44b", move="clap"),
    ], GM, 104, 100, "#f59f00")
    T("bed4", ("momo", "I have a big plan! Today is the Sunset Sandcastle Show!", CASTLE, "jump"),
      ("pip", "Let's build the biggest, best sandcastle ever!", CASTLE, "jump"),
      ("tuck", "Can we have breakfast first? My tummy is rumbling.", "1f96a", "honk"),
      ("bubbs", "Ha ha! Yes, Tuck. Then we pack our beach bag!", "1f9fa", "laugh"))
    SONG("Pack Our Beach Bag", "bed4", [
        sec("bubbs", "What do we pack? A big sun hat,", "A stripy towel, just like that!", feat=HAT, move="clap"),
        sec("all", "Pack, pack, pack our beach bag,", "Zip it up and off we go!", tag="Chorus", feat="1f9fa", move="jump"),
        sec("momo", "A bucket and a spade for digging in the sand,", "Sunscreen for our faces and our hands!", feat=BUCKET, move="sway"),
        sec("all", "Pack, pack, pack our beach bag,", "Zip it up and off we go!", tag="Chorus", feat="1f9fa", move="jump"),
        sec("tuck", "A bottle of water and a yummy snack,", "Lots of snacks! Don't forget the snacks!", feat=DRINK, move="wiggle"),
    ], GM, 108, 85, "#ff922b")
    G("bed4", "pip", "What keeps the sun off your head?", [HAT, BALL, SHELL], 0, "momo", "A sun hat! Hat on!")
    G("bed4", "momo", "What do we dig with?", [ICE, BUCKET, GLASSES], 1, "tuck", "A bucket and spade! Dig, dig!")
    G("bed4", "bubbs", "What do we drink when it's hot?", [DRINK, LOTION, BOAT], 0, "pip", "Water! Glug, glug!")

    # ================================================================ 2. The car trip (Pip's gag)
    T("beach4", ("bubbs", "Everybody in the car! Seat belts on. Click!", CAR, "pop"),
      ("pip", "Are we there yet?", CAR, "ask"),
      ("bubbs", "Not yet, Pip. We only just started!", None, "laugh"),
      ("_wait", .6),
      ("pip", "Are we there yet?", CAR, "ask"),
      ("momo", "Pip! Let's sing a song while we wait!", "1f3b5", "jump"))
    SONG("Are We There Yet?", "beach4", [
        sec("pip", "Are we there yet? Are we there yet?", "I can't wait to get my feet all wet!", feat=CAR, move="jump"),
        sec("all", "Not yet, not yet, round and round we go,", "The wheels go fast, the clouds go slow!", tag="Chorus", feat=CAR, move="sway"),
        sec("tuck", "Are we there yet? I want my lunch,", "Something yummy I can munch, munch, munch!", feat="1f96a", move="wiggle"),
        sec("all", "Not yet, not yet, round and round we go,", "The wheels go fast, the clouds go slow!", tag="Chorus", feat=CAR, move="sway"),
        sec("bubbs", "Look out the window, what can you see?", "The big blue sea! We're here! Yippee!", feat=WAVE, move="reach"),
    ], "bouncy road trip song with ukulele, glockenspiel, claps and a little car horn beep", 112, 85, "#4dabf7")
    T("beach4", ("pip", "We're there! We're really there!", "1f3d6", "jump"),
      ("momo", "Look at the sand! And the waves! Whoosh!", WAVE),
      ("tuck", "And a seagull! Hello, seagull!", BIRD, "laugh"))
    SONG("Hello, Beach!", "beach4", [
        sec("bubbs", "Hello, sand, so warm and gold,", "Hello, waves, so big and bold!", feat="1f3d6", move="sway"),
        sec("all", "Hello, hello, hello, beach,", "The sea is close, it's in our reach!", tag="Chorus", feat="1f44b", move="jump"),
        sec("momo", "Hello, seagull, flying high,", "Hello, clouds up in the sky!", feat=BIRD, move="reach"),
        sec("all", "Hello, hello, hello, beach,", "The sea is close, it's in our reach!", tag="Chorus", feat="1f44b", move="jump"),
    ], GM, 106, 75, "#20c997")
    G("beach4", "tuck", "What is the sand like?", ["2744", "1f525", "1f3d6"], 2, "bubbs", "Warm and soft! Wiggle your toes!")
    G("beach4", "pip", "Who flies over the sea?", [BIRD, CRAB, FISH], 0, "momo", "The seagull! Flap, flap!")

    # ================================================================ 3. Sun safe
    T("beach4", ("bubbs", "Before we play, let's be sun safe!", SUN, "ask"),
      ("tuck", "I'll put my sun hat on... my foot!", HAT, "honk"),
      ("momo", "Tuck! The hat goes on your head!", None, "laugh"),
      ("tuck", "Oh! Silly me. Head. Got it.", HAT, "boing"))
    SONG("Sun Safe Song", "beach4", [
        sec("bubbs", "Slip on a shirt, slop on the cream,", "Slap on a hat, we're a sun safe team!", feat=LOTION, move="clap"),
        sec("all", "Sun safe, sun safe, that's what we do,", "Sun safe, sun safe, me and you!", tag="Chorus", feat=SUN, move="jump"),
        sec("pip", "Sip some water when it's hot,", "Sit in the shade, a cool shady spot!", feat=DRINK, move="sway"),
        sec("all", "Sun safe, sun safe, that's what we do,", "Sun safe, sun safe, me and you!", tag="Chorus", feat=SUN, move="jump"),
        sec("momo", "Sunglasses on, look cool like me,", "Now we're ready for the sea!", feat=GLASSES, move="wiggle"),
    ], GM, 108, 85, "#fab005")
    G("beach4", "momo", "Where does the sun hat go?", ["1f45f", HAT, "1f9e4"], 1, "pip", "On your head! Sun hat on!")
    G("beach4", "bubbs", "Where is it cool and shady?", [UMB, SUN, WAVE], 0, "tuck", "Under the umbrella! Nice and cool.")
    G("beach4", "pip", "What do we put on our skin?", [ICE, LOTION, SHELL], 1, "momo", "Sunscreen! Slop, slop, slop!")

    # ================================================================ 4. Row your boat
    T("beach4", ("pip", "Look! A little rowing boat!", BOAT, "jump"),
      ("bubbs", "Let's pretend to row. Sit down, hold your oars, and row with me!", BOAT, "ask"))
    SONG("Row, Row, Row Your Boat", "beach4", [
        sec("all", "Row, row, row your boat, gently down the stream,", "Merrily, merrily, merrily, merrily, life is but a dream!", feat=BOAT, move="sway"),
        sec("bubbs", "Row, row, row your boat, gently to the shore,", "If you see a lion there, don't forget to roar! Roar!", feat="1f981", move="jump"),
        sec("all", "Row, row, row your boat, gently down the stream,", "If you see a crocodile, don't forget to scream! Aaah!", feat="1f40a", move="wiggle"),
        sec("momo", "Row, row, row your boat, gently on the sea,", "If you see a little fish, wave and count to three!", feat=FISH, move="clap"),
    ], "classic nursery rhyme, " + GM, 100, 85, "#339af0")
    G("beach4", "tuck", "What do we row?", [CAR, BOAT, BALL], 1, "bubbs", "A boat! Row, row, row!")
    G("beach4", "momo", "Who says roar?", [FISH, "1f981", BIRD], 1, "pip", "The lion! Roar!")

    # ================================================================ 5. Who lives in the sea?
    T("beach4", ("momo", "Who lives in the big blue sea?", WAVE, "ask"),
      ("bubbs", "Lots of animals! Fish, whales, dolphins and turtles!", WHALE, "jump"),
      ("tuck", "And cows! Cows live in the sea.", "1f404", "honk"),
      ("pip", "No, Tuck! Cows live on the farm! Moo!", None, "laugh"))
    SONG("Who Lives in the Sea?", "beach4", [
        sec("bubbs", "Who lives in the sea? The fish, swish, swish,", "Swimming all around with a wiggle and a swish!", feat=TFISH, move="wiggle"),
        sec("all", "Under the sea, under the sea,", "So many friends under the sea!", tag="Chorus", feat=WAVE, move="sway"),
        sec("pip", "Who lives in the sea? The turtle, slow and steady,", "Paddle, paddle, paddle, are you ready?", feat=TURTLE, move="reach"),
        sec("all", "Under the sea, under the sea,", "So many friends under the sea!", tag="Chorus", feat=WAVE, move="sway"),
        sec("momo", "Who lives in the sea? The dolphin, jump so high,", "Splash! Splash! Leaping to the sky!", feat=DOLPHIN, move="jump"),
        sec("all", "Under the sea, under the sea,", "So many friends under the sea!", tag="Chorus", feat=WAVE, move="clap"),
    ], GM, 104, 100, "#1c7ed6")
    G("beach4", "pip", "Who lives in the sea?", ["1f404", TFISH, "1f415"], 1, "momo", "The fish! Swish, swish!")
    G("beach4", "momo", "Who has a shell on its back?", [TURTLE, DOLPHIN, BIRD], 0, "tuck", "The turtle! Slow and steady.")
    G("beach4", "tuck", "Who jumps out of the water?", [CRAB, ROCK, DOLPHIN], 2, "bubbs", "The dolphin! Splash!")
    T("beach4", ("bubbs", "The biggest animal in the sea is the whale. It's bigger than a bus!", WHALE, "jump"),
      ("pip", "Whoa! That's so big!", WHALE, "ask"))
    SONG("The Whale Goes Whoosh", "beach4", [
        sec("bubbs", "The big blue whale goes whoosh, whoosh, whoosh,", "Water shoots up high, a great big swoosh!", feat=WHALE, move="reach"),
        sec("all", "Whoosh goes the whale, splash goes the sea,", "The biggest animal, big as can be!", tag="Chorus", feat=WAVE, move="jump"),
        sec("tuck", "The whale sings a song, ooo, ooo, ooo,", "Deep in the ocean, singing to you!", feat=WHALE, move="sway"),
        sec("all", "Whoosh goes the whale, splash goes the sea,", "The biggest animal, big as can be!", tag="Chorus", feat=WAVE, move="jump"),
    ], GM, 96, 75, "#4263eb")
    G("beach4", "bubbs", "Who is the biggest?", [FISH, WHALE, CRAB], 1, "pip", "The whale! The biggest animal in the sea!")

    # ================================================================ 6. Rock pool: Momo and Pinchy (bravery story)
    T("pool4", ("momo", "Let's look in the rock pool. I'm brave! I'm not scared of anything!", "1f4aa", "jump"),
      ("pip", "Look, Momo! A tiny little crab!", CRAB, "ask"),
      ("momo", "Eek! A crab! Help!", CRAB, "bonk"),
      ("tuck", "Momo is brave... but scared of a tiny crab?", CRAB, "laugh"),
      ("bubbs", "It's okay to feel scared, Momo. Let's look slowly. What is he doing?", "2764"),
      ("momo", "He's... waving at me? Hello, little crab.", CRAB),
      ("pip", "His name is Pinchy! He wants to be your friend!", CRAB, "jump"),
      ("momo", "Hello, Pinchy! I was a tiny bit scared, but I was brave!", "1f4aa", "laugh"))
    SONG("Brave Little Me", "pool4", [
        sec("momo", "When I feel a little scared, I take a big deep breath,", "In through my nose, and out, and then I'm at my best!", feat="1f4aa", move="sway"),
        sec("all", "Brave, brave, brave little me,", "I can be brave, just wait and see!", tag="Chorus", feat="1f4aa", move="jump"),
        sec("bubbs", "I can hold a friend's hand, I can take it slow,", "Step by step, a little bit, and off I go!", feat="1f91d", move="reach"),
        sec("all", "Brave, brave, brave little me,", "I can be brave, just wait and see!", tag="Chorus", feat="1f4aa", move="jump"),
    ], "gentle encouraging song with ukulele, glockenspiel, warm strings and soft claps", 96, 80, "#e64980")
    G("pool4", "bubbs", "What can we do when we feel scared?", ["1f4a8", "1f926", "1f4a4"], 0, "momo", "Take a big deep breath! In... and out.")
    G("pool4", "pip", "How does Pinchy walk?", ["2b06", "27a1", "2b07"], 1, "tuck", "Sideways! Side, side, side!")
    SONG("Crab Walk", "pool4", [
        sec("pip", "Walk like a crab, side, side, side,", "Snap your claws open, nice and wide!", feat=CRAB, move="wiggle"),
        sec("all", "Crab walk, crab walk, snap, snap, snap,", "Crab walk, crab walk, clap, clap, clap!", tag="Chorus", feat=CRAB, move="clap"),
        sec("momo", "Walk to the left, then walk to the right,", "Pinchy and me, we dance all night!", feat=CRAB, move="sway"),
        sec("all", "Crab walk, crab walk, snap, snap, snap,", "Crab walk, crab walk, clap, clap, clap!", tag="Chorus", feat=CRAB, move="clap"),
    ], "funny bouncy dance song with ukulele, marimba, claps and snapping sounds", 116, 75, "#f03e3e")
    T("pool4", ("bubbs", "What else is in the rock pool? Let's count the little fish!", FISH, "ask"))
    SONG("One, Two, Three, Four, Five", "pool4", [
        sec("all", "One, two, three, four, five,", "Once I caught a fish alive!", mode="count", feat=FISH, move="clap"),
        sec("bubbs", "Six, seven, eight, nine, ten,", "Then I let it go again!", mode="count", feat=FISH, move="sway"),
        sec("pip", "Why did you let it go?", "Because it bit my finger so!", feat=FISH, move="jump"),
        sec("momo", "Which finger did it bite?", "This little finger on my right!", feat="1f449", move="wiggle"),
    ], "classic counting nursery rhyme, " + GM, 104, 75, "#fab005")
    G("pool4", "momo", "How many fish?", [TFISH], 0, "pip", "Four fish! One, two, three, four!", (TFISH, 4))
    G("pool4", "tuck", "How many crabs?", [CRAB], 0, "bubbs", "Two crabs! Pinchy and his friend!", (CRAB, 2))
    T("pool4", ("pip", "Look! An octopus! How many arms does it have?", OCTO, "ask"),
      ("bubbs", "Let's count them together!", OCTO))
    SONG("Eight Arms Octopus", "pool4", [
        sec("bubbs", "One, two, three, four, wiggle, wiggle, wave,", "Five, six, seven, eight, octopus is brave!", mode="count", feat=OCTO, move="wiggle"),
        sec("all", "Eight arms, eight arms, wave them all about,", "Octopus, octopus, wiggle in and out!", tag="Chorus", feat=OCTO, move="sway"),
        sec("tuck", "One arm for a hug, one arm for a snack,", "One arm to wave hello, and one to scratch his back!", feat=OCTO, move="clap"),
        sec("all", "Eight arms, eight arms, wave them all about,", "Octopus, octopus, wiggle in and out!", tag="Chorus", feat=OCTO, move="sway"),
    ], GM, 108, 80, "#ae3ec9")
    G("pool4", "momo", "How many arms does the octopus have?", ["0033_20e3", "0038_20e3", "0035_20e3"], 1, "pip", "Eight arms! One, two, three, four, five, six, seven, eight!")

    # ================================================================ 7. Shells and shapes
    T("beach4", ("bubbs", "Let's collect shells to decorate our sandcastle!", SHELL, "jump"),
      ("tuck", "Can I eat the shells?", SHELL, "honk"),
      ("momo", "No, Tuck! Shells are not for eating!", None, "laugh"))
    SONG("Count the Shells", "beach4", [
        sec("bubbs", "One little shell, pink and small,", "Two little shells, I'll collect them all!", mode="count", feat=SHELL, move="sway"),
        sec("all", "Count the shells along the shore,", "One, two, three, and then some more!", tag="Chorus", feat=SHELL, move="clap"),
        sec("pip", "Three little shells, four and five,", "Look at the beach, it feels alive!", mode="count", feat=SHELL, move="jump"),
        sec("all", "Count the shells along the shore,", "One, two, three, and then some more!", tag="Chorus", feat=SHELL, move="clap"),
    ], GM, 104, 75, "#f783ac")
    G("beach4", "pip", "How many shells?", [SHELL], 0, "momo", "Five shells! One, two, three, four, five!", (SHELL, 5))
    G("beach4", "momo", "How many shells now?", [SHELL], 0, "tuck", "Three shells! One, two, three!", (SHELL, 3))
    T("beach4", ("momo", "I can draw shapes in the sand with a stick! Look, a circle!", "1f534", "jump"),
      ("pip", "A circle is round, like the sun!", SUN),
      ("bubbs", "And a triangle has three sides, like our sandcastle flag!", "1f53a"))
    SONG("Shapes in the Sand", "beach4", [
        sec("momo", "Draw a circle, round and round,", "A big round circle on the ground!", feat="1f534", move="sway"),
        sec("all", "Shapes in the sand, shapes in the sand,", "Draw them with a stick in your hand!", tag="Chorus", feat="1f3d6", move="clap"),
        sec("pip", "Draw a triangle, one, two, three,", "Three pointy corners, look and see!", feat="1f53a", move="jump"),
        sec("all", "Shapes in the sand, shapes in the sand,", "Draw them with a stick in your hand!", tag="Chorus", feat="1f3d6", move="clap"),
        sec("tuck", "Draw a square, four sides the same,", "Then a star! I love this game!", feat="1f7e5", move="wiggle"),
    ], GM, 106, 85, "#7950f2")
    G("beach4", "bubbs", "Which one is a circle?", ["1f53a", "1f534", "1f7e5"], 1, "pip", "The circle! Round and round!")
    G("beach4", "tuck", "Which one is a triangle?", ["1f53a", "2b50", "1f534"], 0, "momo", "The triangle! Three sides!")
    G("beach4", "momo", "Which one is a star?", ["1f7e5", "1f534", STAR], 2, "bubbs", "The star! It has five points!")

    # ================================================================ 8. Build the castle
    T("beach4", ("bubbs", "Now let's build our sandcastle! Fill the bucket with sand.", BUCKET, "ask"),
      ("pip", "Pat, pat, pat! Then flip it over!", BUCKET, "pop"),
      ("momo", "A tower! Let's make four towers!", CASTLE, "jump"))
    SONG("Build a Sandcastle", "beach4", [
        sec("bubbs", "Scoop the sand and fill it up,", "Pat it down, then flip the cup!", feat=BUCKET, move="clap"),
        sec("all", "Build it up, build it high,", "A sandcastle reaching to the sky!", tag="Chorus", feat=CASTLE, move="reach"),
        sec("pip", "One tower, two towers, three and four,", "A wall, a bridge and a big front door!", mode="count", feat=CASTLE, move="jump"),
        sec("all", "Build it up, build it high,", "A sandcastle reaching to the sky!", tag="Chorus", feat=CASTLE, move="reach"),
        sec("momo", "Add some shells and a flag on top,", "Our castle is the best, we'll never stop!", feat="1f6a9", move="sway"),
    ], GM, 106, 85, "#f08c00")
    G("beach4", "pip", "How many towers?", [CASTLE], 0, "momo", "Four towers! One, two, three, four!", (CASTLE, 4))
    T("beach4", ("tuck", "Our buckets are so colourful! A red bucket, a blue bucket!", BUCKET, "jump"),
      ("bubbs", "Let's sing the beach colours!", "1f308"))
    SONG("Colours at the Beach", "beach4", [
        sec("bubbs", "Blue is the sea and blue is the sky,", "Yellow is the sun up very high!", feat="1f7e6", move="reach"),
        sec("all", "Colours, colours, at the beach,", "Colours, colours, one for each!", tag="Chorus", feat="1f308", move="clap"),
        sec("momo", "Red is my bucket, green is my spade,", "Orange is the umbrella, making shade!", feat="1f7e5", move="sway"),
        sec("all", "Colours, colours, at the beach,", "Colours, colours, one for each!", tag="Chorus", feat="1f308", move="clap"),
        sec("tuck", "Pink is my ice cream, yum, yum, yum,", "Purple is the shell, and here I come!", feat=ICE, move="wiggle"),
    ], GM, 106, 85, "#e64980")
    G("beach4", "tuck", "What colour is the sea?", ["1f7e5", "1f7e6", "1f7e8"], 1, "pip", "Blue! The sea is blue!")
    G("beach4", "pip", "What colour is the sun?", ["1f7e8", "1f7e9", "1f7ea"], 0, "bubbs", "Yellow! The sun is yellow!")
    G("beach4", "momo", "Which bucket is red?", ["1f535", "1f7e2", "1f534"], 2, "tuck", "The red one! Red like a strawberry!")

    # ================================================================ 9. Oh no, the wave! (feelings and trying again)
    T("beach4", ("pip", "Our castle is finished! It's the best castle ever!", CASTLE, "jump"),
      ("momo", "Wait... what's that sound? Whoosh...", WAVE, "ask"),
      ("bubbs", "A big wave is coming!", WAVE, "ask"),
      ("tuck", "Oh no! Splash!", WAVE, "bonk"),
      ("_wait", .8),
      ("pip", "Our castle... it's all gone.", "1f622"),
      ("momo", "I feel sad. We worked so hard.", "1f622"),
      ("bubbs", "It's okay to feel sad. Let's give each other a big hug.", "1f917"))
    SONG("It's Okay to Feel Sad", "beach4", [
        sec("bubbs", "When something goes wrong and we feel blue,", "A hug from a friend can help us through.", feat="1f917", move="sway"),
        sec("all", "It's okay, it's okay, it's okay to feel sad,", "And soon we'll feel happy, soon we'll feel glad.", tag="Chorus", feat="2764", move="sway"),
        sec("momo", "I can cry a little, I can say how I feel,", "I can take a deep breath, and my heart will heal.", feat="1f622", move="sway"),
        sec("all", "It's okay, it's okay, it's okay to feel sad,", "And soon we'll feel happy, soon we'll feel glad.", tag="Chorus", feat="1f60a", move="sway"),
    ], "soft gentle caring song with ukulele, warm strings and a music box, calm and kind", 84, 80, "#748ffc")
    G("beach4", "momo", "How does Pip feel?", ["1f60a", "1f622", "1f621"], 1, "bubbs", "Sad. Pip feels sad. A hug will help.")
    T("beach4", ("pip", "I feel a little better now. Thank you for the hug.", "1f60a"),
      ("bubbs", "Shall we try again? This time, let's build it further from the waves!", CASTLE, "ask"),
      ("momo", "And we'll all work together! Teamwork!", "1f91d", "jump"),
      ("tuck", "I'll carry the water. And maybe eat a snack.", DRINK, "laugh"))
    SONG("Let's Try Again", "beach4", [
        sec("bubbs", "When it falls down, we don't give up,", "We scoop the sand and fill the cup!", feat=BUCKET, move="clap"),
        sec("all", "Try again, try again, we can do it, friends,", "Try again, try again, that's how the story ends!", tag="Chorus", feat="1f4aa", move="jump"),
        sec("pip", "You dig here, and I'll dig there,", "Working together, we share and care!", feat="1f91d", move="sway"),
        sec("all", "Try again, try again, we can do it, friends,", "Try again, try again, that's how the story ends!", tag="Chorus", feat="1f4aa", move="jump"),
        sec("momo", "Look at our castle, bigger than before,", "Because we did it together, and that's what friends are for!", feat=CASTLE, move="reach"),
    ], GM, 108, 90, "#2f9e44")
    G("beach4", "pip", "What do we do when it falls down?", ["1f622", "1f4aa", "1f634"], 1, "momo", "Try again! We don't give up!")
    G("beach4", "tuck", "Where is a safe place for the castle?", [WAVE, "1f3d6"], 1, "bubbs", "Far from the waves, up on the dry sand!")

    # ================================================================ 10. Sink or float, big and small waves
    T("beach4", ("bubbs", "While the castle dries, let's play sink or float!", "1f4a7", "ask"),
      ("pip", "A rock. Plop! It sinks to the bottom!", ROCK, "pop"),
      ("momo", "A feather. It floats on top!", FEATHER, "boing"),
      ("tuck", "My sandwich. It... oh no, it's soggy!", "1f96a", "honk"))
    SONG("Sink or Float?", "beach4", [
        sec("bubbs", "Drop in a rock, plop, plop, plop,", "Down it sinks, right to the bottom, stop!", feat=ROCK, move="reach"),
        sec("all", "Sink or float, sink or float,", "Will it go down, or float like a boat?", tag="Chorus", feat=BOAT, move="sway"),
        sec("pip", "Drop in a leaf, light as can be,", "It floats on the water, look and see!", feat=LEAF, move="wiggle"),
        sec("all", "Sink or float, sink or float,", "Will it go down, or float like a boat?", tag="Chorus", feat=BOAT, move="sway"),
        sec("tuck", "Drop in a duck, a rubber duck,", "It floats! Quack, quack, what good luck!", feat=DUCK, move="jump"),
    ], GM, 104, 90, "#15aabf")
    G("beach4", "momo", "Does the rock sink or float?", ["2b07", "2b06"], 0, "pip", "It sinks! Plop, down to the bottom!")
    G("beach4", "bubbs", "Does the rubber duck sink or float?", ["2b07", "2b06"], 1, "tuck", "It floats! Quack, quack!")
    SONG("Big Waves, Little Waves", "beach4", [
        sec("bubbs", "Big waves go whoosh, whoosh, big and tall,", "Little waves go lap, lap, tiny and small!", feat=WAVE, move="reach"),
        sec("all", "Big and little, up and down,", "Fast and slow, all around!", tag="Chorus", feat=WAVE, move="jump"),
        sec("momo", "Fast like a dolphin, zoom, zoom, zoom,", "Slow like a turtle, there's lots of room!", feat=DOLPHIN, move="wiggle"),
        sec("all", "Big and little, up and down,", "Fast and slow, all around!", tag="Chorus", feat=WAVE, move="jump"),
    ], GM, 108, 75, "#1971c2")
    G("beach4", "pip", "Who is fast?", [TURTLE, DOLPHIN], 1, "momo", "The dolphin! Zoom, zoom!")
    G("beach4", "tuck", "Who is slow?", [TURTLE, DOLPHIN], 0, "bubbs", "The turtle! Slow and steady.")

    # ================================================================ 11. Ice cream and seagull says
    T("beach4", ("tuck", "I hear the ice cream van! Ding-a-ling!", ICE, "jump"),
      ("bubbs", "Ice cream for everyone! What flavour will you choose?", ICE, "ask"),
      ("tuck", "All of them!", ICE, "honk"))
    SONG("Ice Cream Colours", "beach4", [
        sec("tuck", "Pink is strawberry, yum, yum, yum,", "Brown is chocolate in my tum!", feat=ICE, move="wiggle"),
        sec("all", "Ice cream, ice cream, cold and sweet,", "Ice cream, ice cream, a yummy treat!", tag="Chorus", feat=ICE, move="clap"),
        sec("pip", "White is vanilla, yellow is banana,", "Green is mint, lick it up, la la la!", feat="1f34c", move="sway"),
        sec("all", "Ice cream, ice cream, cold and sweet,", "Ice cream, ice cream, a yummy treat!", tag="Chorus", feat=ICE, move="clap"),
        sec("momo", "Share with a friend, a lick for you,", "Sharing is caring, that's what friends do!", feat="2764", move="jump"),
    ], GM, 108, 85, "#f783ac")
    G("beach4", "momo", "Strawberry ice cream is...", ["1f7e6", "1fa77", "1f7e9"], 1, "pip", "Pink! Strawberry is pink!")
    T("beach4", ("bubbs", "The seagull wants to play a game! Do what the seagull says!", BIRD, "ask"))
    SONG("Seagull Says", "beach4", [
        sec("bubbs", "Seagull says, flap your wings up high,", "Flap, flap, flap, and fly, fly, fly!", feat=BIRD, move="reach"),
        sec("all", "Seagull says, seagull says,", "Listen and do what the seagull says!", tag="Chorus", feat=BIRD, move="clap"),
        sec("pip", "Seagull says, stomp your feet on the sand,", "Stomp, stomp, stomp, isn't it grand!", feat="1f45f", move="jump"),
        sec("all", "Seagull says, seagull says,", "Listen and do what the seagull says!", tag="Chorus", feat=BIRD, move="clap"),
        sec("momo", "Seagull says, wiggle like a fish,", "Wiggle, wiggle, wiggle, swish, swish, swish!", feat=FISH, move="wiggle"),
        sec("tuck", "Seagull says, now sit down and freeze,", "Very still, like a statue, please!", feat=BIRD, move="sway"),
    ], "playful movement game song with ukulele, glockenspiel, claps and little bird whistles", 112, 95, "#868e96")

    # ================================================================ 11b. Five little fish
    T("pool4", ("tuck", "Look, five little fish in the rock pool! Let's count them down!", FISH, "ask"))
    SONG("Five Little Fish", "pool4", [
        sec("bubbs", "Five little fish swimming in the sea,", "One swam away, how many can it be?", mode="count", feat=FISH, move="wiggle"),
        sec("all", "Swish, swish, swim, swim, splash, splash, splash,", "Count the little fish, quick as a flash!", tag="Chorus", feat=WAVE, move="clap"),
        sec("pip", "Four little fish, then three, then two,", "Swimming in the water, sparkly blue!", mode="count", feat=TFISH, move="sway"),
        sec("all", "Swish, swish, swim, swim, splash, splash, splash,", "Count the little fish, quick as a flash!", tag="Chorus", feat=WAVE, move="clap"),
        sec("momo", "One little fish, all on his own,", "Then all his friends came swimming home!", mode="count", feat=FISH, move="jump"),
    ], GM, 108, 80, "#1c7ed6")
    G("pool4", "bubbs", "Five little fish, one swims away. How many now?", ["0034_20e3", "0032_20e3"], 0, "pip", "Four! Four little fish!")

    # ================================================================ 12. Sea ABC and a sailor
    T("beach4", ("pip", "Bubbs, can we sing the letters with sea animals?", "1f524", "ask"),
      ("bubbs", "Yes! C is for crab! D is for dolphin!", CRAB, "jump"))
    SONG("Sea Animal ABC", "beach4", [
        sec("bubbs", "C is for crab, walking sideways, snap,", "D is for dolphin, splash and clap!", feat=CRAB, move="clap"),
        sec("pip", "F is for fish, swimming all around,", "O is for octopus, upside down!", feat=FISH, move="wiggle"),
        sec("momo", "S is for shell, T is for turtle,", "W is for whale, a big blue swirl!", feat=SHELL, move="sway"),
        sec("all", "Letters in the sea, one, two, three,", "Sing your sea letters along with me!", tag="Chorus", feat="1f524", move="jump"),
    ], "bright catchy learning song, " + GM, 108, 75, "#7048e8")
    G("beach4", "momo", "C is for...", [CRAB, WHALE, FISH], 0, "tuck", "Crab! C is for crab!")
    G("beach4", "pip", "W is for...", [DOLPHIN, WHALE, SHELL], 1, "bubbs", "Whale! W is for whale!")
    SONG("A Sailor Went to Sea", "beach4", [
        sec("all", "A sailor went to sea, sea, sea,", "To see what he could see, see, see,", feat=BOAT, move="clap"),
        sec("bubbs", "But all that he could see, see, see,", "Was the bottom of the deep blue sea, sea, sea!", feat=WAVE, move="sway"),
        sec("pip", "A sailor went to chop, chop, chop,", "To see what he could chop, chop, chop!", feat=BOAT, move="jump"),
        sec("all", "But all that he could see, see, see,", "Was the bottom of the deep blue sea, sea, sea!", tag="Chorus", feat=WAVE, move="clap"),
    ], "classic clapping nursery rhyme, " + GM, 112, 70, "#1864ab")

    # ================================================================ 13. Beach dance party
    T("beach4", ("momo", "Our castle is dry! Let's have a beach dance party!", "1f389", "jump"),
      ("tuck", "Can Pinchy come too?", CRAB, "ask"),
      ("momo", "Yes! Pinchy is my friend now!", CRAB, "laugh"))
    SONG("Beach Dance Party", "beach4", [
        sec("pip", "Jump like a dolphin, up, up, high,", "Swim like a fish as the waves go by!", feat=DOLPHIN, move="jump"),
        sec("all", "Beach dance party, dance in the sun,", "Beach dance party, everyone!", tag="Chorus", feat="1f389", move="wiggle"),
        sec("momo", "Walk like a crab, side to side,", "Wiggle like an octopus, arms open wide!", feat=CRAB, move="sway"),
        sec("all", "Beach dance party, dance in the sun,", "Beach dance party, everyone!", tag="Chorus", feat="1f389", move="wiggle"),
        sec("tuck", "And now... freeze like a starfish, stay,", "Very, very still... and now hooray!", feat=STAR, move="reach"),
    ], "happy upbeat kids dance song with ukulele, steel drums, bass and claps", 120, 90, "#d6336c")
    G("beach4", "bubbs", "Who jumps like this?", [DOLPHIN, CRAB, ROCK], 0, "pip", "The dolphin! Jump, jump!")

    # ================================================================ 13b. The tide, and rinse off
    T("beach4", ("pip", "Look! The water is coming closer and closer!", WAVE, "ask"),
      ("bubbs", "That's the tide. It comes in, and then it goes out again.", WAVE))
    SONG("The Tide Goes In and Out", "beach4", [
        sec("bubbs", "The tide comes in, in, in, up to my toes,", "The tide goes out, out, out, away it goes!", feat=WAVE, move="reach"),
        sec("all", "In and out, in and out,", "That's what the tide is all about!", tag="Chorus", feat=WAVE, move="sway"),
        sec("momo", "Big waves, little waves, high and low,", "Fast waves, slow waves, watch them go!", feat=WAVE, move="jump"),
        sec("all", "In and out, in and out,", "That's what the tide is all about!", tag="Chorus", feat=WAVE, move="sway"),
        sec("tuck", "Wet sand, dry sand, cold and hot,", "I like the warm sand best, a lot!", feat="1f3d6", move="wiggle"),
    ], "gentle swaying opposites song with ukulele, glockenspiel and soft claps", 100, 75, "#1098ad")
    G("beach4", "momo", "The tide comes in... and then it goes...", ["2b06", "27a1"], 1, "tuck", "Out! In and out!")
    T("beach4", ("momo", "I'm all sandy! Sand on my feet, sand on my ears!", "1f3d6", "laugh"),
      ("bubbs", "Let's rinse the sand away at the beach shower. Then we put on dry clothes.", "1f4a7"))
    SONG("Rinse the Sand Away", "beach4", [
        sec("bubbs", "Rinse, rinse, rinse the sand away,", "Off my toes, hip hip hooray!", feat="1f4a7", move="wiggle"),
        sec("all", "Splish, splash, rinse and dry,", "Wrap up in a towel, warm and dry!", tag="Chorus", feat="1f4a7", move="clap"),
        sec("pip", "Rinse my hands and rinse my knees,", "Shake off the water, if you please!", feat="1f44f", move="jump"),
        sec("all", "Splish, splash, rinse and dry,", "Wrap up in a towel, warm and dry!", tag="Chorus", feat="1f4a7", move="clap"),
    ], GM, 108, 70, "#15aabf")
    G("beach4", "pip", "What do we use to get dry?", ["1f4a7", "1f9fa"], 1, "bubbs", "A towel from our beach bag!")

    # ================================================================ 14. Sunset show
    T("sunset4", ("bubbs", "Look! The sun is going down. It's time for the Sunset Sandcastle Show!", "1f305", "jump"),
      ("pip", "Our castle is still standing! And it's even bigger!", CASTLE, "jump"),
      ("momo", "Because we tried again, and we worked together.", "1f91d"),
      ("tuck", "Our castle wins the prize for the happiest castle! Hooray!", STAR, "laugh"))
    SONG("Sunset Colours", "sunset4", [
        sec("bubbs", "Orange and pink, the sky is aglow,", "The sun says goodnight, so soft and slow.", feat="1f305", move="sway"),
        sec("all", "Sunset, sunset, colours in the sky,", "Sunset, sunset, waving bye-bye.", tag="Chorus", feat="1f307", move="sway"),
        sec("momo", "Purple and gold on the sleepy sea,", "The day is done for you and me.", feat=WAVE, move="sway"),
        sec("all", "Sunset, sunset, colours in the sky,", "Sunset, sunset, waving bye-bye.", tag="Chorus", feat="1f307", move="sway"),
    ], "soft warm evening song with ukulele, glockenspiel and gentle strings, calm", 84, 75, "#f76707")
    G("sunset4", "pip", "What colour is the sunset sky?", ["1f7e7", "1f7e9", "26ab"], 0, "momo", "Orange! And pink and purple!")

    # ================================================================ 15. Goodnight
    T("night4", ("bubbs", "What a beach day! We packed our bag and stayed sun safe.", MOON),
      ("pip", "We met the sea animals, and counted shells!", SHELL),
      ("momo", "I was brave with Pinchy. And when our castle fell, we tried again!", CRAB),
      ("tuck", "And I had ice cream. Two ice creams.", ICE, "laugh"),
      ("bubbs", "Let's look at the stars and sing very softly.", STAR))
    SONG("Twinkle, Twinkle, Little Star", "night4", [
        sec("bubbs", "Twinkle, twinkle, little star,", "How I wonder what you are!", feat=STAR, move="sway"),
        sec("all", "Up above the world so high,", "Like a diamond in the sky.", tag="Chorus", feat=STAR, move="sway"),
        sec("momo", "Twinkle, twinkle, little star,", "How I wonder what you are!", feat=STAR, move="sway"),
    ], "very soft classic lullaby with music box, harp and gentle ukulele, slow and dreamy", 72, 75, "#748ffc")
    SONG("Bye Bye, Beach Friends", "night4", [
        sec("bubbs", "Bye bye, beach, bye bye, sea,", "Thank you for playing today with me,", feat="1f44b", move="sway"),
        sec("all", "Bye bye, bye bye, see you soon,", "Sleep tight under the silver moon.", tag="Chorus", feat=MOON, move="sway"),
        sec("momo", "Bye bye, Pinchy, bye bye, shells,", "Bye bye, waves and the seagull's yells,", feat=CRAB, move="sway"),
        sec("all", "Bye bye, bye bye, see you soon,", "Sleep tight under the silver moon.", tag="Chorus", feat=STAR, move="sway"),
    ], "soft gentle goodbye lullaby with warm ukulele, music box and a hushed choir, very calm", 76, 80, "#9775fa")
    T("night4", ("bubbs", "Thank you for coming to the beach with us. You were bubbly brilliant!", "2764"),
      ("pip", "Bye bye, friends!", "1f44b"),
      ("momo", "Be brave, and always try again!", "1f4aa"),
      ("tuck", "Goodnight... and don't forget the snacks...", "1f634"),
      ("bubbs", "Goodnight, friends. Sweet dreams!", STAR))
    return S
