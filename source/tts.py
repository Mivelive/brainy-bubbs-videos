import os, sys, numpy as np, soundfile as sf, config
from kokoro_onnx import Kokoro
keys = []
for s in config.programme():
    for k in config.phrases_for(s):
        if k not in keys: keys.append(k)
if "--1000" in sys.argv:
    keys = [config.word(i) for i in range(1, 1001)] + config.K_EXTRA + [config.word(i*100).capitalize() + "!" for i in range(1, 10)]
todo = [k for k in keys if not os.path.exists(config.clip_file(k))]
print(len(keys), "phrases,", len(todo), "to synthesize", flush=True)
if todo:
    k = Kokoro(f"{config.ASSETS}/kokoro.onnx", f"{config.ASSETS}/voices.bin")
    for key in todo:
        a, sr = k.create(config.clip_text(key), voice="af_heart", speed=0.88, lang="en-us")
        idx = np.where(np.abs(a) > 0.01)[0]
        a = a[max(0, idx[0] - int(0.02*sr)): idx[-1] + int(0.12*sr)]
        a = a / max(1e-6, np.abs(a).max()) * 0.9
        sf.write(config.clip_file(key), a, sr)
print("done")
