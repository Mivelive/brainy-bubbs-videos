"""Bubbs & Friends, Episode 11: The Big Feelings Picnic! (1 hour, fast paced, research-led).
The friends go on a picnic and every few minutes something small happens: the blanket blows away (surprised), Pip drops
her ice cream (sad), Tuck's tower falls (cross), thunder rumbles (scared), a new duckling arrives (shy), a surprise party
(excited), Pip learns to hop over the log (proud), the sun goes down (sleepy). Each mini-story names the feeling with a
big face quiz, shows a way to cope (hug a friend, count to ten, take a deep breath, hold a hand, wave hello, ask for help),
and ends with a short song. The child at home copies the faces (participatory). Prosocial content per the brief."""
import show
from show import Song
import bfx
from bfx import FastTalk, FastGame, QuickTitle
import ep10  # noqa: F401  (all places + emoji)
from ep10 import peek, NOOD
from ep7 import train, sea, zoo
from ep1 import (balverse, busverse, where, macverse, FRERE, FRERE_CH, THEME, THEME_CH, WHEELS, WHEELS_CH, TEN, TEN_CH,
                 LONDON, LONDON_CH, OLDMAC, OLDMAC_CH, MARY, MARY_CH, TWINKLE, TWINKLE_CH, tenverse, actverse)
from ep3 import (HAPPY, HAPPY_CH, MONKEYS, MONKEYS_CH, HEAD, HEAD_CH, ROW, ROW_CH, NOODLE, NOODLE_CH, happy, monkeys, head, row, noodle)

SHOW = "Bubbs & Friends"
SLUG = "bubbs-and-friends-ep11-big-feelings-picnic"
FACES = {"happy": "1f600", "sad": "1f622", "cross": "1f620", "scared": "1f628", "surprised": "1f62e", "sleepy": "1f634",
         "shy": "1f633", "excited": "1f929", "proud": "1f60a", "calm": "1f60c", "love": "1f970", "silly": "1f61c"}
EMOJI = sorted(set(ep10.EMOJI + list(FACES.values()) + [
    "1f9fa", "1f96a", "1f366", "1f367", "1f9c3", "1f9f1", "26c8", "1f329", "1f327", "1f308", "1f986", "1f425", "1f382", "1f388",
    "1f381", "1f389", "1fab5", "1f305", "1f319", "2b50", "1f338", "1f56f", "1f32c", "1f4a8", "1f917", "1f91d", "1f44b", "1f9e1",
    "1f9c1", "1f36a", "1f353", "1f34e", "1f34c", "1f347", "1f9c0", "1f95b", "1f4a4", "1f6cf", "1f9f8", "1f3c3", "1f590", "1f9e9",
    "1f3c6", "1f44f", "1f525", "1f97a", "1f60d", "1f924", "1f63a", "1f436", "1f430", "1f422", "1f39f", "1f3b6"]))

S = []


def T(bg, *ls):
    S.append(FastTalk(bg, list(ls)))


def G(bg, asker, q, opts, ans, who, a, show_=None):
    S.append(FastGame(bg, (asker, q), opts, ans, (who, a), show_))


def SONG(*a, **k):
    k.setdefault("gap", 3)
    S.append(Song(*a, **k))


def F(*names):
    return [FACES[n] for n in names]


def feelmary(lead, when, act, code, end="then I feel bet-ter"):
    """When I'm sad I hug a friend (Mary had a little lamb). when=1 syllable, act=3 syllables."""
    a = f"When I'm {when} I {act}"
    return dict(feat=code, lines=[(lead, a), ("all", act), ("all", act), (lead, a.lower() + " and"), ("all", end)])


def feelhappy(lead, feel, act, h, move=None, feat=None):
    """If you're sleep-y and you know it ... (feel = 2 syllables, act = 3 syllables)."""
    line = f"If you're {feel} and you know it {act}"
    return dict(move=move, feat=feat, lines=[(lead, f"{line} *{h} *{h}"), ("all", f"{line} *{h} *{h}"),
                                             (lead, f"If you're {feel} and you know it then your face will sure-ly show it"), ("all", f"{line} *{h} *{h}")])


def copy_face(bg, who, feel):
    T(bg, (who, f"Can you make a {feel} face? Show me your {feel} face!", FACES[feel], "ask"))


