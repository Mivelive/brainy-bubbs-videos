"""Tall 1080x1920 covers for Instagram/TikTok. Key content sits inside the centre 3:4 area (y 240-1680) that profile grids show."""
from PIL import Image, ImageFilter, ImageDraw
import render as R, brand, chars, show

def vbg(bgn):
    f = show.bg(bgn).copy().convert("RGBA"); w, h = f.size; cw = int(h * 1080 / 1920)
    return f.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h)).resize((1080, 1920), Image.LANCZOS)

def song_tall(title, emo, bgn, out, series="Bubbs & Friends"):
    f = vbg(bgn)
    R.put(f, brand.lockup(120), 540, 330, 520)
    R.put(f, show.pill(760, 130), 540, 470, 760)
    R.put(f, R.text(series, 72, "#ffffff", R.rgb("#3d4bd8"), 10, max_w=680), 540, 468)
    R.put(f, R.emoji(emo), 540, 680, 260, 8)
    for who, x, y, w, a in [("pip", 250, 1020, 300, -6), ("bubbs", 540, 980, 400, 0), ("momo", 830, 1020, 320, 5)]:
        R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, y, w, a)
    R.put(f, chars.sprite("tuck", mouth=2, blink=0, arms=1), 540, 1190, 220, -4)
    words = title.split()
    if len(title) > 18 and len(words) > 1:
        best = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
        lines = [" ".join(words[:best]), " ".join(words[best:])]
        R.put(f, show.pill(1040, 340), 540, 1490, 1040)
        for j, ln in enumerate(lines):
            R.put(f, R.text(ln, 108, "#ffffff", R.rgb("#ff4d8d"), 16, max_w=960), 540, 1430 + j * 120)
    else:
        R.put(f, show.pill(1040, 280), 540, 1490, 1040)
        R.put(f, R.text(title, 110, "#ffffff", R.rgb("#ff4d8d"), 16, max_w=960), 540, 1490)
    f.convert("RGB").save(out, quality=92)

def from_wide(src, out):
    w = Image.open(src).convert("RGB")
    bg = w.resize((int(w.width * 1920 / w.height), 1920), Image.LANCZOS)
    x = (bg.width - 1080) // 2
    bg = bg.crop((x, 0, x + 1080, 1920)).filter(ImageFilter.GaussianBlur(28)).convert("RGBA")
    bg.alpha_composite(Image.new("RGBA", bg.size, (255, 255, 255, 70)))
    R.put(bg, brand.lockup(120), 540, 420, 560)
    card = w.resize((1040, int(1040 * w.height / w.width)), Image.LANCZOS)
    d = ImageDraw.Draw(bg); y0 = 960 - card.height // 2
    d.rounded_rectangle([12, y0 - 14, 1068, y0 + card.height + 14], 36, fill=(255, 255, 255, 255))
    m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, *card.size], 28, fill=255)
    bg.paste(card, (20, y0), m)
    R.put(bg, show.pill(700, 150), 540, 1500, 700)
    R.put(bg, R.text("Tap to watch!", 80, "#ffffff", R.rgb("#ff4d8d"), 12, max_w=620), 540, 1498)
    bg.convert("RGB").save(out, quality=92)
