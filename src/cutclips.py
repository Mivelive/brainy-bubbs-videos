"""Cut each song of a Bubbs & Friends episode into its own clip: python3 cutclips.py <ep number>."""
import importlib, subprocess, sys
sys.path.insert(0, '/home/user/counting-video')
EP = int(sys.argv[1])
cov = importlib.import_module(f'covers{EP}')
epm = importlib.import_module(f'ep{EP}')
plan = [l.split(None, 4) for l in open(f'/home/user/counting-video/build/show/ep{EP}_plan.txt') if l.strip()]
T = {slug: v[0] for slug, v in cov.SONGS.items()}
t = 0; starts = {}
for p in plan:
    d = float(p[2]); lab = p[4].strip() if len(p) > 4 else ''
    if p[3] == 'MusicSong':
        for slug, title in T.items():
            if lab == title and slug not in starts: starts[slug] = (t, d)
    t += d
src = f'/home/user/counting-video/out/final/{epm.SLUG}.mp4'
for slug, (s, d) in starts.items():
    out = f'/home/user/brainy-bubbs-videos/clips/bubbs-and-friends-{slug}.mp4'
    L = d + .4
    subprocess.run(['ffmpeg', '-v', 'error', '-n', '-ss', f'{max(0, s - .2):.2f}', '-i', src, '-t', f'{L:.2f}', '-c:v', 'libx264',
                    '-preset', 'veryfast', '-crf', '22', '-c:a', 'aac', '-b:a', '160k', '-af', f'afade=t=out:st={L - .8:.2f}:d=0.8',
                    '-movflags', '+faststart', out], check=True)
    print(slug, round(s, 1), round(d, 1))
print(len(starts), 'of', len(T))
