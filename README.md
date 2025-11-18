# Blog → Voice Podcast (LLM + TTS)

Turn any article or blog post into a natural-sounding podcast dialogue.

## ✨ What it does
1. Fetches content from a URL (or reads a local .txt)
2. Summarizes it into a lively two-host dialogue using an LLM (OpenAI GPT-4o or Google Gemini)
3. Converts each line into speech with ElevenLabs (or dry-run text-only)
4. Stitches everything together; optionally adds intro music
5. Outputs a single audio file (WAV by default; MP3 requires ffmpeg)

---

## 🧰 Tech
- **LLM**: OpenAI (`gpt-4o-mini` by default) or Google Gemini (`gemini-1.5-flash`)
- **TTS**: ElevenLabs (choose voice IDs) — or dry-run to skip audio
- **Audio**: pydub for stitching/levels; built-in wave writer fallback for WAV exports
- **Extraction**: `trafilatura` for robust article text extraction

---

## 🚀 Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# edit .env and add your keys
# OPENAI_API_KEY=...
# GOOGLE_API_KEY=...      # optional if using Gemini
# ELEVENLABS_API_KEY=...  # optional for TTS; dry-run works without it

# Basic usage (URL):
python app.py --url "https://example.com/your-article" --out out/podcast.wav --model openai --with-intro

# From a local text file:
python app.py --file examples/sample_article.txt --out out/podcast.wav --model gemini --with-intro

# Dry-run (no TTS; prints dialogue and writes a script file):
python app.py --file examples/sample_article.txt --out out/podcast.wav --dry-run
```

> **Note**: Exporting MP3 requires `ffmpeg` installed and on your PATH. WAV export works without ffmpeg.

---

## 🔧 Configuration
Environment variables (.env):
```
OPENAI_API_KEY=your_openai_key
GOOGLE_API_KEY=your_gemini_key
ELEVENLABS_API_KEY=your_elevenlabs_key
```
CLI flags:
```
--url URL                  Fetch article from URL
--file PATH                Read plain text file
--model [openai|gemini]    Choose LLM backend (default: openai)
--voice-a VOICE_ID         ElevenLabs voice for Host A (default: Rachel)
--voice-b VOICE_ID         ElevenLabs voice for Host B (default: Adam)
--with-intro               Add intro music from examples/intro.wav
--out PATH                 Output audio file (.wav or .mp3) (default: out/podcast.wav)
--max-tokens INT           Max tokens for summary (default: 1200)
--dry-run                  Skip audio generation, only produce dialogue + script
```

---

## 🧪 Demo content
We included:
- `examples/sample_article.txt` – a short article to try locally
- `examples/intro.wav` – a tiny CC0 intro jingle (generated procedurally)

---

## 📝 Resume line
> Built an AI system that transforms written content into natural podcast dialogues using LLMs and generative speech synthesis.

---

## 🧱 Project layout
```
podcast_gen/
  config.py        # env + defaults
  fetch.py         # URL/file loaders
  llm.py           # OpenAI/Gemini dialogue generation
  tts.py           # ElevenLabs TTS
  audio.py         # assembly, intro, export
  pipeline.py      # orchestration
app.py             # CLI
requirements.txt
.env.example
```

---

## ⚠️ Notes & Tips
- If `trafilatura` struggles on a URL, pass `--file` with cleaned text.
- To use MP3 output, install ffmpeg (`brew install ffmpeg`, `choco install ffmpeg`, or your package manager).
- ElevenLabs voice IDs: use any you like from your account; defaults are common public voices (`Rachel`, `Adam`).

---

## 📄 License
MIT
