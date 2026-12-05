"""Regenerate the estimate field of docs/mock/{whoami,select,chat,chat-citation-removed}.json from the LIVE server
(persona and selection taken from docs/mock/whoami.json). Run after changes to the prompt, tools or limits:
    python gen_mocks.py        (server running on http://127.0.0.1:8000)
The chat mocks keep their sample usage; test_api.py asserts it lies inside the forecast (otherwise adjust it by hand)."""
import json, urllib.request
from pathlib import Path

from core import Platform

BASE, MOCK = "http://127.0.0.1:8000", Path(__file__).resolve().parents[2] / "docs" / "mock"
P = Platform()
token = P.personas["claudia"]["token"]
selected = json.loads((MOCK / "whoami.json").read_text(encoding="utf-8"))["selected"]
req = urllib.request.Request(BASE + "/api/select", json.dumps({"bundles": selected}).encode(),
                             {"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
with urllib.request.urlopen(req) as r:
    est = json.load(r)["estimate"]
for name in ("whoami", "select", "chat", "chat-citation-removed"):
    f = MOCK / f"{name}.json"
    data = json.loads(f.read_text(encoding="utf-8"))
    data["estimate"] = est
    f.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("estimate written to 4 mocks:", est["tokens_low"], "-", est["tokens_high"])
