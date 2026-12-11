#!/usr/bin/env python3
"""Clone a consenting speaker's voice with the Qwen-Audio-TTS models (Alibaba Cloud Model Studio, Singapore).

One-time setup (sample.wav, one speaker only, 10 to 30 seconds, is the voice that gets cloned):
  python3 qwenvoice.py enroll --consented                         # sample.wav -> voice_id.txt
  python3 qwenvoice.py enroll --consented --audio calm.wav --prefix calm --seconds 15
                                                                  # enroll a different clip (overwrites voice_id.txt)

Speak is the default job, so the word "speak" is optional: "qwenvoice.py --consented --text talk.txt".
Warm by default: speech uses a slightly warmer, friendly tone unless you pass --instruction or --plain.
You write the emotion tags into the text file yourself (list below). Unknown tags give a warning.
  python3 qwenvoice.py --consented --text talk.txt --plain  # no style prompt

The text always comes from a file (--text is required). With no --out, the audio is named after the
text file and the style:
  python3 qwenvoice.py --consented --text talk.txt          # talk.wav
  python3 qwenvoice.py --consented --text hello.txt         # hello.wav
  python3 qwenvoice.py --consented --text talk.txt --instruction "Speak warmly."   # talk-speak-warmly.wav
  python3 qwenvoice.py --consented --text hello.txt --outdir out   # out/hello.wav (folder is created)
  python3 qwenvoice.py --consented --text talk.txt --out my/own/name.wav   # your own name
  A text that starts with a tag, such as [excited]Hi there, is named hello-excited.wav.

Style with --instruction (same language as the text):
  python3 qwenvoice.py --consented --text talk.txt --instruction "Speak in a warm and happy tone."
  python3 qwenvoice.py --consented --text talk.txt --instruction "Speak in a calm, steady tone, at a relaxed pace."
  python3 qwenvoice.py --consented --text talk.txt --instruction "Speak gently and kindly, like comforting a friend."
  python3 qwenvoice.py --consented --text talk.txt --instruction "Speak with excitement and energy."
  python3 qwenvoice.py --consented --text talk.txt --instruction "Speak slowly and clearly."

Style with emotion tags typed into the text. A tag applies until the next tag:
  [excited]What a beautiful day![laughing] Let us go outside.
  [serious]Please pay attention. [empathetic]I know this is hard.
  [whispers]Come closer. [very fast]Now run!
  Control tags: sad, amazed, angry, excited, sarcastic, curious, bored, tired, scornful, shouting,
    asmr, panicked, mischievously, empathetic, whispers, reluctantly, crying, serious,
    very slowly, very fast, trembling, deep and loud shouting, like dracula
  Sound tags (add a sound, keep the style): gasp, sighing, clears throat, giggles, laughing, cough, snorts

Compare versions of one text:
  for i in warm calm serious; do
    python3 qwenvoice.py --consented --text talk.txt --instruction "Speak in a $i tone." --outdir versions
  done

Needs DASHSCOPE_API_KEY (Singapore key) in the environment or in .env next to this file.
Optional in .env: DASHSCOPE_WORKSPACE_ID, which switches to the workspace endpoint
  https://<WorkspaceId>.ap-southeast-1.maas.aliyuncs.com
Uses only the standard library plus `requests`.
"""
import argparse
import base64
import json
import os
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
SAMPLE = HERE / "sample.wav"
VOICE_FILE = HERE / "voice_id.txt"
DEFAULT_MODEL = "qwen-audio-3.1-tts-plus"  # a voice only works with the model it was enrolled for
DEFAULT_INSTRUCTION = "Speak in a slightly warmer, friendly tone."  # used unless --instruction or --plain
STYLE_TAGS = ["sad", "amazed", "deep and loud shouting", "trembling", "angry", "excited", "sarcastic", "curious",
              "like dracula", "bored", "tired", "scornful", "shouting", "asmr", "panicked", "mischievously",
              "empathetic", "whispers", "reluctantly", "crying", "serious", "very slowly", "very fast"]
SOUND_TAGS = ["gasp", "sighing", "clears throat", "giggles", "laughing", "cough", "snorts"]



def load_env():
    envfile = HERE / ".env"
    if envfile.exists():
        for line in envfile.read_text().splitlines():
            name, _, value = line.partition("=")
            if name.strip() and value.strip():
                os.environ.setdefault(name.strip(), value.strip())


def base_url():
    ws = os.environ.get("DASHSCOPE_WORKSPACE_ID")
    if ws:
        return f"https://{ws}.ap-southeast-1.maas.aliyuncs.com/api/v1/services/audio/tts"
    return "https://dashscope-intl.aliyuncs.com/api/v1/services/audio/tts"


