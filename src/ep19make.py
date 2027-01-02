"""Episode 19 "First Words with Bubbs": the real host and her cartoon self, cut together with bubble-pop transitions.

Inputs in build/ep19/: clips/<id>.mp4 (lip-synced host clips), dance/<song>_<n>.mp4 (song footage),
songs/<song>.mp3 and songs/<song>_words.json ([[t0, t1, word], ...]).
  python3 ep19make.py            builds out/final/<SLUG>.mp4
"""
import json, math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import config

D = f"{config.BUILD}/ep19"
T = f"{D}/parts"
W, H, FPS, SR = 1920, 1080, 30, 48000
SLUG = "bubbs-and-friends-ep19-first-words"
FONT = f"{config.ROOT}/assets/Baloo2.ttf"
EMO = f"{config.BUILD}/emoji"
GRADE = "eq=saturation=1.08:contrast=1.03:gamma=1.02,colorbalance=rm=.02:bm=-.02"

# word cards: (word, emoji, colour)
CARDS = {
    "ball": ("ball", "26bd", (235, 70, 70)), "up": ("up", "1f388", (70, 150, 235)),
    "more": ("more", "1fae7", (120, 90, 220)), "moo": ("moo", "1f404", (60, 170, 90)),
    "baa": ("baa", "1f411", (230, 140, 40)), "woof": ("woof", "1f436", (200, 110, 60)),
    "uhoh": ("uh-oh", "1f9f1", (230, 90, 120)), "mama": ("mama", "1f917", (235, 100, 160)),
    "dada": ("dada", "1f468", (60, 140, 210)), "alldone": ("all done", "1f37d", (90, 170, 120)),
    "hi": ("hi!", "1f44b", (240, 170, 40)),
}
# the running order. ("clip", id) ("card", key) ("pop",) ("song", key) ("title",) ("end",)
ORDER = [("title",), ("clip", "r01"), ("clip", "r02"), ("pop",), ("clip", "t01"), ("song", "say"),
         ("clip", "t02"), ("card", "ball"), ("clip", "t03"), ("card", "up"), ("clip", "t04"), ("card", "more"),
         ("clip", "t05"), ("card", "moo"), ("clip", "t06"), ("card", "baa"), ("clip", "t07"), ("card", "woof"),
         ("clip", "t08"), ("pop",), ("clip", "r03"), ("card", "uhoh"), ("clip", "r04"), ("card", "mama"),
         ("clip", "r05"), ("card", "dada"), ("clip", "r06"), ("pop",), ("clip", "t09"), ("card", "alldone"),
         ("song", "say"), ("clip", "t10"), ("pop",), ("clip", "r07"), ("card", "hi"), ("song", "bye"),
         ("clip", "r08"), ("end",)]


def run(cmd):
    subprocess.run(cmd, check=True)


def enc(out, vf_in, audio, dur, extra_v=()):
    """Encode frames (list of file pattern) + audio into a uniform part."""


FIX = {"bubs": "Bubbs", "bubs.": "Bubbs.", "bub's": "Bubbs'", "whew!": "Whoooo!", "up?": "Up!"}
LESSON = {"ball", "up", "more", "moo", "baa", "woof", "uh-oh", "mama", "dada", "all", "done", "hi", "bye-bye"}


def caption_ass(key, out):
    """Big clear captions for every spoken line, the lesson word in colour, timed from the voice's word timings."""
    words = json.load(open(f"{D}/tx.json"))[key]
    off = json.load(open(f"{D}/offsets.json")).get(key, 0)
    ws = []
    for a, b, w in words:
        if w.startswith("-") and ws:
            ws[-1] = [ws[-1][0], b, ws[-1][2] + w]
        else:
            ws.append([a, b, FIX.get(w.lower(), w)])
    phrases, cur = [], []
    for w in ws:
        if cur and (w[0] - cur[-1][1] > .45 or cur[-1][2][-1] in ".!?" or len(cur) >= 7):
            phrases.append(cur)
            cur = []
        cur.append(w)
    if cur:
        phrases.append(cur)
    ts = lambda t: f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
    lines = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "", "[V4+ Styles]",
             "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
             "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
             "Style: Cap,Baloo 2,124,&H00602A3C,&H00602A3C,&H00FFFFFF,&H64000000,1,0,0,0,100,100,1,0,3,28,0,2,80,80,55,1",
             "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for i, p in enumerate(phrases):
        t0 = p[0][0] + off - .08
        t1 = min(p[-1][1] + off + .7, phrases[i + 1][0][0] + off - .1) if i + 1 < len(phrases) else p[-1][1] + off + 1.0
        txt = []
        for w in p:
            core = w[2].lower().strip(",.!?'")
            txt.append("{\\c&H009650FF&}" + w[2] + "{\\c&H00602A3C&}" if core in LESSON else w[2])
        lines.append(f"Dialogue: 0,{ts(max(0, t0))},{ts(t1)},Cap,,0,0,0,,{' '.join(txt)}")
    open(out, "w").write("\n".join(lines) + "\n")


