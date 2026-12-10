#!/usr/bin/env python3
"""Clone a consenting speaker's voice with Alibaba Cloud Model Studio (Singapore) and read talk.txt.

Steps (run in order):
  1. python3 clonevoice.py trim   --start 70 --end 118
       Cuts one speaker's clean span from the meeting mp3 into sample.wav.
  2. Upload sample.wav to a public URL (OSS bucket with a signed URL works), then:
     python3 clonevoice.py enroll --url https://.../sample.wav
       Creates the voice and saves voice_id to voice_id.txt.
  3. python3 clonevoice.py speak
       Reads talk.txt and writes talk.mp3.

Both enroll and speak need --consented, a statement that the speaker agreed in writing.
Requires: pip install dashscope, ffmpeg, and DASHSCOPE_API_KEY (Singapore key) in the environment.
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "2026-12-09 14-50-57.mp3"
SAMPLE = HERE / "sample.wav"
TEXT = HERE / "talk.txt"
VOICE_FILE = HERE / "voice_id.txt"
OUTPUT = HERE / "talk.mp3"

# Singapore (international) endpoints
HTTP_URL = "https://dashscope-intl.aliyuncs.com/api/v1"
WS_URL = "wss://dashscope-intl.aliyuncs.com/api-ws/v1/inference"
DEFAULT_MODEL = "cosyvoice-v3-plus"  # check the Model Studio console for models offered in Singapore


def setup_dashscope():
    import dashscope

    envfile = HERE / ".env"
    if envfile.exists():
        for line in envfile.read_text().splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "DASHSCOPE_API_KEY" and value.strip():
                os.environ.setdefault("DASHSCOPE_API_KEY", value.strip())
    key = os.environ.get("DASHSCOPE_API_KEY")
    if not key:
        sys.exit("Set DASHSCOPE_API_KEY (a Singapore region key) first.")
    dashscope.api_key = key
    dashscope.base_http_api_url = HTTP_URL
    dashscope.base_websocket_api_url = WS_URL
    return dashscope


def require_consent(args):
    if not args.consented:
        sys.exit("Refusing to continue: pass --consented to confirm the speaker agreed to voice cloning.")


def cmd_trim(args):
    if args.end - args.start < 10:
        sys.exit("Use at least 10 seconds of audio.")
    subprocess.run(
        ["ffmpeg", "-y", "-ss", str(args.start), "-to", str(args.end), "-i", str(SOURCE),
         "-ac", "1", "-ar", "24000", "-af", "highpass=f=80,loudnorm", str(SAMPLE)],
        check=True,
    )
    print(f"Wrote {SAMPLE}. Listen to it: it must contain only one speaker.")


def cmd_enroll(args):
    require_consent(args)
    setup_dashscope()
    from dashscope.audio.tts_v2 import VoiceEnrollmentService

    svc = VoiceEnrollmentService()
    voice_id = svc.create_voice(target_model=args.model, prefix=args.prefix, url=args.url)
    VOICE_FILE.write_text(f"{args.model}\n{voice_id}\n")
    print(f"Voice created: {voice_id} (saved to {VOICE_FILE.name}). Keep it private.")


def cmd_speak(args):
    require_consent(args)
    setup_dashscope()
    from dashscope.audio.tts_v2 import SpeechSynthesizer

    if not VOICE_FILE.exists():
        sys.exit("Run enroll first.")
    model, voice_id = VOICE_FILE.read_text().split()
    text = TEXT.read_text().strip()
    synth = SpeechSynthesizer(model=model, voice=voice_id)
    audio = synth.call(text)
    if not audio:
        sys.exit("No audio returned.")
    OUTPUT.write_bytes(audio)
    print(f"Wrote {OUTPUT} ({len(text)} characters).")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("trim")
    t.add_argument("--start", type=float, required=True, help="seconds into the mp3")
    t.add_argument("--end", type=float, required=True)
    t.set_defaults(func=cmd_trim)

    e = sub.add_parser("enroll")
    e.add_argument("--url", required=True, help="public URL of sample.wav")
    e.add_argument("--model", default=DEFAULT_MODEL)
    e.add_argument("--prefix", default="ginger", help="letters/digits only, under 10 chars")
    e.add_argument("--consented", action="store_true")
    e.set_defaults(func=cmd_enroll)

    s = sub.add_parser("speak")
    s.add_argument("--consented", action="store_true")
    s.set_defaults(func=cmd_speak)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
