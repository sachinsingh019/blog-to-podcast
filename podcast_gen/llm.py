from __future__ import annotations
import json, re
from typing import Dict

SYSTEM_PROMPT = """You are a podcast scriptwriter. Convert the given article into a lively, concise dialogue between two hosts (A and B).
- Keep it friendly, informative, and engaging.
- Use short turns, natural phrasing, and add brief signposts.
- Include a 1–2 sentence hook up top and a crisp outro.
- Avoid hallucinating facts; if unsure, say so.
Return JSON with: {"title": str, "dialogue": [{"speaker":"A"|"B","text":str}]}.
Aim for 6–14 turns depending on article length."""

def _openai_dialogue(article: str, max_tokens: int = 1200) -> Dict:
    from openai import OpenAI
    client = OpenAI()
    # Use Chat Completions for broad SDK compatibility
    rsp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": article},
        ],
        temperature=0.7,
        max_tokens=max_tokens,
    )
    text = rsp.choices[0].message.content or ""
    # Try to parse a JSON object from the response
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except Exception:
            pass
    return {"title": "Podcast Episode", "dialogue": [{"speaker": "A", "text": text}]}

def _gemini_dialogue(article: str, max_tokens: int = 1200) -> Dict:
    import google.generativeai as genai
    import os
    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
    model = genai.GenerativeModel("gemini-1.5-flash")
    prompt = SYSTEM_PROMPT + "\n\nARTICLE:\n" + article[:200000]
    rsp = model.generate_content(prompt)
    text = (rsp.text or "")
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        try:
            return json.loads(m.group(0))
        except Exception:
            pass
    return {"title": "Podcast Episode", "dialogue": [{"speaker": "A", "text": text}]}

def to_dialogue(backend: str, article: str, max_tokens: int = 1200) -> Dict:
    backend = (backend or "openai").lower()
    if backend == "gemini":
        return _gemini_dialogue(article, max_tokens=max_tokens)
    return _openai_dialogue(article, max_tokens=max_tokens)
