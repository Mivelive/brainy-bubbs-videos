"""Episode 19 covers: the real host on the left, her cartoon self in Bubbs' world on the right."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import config
D = f"{config.BUILD}/ep19"
F = f"{config.ROOT}/assets/Baloo2.ttf"
EMO = f"{config.BUILD}/emoji"
REPO = "/home/user/brainy-bubbs-videos/covers"

def crop(im, w, h, cx=.5):
    s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = int((im.width - w) * cx)
    return im.crop((x, 0, x + w, h))

def text(d, xy, t, sz, fill, sw=14):
    d.text(xy, t, font=ImageFont.truetype(F, sz), fill=fill, stroke_width=sw, stroke_fill="white", anchor="mm")

def pill(d, xy, t, sz, fill, bg):
    f = ImageFont.truetype(F, sz)
    w = d.textlength(t, font=f)
    x, y = xy
    d.rounded_rectangle([x - w / 2 - 34, y - sz * .62, x + w / 2 + 34, y + sz * .62], int(sz * .6), fill=bg)
    d.text((x, y + 4), t, font=f, fill=fill, anchor="mm")

def emoji(im, code, x, y, sz, rot=0):
    e = Image.open(f"{EMO}/3D_{code}.png").convert("RGBA").resize((sz, sz), Image.LANCZOS).rotate(rot, expand=True)
    im.paste(e, (x - e.width // 2, y - e.height // 2), e)

def split(w, h, real, toon, tall=False):
    im = Image.new("RGB", (w, h))
    if tall:
        a = crop(real, w, h // 2, .35); b = crop(toon, w, h - h // 2, .5)
        im.paste(a, (0, 0)); im.paste(b, (0, h // 2))
        d = ImageDraw.Draw(im)
        d.rectangle([0, h // 2 - 7, w, h // 2 + 7], fill="white")
    else:
        a = crop(real, w, h, .3)
        b = Image.new('RGB', (w, h)); tc = toon.crop((0, 0, int(toon.width * .75), toon.height)).resize((int(h * .75 * toon.width / toon.height), h), Image.LANCZOS)
        b.paste(crop(toon, w, h, .5)); b.paste(tc, (w - tc.width, 0))
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).polygon([(w * .56, 0), (w, 0), (w, h), (w * .44, h)], fill=255)
        im.paste(a, (0, 0)); im.paste(b, (0, 0), m)
        d = ImageDraw.Draw(im)
        d.line([(w * .56, 0), (w * .44, h)], fill="white", width=14)
    return im

real = Image.open(f"{D}/stills/real.png").convert("RGB")
toon = Image.open(f"{D}/stills/toon.png").convert("RGB")
# wide 1280x720 for YouTube
im = split(1280, 720, real, toon)
d = ImageDraw.Draw(im)
text(d, (640, 92), "Say It With Me!", 112, (255, 90, 150))
pill(d, (640, 660), "First Words • Bubbs & Friends Ep 19", 40, "white", (120, 90, 220))
emoji(im, "26bd", 560, 520, 150, 12)
emoji(im, "1fae7", 1180, 560, 120)
im.save(f"{REPO}/bubbs-and-friends-ep19-first-words.jpg", quality=92)
# tall 1080x1920 for Instagram and TikTok
im = split(1080, 1920, real, toon, tall=True)
d = ImageDraw.Draw(im)
text(d, (540, 800), "Say It", 190, (255, 90, 150), 18)
text(d, (540, 1000), "With Me!", 190, (255, 90, 150), 18)
emoji(im, "26bd", 190, 960, 190, -12)
emoji(im, "1fae7", 900, 960, 170)
pill(d, (540, 1790), "First Words • Episode 19", 60, "white", (120, 90, 220))
im.save(f"{REPO}/tall/bubbs-and-friends-ep19-first-words.jpg", quality=92)
print("ok")
