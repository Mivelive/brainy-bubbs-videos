"""Bubbs & Friends, Episode 15: Bubbs' Busy Day (about 1 hour).

A whole day of everyday routines with Bubbs, Pip, Momo and Tuck: wake up, get dressed, tidy up, wash hands,
a rainbow breakfast, brush teeth, the park, the garden, the potty, bath time and bedtime. Research-led (routine
songs parents look for, "your turn" repeat-after-me pauses, quizzes with 3 choices, one idea per scene, calm
bye-bye ending). First episode on the v4 engine (bfx4): premium studio voices for the four friends, twelve fully
produced original songs with real singing, painted backgrounds."""
import show
import bfx
import ep13  # noqa: F401  (helpers, emoji and home places)
import bfx4
from bfx4 import MoveTalk, MoveGame, MusicSong, sec

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep15-bubbs-busy-day"
TITLE = "Bubbs' Busy Day"

bfx4.BG4.update({"bed4": "bedroom.png", "bath4": "bathroom.png", "kitch4": "kitchen.png", "play4": "playroom.png",
                 "park4": "park.png", "garden4": "garden.png", "night4": "night.png"})
INDOOR = {"bed4": "playroom", "bath4": "playroom", "kitch4": "playroom", "play4": "playroom", "night4": "night"}
_amb = bfx.ambient
bfx.ambient = lambda f, T, bgname, seed=0: _amb(f, T, INDOOR.get(bgname, bgname), seed)

EMOJI = sorted(set(ep13.EMOJI + [
    "1faa5", "1f9b7", "1f9fc", "1f6c1", "1f986", "2600", "1f319", "2b50", "1f6cf", "1f9f8", "1f34e", "1f34c", "1f347", "1f34a",
    "1f353", "1f350", "1f95b", "1f963", "1f6bd", "1f450", "1f4a7", "1f9fd", "1f455", "1f9e6", "1f45f", "1f9e2", "1f9f1", "26bd",
    "1f697", "1f4d6", "1f333", "1f33c", "1f955", "1f345", "1fab4", "1f98b", "1f41e", "1f41d", "1f426", "23f0", "1f4a4", "1f308",
    "2764", "1f44d", "1f44b", "1f44f", "1f9f9", "1f9fa", "1f58d", "1f9f4", "1fae7", "1f634", "1f971", "1fa81", "1f96a", "1f964",
    "1f95e", "1f35e", "1f53a", "1f7e2", "1f7e5", "1f7e6", "1f7e1", "1f536", "1f966", "1f952", "1f33d", "1f346", "1f36a", "1f60b",
    "1f917", "1f31f", "1f388", "1f3e0", "1f6b6", "1f31b", "1f49b", "1f49a", "1f499", "1f49c", "1f9e1", "1f90e", "1f622", "1f620", "1f62e", "1f4a8", "1f438", "1f996", "1f404", "1f416", "1f415", "1f408", "1f327", "2614", "2602", "1f4c5", "1f524", "1f171", "1f170", "1f17e", "1f91d", "1f6a6", "1f440", "1f6a5", "1f534", "1f535", "2b06", "1f418", "1f422", "1f4e3", "1f42d", "1f407", "1f442", "1f443", "1f445"]))

S = []


def T(bg, *ls):
    S.append(MoveTalk(bg, list(ls)))


def G(bg, asker, q, opts, ans, who, a, show_=None):
    S.append(MoveGame(bg, (asker, q), opts, ans, (who, a), show_))


STYLE = ("Cheerful original preschool children's song for a kids' TV cartoon, {extra}, a bright warm young female lead "
         "singing every word slowly and very clearly in friendly well-spoken English, a small group of happy kids joining "
         "in on the chorus, simple catchy melody, major key, about {bpm} BPM, clean bright studio mix")


def SONG(title, bg, sections, extra, bpm, dur, col="#ff5d8f"):
    S.append(MusicSong(title, bg, sections, STYLE.format(extra=extra, bpm=bpm), dur=dur, bpm=bpm, lead_col=col))


def title_card(bg):
    s = bfx.QuickTitle(SHOW, 15, TITLE)
    s.bgname = bg
    S.append(s)


