# Brainy Bubbs video generator (source)

Everything on the channel is rendered by these Python scripts (Pillow frames piped to ffmpeg, kokoro-onnx voices, synthesized music).

## Set up
    pip install pillow numpy soundfile kokoro-onnx pyworld
    # ffmpeg must be installed
    # put kokoro.onnx and voices.bin (kokoro-onnx model release files) into assets/
    python3 fetch_emoji.py        # emoji art into build/emoji

## What makes what
- `count1000.py`, `render.py`, `config.py`, `audio.py` - counting videos (1-100, 1-1000, dance)
- `lessons.py`, `topics.py` - long lessons: alphabet, colours, shapes, animals, days
- `shorts.py`, `covers.py`, `learn_plan.json` - shorts, reels and their covers
- `brand.py` - logo, banner, profile art
- `show.py` (engine), `chars.py` (cast), `voices.py` (speaking + singing voices), `ep1.py`, `ep2.py` - Bubbs & Friends 30 minute episodes

## Bubbs & Friends
    python3 show.py ep1 --plan      # timing plan
    python3 show.py ep1 --audio     # voices + music
    python3 show.py ep1 --render    # out/final/<slug>.mp4
A new episode is a new `epN.py` built from the same helpers as `ep2.py`.