def episode():
    S.clear()
    # ================================================================ 5-second hook
    T("picnic", ("momo", "Oh no! The picnic blanket is blowing away! Whoosh!", "1f32c", "ask"))
    qt = QuickTitle(SHOW, 11, "The Big Feelings Picnic!")
    qt.bgname = "picnic"
    S.append(qt)

    # ================================================================ 1. surprised: the blanket blows away
    T("picnic",
      ("pip", "Whoa! The wind took our blanket! Up, up, up!", "1f4a8", "jump"),
      ("tuck", "My mouth is open. Like this. Oh!", "1f62e"),
      ("bubbs", "When something happens suddenly, we feel SURPRISED!", FACES["surprised"]))
    G("picnic", "bubbs", "Which face is surprised?", F("surprised", "sad", "sleepy"), 0, "momo", "This one! Surprised! Oh! Big round mouth!")
    copy_face("picnic", "pip", "surprised")
    T("picnic",
      ("momo", "Look! The blanket landed in the tree!", "1f333"),
      ("bubbs", "Let's ask for help. Mister Owl, can you help us?", "1f989"),
      ("pip", "Hooray! He dropped it down! Thank you, Mister Owl!", None, "jump"))
    G("picnic", "momo", "How do they feel now?", F("happy", "cross", "scared"), 0, "tuck", "Happy. Big smile. Happy.")
    SONG("If You're Happy and You Know It", "picnic", 126, HAPPY, HAPPY_CH,
         [happy("pip", "clap your hands", "clap", "clap", "1f44f"), happy("momo", "shout hoo-ray", "clap", "jump", "1f389")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ 2. excited: unpacking the picnic
    T("picnic",
      ("pip", "Picnic time! I'm so excited! I can't stop bouncing!", FACES["excited"], "jump"),
      ("bubbs", "Excited is a big, bouncy happy feeling!"),
      ("tuck", "I'm excited too. On the inside.", None, "laugh"))
    G("picnic", "momo", "Which face is excited?", F("excited", "sleepy", "sad"), 0, "pip", "This one! Excited! Starry eyes! Bounce bounce!")
    G("picnic", "bubbs", "How many sandwiches?", ["t:4", "t:8", "t:2"], 0, "momo", "Four sandwiches! One for each friend! Four!", ("1f96a", 4))
    G("picnic", "pip", "How many strawberries?", ["t:7", "t:3", "t:10"], 0, "tuck", "Seven strawberries. Seven. Yum.", ("1f353", 7))
    SONG("Ten Little Cupcakes", "picnic", 120, TEN, TEN_CH, [tenverse("pip", "cup-cakes", "yum", "1f9c1"), tenverse("all", "cook-ies", "crunch", "1f36a")],
         tr=5, lead_col="#f03e8c", groove=True)

    # ================================================================ 3. sad: Pip drops her ice cream
    T("picnic",
      ("pip", "Oh no! My ice cream fell on the ground. Splat.", "1f366", "bonk"),
      ("pip", "I feel sad. My eyes feel wet.", FACES["sad"]),
      ("bubbs", "It's okay to feel sad, Pip. Do you want a hug?", "1f917"))
    G("picnic", "bubbs", "How does Pip feel?", F("sad", "happy", "silly"), 0, "momo", "Sad. Pip feels sad. Let's help her.")
    T("picnic",
      ("momo", "Here, Pip. Let's share my ice cream. One for you, one for me.", "1f367"),
      ("pip", "Thank you, Momo! A hug and sharing made me feel better!", "1f917", "jump"))
    copy_face("picnic", "momo", "sad")
    T("picnic", ("bubbs", "Now turn it into a happy face! Big smile!", FACES["happy"], "ask"))
    SONG("When I'm Sad", "picnic", 104, MARY, MARY_CH,
         [feelmary("bubbs", "sad", "hug a friend", "1f917"), feelmary("momo", "sad", "share a treat", "1f367")],
         tr=4, lead_col="#1c7ed6")

    # ================================================================ wiggle break
    T("meadow", ("pip", "Happy wiggle break! Everybody up!", None, "jump"))
    SONG("The Happy Wiggle", "meadow", 130, NOODLE, NOODLE_CH, [NOOD()], lead_col="#f03e8c", groove=True)

    # ================================================================ 4. cross: Tuck's block tower falls
    T("playroom",
      ("tuck", "I'm building the tallest tower. Slowly. Carefully.", "1f9f1"),
      ("pip", "Oops! I bumped it! Crash!", None, "bonk"),
      ("tuck", "Hmph! My tower! I feel CROSS! My face is hot!", FACES["cross"]))
    G("playroom", "momo", "How does Tuck feel?", F("cross", "happy", "sleepy"), 0, "bubbs", "Cross. Tuck feels cross. That's okay.")
    T("playroom",
      ("bubbs", "When we feel cross, we can count to ten. Let's count with Tuck!", None, "ask"),
      ("tuck", "One, two, three, four, five, six, seven, eight, nine, ten.", None),
      ("tuck", "Phew. I feel calmer now.", FACES["calm"]))
    T("playroom",
      ("pip", "I'm sorry I bumped your tower, Tuck.", "1f64f"),
      ("tuck", "That's okay, Pip. Let's build it again. Together.", "1f91d"))
    G("playroom", "pip", "How many blocks tall?", ["t:6", "t:3", "t:9"], 0, "tuck", "Six blocks. Six. Our best tower.", ("1f9f1", 6))
    copy_face("playroom", "tuck", "cross")
    SONG("When I'm Mad", "playroom", 104, MARY, MARY_CH,
         [feelmary("tuck", "mad", "count to ten", "1f9f1"), feelmary("all", "mad", "take a breath", "1f32c")],
         tr=4, lead_col="#e03131")

    # ================================================================ 5. calm: deep breaths
    T("meadow",
      ("momo", "Let's all take a deep breath! Smell the flower!", "1f338", "ask"),
      ("momo", "Now blow out the candle! Whoooo!", "1f56f"),
      ("bubbs", "Again! Smell the flower... blow the candle!", None, "ask"))
    G("meadow", "bubbs", "Which face is calm?", F("calm", "cross", "scared"), 0, "momo", "This one! Calm. Nice and relaxed.")
    SONG("Smell the Flower", "meadow", 84, TWINKLE, TWINKLE_CH,
         [dict(mode="twinkle", feat="1f338", lines=[("momo", "Smell the flow-er one two three"), ("all", "blow the can-dle out with me"),
                                                    ("momo", "breathe in breathe out nice and slow"), ("all", "now I feel all calm you know"),
                                                    ("all", "smell the flow-er one two three"), ("all", "blow the can-dle out with me")])],
         lead_col="#2f9e44", soft=True)

    # ================================================================ 6. scared: thunder
    T("pond",
      ("pip", "Boom! What was that noise?!", "1f329", "jump"),
      ("momo", "It's thunder. I feel scared. My ears go down.", FACES["scared"]),
      ("bubbs", "It's okay to feel scared. Let's hold hands.", "1f91d"))
    G("pond", "tuck", "How does Momo feel?", F("scared", "excited", "happy"), 0, "pip", "Scared. Momo feels scared. Let's hold her hand.")
    T("pond",
      ("tuck", "Thunder is loud, but it can't hurt us. We're safe under the tree.", "1f327"),
      ("momo", "Holding hands makes me feel brave!", "1f91d"),
      ("pip", "Look! The rain stopped! A rainbow!", "1f308", "jump"))
    G("pond", "momo", "How does Momo feel now?", F("happy", "scared", "cross"), 0, "bubbs", "Happy! Brave and happy! Hooray!")
    copy_face("pond", "pip", "scared")
    SONG("When I'm Scared", "pond", 104, MARY, MARY_CH,
         [feelmary("momo", "scared", "hold a hand", "1f91d"), feelmary("all", "scared", "hug my bear", "1f9f8")],
         tr=4, lead_col="#7048e8")
    SONG("Rain on the Pond", "pond", 104, MARY, MARY_CH,
         [dict(feat="1f327", lines=[("momo", "Rain is fall-ing on the pond"), ("all", "on the pond"), ("all", "on the pond"),
                                    ("momo", "rain is fall-ing on the pond and"), ("all", "splash-ing all a-round")]),
          dict(feat="1f308", lines=[("bubbs", "Now the sun is shin-ing bright"), ("all", "shin-ing bright"), ("all", "shin-ing bright"),
                                    ("bubbs", "now the sun is shin-ing bright and"), ("all", "here's a rain-bow too")])],
         tr=4, lead_col="#1c7ed6")

    # ================================================================ 7. shy: a new duckling
    T("pond",
      ("bubbs", "Look, a little duckling! She's hiding behind her mum.", "1f425"),
      ("pip", "She feels shy. Shy means a bit nervous with new friends.", FACES["shy"]),
      ("momo", "Let's be kind. Let's wave hello gently.", "1f44b"))
    G("pond", "pip", "Which face is shy?", F("shy", "cross", "excited"), 0, "momo", "This one. Shy. Pink cheeks. Let's be gentle.")
    T("pond",
      ("tuck", "Hello, little duckling. I'm Tuck. I'm shy sometimes too.", "1f44b"),
      ("pip", "Quack! She waved back! She wants to play!", "1f986", "jump"))
    copy_face("pond", "tuck", "shy")
    SONG("When I'm Shy", "pond", 104, MARY, MARY_CH,
         [feelmary("tuck", "shy", "wave hel-lo", "1f44b", "and make a new friend"), feelmary("all", "shy", "say hi there", "1f425", "and make a new friend")],
         tr=4, lead_col="#f08c00")
    SONG("Row Row Row to the Pond", "pond", 112, ROW, ROW_CH,
         [row("tuck", "to the pond", "if you see a big jump-y jump-y green-y frog", "don't for-get to hop", "1f438"),
          row("all", "to the pond", "if you see a lit-tle fluff-y yel-low duck-ling", "don't for-get to wave", "1f425")],
         lead_col="#2f9e44", groove=True)

    # ================================================================ feelings quiz 1
    T("rainbow", ("bubbs", "Feelings quiz! Look at the face! What's the feeling?", "1f600", "pop"))
    G("rainbow", "bubbs", "What feeling is this?", ["t:Happy", "t:Sad", "t:Sleepy"], 0, "pip", "Happy! A big smile! Happy!", (FACES["happy"], 1))
    G("rainbow", "momo", "What feeling is this?", ["t:Sad", "t:Happy", "t:Cross"], 0, "tuck", "Sad. A tear. Sad.", (FACES["sad"], 1))
    G("rainbow", "pip", "What feeling is this?", ["t:Cross", "t:Shy", "t:Happy"], 0, "momo", "Cross! A grumpy face! Cross!", (FACES["cross"], 1))
    G("rainbow", "tuck", "What feeling is this?", ["t:Scared", "t:Excited", "t:Calm"], 0, "bubbs", "Scared! A wobbly face! Scared!", (FACES["scared"], 1))

    # ================================================================ dance break
    T("meadow", ("momo", "Dance break! Shake out the feelings!", None, "jump"))
    SONG("Head, Shoulders, Knees and Toes", "meadow", 112, HEAD, HEAD_CH, [head("bubbs"), head()], lead_col="#2f9e44", groove=True)
    T("meadow", ("pip", "Faster!", None, "jump"))
    SONG("Head, Shoulders... Faster!", "meadow", 140, HEAD, HEAD_CH, [head("all")], lead_col="#e8590c", groove=True)

    # ================================================================ 8. surprise party for Bubbs
    T("playroom",
      ("momo", "Shh! We're planning a surprise party for Bubbs!", "1f382", "ask"),
      ("pip", "Balloons! Cake! Presents! I'm so excited!", "1f388", "jump"),
      ("tuck", "I'm in charge of the cake. And tasting the cake.", "1f382", "laugh"))
    G("playroom", "momo", "How many balloons for the party?", ["t:5", "t:8", "t:3"], 0, "pip", "Five balloons! Five! Pop pop!", ("1f388", 5))
    T("playroom",
      ("bubbs", "Hello? Why is it so quiet?", None, "ask"),
      ("pip", "SURPRISE!", "1f389", "pop"),
      ("bubbs", "Wow! A party for me? I feel surprised AND loved!", FACES["love"]))
    G("playroom", "pip", "How does Bubbs feel?", F("love", "cross", "scared"), 0, "momo", "Loved! Hearts! Bubbs feels loved!")
    SONG("The Balloon Song", "playroom", 104, MARY, MARY_CH,
         [balverse("bubbs", "Pip", "has got", "red", "#ff4d4d"), balverse("pip", "Mo-mo", "has", "blue", "#4dabf7"),
          balverse("momo", "Tuck", "has got", "green", "#51cf66")],
         tr=4, lead_col="#ae3ec9")
    G("playroom", "bubbs", "How many candles on the cake?", ["t:3", "t:6", "t:9"], 0, "tuck", "Three candles. Make a wish. Blow!", ("1f56f", 3))

    # ================================================================ 9. proud: Pip hops over the log
    T("forest",
      ("pip", "I want to hop over the big log, but it's tricky.", "1fab5"),
      ("pip", "I tried. I fell. I feel a bit sad and cross.", FACES["sad"]),
      ("momo", "Keep trying, Pip! Mistakes help us learn!", "1f91d"))
    T("forest",
      ("bubbs", "Ready? One, two, three... hop!", None, "ask"),
      ("pip", "I did it! I did it! I feel so PROUD!", FACES["proud"], "jump"))
    G("forest", "tuck", "How does Pip feel?", F("proud", "sad", "scared"), 0, "bubbs", "Proud! Pip feels proud! Well done, Pip!")
    copy_face("forest", "bubbs", "proud")
    T("forest", ("tuck", "What makes YOU feel proud? Tell a grown-up!", "1f3c6", "ask"))
    SONG("If You're Proud", "forest", 124, HAPPY, HAPPY_CH,
         [feelhappy("pip", "hap-py", "give a cheer", "clap", "jump", "1f3c6"), feelhappy("all", "sil-ly", "wig-gle round", "boing", "wiggle", "1f61c")],
         lead_col="#f08c00", groove=True)

    # ================================================================ 10. jealous? taking turns on the swing
    T("meadow",
      ("momo", "I want a turn on the swing! But Tuck has been on it forever.", "1f620"),
      ("tuck", "I'm swinging slowly. It takes a long time.", None, "laugh"),
      ("bubbs", "Let's take turns! Tuck, then Momo, then Pip, then me!", "1f91d"))
    G("meadow", "pip", "What's a fair way to share the swing?", ["t:Take turns", "t:Push", "t:Shout"], 0, "momo", "Take turns! Taking turns is fair!")
    T("meadow",
      ("tuck", "Your turn, Momo. Wheee. Slowly.", "1f91d"),
      ("momo", "Thank you, Tuck! Taking turns makes everyone happy!", FACES["happy"], "jump"))
    SONG("Take Turns with Friends", "meadow", 112, LONDON, LONDON_CH,
         [actverse("momo", "First it's your turn", "then it's mine", "clap"), actverse("tuck", "Shar-ing toys with", "all my friends", "sway"),
          actverse("all", "Tak-ing turns is", "fair and fun", "jump")],
         tr=3, lead_col="#f03e8c", groove=True)

    # ================================================================ 11. silly: funny faces
    T("picnic",
      ("tuck", "I put a strawberry on my nose. I'm a clown.", "1f353", "laugh"),
      ("pip", "Ha ha! Tuck is so silly! I feel giggly!", FACES["silly"], "laugh"))
    G("picnic", "bubbs", "Which face is silly?", F("silly", "sad", "calm"), 0, "pip", "This one! Silly! Tongue out! Ha ha!")
    copy_face("picnic", "momo", "silly")
    SONG("Make a Silly Face", "picnic", 112, LONDON, LONDON_CH,
         [actverse("pip", "Make a sil-ly", "face like me", "wiggle"), actverse("tuck", "Stick your tongue out", "wig-gle round", "wiggle"),
          actverse("all", "Make a hap-py", "face like me", "clap")],
         tr=3, lead_col="#f08c00", groove=True)

    # ================================================================ 12. animal feelings at the farm
    T("farm",
      ("bubbs", "Animals have feelings too! Let's visit the farm!", "1f42e"),
      ("momo", "The puppy is wagging her tail. She feels happy!", "1f436"),
      ("pip", "The kitten is hiding. Maybe she feels scared.", "1f431"))
    G("farm", "momo", "The puppy wags her tail. How does she feel?", F("happy", "sad", "cross"), 0, "tuck", "Happy. Wag wag. Happy.")
    G("farm", "pip", "The kitten is hiding. How does she feel?", F("scared", "excited", "silly"), 0, "momo", "Scared. Let's be quiet and gentle.")
    T("farm", ("tuck", "We're gentle and kind to animals.", "1f917"))
    SONG("Old MacDonald Had a Farm", "farm", 118, OLDMAC, OLDMAC_CH,
         [macverse("pip", "dog", "woof", "1f436"), macverse("momo", "cow", "moo", "1f42e"), macverse("all", "duck", "quack", "1f986")],
         lead_col="#2f9e44", groove=True)

    # ================================================================ 13. helping feels good
    T("road",
      ("pip", "Oh! An old turtle dropped her shopping. Apples everywhere!", "1f34e"),
      ("bubbs", "Let's help her pick them up!", "1f91d"),
      ("momo", "Helping makes my heart feel warm!", "1f9e1"))
    G("road", "bubbs", "How many apples did they pick up?", ["t:8", "t:4", "t:6"], 0, "tuck", "Eight apples. Eight. She said thank you.", ("1f34e", 8))
    G("road", "momo", "How does it feel to help?", F("happy", "cross", "scared"), 0, "pip", "Happy! Helping feels happy!")
    SONG("The Wheels on the Bus", "road", 126, WHEELS, WHEELS_CH,
         [busverse("bubbs", "wheels", "go", ("round", "and", "round")), busverse("pip", "friends", "say", ("thank", "you", "friend")),
          busverse("all", "kids", "go", ("help", "help", "help"))],
         lead_col="#f08c00", groove=True)

    # ================================================================ feelings quiz 2
    T("rainbow", ("momo", "Feelings quiz two! What would you do?", "1f914", "pop"))
    G("rainbow", "momo", "Your friend is sad. What can you do?", ["t:Hug", "t:Laugh", "t:Run"], 0, "bubbs", "Give a hug! Hugs help sad friends!")
    G("rainbow", "pip", "You feel cross. What can you do?", ["t:Count to 10", "t:Throw", "t:Shout"], 0, "tuck", "Count to ten. One, two, three... Calm.")
    G("rainbow", "bubbs", "You feel scared. What can you do?", ["t:Hold a hand", "t:Hide forever", "t:Cry alone"], 0, "momo", "Hold a hand! Friends make us brave!")
    G("rainbow", "tuck", "A new friend is shy. What can you do?", ["t:Wave hello", "t:Ignore", "t:Shout"], 0, "pip", "Wave hello! Be gentle and kind!")

    # ================================================================ 14. beach: excited & a sandcastle
    T("beach",
      ("pip", "The beach! I'm SO excited! Sandcastle time!", FACES["excited"], "jump"),
      ("momo", "A wave washed it away! Oh no!", "1f30a", "bonk"),
      ("tuck", "Waves are like that. Let's build another. Bigger.", "1f3f0"))
    G("beach", "bubbs", "How does Momo feel when the castle is gone?", F("sad", "happy", "silly"), 0, "pip", "Sad. But we can build again!")
    G("beach", "pip", "How many shells on the castle?", ["t:9", "t:4", "t:6"], 0, "momo", "Nine shells! Nine! So pretty!", ("1f41a", 9))
    SONG("Down in the Sea", "beach", 124, WHEELS, WHEELS_CH,
         [sea("pip", "crabs", ("snap", "snap", "snap"), "1f980"), sea("all", "fish", ("swish", "swish", "swish"), "1f41f")],
         lead_col="#1098ad", groove=True)

    # ================================================================ 15. missing someone
    T("sunset",
      ("tuck", "I miss my grandpa. He lives far away.", FACES["sad"]),
      ("bubbs", "Missing someone means you love them. Let's draw him a picture!", "1f58d"),
      ("tuck", "I drew a turtle with a big smile. That's him.", "1f422"))
    G("sunset", "momo", "What can Tuck do when he misses grandpa?", ["t:Draw a picture", "t:Shout", "t:Hide"], 0, "pip", "Draw a picture! Or call him!")
    SONG("When I'm Sad", "sunset", 100, MARY, MARY_CH,
         [feelmary("tuck", "sad", "draw a card", "1f58d"), feelmary("all", "sad", "call my nan", "1f4de")],
         tr=4, lead_col="#1c7ed6")

    # ================================================================ 16. monkeys (silly break)
    T("jungle", ("pip", "Silly monkey time! Jump jump jump!", "1f412", "jump"))
    SONG("Five Little Monkeys", "jungle", 124, MONKEYS, MONKEYS_CH, [monkeys(5, "Five"), monkeys(4, "Four"), monkeys(3, "Three")],
         lead_col="#f08c00", groove=True)
    G("jungle", "momo", "The monkey bumped his head. How does he feel?", F("sad", "excited", "proud"), 0, "bubbs", "Sad. Ouch. Let's get him an ice pack.")

    # ================================================================ 17. feelings train
    T("road", ("bubbs", "All aboard the feelings train! Choo choo!", "1f682", "jump"))
    SONG("The Feelings Train", "road", 126, WHEELS, WHEELS_CH,
         [train("pip", "kids", "go", "yay", FACES["happy"]), train("momo", "kids", "go", "boo", FACES["sad"]),
          train("tuck", "kids", "go", "grr", FACES["cross"]), train("all", "kids", "go", "wow", FACES["surprised"])],
         lead_col="#f08c00", groove=True)

    # ================================================================ 18. if you're ... song
    SONG("If You're Sleepy", "sunset", 108, HAPPY, HAPPY_CH,
         [feelhappy("momo", "an-gry", "stomp your feet", "stomp", "jump", FACES["cross"]),
          feelhappy("tuck", "sleep-y", "give a yawn", "slide", "sway", FACES["sleepy"])],
         lead_col="#7048e8")

    # ================================================================ 19. feelings mirror (participation)
    T("meadow",
      ("bubbs", "Mirror time! Copy my faces! Happy!", FACES["happy"], "ask"),
      ("pip", "Sad!", FACES["sad"], "ask"),
      ("tuck", "Cross. Grr.", FACES["cross"], "ask"),
      ("momo", "Surprised! Oh!", FACES["surprised"], "ask"),
      ("bubbs", "And back to happy! Great job, feelings friends!", FACES["happy"], "pop"))

    # ================================================================ 20. last dance
    T("seals", ("pip", "One last happy dance! Everybody up!", None, "jump"))
    SONG("The Happy Wiggle, Again!", "seals", 134, NOODLE, NOODLE_CH,
         [NOOD(), noodle("all", "Stomp like a di-no-saur", "stomp-y stomp-y *stomp *stomp", "flap like a lit-tle bird", "flap-py flap-py *tweet", ["1f996", "1f426"], "clap")],
         lead_col="#f03e8c", groove=True)

    # ================================================================ 22. frustrated: the tricky puzzle
    T("playroom",
      ("momo", "This puzzle piece won't fit! I tried and tried! Grr!", "1f9e9", "bonk"),
      ("bubbs", "That feeling is called frustrated. It's when something is tricky.", FACES["cross"]),
      ("pip", "Turn it around, Momo! Try the other way!", None, "ask"))
    G("playroom", "tuck", "What can Momo do when it's tricky?", ["t:Ask for help", "t:Throw it", "t:Give up"], 0, "bubbs", "Ask for help! Friends help friends!")
    T("playroom", ("momo", "Click! It fits! Thank you, Pip! I feel proud!", FACES["proud"], "jump"))
    G("playroom", "pip", "How many puzzle pieces?", ["t:6", "t:9", "t:3"], 0, "momo", "Six pieces! Six! A picture of a cat!", ("1f9e9", 6))
    SONG("Ask a Friend for Help", "playroom", 112, LONDON, LONDON_CH,
         [actverse("momo", "When it's trick-y", "ask for help", "clap"), actverse("pip", "Turn it ov-er", "try a-gain", "sway"),
          actverse("all", "Keep on try-ing", "don't give up", "jump")],
         tr=3, lead_col="#ae3ec9", groove=True)

    # ================================================================ 23. zoo feelings
    T("zoo",
      ("pip", "Zoo time! Let's guess how the animals feel!", "1f981", "jump"),
      ("tuck", "The lion is yawning. Very big yawn. Like me.", FACES["sleepy"], "laugh"),
      ("momo", "The monkey is swinging and giggling!", "1f412"))
    G("zoo", "bubbs", "The lion yawns. How does he feel?", F("sleepy", "excited", "scared"), 0, "pip", "Sleepy! Yawn! The lion is sleepy!")
    G("zoo", "momo", "The monkey giggles. How does he feel?", F("silly", "sad", "cross"), 0, "tuck", "Silly. Ooh ooh ah ah. Silly.")
    G("zoo", "pip", "How many baby elephants?", ["t:3", "t:7", "t:5"], 0, "bubbs", "Three baby elephants! Three! Toot toot!", ("1f418", 3))
    SONG("Bubbs and Friends Went to the Zoo", "zoo", 118, OLDMAC, OLDMAC_CH,
         [zoo("pip", "bear", "grr", "1f43b"), zoo("momo", "seal", "arf", "1f9ad")], lead_col="#e8590c", groove=True)

    # ================================================================ 24. cold penguins: a warm hug
    T("ice",
      ("pip", "Brrr! It's so cold! The little penguin is shivering!", "1f427", "ask"),
      ("bubbs", "Penguins huddle together to keep warm. A big penguin hug!", "1f917"),
      ("momo", "Let's do a penguin huddle too! Squeeze!", None, "jump"))
    G("ice", "tuck", "How do the penguins feel in the huddle?", F("happy", "cross", "scared"), 0, "momo", "Happy! Warm and happy! Huddle!")
    G("ice", "bubbs", "How many penguins in the huddle?", ["t:8", "t:4", "t:6"], 0, "pip", "Eight penguins! Eight! Waddle waddle!", ("1f427", 8))
    SONG("Ten Little Penguins", "ice", 120, TEN, TEN_CH, [tenverse("pip", "pen-guins", "brr", "1f427")], tr=5, lead_col="#1c7ed6", groove=True)

    # ================================================================ 25. shy octopus
    T("aquarium",
      ("momo", "Look! The octopus turned red and hid in the rock!", "1f419"),
      ("tuck", "Maybe he feels shy. I hide in my shell when I'm shy.", "1f422"),
      ("bubbs", "Let's be quiet and gentle. Hello, little octopus!", "1f44b"))
    G("aquarium", "pip", "How does the octopus feel?", F("shy", "excited", "cross"), 0, "momo", "Shy. Let's be gentle. Hello, octopus!")
    T("aquarium", ("pip", "He's coming out! He's waving all eight arms!", "1f419", "jump"))
    G("aquarium", "momo", "How many arms does an octopus have?", ["t:8", "t:4", "t:2"], 0, "tuck", "Eight arms. Eight. That's a lot of hugs.", ("1f419", 1))
    SONG("Down in the Sea", "aquarium", 124, WHEELS, WHEELS_CH,
         [sea("momo", "fish", ("blub", "blub", "blub"), "1f41f"), sea("all", "whales", ("splash", "splash", "splash"), "1f433")],
         lead_col="#1098ad", groove=True)

    # ================================================================ 26. happy birds sing
    T("aviary",
      ("pip", "Birds sing when they feel happy! Tweet tweet!", "1f426", "jump"),
      ("tuck", "I sing when I'm happy too. La. That's my song.", None, "laugh"),
      ("momo", "The parrot is copying us! Hello! Hello!", "1f99c"))
    G("aviary", "bubbs", "The birds are singing. How do they feel?", F("happy", "sad", "scared"), 0, "pip", "Happy! Tweet tweet! Happy birds!")
    SONG("If You're Happy, Flap Your Wings", "aviary", 126, HAPPY, HAPPY_CH,
         [happy("pip", "flap your wings", "tweet", "flap", "1f426"), happy("all", "stomp your feet", "stomp", "jump", "1f9b6")],
         lead_col="#f08c00", groove=True)

    # ================================================================ 27. kindness: a flower for Tuck
    T("meadow",
      ("momo", "Tuck looks a bit sad today. Let's pick him a flower!", "1f338"),
      ("tuck", "For me? Thank you, Momo. My heart feels warm.", FACES["love"]),
      ("bubbs", "Being kind makes two people happy! The giver AND the getter!", "1f9e1"))
    G("meadow", "pip", "How does Tuck feel now?", F("love", "cross", "scared"), 0, "momo", "Loved! Tuck feels loved!")
    G("meadow", "tuck", "How many flowers in the bunch?", ["t:5", "t:9", "t:2"], 0, "pip", "Five flowers! Five! So pretty!", ("1f338", 5))
    SONG("Be Kind to Your Friends", "meadow", 112, LONDON, LONDON_CH,
         [actverse("momo", "Give a hug to", "all your friends", "sway"), actverse("pip", "Share a flow-er", "say thank you", "clap")],
         tr=3, lead_col="#f03e8c", groove=True)

    # ================================================================ 28. excited kangaroos
    T("outback",
      ("pip", "The kangaroos are SO excited! Hop hop hop!", "1f998", "jump"),
      ("tuck", "There's a baby in the pocket. Peekaboo, baby!", "1f998"),
      ("bubbs", "Let's hop like kangaroos! Count the hops!", None, "ask"))
    G("outback", "momo", "How many hops?", ["t:10", "t:4", "t:7"], 0, "pip", "Ten hops! Ten! Boing boing boing!", ("1f998", 10))
    SONG("The Kangaroo Wiggle", "outback", 132, NOODLE, NOODLE_CH,
         [noodle("all", "Hop like a kan-ga-roo", "hop-py hop-py *boing *boing", "jump like a lit-tle frog", "jump-y jump-y *boing", ["1f998", "1f438"], "jump")],
         lead_col="#e8590c", groove=True)

    # ================================================================ 29. patient: waiting for slow Tuck
    T("reptile",
      ("pip", "Hurry up, Tuck! We want to see the snakes!", None, "ask"),
      ("tuck", "I'm coming. Slowly. Turtles take their time.", "1f422"),
      ("bubbs", "Waiting is hard! When we wait nicely, we are being patient.", FACES["calm"]))
    G("reptile", "momo", "What can we do while we wait?", ["t:Sing a song", "t:Shout", "t:Stomp"], 0, "pip", "Sing a song! Waiting is easier with a song!")
    T("reptile", ("tuck", "I'm here! Thank you for waiting, friends.", FACES["happy"]))
    G("reptile", "bubbs", "How many lizards on the rock?", ["t:4", "t:8", "t:2"], 0, "tuck", "Four lizards. Four. Sunbathing. Like me.", ("1f98e", 4))
    SONG("The Feelings Train Goes On", "reptile", 126, WHEELS, WHEELS_CH,
         [train("tuck", "kids", "go", "hiss", "1f40d"), train("all", "kids", "go", "chomp", "1f40a")],
         lead_col="#2f9e44", groove=True)

    # ================================================================ 30. scared of the dark: a nightlight
    T("night",
      ("pip", "It's dark in my room. I feel a little bit scared.", FACES["scared"]),
      ("momo", "Let's turn on your nightlight! Click!", "1f56f"),
      ("bubbs", "And cuddle your teddy. You're safe and cosy.", "1f9f8"))
    G("night", "tuck", "How does Pip feel with her nightlight?", F("calm", "scared", "cross"), 0, "momo", "Calm. Safe and calm. Goodnight, Pip!")
    SONG("When I'm Scared at Night", "night", 96, MARY, MARY_CH,
         [feelmary("pip", "scared", "use my light", "1f56f"), feelmary("all", "scared", "hug my bear", "1f9f8")],
         tr=4, lead_col="#7048e8", soft=True)

    # ================================================================ 31. feelings quiz 3
    T("rainbow", ("bubbs", "Feelings quiz three! How would YOU feel?", "1f914", "pop"))
    G("rainbow", "pip", "You get a present! How do you feel?", F("excited", "sad", "scared"), 0, "momo", "Excited! A present! Hooray!")
    G("rainbow", "momo", "Your balloon pops! How do you feel?", F("surprised", "sleepy", "calm"), 0, "tuck", "Surprised. Pop! Oh!")
    G("rainbow", "tuck", "It's bedtime! How do you feel?", F("sleepy", "excited", "cross"), 0, "bubbs", "Sleepy! Yawn! Sleepy!")
    G("rainbow", "bubbs", "You hug your friend! How do you feel?", F("love", "cross", "scared"), 0, "pip", "Loved! Hugs make us feel loved!")

    # ================================================================ 32. farm again: Old MacDonald
    T("farm",
      ("tuck", "The piglet is rolling in the mud. Very happy pig.", "1f437", "laugh"),
      ("pip", "Silly piggy! Oink oink!", "1f437", "jump"))
    G("farm", "momo", "How many piglets in the mud?", ["t:5", "t:2", "t:8"], 0, "tuck", "Five muddy piglets. Five. Oink.", ("1f437", 5))
    SONG("Old MacDonald, More Animals!", "farm", 120, OLDMAC, OLDMAC_CH,
         [macverse("tuck", "pig", "oink", "1f437"), macverse("momo", "sheep", "baa", "1f411")], lead_col="#2f9e44", groove=True)

    # ================================================================ 33. feelings freeze dance
    T("meadow",
      ("bubbs", "Feelings freeze dance! Dance, and when the music stops, make the face!", None, "jump"))
    SONG("Feelings Freeze Dance", "meadow", 134, NOODLE, NOODLE_CH, [NOOD()], lead_col="#f03e8c", groove=True)
    copy_face("meadow", "pip", "happy")
    copy_face("meadow", "tuck", "surprised")
    copy_face("meadow", "momo", "silly")

    # ================================================================ 34. monkeys finish
    T("jungle", ("pip", "Back to the monkeys! Two more!", "1f412", "jump"))
    SONG("Five Little Monkeys, The End!", "jungle", 126, MONKEYS, MONKEYS_CH, [monkeys(2, "Two"), monkeys(1, "One")], lead_col="#f08c00", groove=True)
    T("jungle", ("momo", "All the monkeys are resting now. They feel calm.", FACES["calm"]))

    # ================================================================ 35. bus of feelings
    T("road", ("tuck", "All aboard the bus. Beep beep.", "1f68c"))
    SONG("The Wheels on the Bus, Feelings!", "road", 126, WHEELS, WHEELS_CH,
         [busverse("pip", "kids", "go", ("ha", "ha", "ha")), busverse("momo", "dogs", "go", ("woof", "woof", "woof"), "1f436"),
          busverse("all", "friends", "go", ("hug", "hug", "hug"), "1f917")],
         lead_col="#f08c00", groove=True)

    # ================================================================ 36. feeling small: the tall giraffe
    T("savanna",
      ("pip", "The giraffe is SO tall. I feel tiny.", "1f992"),
      ("bubbs", "Little friends can do big things! You're the best at bouncing, Pip!", None, "jump"),
      ("pip", "Bounce! Bounce! I feel proud of being me!", FACES["proud"], "jump"))
    G("savanna", "momo", "How does Pip feel now?", F("proud", "sad", "scared"), 0, "tuck", "Proud. Small and proud. Like me.")
    G("savanna", "tuck", "How many zebras?", ["t:6", "t:3", "t:9"], 0, "pip", "Six zebras! Six! Stripy!", ("1f993", 6))
    SONG("Head, Shoulders... SUPER Fast!", "savanna", 150, HEAD, HEAD_CH, [head("all")], lead_col="#e8590c", groove=True)

    # ================================================================ 37. lost in the forest: stay put and call
    T("forest",
      ("momo", "Oh no. Where are my friends? I can't see them. I feel scared.", FACES["scared"]),
      ("bubbs", "If you get lost, stay where you are and call out loud!", None, "ask"),
      ("momo", "Bubbs! Pip! Tuck! I'm here!", None, "ask"),
      ("pip", "We hear you, Momo! Here we come!", None, "jump"))
    G("forest", "bubbs", "If you get lost, what do you do?", ["t:Stay and call", "t:Run away", "t:Hide"], 0, "tuck", "Stay where you are and call. Good job, Momo.")
    SONG("Where Is Momo?", "forest", 108, FRERE, FRERE_CH, [where("momo", "Mo-mo")], lead_col="#f03e8c")

    # ================================================================ 38. excited seals
    T("seals",
      ("tuck", "The seals are clapping. They're excited about fish.", "1f9ad", "laugh"),
      ("pip", "Arf arf! Clap clap! Let's clap like seals!", None, "jump"))
    G("seals", "momo", "The seals clap. How do they feel?", F("excited", "sad", "sleepy"), 0, "bubbs", "Excited! Arf arf! Clap clap!")
    G("seals", "pip", "How many fish for the seals?", ["t:7", "t:2", "t:5"], 0, "tuck", "Seven fish. Seven. Yum yum.", ("1f41f", 7))
    SONG("If You're Happy, Tap Your Nose", "seals", 126, HAPPY, HAPPY_CH,
         [happy("pip", "tap your nose", "pop", "reach", "1f443"), happy("all", "shout hoo-ray", "clap", "jump", "1f389")], lead_col="#1098ad", groove=True)

    # ================================================================ 39. sharing the bucket at the beach
    T("beach",
      ("pip", "I want the bucket! No, I want it!", "1faa3", "ask"),
      ("momo", "Me too! Hmph!", FACES["cross"]),
      ("bubbs", "Let's share! Pip fills it, Momo pours it! Teamwork!", "1f91d"))
    G("beach", "tuck", "How can they both play with one bucket?", ["t:Share", "t:Grab", "t:Cry"], 0, "pip", "Share! Sharing is fun!")
    T("beach", ("momo", "Look! Our sandcastle is the biggest ever!", "1f3f0", "jump"))
    SONG("Share with a Friend", "beach", 112, LONDON, LONDON_CH,
         [actverse("pip", "Share your buck-et", "with a friend", "clap"), actverse("momo", "Fill it pour it", "build a castle", "sway")],
         tr=3, lead_col="#1098ad", groove=True)

    # ================================================================ 40. thankful at sunset
    T("sunset",
      ("bubbs", "What made you happy today? I loved our picnic!", FACES["happy"]),
      ("momo", "I loved Tuck's strawberry nose!", "1f353", "laugh"),
      ("tuck", "I loved my friends waiting for me.", "1f9e1"),
      ("pip", "I loved hopping over the log! Tell a grown-up what made YOU happy!", None, "ask"))
    SONG("Smell the Flower, Goodnight", "sunset", 84, TWINKLE, TWINKLE_CH,
         [dict(mode="twinkle", feat="1f338", lines=[("momo", "Smell the flow-er one two three"), ("all", "blow the can-dle out with me"),
                                                    ("momo", "breathe in breathe out nice and slow"), ("all", "now I feel all calm you know"),
                                                    ("all", "smell the flow-er one two three"), ("all", "blow the can-dle out with me")])],
         lead_col="#2f9e44", soft=True)

    # ================================================================ 41. losing a game: good game!
    T("playroom",
      ("pip", "I won the race! Yay!", "1f3c6", "jump"),
      ("tuck", "I came last. Again. I feel disappointed.", FACES["sad"]),
      ("bubbs", "Winning is fun, but playing together is the best part!", "1f91d"),
      ("pip", "Good game, Tuck! High five!", "1f590", "pop"))
    G("playroom", "momo", "What do we say after a game?", ["t:Good game!", "t:Ha ha!", "t:Go away!"], 0, "tuck", "Good game. High five. I feel better now.")
    G("playroom", "bubbs", "How many friends in the race?", ["t:4", "t:2", "t:8"], 0, "pip", "Four friends! Four! Ready, set, go!", ("1f3c3", 4))
    SONG("Win or Lose", "playroom", 112, LONDON, LONDON_CH,
         [actverse("pip", "Win or lose it", "still is fun", "clap"), actverse("tuck", "Say good game and", "give high five", "jump")],
         tr=3, lead_col="#f08c00", groove=True)

    # ================================================================ 42. froggy pond counting
    T("pond",
      ("momo", "The frogs are jumping in the puddles! They look so happy!", "1f438", "jump"),
      ("tuck", "Rain makes frogs happy. Rain makes me sleepy.", FACES["sleepy"], "laugh"))
    G("pond", "pip", "How many frogs on the lily pad?", ["t:9", "t:5", "t:3"], 0, "momo", "Nine frogs! Nine! Ribbit ribbit!", ("1f438", 9))
    SONG("Ten Little Froggies", "pond", 122, TEN, TEN_CH, [tenverse("momo", "frog-gies", "hop", "1f438")], tr=5, lead_col="#2f9e44", groove=True)

    # ================================================================ 43. calling grandpa: glad
    T("road",
      ("tuck", "I'm calling Grandpa Turtle! Ring ring!", "1f4de"),
      ("tuck", "Hello, Grandpa! I made you a picture! He's happy! I'm glad!", FACES["happy"], "jump"),
      ("momo", "Talking to someone you love makes you feel glad!", "1f9e1"))
    G("road", "pip", "How does Tuck feel talking to Grandpa?", F("happy", "cross", "scared"), 0, "bubbs", "Happy! Glad and happy!")
    SONG("When I'm Glad", "road", 104, MARY, MARY_CH,
         [feelmary("tuck", "glad", "sing a song", "1f3b6", "and dance all a-round"), feelmary("all", "glad", "jump up high", "1f389", "and dance all a-round")],
         tr=4, lead_col="#f08c00")

    # ================================================================ 21. sleepy: goodbye
    T("sunset",
      ("momo", "What a day of big feelings! Surprised, sad, cross, scared, shy, proud...", "1f305"),
      ("tuck", "All feelings are okay. Even the big ones.", "1f917"),
      ("bubbs", "And now I feel... sleepy. Yawn.", FACES["sleepy"]))
    G("sunset", "pip", "Which face is sleepy?", F("sleepy", "excited", "cross"), 0, "momo", "Sleepy. Yawn. Time for bed.")
    T("night", ("pip", "Let's take one more calm breath. Smell the flower... blow the candle.", "1f338", "ask"))
    SONG("Goodbye, Feelings Friends!", "sunset", 100, FRERE, FRERE_CH,
         [dict(lines=[("all", "Good-bye good-bye"), ("all", "good-bye good-bye"), ("all", "big feel-ings"), ("all", "are o-kay"),
                      ("pip+momo", "thank you for the shar-ing"), ("bubbs+tuck", "thank you for the car-ing"), ("all", "bye bye bye"), ("all", "bye bye bye")],
               move="sway", feat=["1f917", "1f44b"])],
         lead_col="#f08c00")
    SONG("Twinkle, Twinkle, Little Star", "night", 88, TWINKLE, TWINKLE_CH,
         [dict(mode="twinkle", lines=[("all", "Twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are"), ("all", "up a-bove the world so high"),
                                       ("all", "like a dia-mond in the sky"), ("all", "twin-kle twin-kle lit-tle star"), ("all", "how I won-der what you are")])],
         lead_col="#7048e8", soft=True)
    S.append(show.Card("night", "See You Next Time!", "More Bubbs & Friends adventures coming soon",
                       ("bubbs", "Bye bye! See you next time on Bubbs and Friends!")))
    return bfx.same_place_cuts(list(S))
