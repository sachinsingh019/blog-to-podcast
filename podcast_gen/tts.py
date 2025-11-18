from __future__ import annotations
from typing import Iterable, List, Dict
import io, os

def synth_lines_elevenlabs(lines: List[Dict], voice_a: str = "Rachel", voice_b: str = "Adam") -> List[bytes]:
    """Return a list of audio bytes (mp3) per line using ElevenLabs."""
    from elevenlabs.client import ElevenLabs
    client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))
    out: List[bytes] = []
    for ln in lines:
        voice = voice_a if ln.get("speaker") == "A" else voice_b
        audio = client.text_to_speech.convert(
            text=ln["text"],
            voice_id=voice, # voice id or name
            model_id="eleven_multilingual_v2",
            output_format="mp3_44100_128",
        )
        # audio is a generator yielding bytes
        buf = io.BytesIO()
        for chunk in audio:
            if chunk: buf.write(chunk)
        out.append(buf.getvalue())
    return out
