# Task_06_Deep_Fake

A complete, free, and reproducible pipeline to transform a data narrative into an AI-generated interview (audio-first, optional video).  
Dataset: `constructure-world-championship.csv` (Motorcycle Constructors' titles by class, 1949–2021).

## 0) Overview

- **Goal:** Turn a short narrative about the dataset into a synthetic “street interview”-style conversation between a host and a guest data expert.
- **Output:** One combined audio file (MP3/WAV) with two distinct synthetic voices + optional audiogram video.
- **Stack (free):**
  - Python 3.10+
  - `pyttsx3` (offline TTS) or Coqui `TTS` (optional, higher quality)
  - `pydub` for stitching/volume/pauses
  - `matplotlib` for simple visuals (already generated in `/outputs`)
  - (Optional) `ffmpeg` CLI for exporting and audiograms

> Ethical note: Do **not** impersonate real people without consent. Include a watermark/disclaimer that the audio is AI-generated.

## 1) Set up environment

```bash
git clone <your-repo-url>
cd Task_06_Deep_Fake

# Recommended: create a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

pip install -r requirements.txt

# Optional (higher quality voices):
# pip install TTS
# Also install ffmpeg if you want MP3 export or audiograms
```

## 2) Explore the data (already summarized)

- Data is provided in `data/constructure-world-championship.csv`.
- Quick summary and charts are already saved in `/outputs`:
  - `dataset_summary.txt`
  - `top10_constructors.png`
  - `titles_by_class.png`
  - `titles_per_decade.png`

If you want to regenerate analysis or create new charts, open a notebook in `/notebooks` and use `pandas`/`matplotlib`.

## 3) Narrative → Interview script

- The interview script is in `assets/interview_script.txt`.
- You can edit names, tone, or add context.
- Keep each line prefixed with the speaker name in ALL CAPS, e.g., `HOST:` or `GUEST:`.

## 4) Synthesize audio (two free paths)

### Path A — **Offline & simple (recommended):** `pyttsx3`

```bash
python scripts/generate_audio_pyttsx3.py   --script assets/interview_script.txt   --out outputs/interview.wav   --voice_host 0   --voice_guest 1   --rate 170   --gap_ms 250
```

Notes:
- `--voice_host` and `--voice_guest` are integer indices of the installed voices on your machine (script will list them).
- Use `--rate` to slow/speed speech; `--gap_ms` inserts a small pause between lines.

### Path B — **Higher quality (optional):** Coqui TTS

```bash
# Example: two different speakers with two different models/voices
python scripts/generate_audio_coqui.py   --script assets/interview_script.txt   --out outputs/interview_coqui.wav
```

You may need to choose specific models/voices inside the script depending on your platform/GPU.

## 5) Export to MP3 and/or make an audiogram (optional)

```bash
# WAV -> MP3 (requires ffmpeg)
ffmpeg -i outputs/interview.wav -b:a 192k outputs/interview.mp3

# Simple audiogram (static image + audio)
ffmpeg -loop 1 -i assets/cover.png -i outputs/interview.mp3 -c:v libx264 -tune stillimage -c:a aac -b:a 192k -shortest outputs/interview_audiogram.mp4
```

You can replace `assets/cover.png` with your own banner or a chart from `/outputs`.

## 6) Documentation & Prompts

- `prompts/prompt_llm.txt` contains LLM prompts used to turn dataset insights into interview answers.
- Update this as you iterate (include date/time).

## 7) Submission checklist

- Push the repository to GitHub as **Task_06_Deep_Fake**.
- Email the link to your instructor.
- Complete your time reporting in Qualtrics.

## 8) License & Attribution

- MIT License (see `LICENSE`).
- Data source: provided CSV.
- Generated audio is synthetic; include a disclaimer where published.

---

*Last updated:* 2025-09-06
