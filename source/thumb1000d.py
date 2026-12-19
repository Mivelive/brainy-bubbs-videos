import render as R, config
from PIL import Image
f = R.background("disco", None).copy()
s = R.text("1000", 500, "#ffd43b", (255, 255, 255), 28)
R.put(f, s, 780, 330, None, -4)
t = R.text("Count & Dance!", 230, "#ffffff", R.rgb(R.PAL[6]), 22, max_w=1400)
R.put(f, t, 800, 830)
for c, x, y, w, a in [("1f435", 1640, 320, 420, 10), ("1f427", 1690, 800, 330, -10), ("1f3b5", 1380, 110, 170, 12), ("1f3b5", 150, 130, 150, -14)]:
    R.put(f, R.emoji(c), x, y, w, a)
f.resize((1280, 720), Image.LANCZOS).save(f"{config.OUT}/thumbnail-1000-dance.png")