def norm_clip(src, out, grade=True):
    key = os.path.basename(src)[:-4]
    ass = f"{T}/{key}.ass"
    caption_ass(key, ass)
    vf = (f"scale={W}:{H}:flags=lanczos,fps={FPS}" + ("," + GRADE if grade else "") +
          f",subtitles={ass}:fontsdir={config.ROOT}/assets,format=yuv420p")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", vf, "-af",
         f"loudnorm=I=-16:TP=-1.5:LRA=9,aresample={SR}", "-ac", "2", "-c:v", "libx264", "-preset", "medium",
         "-crf", "19", "-c:a", "aac", "-b:a", "192k", out])


def frame_at(src, t, out):
    run(["ffmpeg", "-y", "-loglevel", "error", "-sseof" if t < 0 else "-ss", str(abs(t) if t >= 0 else t), "-i", src,
         "-frames:v", "1", "-vf", f"scale={W}:{H}", out])
    return Image.open(out).convert("RGB")


def chime(dur, kind="chime"):
    n = int(dur * SR)
    t = np.arange(n) / SR
    a = np.zeros(n, np.float32)
    if kind == "chime":
        for k, f in enumerate((1046.5, 1318.5, 1568.0)):
            s = int((.15 + k * .12) * SR)
            tt = t[:n - s]
            a[s:] += .16 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 4)
    elif kind == "pop":
        s = int(.55 * SR)
        tt = t[:n - s]
        a[:s] += .05 * np.sin(2 * np.pi * (300 + 900 * t[:s] / .55) * t[:s]) * np.linspace(0, 1, s)   # rising shimmer
        a[s:] += .45 * np.sin(2 * np.pi * 180 * tt * np.exp(-tt * 30)) * np.exp(-tt * 28)             # the pop
        for k, f in enumerate((1568, 2093, 2637)):
            s2 = s + int(k * .07 * SR)
            t2 = t[:n - s2]
            a[s2:] += .09 * np.sin(2 * np.pi * f * t2) * np.exp(-t2 * 6)
    return np.stack([a, a], 1)


