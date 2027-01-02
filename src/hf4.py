"""Make and ingest the v4 voices and songs of an episode (premium studio voices and produced songs, made on Higgsfield).

  python3 hf4.py reqs <ep> [tag]                write build/show/hf4/<ep>_req.json: speech scenes (dialogue requests, batches
                                           of 8) and songs not yet in the cache, plus <ep>_chunks.json
  python3 hf4.py cut <ep> <tag> <urls.json> <timings.json>
                                           urls.json: {"s<i>": url, "m<key>": url}; timings.json: {url: [[t0, t1, word]...]}
                                           from speech recognition (hf_tx.py in the Higgsfield sandbox). Downloads each
                                           recording, finds every line in it and saves one clip per line (voices4 cache);
                                           for songs, saves the track and its word timings for karaoke and mouths.
"""
import difflib, json, os, re, subprocess, sys
import numpy as np, soundfile as sf

import config
import voices4

HF = f"{config.BUILD}/show/hf4"
RAW = f"{HF}/raw"
CHUNK_CHARS, CHUNK_LINES = 1400, 22
SR = 44100
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def num_words(n):
    n = int(n)
    if n < 20:
        return [ONES[n]]
    if n < 100:
        return [TENS[n // 10]] + ([ONES[n % 10]] if n % 10 else [])
    if n < 1000:
        return [ONES[n // 100], "hundred"] + (num_words(n % 100) if n % 100 else [])
    return [str(n)]


US = {"cozy": "cosy", "pajamas": "pyjamas", "color": "colour", "colors": "colours", "favorite": "favourite",
      "mom": "mum", "gray": "grey", "okay": "ok", "o.k": "ok", "bub": "bubbs", "bubs": "bubbs", "bob's": "bubbs", "bobs": "bubbs",
      "yay": "yay", "hooray": "hooray", "hurray": "hooray", "tuk": "tuck", "mo": "momo", "momo's": "momo"}


def toks(text):
    out = []
    for w in re.findall(r"[A-Za-z0-9']+", text.replace("-", " ")):
        w = w.lower().strip("'")
        if w.isdigit():
            out += num_words(w)
        elif w:
            out.append(US.get(w, w))
    return out


def tts_text(text):
    """What the voice actor reads: the line as written, with a few spellings that read better aloud."""
    return text.replace("Bubbs", "Bubbs").strip()


# ------------------------------------------------------------------ requests
def collect(ep):
    import show
    mod = show.load(ep)
    assert mod
    show.JOBS = []
    show.build(ep)
    jobs = list(dict.fromkeys(show.JOBS))
    show.JOBS = None
    return jobs


def reqs(ep, tag=""):
    os.makedirs(HF, exist_ok=True)
    jobs = collect(ep)
    import glob
    sent_l, sent_s = set(), set()                       # already requested in another set, waiting to be cut
    for f in glob.glob(f"{HF}/{ep}*_chunks.json"):
        if f != f"{HF}/{ep}{tag}_chunks.json":
            d = json.load(open(f))
            sent_l |= {(w0, t) for c in d["chunks"] for _, t, w0 in c}
            sent_s |= {x["key"] for x in d["songs"]}
    speak = [(j[1], j[2]) for j in jobs if j[0] == "speak" and not voices4.have(j[1], j[2]) and (j[1], j[2]) not in sent_l]
    music = [j for j in jobs if j[0] == "music" and not voices4.song_ready(j[1]) and j[1] not in sent_s]
    chunks, cur, n = [], [], 0
    for who, text in speak:
        entries = [(w, text) for w in ("bubbs", "pip", "momo", "tuck")] if who == "all" else [(who, text)]
        if cur and (n + len(text) * len(entries) > CHUNK_CHARS or len(cur) + len(entries) > CHUNK_LINES):
            chunks.append(cur)
            cur, n = [], 0
        cur += [(w, text, who) for w, text in entries]
        n += len(text) * len(entries)
    if cur:
        chunks.append(cur)
    items = []
    for i, c in enumerate(chunks):
        items.append({"index": i, "params": {
            "model": "elevenlabs_v4", "use_case": "character",
            "prompt": "Warm, clear, cheerful preschool cartoon conversation between four friends",
            "dialogue": [{"text": tts_text(t), "voice_type": "preset", "voice_id": voices4.CAST[w][0]} for w, t, _ in c]}})
    songs = []
    for j in music:
        _, key, title, style, lyrics, dur = j
        songs.append({"index": 1000 + len(songs), "key": key, "title": title, "params": {
            "model": "elevenlabs_music_v2_5", "prompt": style, "lyrics": lyrics, "duration": dur}})
    out = {"b": [items[i:i + 8] for i in range(0, len(items), 8)],
           "m": [[{"index": s["index"], "params": s["params"]} for s in songs[i:i + 4]] for i in range(0, len(songs), 4)]}
    json.dump(out, open(f"{HF}/{ep}{tag}_req.json", "w"))
    json.dump({"chunks": chunks, "songs": [{"index": s["index"], "key": s["key"], "title": s["title"]} for s in songs]},
              open(f"{HF}/{ep}{tag}_chunks.json", "w"))
    nl = sum(len(c) for c in chunks)
    print(f"{len(speak)} new lines -> {len(chunks)} scenes ({nl} voice entries, {sum(len(t) for c in chunks for _, t, _ in c)} chars) "
          f"in {len(out['b'])} batches; {len(songs)} songs ({sum(s['params']['duration'] for s in songs)} s) in {len(out['m'])} batches")


# ------------------------------------------------------------------ cutting
def fetch(url):
    os.makedirs(RAW, exist_ok=True)
    mp3 = f"{RAW}/{url.rsplit('/', 1)[-1]}"
    if not os.path.exists(mp3):
        subprocess.run(["curl", "-sSf", "--retry", "3", "-o", mp3, url], check=True)
    wav = mp3.rsplit(".", 1)[0] + ".wav"
    if not os.path.exists(wav):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ac", "1", "-ar", str(SR), wav], check=True)
    a, _ = sf.read(wav, dtype="float32")
    return a


def align(expected, words):
    """expected: list of token lists (one per line); words: [[t0, t1, word]]. Returns per-line (start, end) or None."""
    flat, owner = [], []
    for li, tl in enumerate(expected):
        for t in tl:
            flat.append(t)
            owner.append(li)
    heard, hidx = [], []
    for wi, (_, _, w) in enumerate(words):
        for t in toks(w):
            heard.append(t)
            hidx.append(wi)
    sm = difflib.SequenceMatcher(None, flat, heard, autojunk=False)
    hit = [None] * len(flat)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            hit[a + k] = hidx[b + k]
    res = []
    for li, tl in enumerate(expected):
        ids = [hit[i] for i in range(len(flat)) if owner[i] == li and hit[i] is not None]
        if len(ids) < max(1, len(tl) * .5):
            res.append(None)
        else:
            res.append((words[min(ids)][0], words[max(ids)][1], len(ids) / len(tl)))
    return res


def trim(a, thr=.012):
    e = np.abs(a)
    k = int(SR * .02)
    if len(a) < k * 3:
        return a
    env = np.convolve(e, np.ones(k) / k, "same")
    on = np.where(env > thr)[0]
    if not len(on):
        return a
    i0, i1 = max(0, on[0] - int(.03 * SR)), min(len(a), on[-1] + int(.08 * SR))
    b = a[i0:i1].copy()
    f = min(len(b) // 4, int(.012 * SR))
    b[:f] *= np.linspace(0, 1, f)
    b[-f:] *= np.linspace(1, 0, f)
    return b


def cut(ep, tag, urls, timings):
    urls, tim = json.load(open(urls)), json.load(open(timings))
    info = json.load(open(f"{HF}/{ep}{tag}_chunks.json"))
    os.makedirs(voices4.VDIR, exist_ok=True)
    bad, saved = [], 0
    for i, c in enumerate(info["chunks"]):
        u = urls.get(f"s{i}")
        if not u or u not in tim:
            bad += [(w, t) for w, t, _ in c]
            continue
        a = fetch(u)
        words = tim[u]
        spans = align([toks(t) for _, t, _ in c], words)
        alls = {}
        for li, ((w, text, who), sp) in enumerate(zip(c, spans)):
            if sp is None:
                bad.append((who, text))
                continue
            s0, s1, _ = sp
            prev_end = next((spans[k][1] for k in range(li - 1, -1, -1) if spans[k]), 0.0)
            next_st = next((spans[k][0] for k in range(li + 1, len(spans)) if spans[k]), len(a) / SR)
            tail = [w_[1] for w_ in words if s1 <= w_[0] < next_st - .05]     # words heard but not matched (spellings)
            if tail:
                s1 = max(s1, max(tail))
            head = [w_[0] for w_ in words if prev_end + .05 < w_[0] < s0]
            if head and li:
                s0 = min(s0, min(head))
            c0 = max(prev_end + .02, s0 - .25) if li else max(0.0, s0 - .25)
            c0 = min(c0, s0 - .02) if s0 > .05 else 0.0
            c1 = min(next_st - .02, s1 + .45)
            c1 = max(c1, s1 + .05)
            clip = trim(a[int(c0 * SR):int(c1 * SR)])
            if who == "all":
                alls.setdefault(text, []).append(clip)
            else:
                sf.write(voices4.path(who, text), clip, SR)
                saved += 1
        for text, parts in alls.items():               # everyone together: stack the four voices
            n = max(len(p) for p in parts)
            mix = np.zeros(n, np.float32)
            for p in parts:
                mix[:len(p)] += p
            mix /= max(1.0, np.abs(mix).max() / .9)
            sf.write(voices4.path("all", text), mix, SR)
            saved += 1
    for s in info["songs"]:
        u = urls.get(f"m{s['key']}")
        if not u or u not in tim:
            print("song missing:", s["title"])
            continue
        song_ingest(ep, s, fetch(u), tim[u])
    print(f"saved {saved} line clips; {len(bad)} lines not found")
    for w, t in bad[:40]:
        print("   MISSING", w, "|", t)
    json.dump(bad, open(f"{HF}/{ep}{tag}_missing.json", "w"))


def song_ingest(ep, s, a, words):
    import show
    mod = show.load(ep)
    show.JOBS = []
    segs = mod.episode()
    show.JOBS = None
    seg = next(x for x in segs if getattr(x, "key", None) == s["key"])
    os.makedirs(voices4.MDIR, exist_ok=True)
    expected, where, disp = [], [], []
    for si, sec in enumerate(seg.verses):
        for li, line in enumerate(sec["lines"]):
            ws = line.split()
            expected.append([t for w in ws for t in toks(w)])
            where.append((si, li))
            disp.append(ws)
    flat, owner = [], []
    for k, (tl, ws) in enumerate(zip(expected, disp)):
        for wi, w in enumerate(ws):
            for t in toks(w):
                flat.append(t)
                owner.append((k, wi))
    heard, hidx = [], []
    for wi, (_, _, w) in enumerate(words):
        for t in toks(w):
            heard.append(t)
            hidx.append(wi)
    sm = difflib.SequenceMatcher(None, flat, heard, autojunk=False)
    got = {}
    for a0, b0, n in sm.get_matching_blocks():
        for k in range(n):
            key = owner[a0 + k]
            w = words[hidx[b0 + k]]
            if key in got:
                got[key] = (min(got[key][0], w[0]), max(got[key][1], w[1]))
            else:
                got[key] = (w[0], w[1])
    out = []
    for k, ws in enumerate(disp):
        known = [(wi, got[(k, wi)]) for wi in range(len(ws)) if (k, wi) in got]
        if len(known) < max(1, len(ws) * .4):
            continue
        times = [None] * len(ws)
        for wi, tt in known:
            times[wi] = tt
        for wi in range(len(ws)):                      # fill gaps by spreading between known neighbours
            if times[wi] is None:
                lo = next(((j, times[j]) for j in range(wi - 1, -1, -1) if times[j]), None)
                hi = next(((j, times[j]) for j in range(wi + 1, len(ws)) if times[j]), None)
                if lo and hi:
                    span = (hi[1][0] - lo[1][1]) / (hi[0] - lo[0])
                    t0 = lo[1][1] + span * (wi - lo[0] - 1)
                    times[wi] = (t0, t0 + span * .9)
                elif lo:
                    t0 = lo[1][1] + .05 + .3 * (wi - lo[0] - 1)
                    times[wi] = (t0, t0 + .3)
                else:
                    t0 = hi[1][0] - .32 * (hi[0] - wi)
                    times[wi] = (t0, t0 + .3)
        si, li = where[k]
        for w, (t0, t1) in zip(ws, times):
            out.append([round(t0, 3), round(max(t1, t0 + .12), 3), w, si, li])
    out.sort(key=lambda x: x[0])
    ap, jp = voices4.song_paths(s["key"])
    sf.write(ap, a, SR)
    json.dump({"words": out, "title": s["title"], "heard": " ".join(w[2] for w in words)}, open(jp, "w"))
    nl = len({(w[3], w[4]) for w in out})
    print(f"song {s['title']}: {len(a) / SR:.1f}s, {nl}/{len(disp)} lines timed")


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    cmd = sys.argv[1]
    if cmd == "reqs":
        reqs(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
    elif cmd == "cut":
        cut(*sys.argv[2:6])
