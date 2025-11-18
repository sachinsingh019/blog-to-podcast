from __future__ import annotations
import importlib
importlib.import_module("bootstrap_patch")

# -------------------------------------------------------------------------------

# -------------------------------------------------------------------------------

import argparse, sys, pathlib, os
from podcast_gen.config import SETTINGS
from podcast_gen import fetch
from podcast_gen.pipeline import run_pipeline

def main():
    ap = argparse.ArgumentParser(description="Blog → Voice Podcast")
    ag = ap.add_mutually_exclusive_group(required=True)
    ag.add_argument("--url", help="Article URL")
    ag.add_argument("--file", help="Path to text file")
    ap.add_argument("--model", default=SETTINGS.model, choices=["openai","gemini"], help="LLM backend")
    ap.add_argument("--voice-a", default=SETTINGS.voice_a, help="ElevenLabs voice for Host A (ID or name)")
    ap.add_argument("--voice-b", default=SETTINGS.voice_b, help="ElevenLabs voice for Host B (ID or name)")
    ap.add_argument("--with-intro", action="store_true", help="Add intro music")
    ap.add_argument("--out", default="out/podcast.wav", help="Output path (.wav or .mp3)")
    ap.add_argument("--max-tokens", type=int, default=SETTINGS.max_tokens)
    ap.add_argument("--dry-run", action="store_true", help="Skip TTS; output dialogue JSON only")
    args = ap.parse_args()

    if args.url:
        text = fetch.fetch_text_from_url(args.url)
    else:
        text = fetch.read_text_file(args.file)

    intro_path = str(pathlib.Path("examples/intro.wav")) if args.with_intro else None

    result = run_pipeline(
        source_text=text,
        model=args.model,
        voice_a=args.voice_a,
        voice_b=args.voice_b,
        with_intro=bool(args.with_intro),
        intro_path=intro_path,
        out_path=args.out,
        dry_run=bool(args.dry_run),
        max_tokens=args.max_tokens,
    )
    if result.get("out"):
        print(f"✅ Done: {result['out']}")
    else:
        print(f"📝 Script written to: {result.get('script_path')}")

if __name__ == "__main__":
    try:
        main()
    except Exception:
        # Print full traceback (temporary diagnostic) so we can see where 'proxies' is coming from
        import traceback, sys
        traceback.print_exc()
        sys.exit(1)

