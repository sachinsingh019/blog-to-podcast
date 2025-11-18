# list_eleven_voices_rest.py
import os, sys, json

API_KEY = os.environ.get("ELEVENLABS_API_KEY")
if not API_KEY:
    sys.exit("❌ Set ELEVENLABS_API_KEY environment variable before running this script.")

import requests

URL = "https://api.elevenlabs.io/v1/voices"  # returns list of voices for your account

headers = {
    "xi-api-key": API_KEY,
    "Content-Type": "application/json",
}

resp = requests.get(URL, headers=headers, timeout=15)
if resp.status_code != 200:
    print("ERROR: status_code:", resp.status_code, "body:", resp.text)
    sys.exit(1)

data = resp.json()
# data may be a dict with "voices" or a list depending on API surface; handle both
voices = data.get("voices") if isinstance(data, dict) else data

if not voices:
    print("No voices found. Response:", json.dumps(data, indent=2, ensure_ascii=False))
    sys.exit(1)

for v in voices:
    # fields vary by version; try common names
    vid = v.get("voice_id") or v.get("id") or v.get("voiceId")
    name = v.get("name") or v.get("display_name") or v.get("label")
    category = v.get("category")
    print(json.dumps({"id": vid, "name": name, "category": category}, ensure_ascii=False))
