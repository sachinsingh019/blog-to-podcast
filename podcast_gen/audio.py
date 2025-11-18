from __future__ import annotations
from typing import List, Dict, Optional
from pathlib import Path
from pydub import AudioSegment
import io, os

def assemble_dialogue_mp3s(mp3_blobs: List[bytes], gap_ms: int = 200) -> AudioSegment:
    combined = AudioSegment.silent(duration=0)
    for blob in mp3_blobs:
        seg = AudioSegment.from_file(io.BytesIO(blob), format="mp3")
        combined += seg + AudioSegment.silent(duration=gap_ms)
    return combined

def add_intro_music(main: AudioSegment, intro_path: str | Path, duck_db: float = -6.0) -> AudioSegment:
    intro = AudioSegment.from_file(str(intro_path))
    # Simple ducking: lower intro, then concat
    intro = intro + duck_db
    return intro + main

def export_audio(seg: AudioSegment, out_path: str):
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.suffix.lower() == ".mp3":
        # Requires ffmpeg
        seg.export(str(out), format="mp3", bitrate="192k")
    else:
        seg.export(str(out), format="wav")
