"""Parent-facing ad cuts (15 s / 30 s) in wide 1920x1080 and tall 1080x1920."""
import subprocess, os
from PIL import Image, ImageDraw
import render as R, show, brand, chars, tall
REPO = "/home/user/brainy-bubbs-videos"; S = "/home/user/brainy-bubbs-videos/ads/_tmp"; os.makedirs(S, exist_ok=True)
SONG = lambda k: f"{REPO}/songs/bubbs-and-friends-{k}.mp4"
CLIPS = [("ten-little-pond-friends", 30, "Counting 1 to 10"), ("treasure-abc", 14, "ABCs & phonics"),
         ("colour-hunt", 40, "Colours"), ("tucky-boing-boing", 22, "Silly sing-alongs"),
         ("shape-song", 30, "Shapes"), ("opposites-song", 35, "Opposites")]

def card(kind, size):
    W, H = size
    f = (show.bg("rainbow").copy().convert("RGBA") if W > H else tall.vbg("rainbow"))
    cx = W // 2
    if kind == "intro":
        R.put(f, brand.lockup(150), cx, int(H * .2), int(W * (.45 if W > H else .8)))
        R.put(f, show.pill(int(W * (.8 if W > H else .94)), 170), cx, int(H * .42), int(W * (.8 if W > H else .94)))
        R.put(f, R.text("Screen time that teaches", 96, "#ffffff", R.rgb("#ff4d8d"), 14, max_w=int(W * (.74 if W > H else .88))), cx, int(H * .42))
        R.put(f, R.text("Counting • ABCs • Colours • Songs", 64, "#ffffff", R.rgb("#3d4bd8"), 10, max_w=int(W * .86)), cx, int(H * .55))
    else:
        R.put(f, brand.lockup(150), cx, int(H * .2), int(W * (.45 if W > H else .8)))
        R.put(f, show.pill(int(W * (.7 if W > H else .94)), 170), cx, int(H * .4), int(W * (.7 if W > H else .94)))
        R.put(f, R.text("Free new videos every day", 88, "#ffffff", R.rgb("#ff4d8d"), 14, max_w=int(W * (.64 if W > H else .88))), cx, int(H * .4))
        R.put(f, show.pill(int(W * (.5 if W > H else .8)), 150), cx, int(H * .54), int(W * (.5 if W > H else .8)))
        R.put(f, R.text("Subscribe & Follow", 72, "#ffffff", R.rgb("#e8590c"), 10, max_w=int(W * (.44 if W > H else .72))), cx, int(H * .54))
    if W > H:
        for who, x, w in [("pip", 520, 250), ("bubbs", 830, 340), ("momo", 1110, 270), ("tuck", 1400, 250)]:
            R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, 880, w)
    else:
        for who, x, w in [("pip", 170, 230), ("bubbs", 420, 300), ("momo", 670, 240), ("tuck", 910, 220)]:
            R.put(f, chars.sprite(who, mouth=2, blink=0, arms=1), x, 1430, w)
    return f.convert("RGB")

def caption_overlay(text, size):
    W, H = size; f = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(f).rectangle([0, H - 130, W, H], fill=(255, 255, 255, 235))
    R.put(f, R.text(text, 80, "#ffffff", R.rgb("#ff4d8d"), 12, max_w=1200), W // 2, H - 65)
    R.put(f, brand.lockup(90), 1700, H - 65, 300)
    return f

def tall_frame(text):
    f = tall.vbg("meadow")
    R.put(f, brand.lockup(120), 540, 300, 560)
    R.put(f, show.pill(980, 160), 540, 470, 980)
    R.put(f, R.text("Screen time that teaches", 76, "#ffffff", R.rgb("#3d4bd8"), 10, max_w=900), 540, 470)
    ImageDraw.Draw(f).rounded_rectangle([20, 640, 1060, 1240], 40, fill=(255, 255, 255, 255))
    R.put(f, show.pill(900, 170), 540, 1400, 900)
    R.put(f, R.text(text, 92, "#ffffff", R.rgb("#ff4d8d"), 14, max_w=820), 540, 1400)
    return f.convert("RGB")

def run(cmd): subprocess.run(cmd, check=True, stdin=subprocess.DEVNULL)

ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2"]

def seg_still(png, dur, audio_src, a_off, out):
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(dur), "-i", png, "-ss", str(a_off), "-t", str(dur), "-i", audio_src,
         "-af", f"afade=t=in:d=0.3,afade=t=out:st={dur-0.4}:d=0.4", "-shortest", *ENC, out])

def seg_clip(src, off, dur, text, size, out, i):
    W, H = size
    if W > H:
        ov = f"{S}/cap{i}.png"; caption_overlay(text, size).save(ov)
        vf = f"[0:v]scale=1920:1080[b];[b][1:v]overlay=0:0[o]"
    else:
        ov = f"{S}/tf{i}.png"; tall_frame(text).save(ov)
        vf = "[0:v]scale=1020:574[v];[1:v][v]overlay=30:653[o]"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(off), "-t", str(dur), "-i", src, "-loop", "1", "-t", str(dur), "-i", ov,
         "-filter_complex", vf, "-map", "[o]", "-map", "0:a", "-af", f"afade=t=in:d=0.2,afade=t=out:st={dur-0.3}:d=0.3", *ENC, out])

def build(name, size, total):
    n = 3 if total == 15 else 6; intro, end = (2.0, 3.0) if total == 15 else (2.5, 5.0)
    cd = round((total - intro - end) / n, 2); parts = []
    for kind, d in (("intro", intro),):
        p = f"{S}/{name}_{kind}.png"; card(kind, size).save(p)
        seg_still(p, d, SONG("treasure-hunt-theme"), 3, f"{S}/{name}_0.mp4"); parts.append(f"{S}/{name}_0.mp4")
    for i, (k, off, text) in enumerate(CLIPS[:n]):
        o = f"{S}/{name}_{i+1}.mp4"; seg_clip(SONG(k), off, cd, text, size, o, f"{name}{i}"); parts.append(o)
    p = f"{S}/{name}_end.png"; card("end", size).save(p)
    o = f"{S}/{name}_9.mp4"; seg_still(p, end, SONG("goodbye-song"), 5, o); parts.append(o)
    lst = f"{S}/{name}.txt"; open(lst, "w").write("".join(f"file '{x}'\n" for x in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", f"{REPO}/ads/{name}.mp4"])

if __name__ == "__main__":
    for total in (15, 30):
        build(f"brainy-bubbs-ad-{total}s-wide", (1920, 1080), total)
        build(f"brainy-bubbs-ad-{total}s-tall", (1080, 1920), total)
