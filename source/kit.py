import os, subprocess, csv, shutil, sys
import config, render as R, count1000 as K, audio
def fmt(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
def describe(sp):
    ty = sp["type"]
    if ty == "count": return f"{'How many? ' if sp['quiz'] else ''}Count {sp['n']} {sp['item'][2] if sp['n']>1 else sp['item'][1]}"
    if ty == "hundred": return f"Count {sp['h']*100+1} to {sp['h']*100+100}"
    if ty == "cheer": return f"Celebration: {sp['n']}"
    if ty in ("grid", "parade"): return f"{'Hundred chart' if ty=='grid' else 'Number parade'} {sp['lo']} to {sp['hi']}"
    return {"tens": "Count by tens", "rocket": "Rocket countdown 10 to 1", "chant": "Rhyme", "say": sp.get("text", ""), "intro": "Intro", "outro": "Goodbye"}[ty]
for name, specs, make in (("count-to-100", config.programme(), R.make), ("count-to-1000", K.programme(), K.make)):
    d = f"{config.BUILD}/kit/{name}-edit-kit"
    os.makedirs(f"{d}/audio-stems", exist_ok=True)
    scenes = [make(s) for s in specs]
    ev, t, rows = [], 0.0, []
    for i, s in enumerate(scenes):
        ev += [(t + a, k, x) for a, k, x in s.ev]
        rows.append([i + 1, fmt(t), fmt(t + s.dur), f"{s.dur:.1f}", s.spec["type"], s.spec["theme"], describe(s.spec)])
        t += s.dur
    with open(f"{d}/scene-timeline.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["scene", "start", "end", "seconds", "type", "background", "what happens"]); w.writerows(rows)
    audio.mix(ev, t, None, stems=f"{d}/audio-stems")
    for st in ("voice", "sound-effects", "music"):
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{d}/audio-stems/{st}.wav", "-c:a", "aac", "-b:a", "160k", "-ac", "2", f"{d}/audio-stems/{st}.m4a"])
        os.remove(f"{d}/audio-stems/{st}.wav")
    print(name, "ok", t, flush=True)
