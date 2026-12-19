import render as R, config
from PIL import Image
f = R.background("meadow", None).copy()
x = 250
for i, n in enumerate([1, 2, 3]):
    s = R.text(str(n), 470, R.PAL[[0, 2, 4][i]], (255, 255, 255), 26)
    R.put(f, s, 330 + i * 330, 330, None, [-8, 4, -5][i])
t = R.text("Count to 100!", 250, "#ffffff", R.rgb("#e8590c"), 22, max_w=1500)
R.put(f, t, 880, 800)
for c, x, y, w, a in [("1f981", 1560, 330, 520, 6), ("1f986", 1700, 800, 330, -6), ("2b50", 1250, 180, 200, 12), ("1f388", 110, 560, 200, -8)]:
    R.put(f, R.emoji(c), x, y, w, a)
f.resize((1280, 720), Image.LANCZOS).save(f"{config.OUT}/thumbnail.png")
