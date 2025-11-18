from __future__ import annotations
from typing import Dict, List
from . import fetch, llm, tts, audio
from .config import SETTINGS

def run_pipeline(
    source_text: str,
    model: str | None = None,
    voice_a: str | None = None,
    voice_b: str | None = None,
    with_intro: bool = False,
    intro_path: str | None = None,
    out_path: str = "out/podcast.wav",
    dry_run: bool = False,
    max_tokens: int = 1200,
) -> Dict:
    # 1) LLM → dialogue
    data = llm.to_dialogue(model or SETTINGS.model, source_text, max_tokens=max_tokens)
    title = data.get("title", "Podcast Episode")
    lines: List[Dict] = data.get("dialogue", [])
    if dry_run:
        # Write the script only
        script_path = out_path.replace(".mp3", ".txt").replace(".wav", ".txt")
        import pathlib, json
        pathlib.Path(script_path).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(script_path).write_text(json.dumps(data, indent=2), encoding="utf-8")
        return {"title": title, "script_path": script_path, "out": None}

    # 2) TTS
    mp3s = tts.synth_lines_elevenlabs(lines, voice_a=voice_a or SETTINGS.voice_a, voice_b=voice_b or SETTINGS.voice_b)

    # 3) Assembly
    track = audio.assemble_dialogue_mp3s(mp3s, gap_ms=200)
    if with_intro and intro_path:
        track = audio.add_intro_music(track, intro_path=intro_path, duck_db=-6.0)

    audio.export_audio(track, out_path)
    return {"title": title, "out": out_path}
