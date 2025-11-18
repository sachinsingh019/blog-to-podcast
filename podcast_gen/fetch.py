from __future__ import annotations
import pathlib, re, requests
from bs4 import BeautifulSoup

def _clean_text(txt: str) -> str:
    # normalize whitespace
    txt = re.sub(r'\r+', '\n', txt)
    txt = re.sub(r'\n{3,}', '\n\n', txt)
    txt = re.sub(r'[ \t]{2,}', ' ', txt)
    return txt.strip()

def fetch_text_from_url(url: str) -> str:
    # simple reader-friendly extraction without lxml
    headers = {"User-Agent": "Mozilla/5.0 (blog-to-podcast)"}
    r = requests.get(url, headers=headers, timeout=20)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")

    # strip scripts/styles/nav/footer
    for tag in soup(["script","style","noscript","svg","nav","footer","form","aside"]):
        tag.decompose()

    # try common article containers
    candidates = []
    selectors = [
        "[role=main]", "article", "main", ".post-content", ".article-content",
        "#content", ".content", ".entry-content", ".post", ".story-body"
    ]
    for sel in selectors:
        for el in soup.select(sel):
            t = el.get_text(separator="\n")
            candidates.append(t)

    # fallback: use body text
    if not candidates:
        candidates.append(soup.get_text(separator="\n"))

    # pick the longest reasonable block
    text = max(candidates, key=lambda s: len(s))
    return _clean_text(text)

def read_text_file(path: str | pathlib.Path) -> str:
    p = pathlib.Path(path)
    return p.read_text(encoding='utf-8')
