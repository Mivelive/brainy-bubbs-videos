"""Bubbs & Friends, Episode 16: Bubbs on the Farm (about 50 minutes).

A day on the farm with Bubbs, Pip, Momo and Tuck. Built from what performs best on the channel: animal sounds and
Old MacDonald, "say it before Bubbs does" quizzes with three choices, counting and colours. Silly wrong-sound jokes
("the cow says QUACK!"), a kind mini-story (finding the lost lamb), move-like-the-animals dances, and a calm counting
lullaby and bye-bye song at sunset. v4 engine (bfx4): studio voices, fully produced songs, painted farm backgrounds."""
import show
import bfx
import ep13  # noqa: F401  (helpers, emoji and home places)
import bfx4
from bfx4 import MoveTalk, MoveGame, MusicSong, sec

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep16-bubbs-on-the-farm"
TITLE = "Bubbs on the Farm"

bfx4.BG4.update({"farm4": "farmyard.png", "barn4": "barn.png", "pond4": "pond.png", "veg4": "vegpatch.png",
                 "dusk4": "farmdusk.png", "night4": "night.png"})
AMB = {"farm4": "park", "barn4": "playroom", "pond4": "park", "veg4": "park", "dusk4": "night", "night4": "night"}
_amb = bfx.ambient
bfx.ambient = lambda f, T, bgname, seed=0: _amb(f, T, AMB.get(bgname, bgname), seed)

COW, PIG, DUCK, SHEEP, HORSE, HEN, CHICK, EGG = "1f404", "1f416", "1f986", "1f411", "1f434", "1f414", "1f424", "1f95a"
DOG, CAT, FROG, MOUSE, GOAT, BEE, ROOSTER, TRACTOR = "1f415", "1f408", "1f438", "1f42d", "1f410", "1f41d", "1f413", "1f69c"
CARROT, CORN, APPLE, MILK, HAY, SUN, MOON, STAR = "1f955", "1f33d", "1f34e", "1f95b", "1f33e", "2600", "1f319", "2b50"

EMOJI = sorted(set(ep13.EMOJI + [
    COW, PIG, DUCK, SHEEP, HORSE, HEN, CHICK, EGG, DOG, CAT, FROG, MOUSE, GOAT, BEE, ROOSTER, TRACTOR, CARROT, CORN,
    APPLE, MILK, HAY, SUN, MOON, STAR, "1f425", "1f423", "1f42e", "1f437", "1f436", "1f431", "1f40e", "1f411", "1f40f",
    "1f41e", "1f98b", "1f33b", "1f333", "1f3e0", "1f9fa", "1f34f", "1f345", "1f966", "1f352", "1f353", "1f7e5", "1f7e8",
    "1f7e9", "1f7e6", "1f7eb", "2b1c", "1f44b", "1f44f", "1f31f", "2764", "1f917", "1f44d", "1f4a4", "1f971", "1f634",
    "1f3b5", "1f50a", "1f442", "1f440", "1f622", "1f60a", "1f389", "1f4a7", "1f327", "1f308", "1f31b", "1f307", "1f49b",
    "1f9e1", "1f49a", "1f499", "1f49c", "1f600", "1f928", "1f62e", "1f926", "26bd", "1f9f8", "1f4d6", "1f95e", "1f36a", "1f418", "1f981", "1f524", "1f3eb", "1f9e6", "1f462", "1f576", "1f9e3", "1f9d1"]))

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
    s = bfx.QuickTitle(SHOW, 16, TITLE)
    s.bgname = bg
    S.append(s)


