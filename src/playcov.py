"""Tall covers for the "Play with Bubbs" quiz shorts (the channel's best-performing Instagram format).
Same look as covers/play-N.png: warm bubbly background, big question mark card, three emoji, episode pill, title."""
import random
from PIL import Image, ImageDraw, ImageFilter
import render as R, brand, chars, show


def bg():
    im = Image.new("RGB", (1080, 1920))
    d = ImageDraw.Draw(im)
    for y in range(1920):
        k = y / 1919
        d.line([(0, y), (1080, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip((255, 236, 170), (255, 196, 110))))
    ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    rnd = random.Random(7)
    for _ in range(26):
        x, y, r = rnd.randint(0, 1080), rnd.randint(0, 1920), rnd.randint(30, 110)
        od.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rnd.randint(40, 90)))
    ov = ov.filter(ImageFilter.GaussianBlur(4))
    im = im.convert("RGBA")
    im.alpha_composite(ov)
    hill = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    ImageDraw.Draw(hill).ellipse([-500, 1700, 1580, 2700], fill=(124, 207, 90, 255))
    im.alpha_composite(hill)
    return im


def cover(n, title, emojis, qcol, out):
    f = bg()
    R.put(f, brand.lockup(110), 540, 150, 520)
    R.put(f, R.text("Play with Bubbs", 110, "#ffffff", R.rgb("#ff7a00"), 14, max_w=980), 540, 330)
    card = Image.new("RGBA", (860, 860), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle([0, 0, 859, 859], 70, fill=(255, 255, 255, 255))
    f.alpha_composite(card, (110, 480))
    R.put(f, R.text("?", 760, qcol, R.rgb("#5c3c00") if qcol == "#ff8c1a" else R.rgb("#3a2a80"), 26), 540, 820)
    for i, e in enumerate(emojis[:3]):
        R.put(f, R.emoji(e), 300 + i * 240, 1150, 210, (-8, 0, 8)[i])
    R.put(f, show.pill(480, 130, "#ff4d8d"), 540, 1470, 480)
    R.put(f, R.text(f"Episode {n}", 78, "#ffffff", max_w=440), 540, 1466)
    R.put(f, R.text(title, 104, "#3d4bd8", "#ffffff", 12, max_w=1000), 540, 1650)
    R.put(f, chars.sprite("bubbs", mouth=2, blink=0, arms=1), 175, 1760, 230, -6)
    f.convert("RGB").save(out, quality=92)


if __name__ == "__main__":
    cover(99, "Find the colour!", ["1f308", "1f353", "1f438"], "#ff8c1a", "/tmp/claude-0/s/931036213999/playtest.jpg")
