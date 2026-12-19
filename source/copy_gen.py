"""Write titles, descriptions, chapters and tags for the topic videos and shorts -> out/final/upload-copy.md"""
import os, re, topics
from config import BUILD, OUT
V = {
 "alphabet": ("Learn the ABC | Alphabet A to Z for Toddlers | 1 Hour | Brainy Bubbs",
   "Learn every letter from A to Z with Bubbs! Each letter comes with words and pictures (A is for apple, B is for ball), then little ones say the alphabet together, name the letter, and find the picture that starts with each letter.",
   "abc, alphabet for toddlers, learn letters, a to z, abc song for kids, phonics for toddlers, preschool learning, letters for babies"),
 "colours": ("Learn Colours for Toddlers | Red, Blue, Yellow and More | 1 Hour | Brainy Bubbs",
   "Learn ten colours with Bubbs: red, orange, yellow, green, blue, purple, pink, brown, black and white. See each colour on real things, name the colour, mix colours together, find the colour and count colourful objects.",
   "colours for toddlers, colors for kids, learn colours, colour mixing for kids, rainbow colours, preschool learning, baby learning video"),
 "shapes": ("Learn Shapes for Toddlers | Circle, Square, Triangle and More | 1 Hour | Brainy Bubbs",
   "Learn ten shapes with Bubbs: circle, square, triangle, rectangle, star, heart, oval, diamond, pentagon and hexagon. Spot shapes in everyday things, count the sides, name the shape and find the right one.",
   "shapes for toddlers, learn shapes, circle square triangle, shapes for kids, count the sides, preschool learning, baby learning video"),
 "animals": ("Animals for Toddlers | Animal Names and Sounds | Farm, Wild and Sea | 1 Hour | Brainy Bubbs",
   "Meet thirty animal friends with Bubbs! Learn animal names, sounds and fun facts on the farm, in the wild and by the water, then guess who says moo, find the right animal and count along.",
   "animals for toddlers, animal sounds, farm animals for kids, wild animals, sea animals, learn animal names, preschool learning"),
 "days": ("Days of the Week and Months of the Year for Kids | 1 Hour | Brainy Bubbs",
   "Learn the seven days of the week and the twelve months of the year with Bubbs. Say them in order, hear what we do on each day, and answer: what day comes next?",
   "days of the week, months of the year, days of the week for kids, calendar for kids, learn the days, preschool learning, toddler learning video"),
}
LEARN = {
 "alphabet": ["All 26 letters, upper case and lower case", "Three words and pictures for every letter", "Saying the alphabet in order, in small groups and all the way from A to Z", "Naming a letter when they see it", "Hearing which word starts with each letter"],
 "colours": ["Ten colour names: red, orange, yellow, green, blue, purple, pink, brown, black and white", "Spotting each colour on everyday things", "What happens when two colours are mixed", "Picking the right colour out of three", "Counting colourful objects up to nine"],
 "shapes": ["Ten shape names, from circle and square to pentagon and hexagon", "Finding shapes in everyday things like a cookie, a door and a kite", "Counting the sides of a shape", "Naming a shape when they see it", "Picking the right shape out of three"],
 "animals": ["Thirty animal names across the farm, the wild and the water", "The sound or special feature of each animal", "A simple fact about each one", "Guessing the animal from a clue", "Picking the right animal out of three"],
 "days": ["The seven days of the week in order", "The twelve months of the year in order", "Which day or month comes next, and which comes before", "Weekdays and the weekend", "Counting seven days in a week"],
}
S = {
 "abc-a-b": "A is for apple, B is for ball! Learn the letters A and B with Bubbs.", "abc-what-letter": "What letter is this? Shout it out before Bubbs does!",
 "abc-starts-with": "Which picture starts with the letter? Point to it!", "abc-c-d": "C is for cat, D is for dog! Learn the letters C and D.",
 "colours-red-orange": "Red and orange! See the colours on real things.", "colours-what-colour": "What colour is this? Say it out loud!",
 "colours-mixing": "What happens when we mix two colours? Watch and see!", "colours-find-it": "Can you find the colour? Point to it!",
 "shapes-circle-square": "Circle and square! Spot the shapes around you.", "shapes-what-shape": "What shape is this? Say it out loud!",
 "shapes-count-sides": "How many sides? Count them with Bubbs!", "shapes-find-it": "Can you find the shape? Point to it!",
 "animals-cow-pig": "Moo! Oink! Meet the animals on the farm.", "animals-who-is-it": "Who says moo? Guess the animal!",
 "animals-find-it": "Can you find the animal? Point to it!", "animals-lion-elephant": "Roar! Meet the animals in the wild.",
 "days-monday-tuesday": "Monday and Tuesday! Learn the days of the week.", "days-what-comes-next": "What day comes next? Say it with Bubbs!",
 "days-months": "January and February! Learn the months of the year.", "days-weekend": "Saturday and Sunday! It's the weekend.",
}
out = ["# Brainy Bubbs — upload text for the topic videos\n",
       "For every video: Audience = **Yes, it's made for kids**. Category = **Education**. Language = English.\n"]
