"""Nagrywa słowa i zdania z index.html dwoma głosami ElevenLabs.
Istniejące pliki pomija, więc można uruchamiać wiele razy bez dopłacania."""
import json, os, re, sys, time, urllib.request, urllib.error
from pathlib import Path

VOICES = {"m": "6IEvIqBOPOMUc5HwR9sQ", "f": "I592VybgtSQDGgm2P1db"}
MODEL = "eleven_multilingual_v2"

def teksty(html):
    out = {}
    for line in html.splitlines():
        m = re.match(r'\s*(\[\d+,.*?\])\s*,?\s*(\]\s*;?)?\s*$', line)
        if not m:
            continue
        try:
            r = json.loads(m.group(1))
        except ValueError:
            continue
        if len(r) >= 6:
            out[r[0]] = (r[2], r[4])
    return out

def nagraj(voice, text, key):
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_64",
        data=json.dumps({"text": text, "model_id": MODEL}).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json"})
    for proba in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace")[:500]
            if e.code not in (429, 500, 502, 503) or "quota_exceeded" in body or proba == 3:
                raise RuntimeError(f"ElevenLabs {e.code}: {body}")
        except OSError as e:
            if proba == 3:
                raise RuntimeError(str(e))
        time.sleep(5 * (proba + 1))

def main():
    words = teksty(Path("index.html").read_text(encoding="utf-8"))
    if not words:
        sys.exit("Nie znaleziono słów w index.html")
    limit = int(os.environ.get("LIMIT") or 0)
    ids = sorted(words)[:limit] if limit > 0 else sorted(words)
    todo = []
    for i in ids:
        for kind, text in zip("ws", words[i]):
            for v, voice in VOICES.items():
                p = Path("audio") / v / f"{kind}{i}.mp3"
                if not p.exists():
                    todo.append((p, voice, text))
    if limit <= 0:  # scenki nagrywamy tylko przy pełnym uruchomieniu
        for n, text in enumerate(json.loads(Path("tools/scenki.json").read_text(encoding="utf-8")), 1):
            for v, voice in VOICES.items():
                p = Path("audio") / v / f"sc{n}.mp3"
                if not p.exists():
                    todo.append((p, voice, text))
    print(f"Słów: {len(ids)}, plików do nagrania: {len(todo)}, znaków: {sum(len(t) for *_, t in todo)}", flush=True)
    if os.environ.get("DRY"):
        return
    key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not key:
        sys.exit("Brak sekretu ELEVENLABS_API_KEY")
    for n, (p, voice, text) in enumerate(todo, 1):
        try:
            data = nagraj(voice, text, key)
        except RuntimeError as e:
            sys.exit(f"Przerwane po {n-1} plikach. {e}")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        if n % 50 == 0:
            print(f"{n}/{len(todo)}", flush=True)
    print("Gotowe.")

if __name__ == "__main__":
    main()
