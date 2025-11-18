import os
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv()

@dataclass
class Settings:
    model: str = os.getenv("MODEL", "openai")
    openai_api_key: str | None = os.getenv("OPENAI_API_KEY")
    google_api_key: str | None = os.getenv("GOOGLE_API_KEY")
    elevenlabs_api_key: str | None = os.getenv("ELEVENLABS_API_KEY")
    voice_a: str = os.getenv("VOICE_A", "Xb7hH8MSUJpSbSDYk0k2")  # Alice
    voice_b: str = os.getenv("VOICE_B", "JBFqnCBsd6RMkjVDRZzb")
    max_tokens: int = int(os.getenv("MAX_TOKENS", "1200"))
    with_intro: bool = os.getenv("WITH_INTRO", "false").lower() in {"1","true","yes"}

SETTINGS = Settings()