for t, (title, desc, tags) in V.items():
    tp = topics.TOPICS[t]
    out += [f"\n## {tp['slug']}  (file: brainy-bubbs-{tp['slug']}.mp4)\n", f"**Title:** {title}\n", "**Description:**\n", "```", desc, "",
            "What your child will learn:"] + ["- " + x for x in LEARN[t]] + ["",
            "How to watch together: pause on the question scenes and let your child answer first, then cheer when Bubbs gives the answer. Saying the words out loud together is where the learning happens.", "",
            "Made for babies, toddlers and preschoolers (ages 1 to 5). Gentle pace, clear voice, bright pictures and lots of repetition so little ones can join in. No ads inside the video, no scary scenes, no fast cuts.", ""]
    p = f"{BUILD}/plan_{t}.txt"
    if os.path.exists(p):
        out.append("Chapters:"); out.append("0:00 Hello from Bubbs!")
        last = 0
        for ln in open(p):
            m = re.match(r"\s*\d+\s+(\d+):(\d\d)\s+[\d.]+ \* say\s+(.*)", ln)
            if m:
                sec = int(m[1]) * 60 + int(m[2])
                if sec - last >= 30:
                    out.append(f"{m[1]}:{m[2]} {m[3].strip()}"); last = sec
    out += ["", "Subscribe to Brainy Bubbs for a new learning video every day!", "```", f"**Tags:** {tags}, brainy bubbs\n",
            f"**Thumbnail:** thumbnails/{tp['slug']}.png\n"]
out.append("\n## Shorts / Reels captions\n")
for k, v in S.items():
    out.append(f"- **{k}.mp4** — {v} #BrainyBubbs #ToddlerLearning #LearnWithMe #Shorts")
import glob, os, re as _re
SUBJ = {"abc": ("letters", "#ABC #Alphabet"), "colours": ("colours", "#Colours #LearnColours"), "shapes": ("shapes", "#Shapes #LearnShapes"),
        "animals": ("animals", "#Animals #AnimalSounds"), "days": ("days and months", "#DaysOfTheWeek #Months")}
KINDS = {"show": "Learn two more {s} with Bubbs! Say each one out loud together.",
         "quiz": "Quiz time! Can your little one name the {s} before Bubbs does?",
         "pick": "Which one is it? Point to the right answer, then see if you were right!",
         "mix": "What happens when two colours mix? Guess first, then watch!",
         "sides": "How many sides? Count them together with Bubbs!"}
for f in sorted(glob.glob(f"{OUT}/final/shorts/*.mp4")):
    k = os.path.basename(f)[:-4]
    m = _re.match(r"(\w+)-(show|quiz|pick|mix|sides)-\d\d$", k)
    if m and m[1] in SUBJ:
        out.append(f"- **{k}.mp4** — {KINDS[m[2]].format(s=SUBJ[m[1]][0])} {SUBJ[m[1]][1]} #BrainyBubbs #ToddlerLearning #Shorts")
open(f"{OUT}/final/upload-copy.md", "w").write("\n".join(out) + "\n")
print("ok")
