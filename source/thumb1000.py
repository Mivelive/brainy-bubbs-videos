import render as R, config
from PIL import Image
f = R.background("candy", None).copy()
s = R.text("1000", 520, R.PAL[9], (255, 255, 255), 28)
R.put(f, s, 800, 340, None, -3)
t = R.text("Count to 1000!", 230, "#ffffff", R.rgb("#e8590c"), 22, max_w=1450)
R.put(f, t, 830, 830)
for c, x, y, w, a in [("1f981", 1640, 330, 440, 6), ("1f9f8", 1700, 820, 330, -6), ("2b50", 1420, 110, 170, 12), ("2b50", 150, 130, 150, -10)]:
    R.put(f, R.emoji(c), x, y, w, a)
f.resize((1280, 720), Image.LANCZOS).save(f"{config.OUT}/thumbnail-1000.png")
