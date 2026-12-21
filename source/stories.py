"""Vertical 1080x1920 Instagram Story cuts (<=30 s) from song clips: clip in the middle, title on top, call-out below."""
import subprocess, sys, os
from PIL import Image, ImageDraw
import render as R, show, brand
REPO = "/home/user/brainy-bubbs-videos"

def frame(title, sub, bgn):
    f = show.bg(bgn).copy().convert("RGBA").resize((1080 * 1920 // 1080, 1920))  # placeholder size fix below
    f = show.bg(bgn).copy().convert("RGBA")
    # stretch bg to vertical by cropping centre and scaling
    w, h = f.size
    cw = int(h * 1080 / 1920)
    f = f.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h)).resize((1080, 1920), Image.LANCZOS)
    R.put(f, show.pill(1000, 230), 540, 230, 1000)
    R.put(f, R.text(title, 96, "#ffffff", R.rgb("#ff4d8d"), 14, max_w=900), 540, 230)
    R.put(f, show.pill(980, 300), 540, 1560, 980)
    R.put(f, R.text(sub, 72, "#ffffff", R.rgb("#3d4bd8"), 10, max_w=880), 540, 1560)
    R.put(f, brand.lockup(120), 540, 1800, 560)
    # hole for the video: dark rounded frame
    d = ImageDraw.Draw(f)
    d.rounded_rectangle([20, 640, 1060, 1240], 40, fill=(255, 255, 255, 255))
    return f.convert("RGB")

def make(src, out, title, sub, bgn, start, dur=28):
    png = out[:-4] + "_bg.png"
    frame(title, sub, bgn).save(png)
    vf = "[1:v]scale=1020:574[v];[0:v][v]overlay=30:653[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-ss", str(start), "-t", str(dur), "-i", src,
                    "-filter_complex", vf, "-map", "[o]", "-map", "1:a", "-t", str(dur), "-r", "30",
                    "-c:v", "libx264", "-preset", "fast", "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                    "-af", f"afade=t=out:st={dur-1.5}:d=1.5", "-movflags", "+faststart", out], check=True)
    os.remove(png)

if __name__ == "__main__":
    import json
    for j in json.load(open(sys.argv[1])):
        make(**j)
        print(j["out"])
