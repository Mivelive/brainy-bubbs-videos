import subprocess, sys
sys.path.insert(0, '/home/user/counting-video')
import covers15
plan=[l.split(None,4) for l in open('/home/user/counting-video/build/show/ep15_plan.txt') if l.strip()]
T={slug: v[0] for slug, v in covers15.SONGS.items()}
t=0; starts={}
for p in plan:
    d=float(p[2]); lab=p[4].strip() if len(p)>4 else ''
    if p[3]=='MusicSong':
        for slug,title in T.items():
            if lab==title and slug not in starts: starts[slug]=(t,d)
    t+=d
src='/home/user/counting-video/out/final/bubbs-and-friends-ep15-bubbs-busy-day.mp4'
for slug,(s,d) in starts.items():
    out=f'/home/user/brainy-bubbs-videos/clips/bubbs-and-friends-{slug}.mp4'
    L=d+.4
    subprocess.run(['ffmpeg','-v','error','-n','-ss',f'{max(0,s-.2):.2f}','-i',src,'-t',f'{L:.2f}','-c:v','libx264','-preset','veryfast','-crf','22',
        '-c:a','aac','-b:a','160k','-af',f'afade=t=out:st={L-.8:.2f}:d=0.8','-movflags','+faststart',out],check=True)
    print(slug, round(s,1), round(d,1))
print(len(starts), 'of', len(T))
