# Voices v3 (Episode 14 on)

Goal: very clear, natural, well-spoken English voices, with character coming second.

- **Speech** uses one top kokoro voice per character (Bubbs af_heart, Pip af_bella, Momo bf_emma, Tuck am_michael). A small formant-preserving pitch shift (Rubber Band R3) gives each character its pitch. Speech is never sped up.
- **Singing**: each sung line is spoken as one natural phrase. Then the phonemes are timed and fitted to the melody:
  - Rubber Band time map: each vowel lands on its note, and only vowels are held.
  - Rubber Band pitch map: formant-preserving pitch toward the notes.
- **Phoneme timings**: `assets/kokoro_timed.onnx` is kokoro.onnx with one extra output, `duration`, so that `Kokoro.create_timed` works. Make it with onnx:
  1. Add a `Cast` node from `/encoder/Round_output_0` to `duration` (INT64).
  2. Add `duration` to the graph outputs.
- **Needs**: `apt install rubberband-cli`, and `pip install onnx pyworld`.
- **bfx3.py** provides the episode side:
  - colour grade (one 256³ colour cube plus a vignette)
  - livelier motion
  - capped pose caches, because smooth arm motion creates many poses
  - the Song hook that turns per-word vocal calls into one natural phrase per sung line
