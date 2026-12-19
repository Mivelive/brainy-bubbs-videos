import os, subprocess, config
from concurrent.futures import ThreadPoolExecutor
def get(c):
    ok = True
    for kind in ("2D", "3D"):
        png = f"{config.BUILD}/emoji/{kind}_{c}.png"
        if os.path.exists(png) and os.path.getsize(png) > 1000: continue
        url = f"https://raw.githubusercontent.com/googlefonts/noto-emoji/main/{kind}/png/512/emoji_u{c}.png"
        r = subprocess.run(["curl","-sfL","-o",png,url])
        if r.returncode != 0:
            ok = False
            if os.path.exists(png): os.remove(png)
    return c, ok
with ThreadPoolExecutor(8) as ex:
    res = list(ex.map(get, config.all_emoji()))
print("missing:", [c for c, ok in res if not ok], "ok:", sum(ok for _, ok in res))
