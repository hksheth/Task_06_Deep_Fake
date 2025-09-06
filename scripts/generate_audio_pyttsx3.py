import argparse
import time
import pyttsx3
from pydub import AudioSegment

def list_voices(engine):
    voices = engine.getProperty("voices")
    print("Available voices:")
    for i, v in enumerate(voices):
        # Some fields can be missing on certain macOS voices
        name = getattr(v, "name", "Unknown")
        lang = getattr(v, "languages", [])
        print(f"[{i}] {name} - {lang} - id={v.id}")

def synth_line(engine, text, rate=None, voice_index=None, out_path="line.wav"):
    if rate is not None:
        engine.setProperty("rate", rate)
    if voice_index is not None:
        voices = engine.getProperty("voices")
        engine.setProperty("voice", voices[voice_index].id)
    engine.save_to_file(text, out_path)
    engine.runAndWait()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--voice_host", type=int, default=0)
    ap.add_argument("--voice_guest", type=int, default=1)
    ap.add_argument("--rate", type=int, default=170)
    ap.add_argument("--gap_ms", type=int, default=250)
    ap.add_argument("--list_voices", action="store_true")
    args = ap.parse_args()

    engine = pyttsx3.init()  # macOS uses 'nsss' driver via pyobjc

    if args.list_voices:
        list_voices(engine)
        return

    lines = []
    with open(args.script, "r") as f:
        for raw in f:
            line = raw.strip()
            if not line or ":" not in line:
                continue
            speaker, text = line.split(":", 1)
            speaker = speaker.strip().upper()
            text = text.strip()
            lines.append((speaker, text))

    chunks = []
    for i, (speaker, text) in enumerate(lines):
        temp_path = f"tmp_{i}.wav"
        voice_idx = args.voice_host if speaker == "HOST" else args.voice_guest
        synth_line(engine, text, rate=args.rate, voice_index=voice_idx, out_path=temp_path)
        time.sleep(0.05)  # give FS a beat
        seg = AudioSegment.from_wav(temp_path)
        chunks.append(seg)
        chunks.append(AudioSegment.silent(duration=args.gap_ms))

    if not chunks:
        final = AudioSegment.silent(duration=500)
    else:
        final = chunks[0]
        for seg in chunks[1:]:
            final += seg

    final.export(args.out, format="wav")
    print(f"Wrote {args.out}")

if __name__ == "__main__":
    main()
