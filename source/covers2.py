"""Covers for the single-topic shorts (1080x1920) and Bubbs & Friends song clips (1280x720)."""
import os, random, subprocess, sys, io
from PIL import Image, ImageDraw, ImageFilter
import render as R, brand

REPO = "/home/user/brainy-bubbs-videos"
W, H = 1080, 1920
TOPIC = {  # prefix -> (series, sky top, sky bottom)
    "count": ("Count with Bubbs", "#ffd36e", "#fff6d9"),
    "abc": ("ABC with Bubbs", "#7cc8ff", "#e3f6ff"),
    "colours": ("Colours with Bubbs", "#ffb3d1", "#fff1c9"),
    "shapes": ("Shapes with Bubbs", "#b9a4ff", "#d9f7ff"),
    "animals": ("Animals with Bubbs", "#9be38b", "#f3ffe0"),
    "days": ("Days with Bubbs", "#ffb36b", "#ffe9c9"),
}
LABEL = {
    "1-count-1-to-5": "Count 1 to 5!", "2-how-many": "How many?", "3-count-by-tens": "Count by tens!",
    "4-count-to-10-rhythm": "Count to 10!", "abc-a-b": "A and B!", "abc-c-d": "C and D!",
    "abc-starts-with": "Starts with...?", "abc-what-letter": "What letter?", "animals-cow-pig": "Cow and pig!",
    "animals-find-it": "Find the animal!", "animals-lion-elephant": "Lion and elephant!",
    "animals-who-is-it": "Who is it?", "colours-find-it": "Find the colour!", "colours-mixing": "Mix the colours!",
    "colours-red-orange": "Red and orange!", "colours-what-colour": "What colour?",
    "days-monday-tuesday": "Monday, Tuesday!", "days-months": "The months!", "days-weekend": "The weekend!",
    "days-what-comes-next": "What comes next?", "shapes-circle-square": "Circle and square!",
    "shapes-count-sides": "Count the sides!", "shapes-find-it": "Find the shape!", "shapes-what-shape": "What shape?",
}
KIND = {"show": {"abc": "Learn letters!", "animals": "Meet the animals!", "colours": "Learn colours!",
                 "shapes": "Learn shapes!", "days": "Days of the week!"},
        "quiz": {"abc": "What letter?", "animals": "Who is it?", "colours": "What colour?", "shapes": "What shape?",
                 "days": "What comes next?"},
        "pick": {"abc": "Which one starts with it?", "animals": "Find the animal!", "colours": "Find the colour!",
                 "shapes": "Find the shape!"},
        "sides": {"shapes": "Count the sides!"}}


def label(name):
    if name in LABEL:
        return LABEL[name]
    topic, kind, *_ = name.split("-")
    return KIND[kind][topic]


def topic_of(name):
    return "count" if name[0].isdigit() else name.split("-")[0]


def frame_at(path, frac=0.45):
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))
    png = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", f"{dur * frac:.2f}", "-i", path, "-frames:v", "1",
                                   "-f", "image2pipe", "-vcodec", "png", "-"])
    return Image.open(io.BytesIO(png)).convert("RGB")


def sky(w, h, top, bot, seed):
    random.seed(seed)
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    a, b = R.rgb(top), R.rgb(bot)
    for y in range(h):
        k = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3)) + (255,))
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for _ in range(int(26 * w * h / (W * H)) + 8):
        r = random.randint(30, 110); x = random.randint(0, w); y = random.randint(0, h)
        od.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, random.randint(40, 90)))
    im.alpha_composite(ov)
    return im


def rounded(img, r):
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, img.width - 1, img.height - 1], r, fill=255)
    out = img.convert("RGBA"); out.putalpha(m)
    return out


def short_cover(name):
    t = topic_of(name)
    series, top, bot = TOPIC[t]
    im = sky(W, H, top, bot, name)
    d = ImageDraw.Draw(im)
    d.ellipse([-300, H - 330, W + 300, H + 500], fill=(126, 211, 106, 255))
    fr = frame_at(f"{REPO}/shorts/{name}.mp4")
    pic = fr.crop((20, 945, 1060, 1752))          # the lesson board of the vertical short
    pic = pic.resize((900, int(900 * pic.height / pic.width)), Image.LANCZOS)
    cx, cy = W // 2, 900
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([cx - 470, cy - pic.height // 2 - 20 + 18, cx + 470, cy + pic.height // 2 + 20 + 18], 80, fill=(40, 60, 120, 90))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([cx - 470, cy - pic.height // 2 - 20, cx + 470, cy + pic.height // 2 + 20], 80, fill=(255, 255, 255, 255))
    p = rounded(pic, 60)
    im.alpha_composite(p, (cx - p.width // 2, cy - p.height // 2))
    lk = brand.lockup(120).get(640)
    im.alpha_composite(lk, (cx - lk.width // 2, 150 - lk.height // 2))
    s = R.text(series, 110, "#ffffff", R.rgb("#ff7a1a"), 12, max_w=980)
    im.alpha_composite(s.img, (cx - s.img.width // 2, 270))
    l = R.text(label(name), 130, "#3d4bd8", R.rgb("#ffffff"), 14, max_w=900)
    im.alpha_composite(l.img, (cx - l.img.width // 2, 1450))
    m = brand.mascot(512).get(260, 10)
    im.alpha_composite(m, (150 - m.width // 2, 1750 - m.height // 2))
    os.makedirs(f"{REPO}/covers/shorts", exist_ok=True)
    im.convert("RGB").save(f"{REPO}/covers/shorts/{name}.png", optimize=True)


SONGS = {
    "hello-song": ("The Hello Song", "1f44b"), "old-macdonald": ("Old MacDonald", "1f404"),
    "mary-had-a-little-lamb": ("Mary Had a Little Lamb", "1f411"), "wheels-on-the-bus": ("Wheels on the Bus", "1f68c"),
    "ten-little-duckies": ("Ten Little Duckies", "1f986"), "balloon-song": ("The Balloon Song", "1f388"),
    "clap-and-stomp": ("Clap and Stomp", "1f44f"), "abc-song": ("The ABC Song", "1f524"),
    "twinkle-twinkle": ("Twinkle Twinkle", "2b50"),
}


def song_cover(key):
    import chars, show
    title, emo = SONGS[key]
    night = key == "twinkle-twinkle"
    f = show.bg("night" if night else "meadow").copy().convert("RGBA")
    cast = [("pip", 330, 690, 330), ("bubbs", 760, 640, 470), ("momo", 1180, 680, 360), ("tuck", 1600, 730, 330)]
    for i, (who, x, y, w) in enumerate(cast):
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, [-6, 0, 5, -4][i])
    R.put(f, R.emoji(emo), 1690, 260, 300, 10)
    t = R.text(title, 190, "#ffffff", R.rgb("#ff4d8d"), 20, max_w=1500)
    R.put(f, t, 900, 940)
    R.put(f, brand.lockup(120), 300, 110, 480)
    s = R.text("Bubbs & Friends", 90, "#ffffff", R.rgb("#3d4bd8"), 12, max_w=900)
    R.put(f, s, 1460, 110)
    os.makedirs(f"{REPO}/covers/songs", exist_ok=True)
    f.convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{REPO}/covers/songs/bubbs-and-friends-{key}.jpg", quality=92)


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(n[:-4] for n in os.listdir(f"{REPO}/shorts"))
    for n in names:
        if n in SONGS:
            song_cover(n)
        else:
            short_cover(n)
        print(n, flush=True)
