"""v4 voices for Bubbs & Friends: premium studio voices (made on Higgsfield, ElevenLabs v4) instead of local TTS.

The episode build never calls a network service. Lines are generated in batches outside the build (hf4.py makes the
request files, the clips are cut from whole-scene recordings by hf4.py ingest) and cached as WAV files here, keyed
by character and text. speak() only looks a line up; a missing line raises Missing so it can't slip into a render.
"""
import hashlib, os, json
import soundfile as sf
import config

VDIR = f"{config.BUILD}/show/voice4"
MDIR = f"{config.BUILD}/show/music4"

# character -> (Higgsfield preset voice id, preset name). Picked 2 Jan 2027 from auditions by pitch and range:
# bright, warm and clear; Pip the highest, Tuck a slow young boy.
CAST = {
    "bubbs": ("032386ec-491b-5bdc-81ac-49e9a6a2c89d", "Daisy"),
    "pip": ("09878754-f20b-5330-9790-58a8027ab5b2", "Gracie"),
    "momo": ("7367e919-3069-5a0b-939e-dfb1c0fd91b4", "Isla"),
    "tuck": ("e18664a7-ee4f-5273-acf8-533eb24cd366", "Miles"),
}
SAY = {"Bubbs": "Bubbs"}


class Missing(Exception):
    pass


def key(who, text):
    return hashlib.md5(f"v4|{who}|{text}".encode()).hexdigest()[:16]


def path(who, text):
    return f"{VDIR}/{key(who, text)}.wav"


def speak(who, text):
    p = path(who, text)
    if not os.path.exists(p):
        raise Missing(f"{who}: {text}")
    return p


def have(who, text):
    return os.path.exists(path(who, text))


def dur(p):
    i = sf.info(p)
    return i.frames / i.samplerate


def song_paths(k):
    return f"{MDIR}/{k}.wav", f"{MDIR}/{k}.json"


def song_ready(k):
    a, j = song_paths(k)
    return os.path.exists(a) and os.path.exists(j)


def song_load(k):
    a, j = song_paths(k)
    return a, json.load(open(j))
