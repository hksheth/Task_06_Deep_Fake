
# Optional high-quality TTS using Coqui TTS. You may need a GPU / proper drivers.
# pip install TTS
from TTS.api import TTS
import argparse
from pydub import AudioSegment

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    # Choose two different models or speakers to differentiate HOST and GUEST
    # Example models (subject to availability):
    model_host = "tts_models/en/ljspeech/tacotron2-DDC"
    model_guest = "tts_models/en/vctk/vits"

    tts_host = TTS(model_host)
    tts_guest = TTS(model_guest)

    host_segments, guest_segments = [], []
    combined = []

    with open(args.script, "r") as f:
        for raw in f:
            line = raw.strip()
            if not line or ":" not in line:
                continue
            speaker, text = line.split(":", 1)
            speaker = speaker.strip().upper()
            text = text.strip()
            wav_path = f"coqui_{speaker}_{len(combined)}.wav"
            if speaker == "HOST":
                tts_host.tts_to_file(text=text, file_path=wav_path)
            else:
                tts_guest.tts_to_file(text=text, file_path=wav_path)
            combined.append(AudioSegment.from_wav(wav_path))
            combined.append(AudioSegment.silent(duration=250))

    final = sum(combined[1:], combined[0])
    final.export(args.out, format="wav")
    print(f"Wrote {args.out}")

if __name__ == "__main__":
    main()