def episode():
    S.clear()
    # ================================================================ 1. Good morning (bedroom)
    T("bed4", ("bubbs", "Good morning, friends! It's me, Bubbs. The sun is up, and it's a brand new day!", "2600", "jump"),
      ("bubbs", "Today is a busy, busy day. Will you help us? Yay!", "1f31f"))
    title_card("bed4")
    T("bed4", ("pip", "Good morning, Bubbs! Good morning, everybody!", "1f44b", "jump"),
      ("momo", "Good morning! I slept sooo well.", "1f917"),
      ("tuck", "Good... morning... Is it breakfast time?", "1f95e", "ask"),
      ("momo", "Not yet, Tuck! First we wake up and stretch!", None, "laugh"),
      ("bubbs", "Let's stretch up high, like a tall, tall tree. Stretch with us!", "1f333", "jump"),
      ("_wait", 1.2),
      ("pip", "And down low, to touch our toes!", None, "boing"))
    SONG("Good Morning Song", "bed4", [
        sec("bubbs", "Good morning, good morning, the sun is in the sky,", "Open up your sleepy eyes and wave a big hi!",
            feat="2600", move="sway"),
        sec("all", "Good morning to you, good morning to me,", "Good morning to all of my friends that I see!",
            tag="Chorus", feat="1f44b", move="jump"),
        sec("pip", "Stretch up high and touch the sky,", "Wiggle your fingers, wave goodbye to sleep!", feat="1f31f", move="reach"),
        sec("all", "Good morning to you, good morning to me,", "Good morning to all of my friends that I see!",
            tag="Chorus", feat="1f44b", move="jump"),
        sec("tuck", "Yawn a big yawn, then give a big cheer,", "A happy new day is finally here!", feat="1f971", move="wiggle"),
        sec("all", "Good morning to you, good morning to me,", "Good morning to all of my friends that I see!",
            tag="Chorus", feat="1f44b", move="clap"),
    ], "ukulele, glockenspiel and soft hand claps, sunny and gentle", 104, 100, "#f59f00")
    G("bed4", "momo", "What comes up in the morning?", ["1f319", "2600", "2b50"], 1, "pip", "The sun! The sun comes up in the morning!")
    T("bed4", ("bubbs", "Now we say good morning in a big, happy voice. Your turn! Good morning!", "1f44b", "ask"),
      ("bubbs", "Bubbly brilliant! I heard you!", "1f31f", "laugh"),
      ("pip", "Now let's get dressed! What do we put on first?", "1f455"),
      ("tuck", "My hat!", "1f9e2", "honk"),
      ("momo", "Tuck! Your hat goes on your head, not on your foot!", None, "laugh"),
      ("tuck", "Oh. Silly me. Hee hee.", None, "boing"))
    SONG("Getting Dressed", "bed4", [
        sec("momo", "This is the way we put on our shirt,", "Arms go in, then pop out your head!", feat="1f455", move="reach"),
        sec("pip", "This is the way we pull up our socks,", "One sock, two socks, left and right!", feat="1f9e6", move="jump"),
        sec("tuck", "This is the way we put on our shoes,", "Push your toes in, stamp, stamp, stamp!", feat="1f45f", move="clap"),
        sec("all", "Getting dressed, getting dressed,", "All by myself, I try my best!", tag="Chorus", feat="1f31f", move="jump"),
        sec("bubbs", "This is the way we put on our hat,", "Right on our heads, just like that!", feat="1f9e2", move="sway"),
        sec("all", "Getting dressed, getting dressed,", "All by myself, I try my best!", tag="Chorus", feat="1f31f", move="jump"),
    ], "bouncy marimba, pizzicato strings and little percussion hits", 112, 95, "#4dabf7")
    G("bed4", "pip", "What goes on our feet?", ["1f9e2", "1f45f", "1f455"], 1, "momo", "Shoes! Shoes go on our feet!")
    G("bed4", "tuck", "What goes on our head?", ["1f9e6", "1f9e2", "1f45f"], 1, "bubbs", "A hat! A hat goes on our head!")
    G("bed4", "momo", "How many socks do we need?", ["1f9e6"], 0, "pip", "Two socks! One, two!", ("1f9e6", 2))
    T("bed4", ("momo", "Bubbs, what day is it today?", "1f4c5", "ask"),
      ("bubbs", "Let's sing the days of the week and find out!", "1f3b5", "jump"))
    SONG("Days of the Week", "bed4", [
        sec("all", "There are seven days, seven days in a week,", "Let's sing them all, it's the song we keep!", tag="Chorus", feat="1f4c5", move="clap"),
        sec("bubbs", "Monday, Tuesday, Wednesday too,", "Thursday, Friday, I'll sing them with you!", feat="1f4c5", move="jump"),
        sec("pip", "Saturday, Sunday, the weekend is here,", "Seven days of the week, let's give a cheer!", feat="1f389", move="reach"),
        sec("all", "There are seven days, seven days in a week,", "Let's sing them all, it's the song we keep!", tag="Chorus", feat="1f4c5", move="clap"),
        sec("momo", "Monday, Tuesday, Wednesday, Thursday,", "Friday, Saturday, and Sunday, hooray!", feat="1f31f", move="jump"),
    ], "upbeat bouncy pop with claps, bells and a cheerful whistle", 112, 80, "#20c997")
    G("bed4", "pip", "How many days are in a week?", ["1f4c5"], 0, "bubbs", "Seven days! Seven days in a week!", ("1f4c5", 7))
    T("bed4", ("bubbs", "We're all dressed. Great job, everybody!", "1f44d", "jump"),
      ("pip", "Let's go to the playroom!", "1f3e0"),
      ("pip", "Are we there yet?", None, "ask"),
      ("momo", "Pip, it's just next door!", None, "laugh"))

    # ================================================================ 2. Tidy up (playroom)
    T("play4", ("momo", "Oh no! Look at this mess! Toys everywhere!", "1f9f8", "bonk"),
      ("tuck", "I can't find my teddy.", "1f9f8"),
      ("bubbs", "When we tidy up, we can find our toys. Let's tidy up together!", "1f9fa", "jump"),
      ("pip", "Tidy up! Your turn to say it! Tidy up!", None, "ask"),
      ("pip", "Yay! Let's go!", None, "jump"))
    SONG("Tidy Up Song", "play4", [
        sec("all", "Tidy up, tidy up, put the toys away,", "Tidy up, tidy up, we'll play another day!", tag="Chorus", feat="1f9fa", move="jump"),
        sec("pip", "Blocks go in the basket, one, two, three,", "Stack them up so neatly, one, two, three!", feat="1f9f1", move="clap"),
        sec("momo", "Books go on the shelf in a nice straight row,", "Teddy on the bed, now we're good to go!", feat="1f4d6", move="sway"),
        sec("all", "Tidy up, tidy up, put the toys away,", "Tidy up, tidy up, we'll play another day!", tag="Chorus", feat="1f9fa", move="jump"),
        sec("tuck", "Cars go in the box, vroom, vroom, vroom,", "Look how clean and tidy is our room!", feat="1f697", move="wiggle"),
        sec("all", "Tidy up, tidy up, put the toys away,", "Tidy up, tidy up, we'll play another day!", tag="Chorus", feat="1f9fa", move="jump"),
    ], "playful piano, xylophone and a fun tuba bass line", 116, 95, "#9775fa")
    G("play4", "bubbs", "Where do the blocks go?", ["1f9fa", "1f6c1", "1f95b"], 0, "tuck", "In the basket! Blocks go in the basket!")
    G("play4", "pip", "Let's count the blocks! How many blocks?", ["1f9f1"], 0, "all", "Five! One, two, three, four, five!", ("1f9f1", 5))
    T("play4", ("pip", "Look! These blocks have letters on them! A, B, C!", "1f524", "jump"),
      ("bubbs", "Let's sing the letters, and stack the blocks up high!", "1f9f1"),
      ("tuck", "A is for apple. Yum.", "1f34e", "honk"))
    SONG("ABC Blocks", "play4", [
        sec("bubbs", "A, B, C, stack them up with me,", "D, E, F, G, as tall as a tree!", feat="1f524", move="jump"),
        sec("pip", "H, I, J, K, L, M, N,", "O, P, Q, let's stack them again!", feat="1f9f1", move="clap"),
        sec("momo", "R, S, T, U, V, W,", "X, Y, Z, I'll sing them with you!", feat="1f524", move="sway"),
        sec("all", "Stack, stack, stack the A B C,", "Now I know my letters, one, two, three!", tag="Chorus", feat="1f9f1", move="jump"),
        sec("tuck", "Oops! The tower fell down, bump, bump, bump,", "We'll build it again, let's jump, jump, jump!", feat="1f9f1", move="wiggle"),
        sec("all", "Stack, stack, stack the A B C,", "Now I know my letters, one, two, three!", tag="Chorus", feat="1f9f1", move="jump"),
    ], "playful piano and xylophone with a bouncy bass and hand claps", 112, 90, "#5c7cfa")
    G("play4", "momo", "Which letter comes after A?", ["1f171", "1f170", "1f17e"], 0, "pip", "B! A, B, C!")
    G("play4", "bubbs", "What does A stand for?", ["1f34e", "1f34c", "1f347"], 0, "tuck", "Apple! A is for apple!")
    T("play4", ("tuck", "I found my teddy! He was hiding under the blocks!", "1f9f8", "jump"),
      ("momo", "Hooray! Tidy rooms are happy rooms!", "1f31f"))

    # ---------------------------------------------------------------- 2b. Feelings and a freeze dance (playroom)
    T("play4", ("momo", "Pip, you look sad. What's wrong?", "1f917"),
      ("pip", "I wanted the red block, but Tuck has it.", "1f9f1"),
      ("tuck", "Oh! You can have a turn, Pip. Here you go.", "1f9f1", "pop"),
      ("pip", "Thank you, Tuck! Now I feel happy!", None, "jump"),
      ("bubbs", "Feelings can change. Sometimes we feel sad, sometimes happy, sometimes cross.", "2764"),
      ("bubbs", "Can you make a happy face? Show me your happy face!", None, "ask"),
      ("bubbs", "Now a sad face. Oh, poor you! Now a surprised face! Wow!", None, "ask"),
      ("momo", "Let's sing about our feelings!", "1f3b5", "jump"))
    SONG("How Do You Feel?", "play4", [
        sec("bubbs", "When I'm happy, I smile so wide,", "I jump up high, with a big happy slide!", feat="1f60a", move="jump"),
        sec("all", "How do you feel, how do you feel?", "Tell a friend, and we'll make it a big deal!", tag="Chorus", feat="2764", move="clap"),
        sec("pip", "When I'm sad, I might cry a tear,", "A great big hug will bring me cheer!", feat="1f917", move="sway"),
        sec("all", "How do you feel, how do you feel?", "Tell a friend, and we'll make it a big deal!", tag="Chorus", feat="2764", move="clap"),
        sec("momo", "When I'm cross, I stamp my feet,", "Then take a breath, in, out, nice and neat!", feat="1f4a8", move="wiggle"),
        sec("all", "How do you feel, how do you feel?", "Tell a friend, and we'll make it a big deal!", tag="Chorus", feat="2764", move="clap"),
    ], "warm friendly pop with acoustic guitar, soft drums and gentle claps", 100, 95, "#f783ac")
    G("play4", "momo", "Which face is happy?", ["1f622", "1f60a", "1f620"], 1, "bubbs", "The smiling face! That face is happy!")
    G("play4", "pip", "Which face is sad?", ["1f60a", "1f622", "1f62e"], 1, "tuck", "The face with a tear. That face is sad.")
    T("play4", ("bubbs", "When we feel cross, we take a big breath. Breathe in... and breathe out. Try it with me!", None, "ask"),
      ("_wait", 1.5),
      ("momo", "Ahh, much better. Now let's have a dance party!", "1f3b5", "jump"),
      ("pip", "A freeze dance! When the music stops, you freeze like a statue!", None, "boing"),
      ("tuck", "I am very good at standing still.", None, "honk"))
    SONG("Freeze Dance", "play4", [
        sec("all", "Dance, dance, wiggle and shake,", "Dance, dance, what moves can you make?", tag="Chorus", move="wiggle"),
        sec("pip", "Jump like a frog, hop, hop, hop,", "When the music stops, you freeze and stop!", feat="1f438", move="jump"),
        sec("bubbs", "Stomp like a dinosaur, big and strong,", "Then freeze! Don't move! It won't be long!", feat="1f996", move="clap"),
        sec("all", "Dance, dance, wiggle and shake,", "Dance, dance, what moves can you make?", tag="Chorus", move="wiggle"),
        sec("momo", "Flap like a bird and fly so high,", "Then freeze like a statue, way up in the sky!", feat="1f426", move="reach"),
        sec("all", "Dance, dance, wiggle and shake,", "Dance, dance, what moves can you make?", tag="Chorus", move="jump"),
    ], "energetic funky kids' dance pop with a punchy beat, brass stabs and short musical stops before each freeze", 124, 95, "#ff922b")
    T("play4", ("momo", "Tuck! The music stopped ages ago!", None, "laugh"),
      ("tuck", "I know. I'm still frozen. It's my best dance move.", None, "boing"),
      ("bubbs", "Ha ha! What a great dancer! Now, before breakfast, what do we do?", "1f450", "ask"),
      ("pip", "Wash our hands!", "1f9fc", "pop"))

    # ================================================================ 3. Wash your hands (bathroom)
    T("bath4", ("bubbs", "First we turn on the water. Then we add some soap.", "1f9fc"),
      ("momo", "Rub, rub, rub! Make lots of bubbles!", "1fae7", "jump"),
      ("bubbs", "Bubbles? I love bubbles! I am a bubble!", None, "laugh"),
      ("pip", "We wash the fronts, the backs, and between our fingers. Let's sing while we wash!", "1f450"))
    SONG("Wash Your Hands", "bath4", [
        sec("bubbs", "Water on, water on, wet your little hands,", "Squirt the soap and rub, rub, rub, as fast as you can!", feat="1f4a7", move="clap"),
        sec("all", "Wash, wash, wash your hands, bubbles all around,", "Scrub the germs away, away, and rinse them down!", tag="Chorus", feat="1f9fc", move="wiggle"),
        sec("momo", "Rub the fronts and rub the backs, in between each finger,", "Round and round your thumbs go, a little bit longer!", feat="1f450", move="reach"),
        sec("all", "Wash, wash, wash your hands, bubbles all around,", "Scrub the germs away, away, and rinse them down!", tag="Chorus", feat="1f9fc", move="wiggle"),
        sec("pip", "Count with me to twenty, then rinse the soap away,", "Dry them with a towel, hooray, hooray, hooray!", feat="1fae7", move="jump"),
        sec("all", "Wash, wash, wash your hands, bubbles all around,", "Scrub the germs away, away, and rinse them down!", tag="Chorus", feat="1f9fc", move="clap"),
    ], "splashy bubbly synth pops, ukulele and hand claps", 118, 95, "#15aabf")
    G("bath4", "momo", "What do we use to wash our hands?", ["1f9fc", "1f36a", "1f9e6"], 0, "bubbs", "Soap! We use soap and water!")
    T("bath4", ("pip", "Clean hands! Let me see yours. Show me your hands!", "1f450", "ask"),
      ("pip", "Sparkly clean! Well done!", "1f31f", "laugh"),
      ("tuck", "Now is it breakfast time?", "1f95e", "ask"),
      ("all", "Yes, Tuck! Breakfast time!", "1f963", "jump"),
      ("tuck", "Yippee!", None, "boing"))

    # ================================================================ 4. Rainbow breakfast (kitchen)
    T("kitch4", ("momo", "Look at all this yummy fruit! Let's make a rainbow breakfast!", "1f308", "jump"),
      ("bubbs", "A rainbow has lots of colours. Let's find a red fruit first.", "1f353"),
      ("pip", "A red strawberry! Say it with me. Red!", "1f353", "ask"),
      ("pip", "Red!", None, "pop"),
      ("momo", "An orange orange! Orange!", "1f34a", "ask"),
      ("tuck", "A yellow banana. Yellow! Mmm.", "1f34c", "ask"),
      ("bubbs", "Green grapes! Green!", "1f347", "ask"),
      ("tuck", "Can I eat them all now?", "1f60b"),
      ("momo", "Let's sing the rainbow song first, Tuck!", None, "laugh"))
    SONG("Rainbow Breakfast", "kitch4", [
        sec("momo", "Red, red strawberries, sweet as can be,", "Red, red strawberries, one for you and me!", feat="1f353", move="sway"),
        sec("pip", "Orange, orange oranges, round and bright,", "Yellow, yellow bananas, take a big bite!", feat=["1f34a", "1f34c"], move="jump"),
        sec("all", "Eat a rainbow, eat a rainbow, every single day,", "Fruits and veggies make us strong to run and play!", tag="Chorus", feat="1f308", move="clap"),
        sec("tuck", "Green, green broccoli, like a little tree,", "Purple, purple grapes, yummy, yum for me!", feat=["1f966", "1f347"], move="wiggle"),
        sec("all", "Eat a rainbow, eat a rainbow, every single day,", "Fruits and veggies make us strong to run and play!", tag="Chorus", feat="1f308", move="clap"),
    ], "cheerful acoustic guitar, steel drums and shakers", 108, 85, "#ff6b6b")
    G("kitch4", "bubbs", "Which fruit is yellow?", ["1f353", "1f34c", "1f347"], 1, "tuck", "The banana! Bananas are yellow!")
    G("kitch4", "momo", "Which fruit is red?", ["1f353", "1f34a", "1f34c"], 0, "pip", "The strawberry! Strawberries are red!")
    G("kitch4", "pip", "How many strawberries can you count?", ["1f353"], 0, "momo", "Four! One, two, three, four!", ("1f353", 4))
    T("kitch4", ("tuck", "Give me more banana!", "1f34c", "honk"),
      ("momo", "Tuck! What's the magic word?", None, "ask"),
      ("tuck", "Oh. Please may I have more banana?", "1f34c"),
      ("momo", "Of course! Here you go.", "1f34c", "pop"),
      ("tuck", "Thank you, Momo!", None, "laugh"),
      ("bubbs", "Please and thank you are kind words. Say them with me! Please! Thank you!", "2764", "ask"))
    SONG("Please and Thank You", "kitch4", [
        sec("momo", "When I want a toy or a yummy treat,", "I say please, and I say it sweet!", feat="1f36a", move="sway"),
        sec("all", "Please and thank you, magic words,", "The kindest words you've ever heard!", tag="Chorus", feat="2764", move="clap"),
        sec("tuck", "When a friend shares with me, I say,", "Thank you, friend, you made my day!", feat="1f917", move="jump"),
        sec("all", "Please and thank you, magic words,", "The kindest words you've ever heard!", tag="Chorus", feat="2764", move="clap"),
        sec("pip", "And if I bump you, I'll say sorry,", "Give a hug, and don't you worry!", feat="1f917", move="reach"),
        sec("all", "Please and thank you, magic words,", "The kindest words you've ever heard!", tag="Chorus", feat="2764", move="clap"),
    ], "gentle sunny acoustic pop with ukulele, soft strings and a happy glockenspiel", 100, 90, "#e64980")
    G("kitch4", "pip", "What do we say when a friend gives us something?", ["1f44d", "1f4a4", "1f6bd"], 0, "momo", "Thank you! We say thank you!")
    T("kitch4", ("tuck", "Munch, munch, munch. I love a rainbow breakfast!", "1f60b", "boing"),
      ("momo", "Tuck, you have banana on your nose!", "1f34c", "laugh"),
      ("tuck", "I was saving it for later.", None, "honk"),
      ("bubbs", "Ha ha! After we eat, we brush our teeth. Let's go!", "1faa5", "jump"))

    # ================================================================ 5. Brush your teeth (bathroom)
    T("bath4", ("pip", "Here's my toothbrush! And a tiny bit of toothpaste, as small as a pea.", "1faa5"),
      ("bubbs", "We brush the top teeth and the bottom teeth. Up and down, round and round!", "1f9b7"),
      ("tuck", "Oh dear. I think I got toothpaste on my nose.", None, "bonk"),
      ("momo", "Silly Tuck! The toothbrush goes in your mouth!", None, "laugh"),
      ("bubbs", "Let's all brush together. Get your toothbrush ready!", "1faa5", "jump"))
    SONG("Brush Your Teeth", "bath4", [
        sec("pip", "Brush, brush, brush your teeth, morning and at night,", "Brush, brush, brush your teeth, keep them clean and bright!",
            tag="Chorus", feat="1faa5", move="wiggle"),
        sec("bubbs", "Top teeth, bottom teeth, round and round we go,", "Front teeth, back teeth, gently, nice and slow!", feat="1f9b7", move="sway"),
        sec("pip", "Brush, brush, brush your teeth, morning and at night,", "Brush, brush, brush your teeth, keep them clean and bright!",
            tag="Chorus", feat="1faa5", move="wiggle"),
        sec("tuck", "Brush your tongue, tickle, tickle, spit it in the sink,", "Rinse, rinse, rinse with water, what a smile, I think!", feat="1f4a7", move="jump"),
        sec("all", "Brush, brush, brush your teeth, morning and at night,", "Brush, brush, brush your teeth, keep them clean and bright!",
            tag="Chorus", feat="1faa5", move="clap"),
    ], "bright pop with a bouncy bass, whistles and hand claps", 120, 85, "#4dabf7")
    G("bath4", "momo", "What do we brush our teeth with?", ["1f9fd", "1faa5", "1f9f9"], 1, "bubbs", "A toothbrush! We brush with a toothbrush!")
    G("bath4", "pip", "When do we brush our teeth?", ["2600", "1f319", "1f31f"], 0, "momo", "In the morning, and at night!")
    T("bath4", ("bubbs", "Show me your big, shiny smile! Cheese!", "1f9b7", "ask"),
      ("bubbs", "Wow! Sparkly clean teeth! Bubbly brilliant!", "1f31f", "laugh"),
      ("pip", "Now can we go to the park? Please, please, please?", "1f333", "jump"),
      ("momo", "Yes! Let's put on our shoes and walk to the park!", "1f6b6"))
    T("park4", ("momo", "Wait! Before we cross the road, we hold a grown-up's hand.", "1f91d", "ask"),
      ("bubbs", "Then we stop, look, and listen. Let's sing it!", "1f6a6"))
    SONG("Stop, Look and Listen", "park4", [
        sec("all", "Stop, look and listen, before you cross the street,", "Hold a grown-up's hand and use your walking feet!", tag="Chorus", feat="1f6a6", move="clap"),
        sec("bubbs", "Look to the left, look to the right,", "Look left again, is it clear? Alright!", feat="1f440", move="sway"),
        sec("all", "Stop, look and listen, before you cross the street,", "Hold a grown-up's hand and use your walking feet!", tag="Chorus", feat="1f6a6", move="clap"),
        sec("pip", "Red light means stop, green light means go,", "Walk, don't run, nice and slow!", feat="1f6a5", move="jump"),
        sec("all", "Stop, look and listen, before you cross the street,", "Hold a grown-up's hand and use your walking feet!", tag="Chorus", feat="1f6a6", move="clap"),
    ], "steady friendly marching pop with snare drum, brass and bells", 104, 80, "#f03e3e")
    G("park4", "pip", "Which light means stop?", ["1f534", "1f7e2", "1f7e1"], 0, "tuck", "Red! Red means stop!")
    G("park4", "momo", "Which light means go?", ["1f534", "1f7e2", "1f535"], 1, "bubbs", "Green! Green means go!")
    T("park4", ("pip", "Are we there yet?", None, "ask"),
      ("tuck", "Yes, Pip. We are here!", None, "boing"),
      ("pip", "Yay! The park!", "1f333", "jump"))

    # ================================================================ 6. The park
    T("park4", ("momo", "Look at the pond! There are ducks swimming!", "1f986", "jump"),
      ("bubbs", "Quack, quack! Let's count the little ducks.", "1f986"),
      ("tuck", "Do ducks eat breakfast too?", "1f986", "ask"),
      ("momo", "Yes, Tuck. Ducks eat little seeds and plants.", None, "laugh"))
    SONG("Count the Ducks", "park4", [
        sec("bubbs", "One little duck went out to play,", "Quack, quack, quack, hip hip hooray!", mode="count", feat="1f986", move="sway"),
        sec("pip", "Two little ducks went swimming by,", "Three little ducks waved a wing goodbye!", mode="count", feat="1f986", move="jump"),
        sec("momo", "Four little ducks dived down below,", "Five little ducks, splash, there they go!", mode="count", feat="1f986", move="wiggle"),
        sec("all", "One, two, three, four, five,", "Five little ducks, so happy and alive!", tag="Chorus", mode="count", feat="1f986", move="clap"),
    ], "gentle country picking with banjo, a soft duck-call kazoo and light drums", 104, 70, "#fcc419")
    G("park4", "pip", "How many ducks are in the pond?", ["1f986"], 0, "tuck", "Five ducks! One, two, three, four, five!", ("1f986", 5))
    T("park4", ("bubbs", "Let's play a shape game! Look around the park. I can see a circle!", "1f7e2"),
      ("pip", "The sun is a circle! And the ball is a circle too!", "26bd", "jump"),
      ("momo", "The kite is a diamond shape!", "1fa81"),
      ("tuck", "And my sandwich is a square. Then a triangle. Then gone!", "1f96a", "honk"),
      ("momo", "Tuck!", None, "laugh"))
    SONG("Shapes in the Park", "park4", [
        sec("bubbs", "Circle, circle, round like the sun,", "Round like a ball, let's roll it, it's fun!", feat="1f7e2", move="sway"),
        sec("pip", "Square, square, four sides the same,", "A square little window, a square picture frame!", feat="1f7e5", move="jump"),
        sec("all", "Shapes, shapes, everywhere,", "Shapes in the park, look here, look there!", tag="Chorus", feat="1f536", move="clap"),
        sec("momo", "Triangle, triangle, one, two, three,", "Three pointy corners, like a little tree!", feat="1f53a", move="reach"),
        sec("all", "Shapes, shapes, everywhere,", "Shapes in the park, look here, look there!", tag="Chorus", feat="1f536", move="clap"),
    ], "sunny indie-pop with bells, ukulele and a playful whistle", 110, 80, "#69db7c")
    G("park4", "momo", "Which one is a circle?", ["1f53a", "1f7e2", "1f7e5"], 1, "pip", "The green circle! It's round!")
    G("park4", "tuck", "Which one is a triangle?", ["1f53a", "1f7e6", "1f7e2"], 0, "bubbs", "The red triangle! Three sides!")
    G("park4", "bubbs", "Which one is a square?", ["1f7e2", "1f53a", "1f7e5"], 2, "momo", "The red square! Four sides!")
    T("park4", ("tuck", "Listen! I can hear animals. Moo! Moo! That's a duck!", "1f986", "honk"),
      ("momo", "No, Tuck! A duck doesn't say moo!", None, "laugh"),
      ("bubbs", "What does a duck say? Your turn! Quack, quack!", "1f986", "ask"),
      ("pip", "A cow says moo. A dog says woof. A cat says meow!", "1f404"),
      ("tuck", "And a pig says... tweet tweet?", "1f416", "tweet"),
      ("all", "No, Tuck! Oink, oink!", "1f416", "laugh"))
    SONG("Silly Animal Sounds", "park4", [
        sec("tuck", "The cow in the field says quack, quack, quack,", "No, no, no! The cow says moo, moo, moo!", feat="1f404", move="wiggle"),
        sec("all", "Silly, silly animal sounds,", "Let's sing them right, all around!", tag="Chorus", move="jump"),
        sec("pip", "The dog in the yard says meow, meow, meow,", "No, no, no! The dog says woof, woof, woof!", feat="1f415", move="clap"),
        sec("all", "Silly, silly animal sounds,", "Let's sing them right, all around!", tag="Chorus", move="jump"),
        sec("momo", "The pig in the mud says tweet, tweet, tweet,", "No, no, no! The pig says oink, oink, oink!", feat="1f416", move="sway"),
        sec("all", "Silly, silly animal sounds,", "Let's sing them right, all around!", tag="Chorus", move="jump"),
    ], "silly fun country hoedown with fiddle, banjo, a cowbell and a funny trombone", 116, 90, "#fab005")
    G("park4", "momo", "Which animal says woof?", ["1f408", "1f415", "1f404"], 1, "pip", "The dog! The dog says woof, woof!")
    G("park4", "pip", "Which animal says moo?", ["1f404", "1f416", "1f986"], 0, "tuck", "The cow! Moo! I got it right!")
    G("park4", "tuck", "Which animal says oink?", ["1f415", "1f408", "1f416"], 2, "bubbs", "The pig! Oink, oink!")
    T("park4", ("bubbs", "Let's play opposites! The swing goes up... and down!", "2b06", "jump"),
      ("pip", "The elephant is big, and the mouse is small!", "1f418"),
      ("tuck", "I am slow... and Pip is fast!", "1f422", "boing"))
    SONG("Opposites", "park4", [
        sec("bubbs", "Up, up, up and down, down, down,", "Swing up high, then touch the ground!", feat="2b06", move="jump"),
        sec("all", "Opposites, opposites, fun to know,", "Big and small, and fast and slow!", tag="Chorus", feat="1f418", move="clap"),
        sec("pip", "Fast, fast, fast like a zooming car,", "Slow, slow, slow, we won't go far!", feat="1f697", move="wiggle"),
        sec("all", "Opposites, opposites, fun to know,", "Big and small, and fast and slow!", tag="Chorus", feat="1f418", move="clap"),
        sec("momo", "Loud, loud, loud, let's shout hooray,", "Quiet, quiet, whisper, hey!", feat="1f4e3", move="reach"),
        sec("all", "Opposites, opposites, fun to know,", "Big and small, and fast and slow!", tag="Chorus", feat="1f418", move="jump"),
    ], "bouncy fun pop with contrasting loud and soft parts, tuba, piccolo and drums", 112, 85, "#fd7e14")
    G("park4", "tuck", "Which animal is big?", ["1f42d", "1f418", "1f41e"], 1, "momo", "The elephant! The elephant is big!")
    G("park4", "bubbs", "Which one is slow?", ["1f697", "1f422", "1f407"], 1, "pip", "The turtle! Slow, slow turtle!")
    T("park4", ("pip", "Let's run and jump! Can you jump with me? Jump, jump, jump!", None, "jump"),
      ("_wait", 1.5),
      ("momo", "Now let's go on tiptoes, quiet as a mouse.", "1f6b6"),
      ("_wait", 1.5),
      ("tuck", "Now let's sit down and have a snack.", "1f36a", "honk"),
      ("bubbs", "Ha ha! Good idea, Tuck. Let's visit the garden next!", "1f33c", "jump"))

    # ================================================================ 7. The garden
    T("garden4", ("momo", "Look at our garden! Carrots and tomatoes are growing!", "1f955", "jump"),
      ("bubbs", "Plants need sunshine and water to grow big and strong.", "1fab4"),
      ("pip", "Let's water the plants! Splish, splash!", "1f4a7", "pop"),
      ("momo", "Eek! What's that on the leaf?", "1f41e", "bonk"),
      ("tuck", "It's just a tiny ladybug, Momo.", "1f41e"),
      ("momo", "I'm very brave, but ladybugs are very... spotty.", None, "ask"),
      ("bubbs", "Ladybugs are friendly. Look, she's waving hello!", "1f41e", "laugh"),
      ("momo", "Oh. Hello, little ladybug. You're actually quite cute.", "1f917"))
    SONG("Little Seeds Grow", "garden4", [
        sec("bubbs", "Dig a little hole and plant a little seed,", "Water and sunshine is all it will need!", feat="1fab4", move="reach"),
        sec("all", "Grow, grow, grow, little seed, grow,", "Up through the ground, slow, slow, slow!", tag="Chorus", feat="1f33c", move="sway"),
        sec("momo", "Rain comes down with a pitter pitter pat,", "The sun comes out, now how about that!", feat="1f4a7", move="jump"),
        sec("all", "Grow, grow, grow, little seed, grow,", "Up through the ground, slow, slow, slow!", tag="Chorus", feat="1f33c", move="sway"),
        sec("tuck", "Carrots and tomatoes, peas and corn,", "A yummy little garden, a veggie is born!", feat=["1f955", "1f345", "1f33d"], move="wiggle"),
        sec("all", "Grow, grow, grow, little seed, grow,", "Up through the ground, slow, slow, slow!", tag="Chorus", feat="1f33c", move="clap"),
    ], "warm folk with acoustic guitar, soft flute and a gentle glockenspiel", 100, 95, "#51cf66")
    G("garden4", "pip", "What do plants need to grow?", ["1f4a7", "1f36a", "1f9e2"], 0, "momo", "Water! And sunshine too!")
    G("garden4", "tuck", "Which vegetable is orange?", ["1f966", "1f955", "1f346"], 1, "bubbs", "The carrot! Carrots are orange!")
    G("garden4", "momo", "Who is sitting on the leaf?", ["1f41e", "1f986", "1f426"], 0, "tuck", "The little ladybug!")
    T("garden4", ("bubbs", "In the garden we use our five senses! We see with our eyes.", "1f440"),
      ("pip", "We hear the birds with our ears. Tweet, tweet!", "1f442", "tweet"),
      ("momo", "We smell the flowers with our nose. Mmm!", "1f443"),
      ("tuck", "And we taste with our tongue. Can I taste a carrot?", "1f445", "honk"))
    SONG("My Five Senses", "garden4", [
        sec("bubbs", "I see with my eyes, the flowers and the trees,", "I hear with my ears, the buzzing of the bees!", feat=["1f440", "1f442"], move="sway"),
        sec("all", "One, two, three, four, five,", "My five senses make me feel alive!", tag="Chorus", feat="1f31f", move="clap"),
        sec("momo", "I smell with my nose, a flower, sniff, sniff, sniff,", "I touch with my hands, soft and smooth and stiff!", feat=["1f443", "1f450"], move="reach"),
        sec("all", "One, two, three, four, five,", "My five senses make me feel alive!", tag="Chorus", feat="1f31f", move="clap"),
        sec("tuck", "I taste with my tongue, a crunchy carrot treat,", "My five senses, oh, they can't be beat!", feat=["1f445", "1f955"], move="jump"),
        sec("all", "One, two, three, four, five,", "My five senses make me feel alive!", tag="Chorus", feat="1f31f", move="clap"),
    ], "bright curious acoustic pop with marimba, flute and soft claps", 106, 90, "#12b886")
    G("garden4", "momo", "What do we smell with?", ["1f443", "1f442", "1f440"], 0, "bubbs", "Our nose! Sniff, sniff!")
    G("garden4", "pip", "What do we hear with?", ["1f440", "1f442", "1f445"], 1, "tuck", "Our ears! We hear with our ears!")
    T("garden4", ("tuck", "Listen! Buzz, buzz! What's that?", "1f41d", "ask"),
      ("bubbs", "Busy bees, visiting the flowers! Let's count them!", "1f41d", "jump"))
    SONG("Busy Bees", "garden4", [
        sec("pip", "One busy bee, buzz, buzz, buzz,", "Two busy bees, fuzzy, fuzzy fuzz!", mode="count", feat="1f41d", move="wiggle"),
        sec("momo", "Three busy bees fly to the tree,", "Four busy bees, come and count with me!", mode="count", feat="1f41d", move="jump"),
        sec("bubbs", "Five busy bees on a flower so sweet,", "Buzzing all day, they never take a seat!", mode="count", feat="1f41d", move="sway"),
        sec("all", "One, two, three, four, five,", "Five busy bees buzzing home to the hive!", tag="Chorus", mode="count", feat="1f41d", move="clap"),
    ], "buzzy playful pizzicato strings, kazoo and light percussion", 116, 70, "#fab005")
    G("garden4", "bubbs", "How many bees can you count?", ["1f41d"], 0, "momo", "Five bees! Buzz, buzz!", ("1f41d", 5))
    T("garden4", ("pip", "Oh! A raindrop on my beak! It's starting to rain!", "1f4a7", "pop"),
      ("bubbs", "Rain is good for our garden. It gives the plants a drink.", "1f327"),
      ("momo", "Let's jump in the puddles! Splash!", "1f4a7", "jump"),
      ("tuck", "I like the rain. It sounds like pitter, patter.", "2614"))
    SONG("Pitter Patter Rain", "garden4", [
        sec("momo", "Pitter patter, pitter patter, raindrops on my head,", "Drip, drop, drip, drop, on the flower bed!", feat="1f4a7", move="sway"),
        sec("all", "Rain, rain, splashing down, puddles all around,", "Jump, jump, splash, splash, raindrops on the ground!", tag="Chorus", feat="2614", move="jump"),
        sec("pip", "Put on boots and a coat so bright,", "Hold up your umbrella, hold it tight!", feat="2602", move="reach"),
        sec("all", "Rain, rain, splashing down, puddles all around,", "Jump, jump, splash, splash, raindrops on the ground!", tag="Chorus", feat="2614", move="jump"),
        sec("bubbs", "Now the sun is peeking through the grey,", "A rainbow comes to say hooray, hooray!", feat="1f308", move="clap"),
    ], "bouncy plinky pizzicato strings, marimba raindrops and a playful beat", 108, 80, "#4dabf7")
    G("garden4", "bubbs", "What do we hold up in the rain?", ["2602", "26bd", "1f36a"], 0, "momo", "An umbrella! It keeps us dry!")
    G("garden4", "momo", "What comes out after the rain?", ["1f319", "1f308", "1f41e"], 1, "pip", "A rainbow! A beautiful rainbow!")
    T("garden4", ("pip", "Look at the rainbow! Red, orange, yellow, green, blue and purple!", "1f308", "jump"),
      ("bubbs", "Can you say the colours with Pip? Red! Orange! Yellow!", "1f308", "ask"),
      ("momo", "Green! Blue! Purple! You did it!", "1f31f", "laugh"),
      ("tuck", "All this rain makes me hungry. Is it lunch time?", "1f96a", "ask"),
      ("momo", "Yes, Tuck! Let's go inside for lunch.", "1f3e0"))
    T("kitch4", ("bubbs", "Here are some sandwiches. There are four friends, so how many sandwiches do we need?", "1f96a", "ask"),
      ("pip", "Four! One for everybody!", "1f96a", "jump"),
      ("tuck", "Oh. I only have one apple, and Momo has none.", "1f34e"),
      ("tuck", "I can share! I'll cut it in half. One half for me, and one half for you, Momo.", "1f34e", "pop"),
      ("momo", "Thank you, Tuck! That's so kind.", "2764", "laugh"),
      ("bubbs", "Sharing is caring! Bubbly brilliant!", "1f31f", "jump"))
    SONG("Sharing Is Caring", "kitch4", [
        sec("tuck", "I have an apple, you have none,", "Let's cut it in half, now we each have one!", feat="1f34e", move="sway"),
        sec("all", "Sharing is caring, caring is sharing,", "When we share, we show that we care!", tag="Chorus", feat="2764", move="clap"),
        sec("pip", "I have a ball, let's play a game,", "I roll it to you, then you do the same!", feat="26bd", move="jump"),
        sec("all", "Sharing is caring, caring is sharing,", "When we share, we show that we care!", tag="Chorus", feat="2764", move="clap"),
        sec("momo", "Take turns on the slide, one at a time,", "First you, then me, and we'll both feel fine!", feat="1f917", move="reach"),
        sec("all", "Sharing is caring, caring is sharing,", "When we share, we show that we care!", tag="Chorus", feat="2764", move="clap"),
    ], "sweet and sunny acoustic pop with ukulele, glockenspiel and whistling", 104, 95, "#ff8787")
    G("kitch4", "pip", "How many sandwiches for four friends?", ["1f96a"], 0, "bubbs", "Four sandwiches! One, two, three, four!", ("1f96a", 4))
    G("kitch4", "momo", "What did Tuck share with Momo?", ["1f34e", "1f9f8", "1f697"], 0, "tuck", "My apple! I shared my apple.")
    T("kitch4", ("tuck", "Yum. Now my tummy is full... and I need the potty!", "1f6bd", "ask"),
      ("bubbs", "That's okay, Tuck! When we need to go, we tell a grown-up and go to the potty.", "1f6bd"),
      ("momo", "Quick, Tuck, this way!", "1f3e0", "jump"))

    # ================================================================ 8. Potty time
    T("bath4", ("tuck", "I made it to the potty in time!", "1f6bd", "jump"),
      ("pip", "Great job, Tuck! That's very grown up.", "1f44d"),
      ("bubbs", "And what do we do after the potty? We flush, and we wash our hands!", "1f9fc"))
    SONG("Potty Song", "bath4", [
        sec("tuck", "When I need to go, I don't wait, I say,", "I need the potty, right away!", feat="1f6bd", move="jump"),
        sec("all", "Potty, potty, I can do it,", "Potty, potty, nothing to it!", tag="Chorus", feat="1f31f", move="clap"),
        sec("pip", "Sit on the potty, then wipe, and then,", "Flush, flush, flush, and we're done again!", feat="1f6bd", move="sway"),
        sec("all", "Potty, potty, I can do it,", "Potty, potty, nothing to it!", tag="Chorus", feat="1f31f", move="clap"),
        sec("momo", "Wash our hands with soap, rub, rub, rub,", "Then give a high five, I'm a big kid, yup!", feat="1f9fc", move="reach"),
        sec("all", "Potty, potty, I can do it,", "Potty, potty, nothing to it!", tag="Chorus", feat="1f31f", move="jump"),
    ], "silly bouncy polka with accordion, tuba and kazoo, gentle and positive", 118, 85, "#ffa94d")
    G("bath4", "pip", "After the potty, what do we do?", ["1f9fc", "1f9f1", "1f6cf"], 0, "momo", "Wash our hands with soap!")
    T("bath4", ("bubbs", "Give Tuck a big high five! Your turn! High five!", "1f44f", "ask"),
      ("tuck", "Thank you, friends!", None, "laugh"),
      ("pip", "Look outside! The sun is going down. It's the evening now.", "1f31b"),
      ("momo", "And the evening means... bath time!", "1f6c1", "jump"),
      ("bubbs", "My favourite! Bubbles, bubbles, bubbles!", "1fae7", "pop"))

    # ================================================================ 9. Bath time
    T("bath4", ("pip", "Let's fill the bath with warm water. Not too hot, not too cold. Just right!", "1f6c1"),
      ("momo", "And my rubber duck! Quack, quack!", "1f986", "honk"),
      ("tuck", "I'm so muddy from the garden.", None, "bonk"),
      ("bubbs", "Splish, splash! Let's get clean, from our heads to our toes!", "1fae7", "jump"))
    SONG("Splashy Bath Time", "bath4", [
        sec("bubbs", "Splish, splash, splish, splash, bath time is here,", "Bubbles on my tummy and bubbles on my ear!", feat="1fae7", move="wiggle"),
        sec("all", "Rub a dub dub, we're in the tub,", "Scrub a dub dub, with a rub, rub, rub!", tag="Chorus", feat="1f6c1", move="clap"),
        sec("momo", "Wash my hair, wash my face, wash between my toes,", "My rubber duck goes quack, quack, quack, and off he goes!", feat="1f986", move="sway"),
        sec("all", "Rub a dub dub, we're in the tub,", "Scrub a dub dub, with a rub, rub, rub!", tag="Chorus", feat="1f6c1", move="clap"),
        sec("tuck", "Now I'm clean, all shiny and new,", "Wrap me in a towel, I love you, bath, thank you!", feat="1f31f", move="jump"),
    ], "bubbly playful pop with xylophone, rubber-duck squeaks and soft horns", 112, 80, "#339af0")
    G("bath4", "bubbs", "What floats in the bath?", ["1f9f1", "1f986", "1f45f"], 1, "momo", "The rubber duck! Quack, quack!")
    G("bath4", "tuck", "How many bubbles can you see?", ["1fae7"], 0, "pip", "Six bubbles! One, two, three, four, five, six!", ("1fae7", 6))
    T("bath4", ("momo", "Now we dry off with a soft, fluffy towel. Pat, pat, pat.", None, "pop"),
      ("pip", "And put on our cosy pyjamas!", "1f455"),
      ("tuck", "Is it bedtime now? I'm a little bit sleepy.", "1f971", "ask"),
      ("bubbs", "Yes, Tuck. Let's go to bed.", "1f319"))

    # ================================================================ 10. Bedtime
    T("night4", ("bubbs", "Look at the moon and the twinkly stars. It's night time.", "1f319"),
      ("momo", "What a busy, busy day we had!", "2b50"),
      ("pip", "We woke up, we got dressed, and we tidied up!", "1f9fa"),
      ("tuck", "We had a rainbow breakfast. Yum.", "1f308"),
      ("momo", "We brushed our teeth and played in the park.", "1faa5"),
      ("bubbs", "And we had a splashy bath. Now it's time to rest.", "1f6c1"),
      ("bubbs", "Can you remember what we did first today? That's right! We woke up and said good morning!", "2600", "ask"))
    G("night4", "pip", "What do we do before bed?", ["1faa5", "26bd", "1f697"], 0, "momo", "Brush our teeth!")
    G("night4", "momo", "What is in the sky at night?", ["2600", "1f319", "1f308"], 1, "tuck", "The moon! And the twinkly stars.")
    T("night4", ("bubbs", "Let's count the twinkly stars as they go to sleep. Ten, nine, eight...", "2b50"),
      ("tuck", "I'm getting sleepy already.", "1f971"))
    SONG("Ten Twinkly Stars", "night4", [
        sec("bubbs", "Ten twinkly stars shining so bright,", "One said goodnight, and then there were nine.", mode="count", feat="2b50", move="sway"),
        sec("momo", "Nine, eight, seven, twinkling in the sky,", "Six, five, four, singing lullaby.", mode="count", feat="2b50", move="sway"),
        sec("pip", "Three little stars, then two, then one,", "One sleepy star, the day is done.", mode="count", feat="2b50", move="sway"),
        sec("all", "Twinkle, twinkle, close your eyes,", "The moon will watch you till the sunrise.", tag="Chorus", feat="1f319", move="sway"),
    ], "very soft calm lullaby with music box, harp and gentle strings, slow and dreamy", 72, 80, "#748ffc")
    T("night4", ("pip", "Let's read a bedtime story. Once upon a time, there was a little star.", "1f4d6"),
      ("pip", "The little star said, goodnight moon. And the moon said, goodnight, little star.", "2b50"),
      ("tuck", "Goodnight, teddy.", "1f9f8"),
      ("momo", "Let's sing our goodnight song, very softly.", "1f4a4"))
    SONG("Goodnight, Friends", "night4", [
        sec("bubbs", "The moon is high, the stars are bright,", "Close your eyes and hold me tight,", feat="1f319", move="sway"),
        sec("all", "Goodnight, goodnight, my friends, goodnight,", "Sweet dreams until the morning light.", tag="Chorus", feat="2b50", move="sway"),
        sec("momo", "We played all day, we laughed and grew,", "Tomorrow there's more fun for you.", feat="1f31f", move="sway"),
        sec("all", "Goodnight, goodnight, my friends, goodnight,", "Sweet dreams until the morning light.", tag="Chorus", feat="2b50", move="sway"),
    ], "soft gentle lullaby with music box, warm piano and a hushed choir, very calm", 76, 90, "#9775fa")
    T("night4", ("bubbs", "Thank you for spending our busy day with us. You did so well!", "2764"),
      ("pip", "Bye bye, friends!", "1f44b"),
      ("momo", "See you next time!", "1f44b"),
      ("tuck", "Goodnight...", "1f634"),
      ("bubbs", "Goodnight, friends. Sweet dreams!", "2b50"))
    return S