def write_part(frames_fn, nframes, audio, out):
    wav = out + ".wav"
    import soundfile as sf
    sf.write(wav, audio, SR, subtype="PCM_16")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-shortest", out],
                         stdin=subprocess.PIPE)
    for k in range(nframes):
        p.stdin.write(np.asarray(frames_fn(k), np.uint8).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    os.remove(wav)


def font(sz):
    return ImageFont.truetype(FONT, sz)


def outlined(d, xy, txt, f, fill, stroke=(255, 255, 255), sw=12, anchor="mm"):
    d.text(xy, txt, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor=anchor)


def ease(x):
    x = min(max(x, 0), 1)
    return 1 - (1 - x) ** 3


def back(x):
    x = min(max(x, 0), 1)
    c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def bubble(r):
    """A shimmering soap bubble of radius r, RGBA."""
    s = int(r * 2 + 8)
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = s / 2
    d.ellipse([c - r, c - r, c + r, c + r], fill=(210, 240, 255, 70))
    rim = max(6, int(r * .06))
    for k in range(rim):
        rr = r - k
        hue = [(120, 200, 255), (255, 140, 220), (150, 255, 200), (255, 230, 120), (190, 150, 255)][(k * 5 // rim) % 5]
        d.ellipse([c - rr, c - rr, c + rr, c + rr], outline=hue + (int(230 - 150 * k / rim),), width=2)
    d.ellipse([c - r * .62, c - r * .68, c - r * .32, c - r * .42], fill=(255, 255, 255, 210))
    d.ellipse([c + r * .35, c + r * .3, c + r * .47, c + r * .42], fill=(255, 255, 255, 150))
    return im.filter(ImageFilter.GaussianBlur(1.2))


def pop_part(a_img, b_img, out):
    """The bubble grows over the last frame, pops in a flash of sparkles, and the new world appears."""
    n = int(1.4 * FPS)
    rnd = random.Random(7)
    sp = [(rnd.uniform(0, 2 * math.pi), rnd.uniform(.4, 1.2), rnd.choice([(255, 230, 120), (255, 160, 220), (160, 220, 255)]))
          for _ in range(40)]

    def fr(k):
        t = k / FPS
        if t < .55:
            base = a_img.copy()
            r = 60 + ease(t / .55) * 700
            b = bubble(r)
            base.paste(b, (int(W / 2 - b.width / 2), int(H / 2 - b.height / 2)), b)
            return base
        u = (t - .55) / .85
        base = b_img.copy() if u > .25 else Image.blend(a_img, b_img, u / .25)
        ov = Image.new("RGBA", (W, H), (255, 255, 255, int(255 * max(0, 1 - u * 2.2))))
        d = ImageDraw.Draw(ov)
        for ang, spd, col in sp:
            rr = 80 + u * 900 * spd
            x, y = W / 2 + math.cos(ang) * rr, H / 2 + math.sin(ang) * rr
            z = 14 * (1 - u)
            if z > 1:
                d.regular_polygon((x, y, z), 4, rotation=45, fill=col + (255,))
        base = base.convert("RGBA")
        base.alpha_composite(ov)
        return base.convert("RGB")
    write_part(fr, n, chime(n / FPS, "pop"), out)


def card_part(key, bg, out):
    word, emo, col = CARDS[key]
    n = int(3.2 * FPS)
    blur = Image.blend(bg.filter(ImageFilter.GaussianBlur(28)), Image.new("RGB", (W, H), (255, 250, 240)), .45)
    em = Image.open(f"{EMO}/3D_{emo}.png").convert("RGBA")
    f = font(210)

    def fr(k):
        t = k / FPS
        im = blur.copy()
        d = ImageDraw.Draw(im)
        s = back(t / .45) * (1 + .03 * math.sin(t * 5))
        sz = int(430 * max(s, .01))
        e = em.resize((sz, sz), Image.LANCZOS)
        im.paste(e, (W // 2 - sz // 2, 390 - sz // 2), e)
        if t > .35:
            a = ease((t - .35) / .3)
            y = 860 + int((1 - a) * 60)
            tw = d.textlength(word, font=f)
            d.rounded_rectangle([W / 2 - tw / 2 - 70, y - 135, W / 2 + tw / 2 + 70, y + 125], 90, fill=(255, 255, 255))
            d.text((W // 2, y), word, font=f, fill=col, anchor="mm", stroke_width=6, stroke_fill=col)
        return im
    write_part(fr, n, chime(n / FPS), out)


def title_part(bg, out, text="First Words with Bubbs!", sub="Bubbs & Friends • Episode 19"):
    n = int(3.0 * FPS)

    def fr(k):
        t = k / FPS
        z = 1.0 + .04 * t / 3
        im = bg.resize((int(W * z), int(H * z)), Image.LANCZOS).crop((0, 0, W, H))
        d = ImageDraw.Draw(im)
        a = back(t / .6)
        outlined(d, (W // 2, int(140 + (1 - a) * -200)), text, font(120), (255, 110, 160), sw=14)
        if t > .5:
            outlined(d, (W // 2, 990), sub, font(56), (110, 90, 220), sw=10)
        return im
    write_part(fr, n, chime(n / FPS), out)


def song_part(key, out):
    """Song footage looped to the song's length, with big karaoke words and picture pops for the first words."""
    import soundfile as sf
    info = json.load(open(f"{D}/songs.json"))[key]
    mp3 = f"{D}/songs/{key}.mp3"
    wav = f"{T}/{key}.wav"
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", str(SR), "-ac", "2", wav])
    dur = sf.info(wav).duration
    dances = sorted(x for x in os.listdir(f"{D}/dance") if x.startswith(key + "_") and not x.endswith("_rev.mp4"))
    seq = []
    for x in dances:        # each clip forward, then backward, so the loop never jumps
        src = f"{D}/dance/{x}"
        rev, fwd = f"{T}/{x[:-4]}_rev.mp4", f"{T}/{x[:-4]}_fwd.mp4"
        if not os.path.exists(fwd):
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-an", "-c:v", "libx264", "-crf", "16", fwd])
        src = fwd
        if not os.path.exists(rev):
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", "reverse", "-an", "-c:v", "libx264", "-crf", "16", rev])
        seq += [src, rev]
    lst = f"{T}/{key}_loop.txt"
    with open(lst, "w") as fh:
        for i in range(16):
            fh.write(f"file '{seq[i % len(seq)]}'\n")
    raw = f"{T}/{key}_raw.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-t", f"{dur:.2f}", "-an", "-vf",
         f"scale={W}:{H}:flags=lanczos,fps={FPS},{GRADE}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", raw])
    words = json.load(open(f"{D}/songs/{key}_words.json")) if os.path.exists(f"{D}/songs/{key}_words.json") else []
    pics = {w: CARDS[w] for w in ("ball", "up", "more", "moo", "baa", "woof", "mama", "dada")}
    ems = {w: Image.open(f"{EMO}/3D_{c[1]}.png").convert("RGBA") for w, c in pics.items()}
    # karaoke: group words into lines by the gaps between them
    lines, cur = [], []
    for w in words:
        if cur and (w[0] - cur[-1][1] > .9 or len(cur) >= 9 or cur[-1][2][-1] in ".!?"):
            lines.append(cur)
            cur = []
        cur.append(w)
    if cur:
        lines.append(cur)
    f = font(84)
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", raw, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    q = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
    k = 0
    while True:
        buf = p.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        t = k / FPS
        im = Image.frombuffer("RGB", (W, H), buf)
        d = ImageDraw.Draw(im, "RGBA")
        ln = next((l for l in lines if l[0][0] - .4 <= t <= l[-1][1] + .6), None)
        if ln:
            txt = [w[2] for w in ln]
            full = " ".join(txt)
            tw = d.textlength(full, font=f)
            d.rounded_rectangle([W / 2 - tw / 2 - 40, 930, W / 2 + tw / 2 + 40, 1050], 50, fill=(255, 255, 255, 215))
            x = W / 2 - tw / 2
            for w in ln:
                sung = t >= w[0]
                d.text((x, 990), w[2], font=f, anchor="lm", fill=(255, 90, 150) if sung else (90, 80, 140))
                x += d.textlength(w[2] + " ", font=f)
        for w in words:          # picture pop when a first word is sung
            key2 = w[2].lower().strip("!,.?()'")
            if key2 in ems and w[0] <= t <= w[0] + 1.6:
                u = (t - w[0]) / 1.6
                sz = int(360 * back(min(u / .3, 1)) * (1 - max(0, u - .8) * 5))
                if sz > 10:
                    e = ems[key2].resize((sz, sz), Image.LANCZOS)
                    im.paste(e, (W - 330 - sz // 2, 330 - sz // 2), e)
        q.stdin.write(im.tobytes())
        k += 1
    q.stdin.close()
    assert q.wait() == 0


def end_part(bg, out):
    n = int(4.0 * FPS)

    def fr(k):
        t = k / FPS
        im = bg.copy()
        d = ImageDraw.Draw(im)
        a = back(t / .6)
        outlined(d, (W // 2, int(160 + (1 - a) * -200)), "Bye-bye, friend!", font(120), (255, 110, 160), sw=14)
        if t > .6:
            outlined(d, (W // 2, 980), "Subscribe to Brainy Bubbs for more first words!", font(54), (110, 90, 220), sw=10)
        return im.point(lambda v: int(v * max(0, min(1, (4 - t) / .8)))) if t > 3.2 else im
    write_part(fr, n, chime(n / FPS), out)


def main():
    os.makedirs(T, exist_ok=True)
    real_bg = Image.open(f"{D}/stills/real.png").convert("RGB").resize((W, H))
    toon_bg = Image.open(f"{D}/stills/toon.png").convert("RGB").resize((W, H))
    parts = []
    world = "real"
    for i, item in enumerate(ORDER):
        out = f"{T}/{i:03d}.mp4"
        kind = item[0]
        if kind == "clip":
            world = "real" if item[1].startswith("r") else "toon"
            if not os.path.exists(out):
                norm_clip(f"{D}/clips/{item[1]}.mp4", out)
        elif kind == "card":
            if not os.path.exists(out):
                prev = frame_at(parts[-1], -0.1, f"{T}/last.png")
                card_part(item[1], prev, out)
        elif kind == "pop":
            if not os.path.exists(out):
                a = frame_at(parts[-1], -0.1, f"{T}/a.png")
                nxt = ORDER[i + 1][1]
                b = frame_at(f"{D}/clips/{nxt}.mp4", 0.05, f"{T}/b.png")
                pop_part(a, b, out)
        elif kind == "song":
            out = f"{T}/song_{item[1]}.mp4"
            if not os.path.exists(out):
                song_part(item[1], out)
        elif kind == "title":
            if not os.path.exists(out):
                title_part(real_bg, out)
        elif kind == "end":
            if not os.path.exists(out):
                end_part(real_bg, out)
        parts.append(out)
    # re-encode every part to the same stream layout, then join
    lst = f"{T}/list.txt"
    with open(lst, "w") as fh:
        for p in parts:
            fh.write(f"file '{p}'\n")
    final = f"{config.OUT}/final/{SLUG}.mp4"
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", f"fps={FPS},format=yuv420p",
         "-af", f"aresample={SR}:async=1", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac",
         "-b:a", "192k", "-ac", "2", "-movflags", "+faststart", final])
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", final]))
    print("DONE", final, f"{dur / 60:.2f} min")


if __name__ == "__main__":
    main()
