#!/usr/bin/env python3
"""Parent-facing YouTube ad cuts for Bubbs' Busy Day (Ep15).

Makes, in /home/user/brainy-bubbs-videos/ads/:
  ep15-ad30-wide.mp4   30 s skippable in-stream (16:9)
  ep15-ad15-wide.mp4   15 s in-stream (16:9)
  ep15-ad6-bumper.mp4  6 s bumper (16:9)
  ep15-ad30-tall.mp4   30 s vertical for Shorts / in-feed (9:16)
  + thumbnails ep15-ad-thumb.jpg
One continuous song (Good Morning) plays under the montage so the audio flows;
each shot gets a parent benefit caption that covers the lyric bar.
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = "/home/user/brainy-bubbs-videos"
CLIPS = f"{REPO}/clips"
OUT = f"{REPO}/ads"
TMP = "/tmp/claude-0/s/931036213999/scratchpad/ads"
FONT = "/home/user/counting-video/assets/Baloo2.ttf"
os.makedirs(OUT, exist_ok=True)
os.makedirs(TMP, exist_ok=True)

BLUE = (40, 120, 230)
PINK = (240, 80, 150)
ORANGE = (255, 140, 30)
GREEN = (40, 170, 90)
PURPLE = (132, 94, 247)


def font(sz):
    f = ImageFont.truetype(FONT, sz)
    try:
        f.set_variation_by_name("ExtraBold")
    except Exception:
        pass
    return f


def clip(slug):
    return f"{CLIPS}/bubbs-and-friends-{slug}.mp4"


# (clip slug, start s, caption, colour)
SHOTS30 = [
    ("good-morning-song-ep15", 30, "Sing-along songs toddlers LOVE", ORANGE),
    ("brush-your-teeth", 44, "Brush teeth without the fuss", BLUE),
    ("count-the-ducks", 43, "Count, colours & ABCs", GREEN),
    ("silly-animal-sounds", 13, "Giggles & animal sounds", PINK),
    ("rainbow-breakfast", 14, "Healthy eating songs", ORANGE),
    ("splashy-bath-time", 14, "Bath time made fun", BLUE),
    ("goodnight-friends-ep15", 28, "Calm bedtime songs", PURPLE),
]
SHOT_LEN30 = [4.0, 3.6, 3.6, 3.4, 3.2, 3.2, 3.5]  # 24.5 s + 5.5 s end card = 30 s
SHOTS15 = [SHOTS30[0], SHOTS30[1], SHOTS30[2], SHOTS30[6]]
SHOT_LEN15 = [3.0, 2.8, 2.7, 2.5]  # 11 s + 4 s end card
SHOTS6 = [SHOTS30[2]]
SHOT_LEN6 = [3.2]  # + 2.8 s end card
MUSIC = (clip("good-morning-song-ep15"), 20.0)  # music bed source + start


def caption_png(text, col, w, path, big=84):
    f = font(big)
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    tw = d0.textlength(text, font=f)
    while tw > w - 160:
        big -= 4
        f = font(big)
        tw = d0.textlength(text, font=f)
    h = int(big * 1.6)
    pw = max(int(tw + 120), int(w * 0.94))
    im = Image.new("RGBA", (w, h + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0 = (w - pw) // 2
    # soft shadow
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, 14, x0 + pw, h + 14], radius=h // 2, fill=(0, 0, 0, 90))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0, 4, x0 + pw, h + 4], radius=h // 2, fill=(255, 255, 255, 255), outline=col, width=8)
    d.text((w // 2, h // 2 + 4), text, font=f, fill=col, anchor="mm")
    im.save(path)
    return h + 30


def logo_bug(path, w=300):
    lg = Image.open(f"{REPO}/brand/logo-full-transparent.png").convert("RGBA")
    lg = lg.resize((w, int(lg.height * w / lg.width)), Image.LANCZOS)
    lg.save(path)


def endcard(W, H, path, tall=False):
    bg = Image.open(f"{REPO}/covers/songs/bubbs-and-friends-ep15-bubbs-busy-day.jpg").convert("RGB")
    bg = bg.resize((W, int(bg.height * W / bg.width))) if not tall else bg
    if tall:
        s = H / bg.height
        bg = bg.resize((int(bg.width * s), H))
        x = (bg.width - W) // 2
        bg = bg.crop((x, 0, x + W, H))
    else:
        bg = bg.resize((W, H))
    bg = bg.filter(ImageFilter.GaussianBlur(36))
    im = Image.alpha_composite(bg.convert("RGBA"), Image.new("RGBA", (W, H), (255, 250, 240, 175)))
    d = ImageDraw.Draw(im)
    lg = Image.open(f"{REPO}/brand/logo-full-transparent.png").convert("RGBA")
    lw = int(W * (0.62 if tall else 0.36))
    lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
    y = int(H * (0.12 if tall else 0.06))
    im.alpha_composite(lg, ((W - lw) // 2, y))
    y += lg.height + int(H * 0.02)
    lines = [
        ("Bubbs' Busy Day", font(int(W * (0.085 if tall else 0.05))), PINK),
        ("50 min  •  25 songs  •  free on YouTube", font(int(W * (0.045 if tall else 0.028))), BLUE),
    ]
    for t, f, c in lines:
        d.text((W // 2, y), t, font=f, fill=c, anchor="mt", stroke_width=6, stroke_fill="white")
        y += int(f.size * 1.25)
    # subscribe button
    bf = font(int(W * (0.06 if tall else 0.034)))
    t = "SUBSCRIBE"
    tw = d.textlength(t, font=bf)
    bw, bh = int(tw + bf.size * 1.6), int(bf.size * 1.7)
    y += int(H * 0.02)
    x0 = (W - bw) // 2
    d.rounded_rectangle([x0, y, x0 + bw, y + bh], radius=bh // 2, fill=(230, 30, 40))
    d.text((W // 2, y + bh // 2 + 2), t, font=bf, fill="white", anchor="mm")
    y += bh + int(H * 0.02)
    sf = font(int(W * (0.036 if tall else 0.022)))
    d.text((W // 2, y), "New learning songs every day", font=sf, fill=(70, 70, 90), anchor="mt",
           stroke_width=4, stroke_fill="white")
    im.convert("RGB").save(path, quality=95)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:])
        sys.exit(1)


def build(name, shots, lens, end_len, tall=False):
    W, H = (1080, 1920) if tall else (1920, 1080)
    segs = []
    for i, ((slug, st, cap, col), L) in enumerate(zip(shots, lens)):
        cp = f"{TMP}/{name}_cap{i}.png"
        caption_png(cap, col, W if not tall else 1080, cp, big=96 if tall else 84)
        sp = f"{TMP}/{name}_s{i}.mp4"
        if not tall:
            vf = (f"[0:v]trim=start={st}:duration={L},setpts=PTS-STARTPTS,scale=1920:1080,"
                  f"zoompan=z='min(1.0+0.0009*on,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30[v];"
                  f"[v][1:v]overlay=(W-w)/2:18[o];[o][2:v]overlay=W-w-30:H-h-24[out]")
        else:
            vf = (f"[0:v]trim=start={st}:duration={L},setpts=PTS-STARTPTS,fps=30,split[a][b];"
                  f"[a]scale=-1:1920,crop=1080:1920,gblur=sigma=28,eq=brightness=0.06[bg];"
                  f"[b]scale=1240:-1,crop=1080:600:80:90[fg];"
                  f"[bg][fg]overlay=0:720[m];[m][1:v]overlay=(W-w)/2:520[o];[o][2:v]overlay=(W-w)/2:150[o2];"
                  f"[o2][3:v]overlay=(W-w)/2:1400[out]")
        extra = ["-i", f"{TMP}/cta_t.png"] if tall else []
        run(["ffmpeg", "-v", "error", "-y", "-i", clip(slug), "-i", cp, "-i", f"{TMP}/logo_{'t' if tall else 'w'}.png", *extra,
             "-filter_complex", vf, "-map", "[out]", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
             "-pix_fmt", "yuv420p", "-r", "30", sp])
        segs.append(sp)
    ec = f"{TMP}/{name}_end.jpg"
    endcard(W, H, ec, tall)
    ep = f"{TMP}/{name}_end.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(end_len), "-i", ec, "-vf",
         f"scale={W}:{H},zoompan=z='min(1.0+0.0012*on,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", ep])
    segs.append(ep)
    total = sum(lens) + end_len
    lst = f"{TMP}/{name}.txt"
    open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    out = f"{OUT}/{name}.mp4"
    msrc, mst = MUSIC
    af = (f"[1:a]atrim=start={mst}:duration={total},asetpts=PTS-STARTPTS,"
          f"afade=t=in:d=0.3,afade=t=out:st={total-1.2}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", msrc,
         "-filter_complex", af, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{total:.2f}",
         "-movflags", "+faststart", out])
    print(out, total)


if __name__ == "__main__":
    logo_bug(f"{TMP}/logo_w.png", 260)
    logo_bug(f"{TMP}/logo_t.png", 420)
    caption_png("Free on YouTube  •  Subscribe", (230, 30, 40), 1080, f"{TMP}/cta_t.png", big=64)
    build("ep15-ad30-wide", SHOTS30, SHOT_LEN30, 5.5)
    build("ep15-ad15-wide", SHOTS15, SHOT_LEN15, 4.0)
    build("ep15-ad6-bumper", SHOTS6, SHOT_LEN6, 2.8)
    build("ep15-ad30-tall", SHOTS30, SHOT_LEN30, 5.5, tall=True)
    endcard(1280, 720, f"{OUT}/ep15-ad-thumb.jpg")