def post(path, body):
    key = os.environ.get("DASHSCOPE_API_KEY")
    if not key:
        sys.exit("Set DASHSCOPE_API_KEY (a Singapore region key) in .env first.")
    r = requests.post(
        f"{base_url()}/{path}",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        data=json.dumps(body),
        timeout=120,
    )
    try:
        data = r.json()
    except ValueError:
        sys.exit(f"HTTP {r.status_code}: {r.text[:300]}")
    if r.status_code != 200:
        sys.exit(f"HTTP {r.status_code}: {json.dumps(data, ensure_ascii=False)[:500]}")
    return data


def require_consent(args):
    if not args.consented:
        sys.exit("Refusing to continue: pass --consented to confirm the speaker agreed to voice cloning.")


def cmd_enroll(args):
    require_consent(args)
    audio = "data:audio/wav;base64," + base64.b64encode(Path(args.audio).read_bytes()).decode("ascii")
    data = post("customization", {
        "model": "voice-enrollment",
        "input": {
            "action": "create_voice",
            "target_model": args.model,
            "prefix": args.prefix,
            "audio": audio,
            "language_hints": [args.language],
            "max_prompt_audio_length": args.seconds,
            "enable_volume_normalization": "true",
        },
    })
    voice_id = data["output"]["voice_id"]
    print(f"Created {voice_id}, waiting for it to be ready...")
    for _ in range(60):
        status = post("customization", {
            "model": "voice-enrollment",
            "input": {"action": "query_voice", "voice_id": voice_id},
        })["output"].get("status")
        if status == "OK":
            VOICE_FILE.write_text(f"{args.model}\n{voice_id}\n")
            print(f"Ready. Saved to {VOICE_FILE.name}. Keep it private.")
            return
        if status == "UNDEPLOYED":
            sys.exit("The voice failed review and cannot be used. Try a different clip.")
        time.sleep(2)
    sys.exit("Timed out waiting for the voice. Run again later.")


def slug(value, limit=30):
    import re

    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")[:limit].strip("-")


def auto_name(text_file, text, instruction):
    """talk.txt + instruction "Speak in a warm and happy tone." -> talk-speak-in-a-warm-and-happy-tone.wav"""
    import re

    parts = [text_file.stem]
    if instruction and instruction != DEFAULT_INSTRUCTION:
        parts.append(slug(instruction))
    else:
        first_tag = re.match(r"\s*\[([^\]]+)\]", text)
        if first_tag:
            parts.append(slug(first_tag.group(1)))
    return "-".join(p for p in parts if p) + ".wav"


def check_tags(text):
    import re

    known = set(STYLE_TAGS + SOUND_TAGS)
    for tag in re.findall(r"\[([^\]]*)\]", text):
        if tag.strip().lower() not in known:
            print(f"Warning: [{tag}] is not a documented tag and may be ignored.", file=sys.stderr)


def cmd_speak(args):
    require_consent(args)
    if not VOICE_FILE.exists():
        sys.exit("Run enroll first.")
    model, voice_id = VOICE_FILE.read_text().split()
    text_file = Path(args.text)
    if not text_file.is_file():
        sys.exit(f"Text file not found: {text_file}")
    text = text_file.read_text().strip()
    if not text:
        sys.exit(f"Text file is empty: {text_file}")
    instruction = None if args.plain else (args.instruction or DEFAULT_INSTRUCTION)
    check_tags(text)
    body = {"model": model, "input": {"text": text, "voice": voice_id, "format": "wav", "sample_rate": 24000}}
    if instruction:
        body["input"]["instruction"] = instruction
    data = post("SpeechSynthesizer", body)
    url = data["output"]["audio"]["url"]
    audio = requests.get(url, timeout=120)
    audio.raise_for_status()
    out = Path(args.out) if args.out else Path(args.outdir) / auto_name(text_file, text, instruction)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(audio.content)
    print(f"Wrote {out} ({len(text)} characters).")


def main():
    load_env()
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    e = sub.add_parser("enroll")
    e.add_argument("--audio", default=str(SAMPLE), help="reference audio, one speaker only")
    e.add_argument("--model", default=DEFAULT_MODEL)
    e.add_argument("--prefix", default="ginger", help="letters and digits only, up to 10")
    e.add_argument("--language", default="en")
    e.add_argument("--seconds", type=float, default=20.0, help="how much audio to use, 3 to 30")
    e.add_argument("--consented", action="store_true")
    e.set_defaults(func=cmd_enroll)

    s = sub.add_parser("speak")
    s.add_argument("--text", required=True, help="text file to read (always a file, never inline text)")
    s.add_argument("--out", default=None, help="output wav path (default: auto name, see below)")
    s.add_argument("--outdir", default=".", help="folder for auto named files, created if missing")
    s.add_argument("--instruction", default=None, help="style prompt, default is a slightly warmer, friendly tone")
    s.add_argument("--plain", action="store_true", help="send no style prompt at all")
    s.add_argument("--consented", action="store_true")
    s.set_defaults(func=cmd_speak)

    argv = sys.argv[1:]
    if argv and argv[0] not in ("enroll", "speak", "-h", "--help"):
        argv.insert(0, "speak")  # speak is the default job
    args = p.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