def episode():
    S.clear()
    # ================================================================ 1. Welcome to the farm
    T("farm4", ("bubbs", "Moo! Oink! Quack! Can you guess where we are today?", COW, "jump"),
      ("bubbs", "We're on the farm! Let's meet the animals!", "1f3e0", "laugh"))
    title_card("farm4")
    T("farm4", ("pip", "Wow! A big red barn! And a tractor!", TRACTOR, "jump"),
      ("momo", "I can hear the animals! Listen!", "1f442"),
      ("_wait", .8),
      ("tuck", "Is that... a cow? I think the cow says... quack!", COW, "honk"),
      ("momo", "Tuck! Cows don't say quack! What does a cow say? Moo!", None, "laugh"),
      ("tuck", "Oh. Moo. Silly me.", None, "boing"))
    SONG("Welcome to the Farm", "farm4", [
        sec("bubbs", "Come along, come along, to the farm today,", "The sun is shining, let's go out and play!", feat=SUN, move="sway"),
        sec("all", "Moo, moo, oink, oink, quack, quack, neigh,", "Welcome to the farm, hip hip hooray!", tag="Chorus", feat=COW, move="jump"),
        sec("pip", "The cow is in the field, the pig is in the mud,", "The duck is in the pond, splish, splash, splud!", feat=PIG, move="wiggle"),
        sec("all", "Moo, moo, oink, oink, quack, quack, neigh,", "Welcome to the farm, hip hip hooray!", tag="Chorus", feat=DUCK, move="clap"),
    ], "bouncy country banjo, fiddle, hand claps and a happy whistle", 112, 80, "#f08c00")
    G("farm4", "bubbs", "Who says moo?", [DUCK, COW, PIG], 1, "pip", "The cow! The cow says moo!")
    G("farm4", "momo", "Who says oink?", [PIG, SHEEP, HORSE], 0, "tuck", "The pig! Oink, oink!")
    G("farm4", "pip", "Who says quack?", [HEN, CAT, DUCK], 2, "momo", "The duck! Quack, quack!")

    # ================================================================ 2. Old MacDonald (barn)
    T("barn4", ("bubbs", "Let's go inside the barn. Shh... the animals live in here.", "1f3e0"),
      ("pip", "Bubbs, can we sing the farm song? The one with E I E I O?", "1f3b5", "ask"),
      ("bubbs", "Yes! Sing it with us, and make all the animal sounds!", "1f3b5", "jump"))
    SONG("Old MacDonald Had a Farm", "barn4", [
        sec("all", "Old MacDonald had a farm, E I E I O,", "And on that farm he had a cow, E I E I O,", feat=COW, move="clap"),
        sec("bubbs", "With a moo moo here and a moo moo there,", "Here a moo, there a moo, everywhere a moo moo!", feat=COW, move="jump"),
        sec("all", "Old MacDonald had a farm, E I E I O,", "And on that farm he had a pig, E I E I O,", feat=PIG, move="clap"),
        sec("pip", "With an oink oink here and an oink oink there,", "Here an oink, there an oink, everywhere an oink oink!", feat=PIG, move="wiggle"),
        sec("all", "Old MacDonald had a farm, E I E I O,", "And on that farm he had a duck, E I E I O,", feat=DUCK, move="clap"),
        sec("momo", "With a quack quack here and a quack quack there,", "Here a quack, there a quack, everywhere a quack quack!", feat=DUCK, move="sway"),
        sec("all", "Old MacDonald had a farm,", "E I E I O!", tag="Outro", feat="1f3e0", move="jump"),
    ], "classic nursery rhyme arrangement with banjo, accordion, fiddle and claps, bright and fun", 116, 110, "#e8590c")
    G("barn4", "tuck", "Who lives on Old MacDonald's farm?", [COW, "1f418", "1f981"], 0, "bubbs", "The cow! Moo, moo!")
    T("barn4", ("momo", "Let's play a silly game! Tuck, what does the horse say?", HORSE, "ask"),
      ("tuck", "The horse says... woof woof!", DOG, "honk"),
      ("pip", "No! That's the dog! The horse says neigh!", HORSE, "laugh"),
      ("bubbs", "Can you say it? Neigh!", HORSE, "ask"),
      ("bubbs", "Bubbly brilliant!", "1f31f", "jump"))
    SONG("Who Says Moo?", "barn4", [
        sec("bubbs", "Who says moo? The cow says moo!", "Who says baa? The sheep says baa!", feat=COW, move="sway"),
        sec("all", "Listen, listen, what do you hear?", "The farm animals are singing near!", tag="Chorus", feat="1f442", move="clap"),
        sec("pip", "Who says neigh? The horse says neigh!", "Who says woof? The dog says woof!", feat=HORSE, move="jump"),
        sec("all", "Listen, listen, what do you hear?", "The farm animals are singing near!", tag="Chorus", feat="1f442", move="clap"),
        sec("tuck", "Who says meow? The cat says meow!", "And who says quack? The duck, not the cow!", feat=CAT, move="wiggle"),
    ], "playful marimba, pizzicato strings and little animal-sound percussion", 110, 85, "#4dabf7")
    G("barn4", "pip", "Who says baa?", [SHEEP, DOG, PIG], 0, "momo", "The sheep! Baa, baa!")
    G("barn4", "momo", "Who says neigh?", [COW, HORSE, CAT], 1, "pip", "The horse! Neigh!")
    G("barn4", "bubbs", "Who says woof?", [DUCK, HEN, DOG], 2, "tuck", "The dog! Woof, woof!")
    G("barn4", "tuck", "Who says meow?", [CAT, SHEEP, HORSE], 0, "bubbs", "The cat! Meow!")

    # ================================================================ 3. Chickens and eggs
    T("farm4", ("pip", "Cock-a-doodle-doo! That's the rooster! He wakes up the farm.", ROOSTER, "jump"),
      ("momo", "And the hens are in the hen house. Cluck, cluck!", HEN),
      ("bubbs", "Look! The hens laid some eggs. Let's count them!", EGG, "ask"))
    G("farm4", "bubbs", "How many eggs?", [EGG], 0, "all", "Five eggs! One, two, three, four, five!", (EGG, 5))
    T("farm4", ("tuck", "Crack! Oh! Something is hatching!", EGG, "pop"),
      ("momo", "It's a baby chick! Peep, peep!", CHICK, "laugh"))
    SONG("Five Little Eggs", "farm4", [
        sec("momo", "Five little eggs in a cosy nest,", "Mummy hen sits on them, she knows best.", mode="count", feat=EGG, move="sway"),
        sec("all", "Crack, crack, peep, peep, out pops a chick,", "Fluffy and yellow, hatching quick!", tag="Chorus", feat=CHICK, move="jump"),
        sec("pip", "Four little eggs, then three, then two,", "One little egg, and a chick says hello to you!", mode="count", feat=EGG, move="clap"),
        sec("all", "Crack, crack, peep, peep, out pops a chick,", "Fluffy and yellow, hatching quick!", tag="Chorus", feat=CHICK, move="jump"),
    ], "sweet bouncy pop with glockenspiel, woodblock cracks and soft strings", 106, 80, "#fab005")
    G("farm4", "pip", "What comes out of the egg?", [CHICK, PIG, CAT], 0, "momo", "A baby chick! Peep, peep!")
    G("farm4", "momo", "How many chicks?", [CHICK], 0, "bubbs", "Three chicks! One, two, three!", (CHICK, 3))
    G("farm4", "tuck", "Who wakes up the farm?", [ROOSTER, MOUSE, FROG], 0, "pip", "The rooster! Cock-a-doodle-doo!")

    # ================================================================ 4. Colours on the farm
    T("farm4", ("bubbs", "The farm is full of colours! The barn is red!", "1f7e5", "jump"),
      ("pip", "The chick is yellow!", "1f7e8"),
      ("momo", "The grass is green!", "1f7e9"),
      ("tuck", "And the pig is... blue?", PIG, "honk"),
      ("momo", "Tuck! Pigs aren't blue! The pig is pink!", None, "laugh"))
    SONG("Colours on the Farm", "farm4", [
        sec("bubbs", "Red, red, the barn is red,", "Yellow, yellow, the chick's fluffy head!", feat="1f7e5", move="jump"),
        sec("all", "Colours, colours, all around,", "Colours on the farm are found!", tag="Chorus", feat="1f308", move="clap"),
        sec("pip", "Green, green, the grass is green,", "Pink, pink, the pinkest pig I've seen!", feat="1f7e9", move="sway"),
        sec("all", "Colours, colours, all around,", "Colours on the farm are found!", tag="Chorus", feat="1f308", move="clap"),
        sec("momo", "Brown, brown, the horse is brown,", "White, white, the sheep's woolly gown!", feat=HORSE, move="reach"),
    ], "bright sunny ukulele pop with xylophone and hand claps", 112, 85, "#40c057")
    G("farm4", "bubbs", "What colour is the barn?", ["1f7e6", "1f7e5", "1f7e9"], 1, "pip", "Red! The barn is red!")
    G("farm4", "pip", "What colour is the chick?", ["1f7e8", "1f7eb", "1f7e6"], 0, "tuck", "Yellow! The chick is yellow!")
    G("farm4", "momo", "What colour is the grass?", ["1f7e5", "1f7e8", "1f7e9"], 2, "bubbs", "Green! The grass is green!")

    # ================================================================ 5. The duck pond
    T("pond4", ("pip", "Let's go to the pond! I can hear splashing!", DUCK, "jump"),
      ("pip", "Are we there yet?", None, "ask"),
      ("momo", "Pip, we're already here!", None, "laugh"),
      ("bubbs", "Look at the ducks swimming. Quack, quack! Let's count them.", DUCK))
    G("pond4", "bubbs", "How many ducks?", [DUCK], 0, "all", "Four ducks! One, two, three, four!", (DUCK, 4))
    SONG("Splash Goes the Duck", "pond4", [
        sec("bubbs", "Splash goes the duck in the big blue pond,", "Paddle, paddle, paddle, to the reeds beyond!", feat=DUCK, move="wiggle"),
        sec("all", "Quack, quack, splash, splash, one, two, three,", "Swim with the ducks, come swim with me!", tag="Chorus", feat="1f4a7", move="jump"),
        sec("momo", "Dip goes the duck, head under the water,", "Up comes the duck, and here comes her daughter!", feat=DUCK, move="reach"),
        sec("all", "Quack, quack, splash, splash, one, two, three,", "Swim with the ducks, come swim with me!", tag="Chorus", feat="1f4a7", move="jump"),
    ], "bubbly playful pop with xylophone, water splashes and soft horns", 112, 80, "#339af0")
    T("pond4", ("tuck", "Ribbit! Who said that?", FROG, "ask"),
      ("momo", "It's a frog on a lily pad! Frogs go hop, hop, hop!", FROG, "jump"),
      ("bubbs", "Let's all hop like a frog! Ready? Hop!", FROG, "boing"),
      ("_wait", 1.2),
      ("pip", "Hop, hop, hop! Great hopping!", None, "boing"))
    SONG("Hop Like a Frog", "pond4", [
        sec("pip", "Hop like a frog, hop, hop, hop,", "Hop like a frog, and then we stop!", feat=FROG, move="jump"),
        sec("all", "Move like the animals, one, two, three,", "Move like the animals, follow me!", tag="Chorus", feat="1f31f", move="clap"),
        sec("momo", "Waddle like a duck, waddle side to side,", "Waddle like a duck, with a big proud stride!", feat=DUCK, move="wiggle"),
        sec("all", "Move like the animals, one, two, three,", "Move like the animals, follow me!", tag="Chorus", feat="1f31f", move="clap"),
        sec("tuck", "Stretch like a cat, a long, slow stretch,", "Run like a puppy, let's play fetch!", feat=CAT, move="reach"),
    ], "energetic fun kids dance pop with funky bass, claps and boing sounds", 120, 90, "#12b886")
    G("pond4", "pip", "Who hops on a lily pad?", [FROG, COW, HORSE], 0, "bubbs", "The frog! Ribbit, ribbit!")
    G("pond4", "momo", "Who swims in the pond?", [PIG, DUCK, SHEEP], 1, "tuck", "The duck! Quack, quack!")

    T("pond4", ("momo", "Look! Mummy duck has five little ducklings.", DUCK, "jump"),
      ("tuck", "Where are they going? Are they going to get a snack?", DUCK, "ask"),
      ("bubbs", "Let's sing about them, and count them with your fingers!", "1f44b", "jump"))
    SONG("Five Little Ducks", "pond4", [
        sec("bubbs", "Five little ducks went out one day,", "Over the hill and far away,", mode="count", feat=DUCK, move="sway"),
        sec("all", "Mother duck said, quack, quack, quack, quack,", "But only four little ducks came back!", tag="Chorus", feat=DUCK, move="clap"),
        sec("pip", "Four little ducks went out one day,", "Over the hill and far away,", mode="count", feat=DUCK, move="sway"),
        sec("all", "Mother duck said, quack, quack, quack, quack,", "But only three little ducks came back!", tag="Chorus", feat=DUCK, move="clap"),
        sec("momo", "Then Mother duck went out one day,", "And all five little ducks came back to play!", feat=DUCK, move="jump"),
    ], "classic nursery rhyme, gentle ukulele, glockenspiel and soft hand claps, warm and sunny", 104, 95, "#fcc419")
    G("pond4", "pip", "How many ducks came home?", [DUCK], 0, "momo", "Five little ducks! One, two, three, four, five!", (DUCK, 5))
    G("pond4", "tuck", "What does Mother duck say?", [COW, DUCK, DOG], 1, "bubbs", "Quack, quack, quack, quack!")

    # ================================================================ 6. Big and small
    T("farm4", ("momo", "Look, a big horse! And look down there... a tiny little mouse!", HORSE, "jump"),
      ("tuck", "Squeak! The mouse is so small.", MOUSE),
      ("bubbs", "Big and small! The horse is big. The mouse is small. Can you say big? Big!", HORSE, "ask"),
      ("bubbs", "Now say small, in a tiny voice. Small!", MOUSE, "ask"),
      ("pip", "Hee hee! Tiny voices!", None, "laugh"))
    SONG("Big Horse, Little Mouse", "farm4", [
        sec("bubbs", "The horse is big, big, big, so tall,", "The mouse is small, small, the smallest of all!", feat=HORSE, move="reach"),
        sec("all", "Big and small, big and small,", "Stretch up tall, then curl up small!", tag="Chorus", feat="1f31f", move="jump"),
        sec("pip", "The cow is big, with a big loud moo,", "The chick is small, with a little peep too!", feat=COW, move="sway"),
        sec("all", "Big and small, big and small,", "Stretch up tall, then curl up small!", tag="Chorus", feat="1f31f", move="jump"),
    ], "fun contrasting arrangement with a big tuba and a tiny music box, playful", 108, 75, "#845ef7")
    G("farm4", "tuck", "Which one is big?", [MOUSE, HORSE, CHICK], 1, "momo", "The horse! The horse is big!")
    G("farm4", "bubbs", "Which one is small?", [COW, HORSE, MOUSE], 2, "pip", "The mouse! The mouse is small!")

    # ================================================================ 7. Feeding time
    T("barn4", ("bubbs", "The animals are hungry! It's feeding time!", HAY, "jump"),
      ("tuck", "Feeding time? Is it my feeding time too?", "1f95e", "ask"),
      ("momo", "Not yet, Tuck! First the animals!", None, "laugh"),
      ("pip", "The horse eats hay. Crunch, crunch!", HAY))
    SONG("Feeding Time", "barn4", [
        sec("pip", "The horse eats hay, crunch, crunch, crunch,", "The rabbit eats a carrot for her lunch!", feat=HAY, move="clap"),
        sec("all", "Feeding time, feeding time, yum, yum, yum,", "Feeding time on the farm, here we come!", tag="Chorus", feat="1f60a", move="jump"),
        sec("momo", "The cow drinks water, slurp, slurp, slurp,", "The pig eats apples, then goes burp!", feat=APPLE, move="wiggle"),
        sec("all", "Feeding time, feeding time, yum, yum, yum,", "Feeding time on the farm, here we come!", tag="Chorus", feat="1f60a", move="jump"),
        sec("tuck", "The hens eat corn, peck, peck, peck,", "And Tuck eats a snack, oh what the heck!", feat=CORN, move="sway"),
    ], "happy country swing with banjo, tuba and silly crunch sound effects", 112, 85, "#f76707")
    G("barn4", "bubbs", "What does the horse eat?", [HAY, "1f36a", "1f95e"], 0, "momo", "Hay! The horse eats hay!")
    G("barn4", "pip", "What do the hens eat?", [CORN, "26bd", "1f9f8"], 0, "tuck", "Corn! Peck, peck, peck!")
    T("barn4", ("momo", "And the cow gives us milk. Thank you, cow!", MILK, "laugh"),
      ("tuck", "Moo! That means you're welcome.", COW, "honk"))

    # ================================================================ 8. Mummies and babies
    T("farm4", ("bubbs", "The baby animals are here! Every baby has a mummy. Let's match them!", "2764", "jump"),
      ("pip", "A baby cow is called a calf!", COW),
      ("momo", "A baby sheep is called a lamb!", SHEEP),
      ("tuck", "And a baby duck is called... a duckling!", DUCK))
    SONG("Mummy and Baby", "farm4", [
        sec("momo", "The mummy cow has a baby calf,", "They jump and play, and make us laugh!", feat=COW, move="sway"),
        sec("all", "Mummy and baby, side by side,", "A cuddle and a kiss, and a farm-yard ride!", tag="Chorus", feat="2764", move="clap"),
        sec("pip", "The mummy sheep has a little lamb,", "The mummy hen has a chick, and that's who I am!", feat=SHEEP, move="jump"),
        sec("all", "Mummy and baby, side by side,", "A cuddle and a kiss, and a farm-yard ride!", tag="Chorus", feat="2764", move="clap"),
        sec("bubbs", "The mummy dog has a puppy small,", "The mummy cat has a kitten, we love them all!", feat=DOG, move="reach"),
    ], "warm gentle acoustic pop with ukulele, soft strings and glockenspiel", 100, 90, "#f06595")
    G("farm4", "bubbs", "A baby sheep is called a...", [CHICK, SHEEP, "1f425"], 1, "momo", "A lamb! A baby sheep is a lamb!")
    G("farm4", "pip", "A baby hen is called a...", [CHICK, CAT, DOG], 0, "tuck", "A chick! Peep, peep!")
    G("farm4", "momo", "A baby dog is called a...", [DOG, PIG, HORSE], 0, "bubbs", "A puppy! Woof!")

    # ================================================================ 9. The lost lamb (kind mini-story)
    T("farm4", ("momo", "Oh no! Listen. A little lamb is crying. Baa... baa...", "1f622"),
      ("bubbs", "The little lamb is lost. She can't find her mummy.", SHEEP),
      ("pip", "We can help! Let's look for her mummy together!", "1f440", "jump"),
      ("tuck", "Is her mummy behind the tractor?", TRACTOR, "ask"),
      ("momo", "No... that's the cat!", CAT, "bonk"),
      ("bubbs", "Is she by the pond?", DUCK, "ask"),
      ("pip", "No... that's a duck!", DUCK, "boing"))
    SONG("Where's Little Lamb's Mummy?", "farm4", [
        sec("bubbs", "Little lamb, little lamb, don't you cry,", "We'll find your mummy, we'll really try!", feat=SHEEP, move="sway"),
        sec("all", "Look up high and look down low,", "Where did mummy sheep go?", tag="Chorus", feat="1f440", move="reach"),
        sec("pip", "Is she in the barn? Is she by the tree?", "Is she in the field? Let's look and see!", feat="1f333", move="jump"),
        sec("all", "Look up high and look down low,", "Where did mummy sheep go?", tag="Chorus", feat="1f440", move="reach"),
    ], "gentle curious folk song with acoustic guitar, flute and soft claps", 100, 75, "#868e96")
    T("farm4", ("momo", "Look! Over the hill! A big woolly sheep!", SHEEP, "jump"),
      ("bubbs", "Baa! It's her mummy! The little lamb found her mummy!", "2764", "laugh"),
      ("tuck", "Yay! A big cuddle! I'm so happy.", "1f917", "jump"),
      ("bubbs", "When someone needs help, we help them. That's what friends do.", "2764"))
    G("farm4", "pip", "Who was the little lamb looking for?", [SHEEP, COW, PIG], 0, "momo", "Her mummy sheep!")
    G("farm4", "bubbs", "How does the lamb feel now?", ["1f622", "1f60a", "1f62e"], 1, "tuck", "Happy! The lamb is happy!")

    T("farm4", ("pip", "Little Lamb is so happy now! She follows Momo everywhere!", SHEEP, "laugh"),
      ("momo", "Just like the song! Mary had a little lamb!", SHEEP, "jump"))
    SONG("Mary Had a Little Lamb", "farm4", [
        sec("momo", "Mary had a little lamb, little lamb, little lamb,", "Mary had a little lamb, its fleece was white as snow.", feat=SHEEP, move="sway"),
        sec("all", "Everywhere that Mary went, Mary went, Mary went,", "Everywhere that Mary went, the lamb was sure to go!", tag="Chorus", feat=SHEEP, move="clap"),
        sec("pip", "It followed her to school one day, school one day, school one day,", "It made the children laugh and play, to see a lamb at school!", feat="1f3eb", move="jump"),
        sec("all", "Everywhere that Mary went, Mary went, Mary went,", "Everywhere that Mary went, the lamb was sure to go!", tag="Chorus", feat=SHEEP, move="clap"),
    ], "classic nursery rhyme, gentle ukulele, glockenspiel and soft hand claps, sweet and sunny", 100, 85, "#f783ac")
    T("farm4", ("tuck", "The sheep have lots of fluffy wool. What is wool for?", SHEEP, "ask"),
      ("bubbs", "Wool keeps us warm! It makes jumpers and hats and socks.", "1f9e6"),
      ("pip", "And there's a black sheep too! Let's sing to him!", SHEEP, "jump"))
    SONG("Baa Baa Black Sheep", "farm4", [
        sec("bubbs", "Baa, baa, black sheep, have you any wool?", "Yes sir, yes sir, three bags full!", feat=SHEEP, move="sway"),
        sec("all", "One for the master, one for the dame,", "And one for the little boy who lives down the lane!", tag="Chorus", feat="1f9fa", move="clap"),
        sec("tuck", "Baa, baa, white sheep, have you any wool?", "Yes sir, yes sir, three bags full!", feat=SHEEP, move="wiggle"),
        sec("all", "One for the master, one for the dame,", "And one for the little girl who lives down the lane!", tag="Chorus", feat="1f9fa", move="jump"),
    ], "classic nursery rhyme, gentle ukulele, glockenspiel and soft hand claps, warm", 100, 80, "#495057")
    G("farm4", "momo", "How many bags of wool?", ["1f9fa"], 0, "pip", "Three bags full! One, two, three!", ("1f9fa", 3))
    G("farm4", "bubbs", "Who gives us wool?", [SHEEP, PIG, DUCK], 0, "tuck", "The sheep! Baa, baa!")
    T("barn4", ("tuck", "All this singing makes me hungry. Where does my breakfast come from?", "1f95e", "ask"),
      ("bubbs", "Lots of our food comes from the farm, Tuck! Let's find out!", "1f3e0", "jump"))
    SONG("Where Does Our Food Come From?", "barn4", [
        sec("bubbs", "Where does milk come from? Moo, moo, moo!", "The cow gives milk for me and you!", feat=MILK, move="sway"),
        sec("all", "Thank you, thank you, farm friends,", "Thank you, thank you, farm friends!", tag="Chorus", feat="2764", move="clap"),
        sec("pip", "Where do eggs come from? Cluck, cluck, cluck!", "The hen lays eggs, we're in luck!", feat=EGG, move="jump"),
        sec("all", "Thank you, thank you, farm friends,", "Thank you, thank you, farm friends!", tag="Chorus", feat="2764", move="clap"),
        sec("tuck", "Where does honey come from? Buzz, buzz, buzz!", "The busy bees make honey, that's what it does!", feat=BEE, move="wiggle"),
        sec("all", "Thank you, thank you, farm friends,", "Thank you, thank you, farm friends!", tag="Chorus", feat="2764", move="clap"),
    ], "gentle ukulele, glockenspiel and soft hand claps, sunny and warm, call and response", 104, 95, "#ffa94d")
    G("barn4", "pip", "Who gives us milk?", [HEN, COW, BEE], 1, "momo", "The cow! Milk comes from the cow!")
    G("barn4", "momo", "Who lays eggs?", [HEN, PIG, HORSE], 0, "tuck", "The hen! Eggs come from the hen!")
    G("barn4", "tuck", "Who makes honey?", [DUCK, CAT, BEE], 2, "bubbs", "The bees! Buzz, buzz!")

    # ================================================================ 10. Vegetable patch and orchard
    T("veg4", ("pip", "Here's the vegetable patch! Look at all the yummy food growing!", CARROT, "jump"),
      ("momo", "Carrots grow under the ground. Pull, pull, pop!", CARROT, "pop"),
      ("tuck", "And apples grow on trees! Can I pick one?", APPLE, "ask"),
      ("bubbs", "Let's count the apples first!", APPLE))
    G("veg4", "bubbs", "How many apples?", [APPLE], 0, "all", "Six apples! One, two, three, four, five, six!", (APPLE, 6))
    SONG("Pick, Pick, Pick", "veg4", [
        sec("tuck", "Pick, pick, pick the apples from the tree,", "One for you and one for me!", feat=APPLE, move="reach"),
        sec("all", "Pick, pick, pick, put them in the basket,", "Healthy food, oh yes, we love it!", tag="Chorus", feat="1f9fa", move="clap"),
        sec("momo", "Pull, pull, pull the carrots from the ground,", "Long and orange, look what we found!", feat=CARROT, move="jump"),
        sec("all", "Pick, pick, pick, put them in the basket,", "Healthy food, oh yes, we love it!", tag="Chorus", feat="1f9fa", move="clap"),
        sec("pip", "Corn so yellow, tomatoes red,", "Crunchy, munchy, yummy, I said!", feat=CORN, move="wiggle"),
    ], "cheerful bouncy pop with marimba, banjo and crunchy percussion", 110, 85, "#e03131")
    G("veg4", "momo", "What grows under the ground?", [CARROT, APPLE, "1f352"], 0, "pip", "The carrot! Pull, pull, pop!")
    G("veg4", "tuck", "What grows on a tree?", [CARROT, CORN, APPLE], 2, "bubbs", "Apples! Apples grow on trees!")
    T("veg4", ("bubbs", "Oh, look! Here comes the tractor! Chug, chug, chug!", TRACTOR, "jump"),
      ("pip", "Can we ride on it? Pleeease?", TRACTOR, "ask"),
      ("bubbs", "Yes! Hold on tight, everybody! Let's sing the tractor song!", "1f3b5", "jump"))
    SONG("The Tractor Goes Chug Chug", "veg4", [
        sec("bubbs", "The tractor goes chug, chug, chug,", "Over the hills with a bump and a thud!", feat=TRACTOR, move="sway"),
        sec("all", "Chug, chug, chug, beep, beep, beep,", "Round the farm, through the mud so deep!", tag="Chorus", feat=TRACTOR, move="jump"),
        sec("pip", "The wheels go round, round, round,", "The horn goes beep, what a happy sound!", feat=TRACTOR, move="clap"),
        sec("all", "Chug, chug, chug, beep, beep, beep,", "Round the farm, through the mud so deep!", tag="Chorus", feat=TRACTOR, move="jump"),
    ], "driving upbeat country rock for kids with a chugging rhythm, harmonica and horn beeps", 118, 75, "#2f9e44")
    G("veg4", "pip", "What sound does the tractor make?", [TRACTOR], 0, "momo", "Chug, chug! Beep, beep!")

    # ================================================================ 11. Momo and the bee (running gag)
    T("veg4", ("momo", "Eek! What's that buzzing?", BEE, "bonk"),
      ("bubbs", "It's a busy bee, Momo. Bees help the flowers grow.", BEE),
      ("momo", "I'm brave... but it's so buzzy!", "1f62e"),
      ("pip", "If we stay still and calm, the bee flies away. Shh...", None),
      ("_wait", 1.0),
      ("momo", "It flew away! I was brave!", "1f31f", "jump"))
    SONG("Buzzy Bee", "veg4", [
        sec("momo", "Buzz, buzz, buzz, goes the busy bee,", "Flying round the flowers and the apple tree!", feat=BEE, move="wiggle"),
        sec("all", "Stay still, stay calm, count one, two, three,", "Bye bye, bee, you can't bother me!", tag="Chorus", feat="1f33b", move="sway"),
        sec("pip", "Bees make honey, sweet and gold,", "Bees are busy, so I'm told!", feat=BEE, move="clap"),
        sec("all", "Stay still, stay calm, count one, two, three,", "Bye bye, bee, you can't bother me!", tag="Chorus", feat="1f33b", move="sway"),
    ], "light buzzy pizzicato strings, flute and soft claps, gentle and brave", 112, 70, "#fcc419")

    # ================================================================ 12. Farm counting and dance
    T("farm4", ("bubbs", "Let's count all the animals on the farm! Count with us, all the way to ten!", "1f31f", "jump"),
      ("tuck", "I can count to ten! One... two... um... seven?", None, "honk"),
      ("pip", "Let's sing it, Tuck! Then it's easy!", "1f3b5", "laugh"))
    SONG("Count the Farm Animals", "farm4", [
        sec("bubbs", "One cow, two pigs, three ducks in a row,", "Four sheep, five hens, and away we go!", mode="count", feat=COW, move="clap"),
        sec("all", "Count, count, count with me,", "One, two, three, four, five, six, seven, eight, nine, ten!", tag="Chorus", feat="1f31f", move="jump"),
        sec("pip", "Six chicks, seven frogs, eight bees buzzing by,", "Nine lambs, ten horses, reaching up so high!", mode="count", feat=HORSE, move="reach"),
        sec("all", "Count, count, count with me,", "One, two, three, four, five, six, seven, eight, nine, ten!", tag="Chorus", feat="1f31f", move="jump"),
    ], "upbeat bright kids pop with claps, bells and a cheerful whistle", 114, 80, "#1c7ed6")
    G("farm4", "momo", "How many pigs?", [PIG], 0, "pip", "Two pigs! One, two!", (PIG, 2))
    G("farm4", "pip", "How many sheep?", [SHEEP], 0, "momo", "Seven sheep! One, two, three, four, five, six, seven!", (SHEEP, 7))
    G("farm4", "tuck", "How many horses?", [HORSE], 0, "bubbs", "Three horses! One, two, three!", (HORSE, 3))
    T("farm4", ("pip", "Let's have a farm dance party! Move like the animals!", "1f389", "jump"),
      ("tuck", "Can I dance like a turtle? Slooowly?", None, "ask"),
      ("momo", "Tuck! There are no turtles on the farm!", None, "laugh"),
      ("tuck", "There is now! Hee hee!", None, "boing"))
    SONG("Farm Dance Party", "farm4", [
        sec("pip", "Stomp like a horse, stomp, stomp, stomp,", "Roll like a pig in the mud, romp, romp!", feat=HORSE, move="jump"),
        sec("all", "Farm dance party, everybody dance,", "Wiggle and jiggle, jump and prance!", tag="Chorus", feat="1f389", move="wiggle"),
        sec("momo", "Flap like a chicken, flap, flap, flap,", "Stand on one leg, then clap, clap, clap!", feat=HEN, move="clap"),
        sec("all", "Farm dance party, everybody dance,", "Wiggle and jiggle, jump and prance!", tag="Chorus", feat="1f389", move="wiggle"),
        sec("tuck", "And now... freeze! Like a scarecrow, stay,", "Stay very still... and now hooray!", feat="1f31f", move="reach"),
    ], "high energy fun kids dance track with funky bass, fiddle and claps", 122, 90, "#d6336c")
    G("farm4", "bubbs", "Who flaps like this?", [HEN, COW, PIG], 0, "pip", "The chicken! Flap, flap, flap!")
    G("farm4", "momo", "Who rolls in the mud?", [SHEEP, PIG, DUCK], 1, "tuck", "The pig! Oink, oink, splat!")

    T("farm4", ("pip", "Uh oh. Dark clouds. Pitter patter... it's raining!", "1f327", "ask"),
      ("momo", "Quick! Put on your boots! Let's jump in the puddles!", "1f4a7", "jump"),
      ("tuck", "The pig loves the rain. More mud! Oink, splat!", PIG, "bonk"))
    SONG("Splish Splash Puddles", "farm4", [
        sec("momo", "Pitter patter, pitter patter, rain is falling down,", "Puddles here and puddles there, all around the town!", feat="1f327", move="sway"),
        sec("all", "Splish, splash, jump, jump, jump!", "Splish, splash, land with a bump!", tag="Chorus", feat="1f4a7", move="jump"),
        sec("tuck", "The pig rolls in the muddy mud, oink, oink, splat,", "The duck says quack, I love it, just like that!", feat=PIG, move="wiggle"),
        sec("all", "Splish, splash, jump, jump, jump!", "Splish, splash, land with a bump!", tag="Chorus", feat="1f4a7", move="jump"),
        sec("bubbs", "Now the sun comes out to play, the rain has gone away,", "Look up high, a rainbow in the sky, hooray!", feat="1f308", move="reach"),
    ], "gentle ukulele, glockenspiel, rain shaker and soft hand claps, bouncy and sunny", 106, 90, "#4dabf7")
    G("farm4", "bubbs", "What do we wear in the rain?", ["1f462", "1f576", "1f9e3"], 0, "pip", "Rain boots! Splish, splash!")
    G("farm4", "momo", "What comes after the rain?", ["1f308", "2744", "1f319"], 0, "tuck", "A rainbow! Hooray!")
    T("farm4", ("bubbs", "Now let's play a farm game! The farmer picks a friend. Who will it be?", "1f9d1", "ask"))
    SONG("The Farmer in the Dell", "farm4", [
        sec("all", "The farmer in the dell, the farmer in the dell,", "Hi ho, the derry-o, the farmer in the dell!", feat="1f33e", move="clap"),
        sec("bubbs", "The farmer takes a dog, the farmer takes a dog,", "Hi ho, the derry-o, the farmer takes a dog!", feat=DOG, move="sway"),
        sec("pip", "The dog takes a cat, the dog takes a cat,", "Hi ho, the derry-o, the dog takes a cat!", feat=CAT, move="jump"),
        sec("momo", "The cat takes a mouse, the cat takes a mouse,", "Hi ho, the derry-o, the cat takes a mouse!", feat=MOUSE, move="wiggle"),
        sec("all", "And we all clap our hands, we all clap our hands,", "Hi ho, the derry-o, we all clap our hands!", tag="Chorus", feat="1f44f", move="clap"),
    ], "classic nursery rhyme, gentle ukulele, glockenspiel and soft hand claps, bouncy", 108, 90, "#82c91e")
    G("farm4", "tuck", "Who does the cat take?", [MOUSE, COW, HORSE], 0, "momo", "The mouse! Squeak, squeak!")
    G("farm4", "pip", "Who does the farmer take first?", [PIG, DOG, DUCK], 1, "bubbs", "The dog! Woof, woof!")

    # ================================================================ 13. Sounds quiz and silly sounds
    T("barn4", ("bubbs", "Now a listening game! I make a sound, you say the animal. Before I do!", "1f442", "ask"),
      ("bubbs", "Moo!", COW, "ask"),
      ("_wait", 1.8),
      ("pip", "The cow!", COW, "jump"),
      ("bubbs", "Baa!", SHEEP, "ask"),
      ("_wait", 1.8),
      ("momo", "The sheep!", SHEEP, "jump"),
      ("bubbs", "Cock-a-doodle-doo!", ROOSTER, "ask"),
      ("_wait", 1.8),
      ("tuck", "The rooster! I got one!", ROOSTER, "jump"))
    SONG("Silly Farm Sounds", "barn4", [
        sec("tuck", "The cow says quack, the duck says moo,", "That's not right, oh what shall we do?", feat=COW, move="wiggle"),
        sec("all", "Silly, silly, silly sounds,", "Let's turn those silly sounds around!", tag="Chorus", feat="1f926", move="clap"),
        sec("pip", "The pig says neigh, the horse says oink,", "The sheep says woof with a boing, boing, boink!", feat=PIG, move="jump"),
        sec("all", "Silly, silly, silly sounds,", "Let's turn those silly sounds around!", tag="Chorus", feat="1f926", move="clap"),
        sec("momo", "The cow says moo, the duck says quack,", "Now every sound is right back on track!", feat=DUCK, move="sway"),
    ], "silly bouncy polka with accordion, tuba, kazoo and boing sounds, goofy and fun", 118, 85, "#ff922b")
    G("barn4", "pip", "The cow says quack. Is that right?", ["1f44d", "1f926"], 1, "momo", "No! The cow says moo!")
    G("barn4", "tuck", "Who says cluck, cluck?", [HEN, FROG, MOUSE], 0, "bubbs", "The hen! Cluck, cluck!")

    # ================================================================ 14. Farm ABC
    T("barn4", ("momo", "Bubbs, can we sing the letters with farm animals?", "1f524", "ask"),
      ("bubbs", "What a great idea, Momo! A is for apple, B is for barn!", APPLE, "jump"))
    SONG("Farm ABC", "barn4", [
        sec("bubbs", "A is for apple, B is for barn,", "C is for cow who lives on the farm!", feat=APPLE, move="clap"),
        sec("pip", "D is for duck and E is for egg,", "F is for frog with a jumpy leg!", feat=DUCK, move="jump"),
        sec("momo", "G is for goat and H is for hen,", "Let's sing our letters again and again!", feat=GOAT, move="sway"),
        sec("all", "A B C D E F G,", "Farm letters, sing with me!", tag="Chorus", feat="1f524", move="jump"),
    ], "bright catchy learning pop with glockenspiel, piano and claps", 110, 70, "#7950f2")
    G("barn4", "bubbs", "C is for...", [COW, DUCK, FROG], 0, "pip", "Cow! C is for cow!")
    G("barn4", "momo", "D is for...", [PIG, DUCK, HEN], 1, "tuck", "Duck! D is for duck!")

    # ================================================================ 15. Sunset on the farm
    T("dusk4", ("pip", "Look, the sun is going down. The sky is orange and pink.", "1f307"),
      ("bubbs", "It's evening on the farm. The animals are getting sleepy.", "1f971"),
      ("tuck", "Me too. Yawn.", "1f971"),
      ("momo", "Let's help the animals go to bed. Goodnight, cow!", COW))
    SONG("Goodnight, Farm", "dusk4", [
        sec("bubbs", "Goodnight, cow, in the quiet barn,", "Goodnight, pig, all snug and warm,", feat=COW, move="sway"),
        sec("all", "Goodnight, goodnight, the farm's asleep,", "Not a moo, not an oink, not a peep.", tag="Chorus", feat=MOON, move="sway"),
        sec("momo", "Goodnight, hens, on your cosy shelf,", "Goodnight, lamb, with your mummy herself,", feat=HEN, move="sway"),
        sec("all", "Goodnight, goodnight, the farm's asleep,", "Not a moo, not an oink, not a peep.", tag="Chorus", feat=MOON, move="sway"),
    ], "soft gentle lullaby with acoustic guitar, warm strings and a music box, calm", 80, 80, "#f59f00")
    G("dusk4", "pip", "Where does the cow sleep?", ["1f3e0", "1f4a7", "1f333"], 0, "bubbs", "In the barn! Goodnight, cow.")

    # ================================================================ 16. Bedtime
    T("night4", ("bubbs", "Look at the moon and the twinkly stars. What a fun day on the farm!", MOON),
      ("pip", "We heard the animals say moo, oink and quack!", COW),
      ("momo", "We saw baby chicks hatch, and we helped the little lamb.", CHICK),
      ("tuck", "And we rode on the tractor. Chug, chug.", TRACTOR),
      ("bubbs", "When we can't sleep, we count sheep. Let's count them, very softly.", SHEEP))
    T("night4", ("pip", "Look at the big moon! Do you think a cow could jump over it?", MOON, "ask"),
      ("tuck", "Only in a silly rhyme! Let's sing it softly.", COW, "laugh"))
    SONG("Hey Diddle Diddle", "night4", [
        sec("bubbs", "Hey diddle diddle, the cat and the fiddle,", "The cow jumped over the moon!", feat=MOON, move="sway"),
        sec("all", "The little dog laughed to see such fun,", "And the dish ran away with the spoon!", tag="Chorus", feat=DOG, move="sway"),
        sec("momo", "Hey diddle diddle, the cat and the fiddle,", "The cow jumped over the moon!", feat=COW, move="sway"),
        sec("all", "The little dog laughed to see such fun,", "And the dish ran away with the spoon!", tag="Chorus", feat=STAR, move="sway"),
    ], "soft classic nursery rhyme with gentle ukulele, glockenspiel and a music box, calm and dreamy", 84, 75, "#748ffc")
    G("night4", "momo", "Who jumped over the moon?", [PIG, COW, DUCK], 1, "pip", "The cow! The cow jumped over the moon!")
    SONG("Ten Sleepy Sheep", "night4", [
        sec("bubbs", "One sleepy sheep jumps over the gate,", "Two sleepy sheep, it's getting late.", mode="count", feat=SHEEP, move="sway"),
        sec("momo", "Three, four, five, soft and slow,", "Six, seven, eight, off they go.", mode="count", feat=SHEEP, move="sway"),
        sec("pip", "Nine sleepy sheep, and then there's ten,", "Close your eyes, we'll play again.", mode="count", feat=SHEEP, move="sway"),
        sec("all", "Baa, baa, softly now,", "Goodnight sheep and goodnight cow.", tag="Chorus", feat=MOON, move="sway"),
    ], "very soft calm lullaby with music box, harp and gentle strings, slow and dreamy", 70, 85, "#748ffc")
    SONG("Bye Bye, Farm Friends", "night4", [
        sec("bubbs", "Bye bye, farm friends, the day is done,", "We had so much farmyard fun,", feat="1f44b", move="sway"),
        sec("all", "Bye bye, bye bye, see you soon,", "Sleep tight under the silver moon.", tag="Chorus", feat=MOON, move="sway"),
        sec("momo", "Wave to the cow and wave to the sheep,", "Now it's time for us to sleep.", feat="1f44b", move="sway"),
        sec("all", "Bye bye, bye bye, see you soon,", "Sleep tight under the silver moon.", tag="Chorus", feat=STAR, move="sway"),
    ], "soft gentle goodbye lullaby with warm piano, music box and a hushed choir, very calm", 76, 80, "#9775fa")
    T("night4", ("bubbs", "Thank you for coming to the farm with us. You were bubbly brilliant!", "2764"),
      ("pip", "Bye bye, friends!", "1f44b"),
      ("momo", "See you next time!", "1f44b"),
      ("tuck", "Goodnight... moo...", "1f634"),
      ("bubbs", "Goodnight, friends. Sweet dreams!", STAR))
    return S
