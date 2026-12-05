"""JSON API checks (docs/API.md) against a running server: auth, denied == not found, no concept IDs of denied
reads in the log, CORS, and docs/mock/*.json matching the live response shapes. Run: python test_api.py
For the CORS part, run it with the same RADJ_CORS_ORIGIN as the server (unset = CORS must be off)."""
import json, os, urllib.error, urllib.parse, urllib.request
from pathlib import Path

from core import Platform

P = Platform()
import atexit  # the test changes live selections and sessions: give the users their state back, also on failure
_saved = {f: f.read_bytes() for f in (P.sel_path, P.sess_path) if f.exists()}
atexit.register(lambda: [f.write_bytes(b) for f, b in _saved.items()])
for _pid in P.personas:  # own sessions, so the probes never show up in a user's live log view
    P.new_session(_pid)
BASE, MOCK = "http://127.0.0.1:8000", Path(__file__).resolve().parents[2] / "docs" / "mock"
TOK = {pid: p["token"] for pid, p in P.personas.items()}


def call(method, path, body=None, token=None, headers=None):
    h = dict(headers or {}, **({"Authorization": f"Bearer {token}"} if token else {}))
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(BASE + path, data, dict(h, **{"Content-Type": "application/json"}) if data else h, method=method)
    try:
        with urllib.request.urlopen(r) as x:
            return x.status, json.load(x), x.headers
    except urllib.error.HTTPError as e:
        return e.code, json.load(e), e.headers


def shape(x):
    if isinstance(x, dict):
        return {k: shape(v) for k, v in sorted(x.items())}
    return [shape(x[0])] if isinstance(x, list) and x else ([] if isinstance(x, list) else type(x).__name__ if x is not None else "null")


def mock(name):
    return json.loads((MOCK / f"{name}.json").read_text(encoding="utf-8"))


# ---- auth: every endpoint except personas/login/logout needs a valid token (Bearer or cookie)
guarded = [("GET", "/api/whoami"), ("GET", "/api/bundles"), ("POST", "/api/select"), ("POST", "/api/chat"),
           ("GET", "/api/concept/" + next(iter(P.concepts))), ("GET", "/api/log"), ("POST", "/api/session/new")]
for method, path in guarded:
    for tok in (None, "not-a-token"):
        s, b, _ = call(method, path, {} if method == "POST" else None, tok)
        assert s == 401 and b["error"] == "not_logged_in", (method, path, s, b)
s, b, h = call("POST", "/api/login", {"persona": "delphine"})
assert s == 200 and b["token"] == TOK["delphine"] and b["persona"]["id"] == "delphine" and "token=" in h["set-cookie"]
assert call("POST", "/api/login", {"persona": "nobody"})[0] == 400
assert call("GET", "/api/whoami", headers={"Cookie": "token=" + TOK["delphine"]})[1]["persona"]["id"] == "delphine"
assert [p["id"] for p in call("GET", "/api/personas")[1]["personas"]] == list(P.personas)

# ---- denied == not found, for every confidential concept of the other account, in both directions
for viewer, foreign, own in [("teodoro", "account/ferrostahl", "account/alutech"), ("delphine", "account/alutech", "account/ferrostahl")]:
    conf = [k for k, c in P.concepts.items() if c["bundle"] == foreign and c["sensitivity"] == "confidential"]
    call("POST", "/api/select", {"bundles": [foreign, own]}, TOK[viewer])
    missing = call("GET", "/api/concept/" + foreign + "/no/such/concept", token=TOK[viewer])[:2]
    assert missing[0] == 404
    for k in conf:
        assert call("GET", "/api/concept/" + k, token=TOK[viewer])[:2] == missing, k
        assert call("GET", "/api/concept/" + k + ".md#x", token=TOK[viewer])[:2] == missing, k
    entries = call("GET", "/api/log?limit=500", token=TOK[viewer])[1]["entries"]
    assert all(e["concept"] is None and (e["reason"] == missing[1]["message"] or e["reason"].endswith("not selected"))
               for e in entries if e["decision"] == "denied")
    assert not any(k in json.dumps(entries) for k in conf), "denied concept ID in the log"
    s, b, _ = call("GET", "/api/concept/" + next(k for k, c in P.concepts.items() if c["bundle"] == own and c["sensitivity"] == "confidential"),
                   token=TOK[viewer])
    assert s == 200 and b["body"] and b["id"].startswith(own)  # own account stays readable
    other = [k for k in P.concepts if k.startswith("portfolio/")][0]
    call("POST", "/api/select", {"bundles": [foreign]}, TOK[viewer])
    s, b, _ = call("GET", "/api/concept/" + other, token=TOK[viewer])
    assert s == 403 and b["error"] == "bundle_not_selected", (s, b)  # allowed by policy, just not selected

# ---- selection, bundles, concept links respect it
s, b, _ = call("POST", "/api/select", {"bundles": ["portfolio/sap", "nope"]}, TOK["claudia"])
assert {k: v for k, v in b.items() if k != "estimate"} == {"selected": ["portfolio/sap"], "unknown": ["nope"]}, b
assert call("POST", "/api/select", {"bundles": "x"}, TOK["claudia"])[0] == 400
cat = call("GET", "/api/bundles", token=TOK["claudia"])[1]
assert [x["id"] for x in cat["bundles"]] == list(P.bundles) and [x["id"] for x in cat["bundles"] if x["selected"]] == ["portfolio/sap"]
assert call("GET", "/api/bundles?q=zzzzqqqq", token=TOK["claudia"])[1]["bundles"] == []
sap = next(k for k in P.concepts if k.startswith("portfolio/sap/items/") and P.concepts[k]["links"])
c = call("GET", "/api/concept/" + sap, token=TOK["claudia"])[1]
assert c["id"] == sap and c["links"] and all(x["id"].startswith("portfolio/sap/") for x in c["links"] + c["backlinks"])
old = P.new_session("claudia")
assert call("POST", "/api/session/new", {}, TOK["claudia"])[1]["session"] != old

# ---- chat: validation always; 503 shape when the server has no LLM key
who = call("GET", "/api/whoami", token=TOK["claudia"])[1]
assert call("POST", "/api/chat", {"question": "  "}, TOK["claudia"])[0] == 400
s, b, _ = call("POST", "/api/chat", {"question": "hello", "mode": "not-a-mode"}, TOK["claudia"])
assert s == 400 and b["error"] == "bad_request", (s, b)
if not who["chat_enabled"]:
    s, b, _ = call("POST", "/api/chat", {"question": "hello"}, TOK["claudia"])
    assert s == 503 and b["error"] == "llm_not_configured", (s, b)
    for mode in ("proposal", "proposal_deck", "proposal_explain"):
        s, b, _ = call("POST", "/api/chat", {"question": "hello", "mode": mode}, TOK["claudia"])
        assert s == 503 and b["error"] == "llm_not_configured", (mode, s, b)
# What this checks: the classic form must not disable its buttons in the submit handler's
# synchronous turn. That drops the clicked button's name=mode, so Angebot, Folien and Kurz
# all post as the default mode. The onsubmit defers the disable with setTimeout, and the
# page still offers value=proposal_deck. POST /api/chat mode=proposal_deck is accepted
# (503 when no key, asserted above); an unknown mode is 400 (asserted above).
cookie = call("POST", "/api/login", {"persona": "claudia"})[2]["set-cookie"].split(";", 1)[0]
with urllib.request.urlopen(urllib.request.Request(BASE + "/chat", headers={"Cookie": cookie})) as x:
    page = x.read().decode()
start = page.index('onsubmit="')
handler = page[start + len('onsubmit="'):page.index('"', start + len('onsubmit="'))]
assert handler.startswith("var f=this;setTimeout(") and handler.index("setTimeout") < handler.index("disabled"), handler
assert "b=>b.disabled" not in handler and "value=proposal_deck" in page
if not who["chat_enabled"]:
    posted = urllib.request.Request(
        BASE + "/chat", urllib.parse.urlencode({"q": "hello", "mode": "proposal_deck"}).encode(),
        {"Cookie": cookie, "Content-Type": "application/x-www-form-urlencoded"}, method="POST")
    try:
        with urllib.request.urlopen(posted) as x:
            form_status, form_page = x.status, x.read().decode()
    except urllib.error.HTTPError as e:
        form_status, form_page = e.code, e.read().decode()
    assert form_status == 200 and "not configured" in form_page.lower(), (form_status, form_page[:300])
print("chat form ok: disable is deferred, so mode=proposal_deck is submitted; API accepts that mode and rejects an unknown one")

# ---- CORS: off unless RADJ_CORS_ORIGIN is set (run this test with the server's value), only for /api/*
origins = [o.strip().rstrip("/") for o in os.environ.get("RADJ_CORS_ORIGIN", "").split(",") if o.strip()]
pre = {"Access-Control-Request-Method": "POST", "Access-Control-Request-Headers": "authorization,content-type"}
r = urllib.request.Request(BASE + "/api/chat", method="OPTIONS", headers=dict(pre, Origin=(origins or ["http://app.example"])[0]))
try:
    with urllib.request.urlopen(r) as x:
        s, h = x.status, x.headers
except urllib.error.HTTPError as e:
    s, h = e.code, e.headers
if origins and "*" not in origins:
    assert s == 200 and h["access-control-allow-origin"] == origins[0] and h["access-control-allow-credentials"] == "true"
    assert "authorization" in h["access-control-allow-headers"].lower()
    r = urllib.request.Request(BASE + "/api/chat", method="OPTIONS", headers=dict(pre, Origin="http://evil.example"))
    try:
        urllib.request.urlopen(r)
    except urllib.error.HTTPError as e:
        assert e.code == 400 and not e.headers["access-control-allow-origin"]
else:
    assert not origins and s in (400, 405) and not h["access-control-allow-origin"], (s, dict(h))

# ---- docs/mock/*.json: same shapes as the live API, public portfolio content only
live = {"personas": call("GET", "/api/personas")[1], "whoami": who,
        "bundles": cat, "bundles-search": call("GET", "/api/bundles?q=SAP", token=TOK["claudia"])[1],
        "select": call("POST", "/api/select", {"bundles": ["portfolio/sap"]}, TOK["claudia"])[1],
        "login": call("POST", "/api/login", {"persona": "claudia"})[1], "logout": call("POST", "/api/logout", {})[1],
        "session-new": call("POST", "/api/session/new", {}, TOK["claudia"])[1],
        "log": call("GET", "/api/log", token=TOK["claudia"])[1], "concept": c}
for name, data in live.items():
    m, d = mock(name), dict(data)
    if name == "concept":
        m, d = dict(m, metadata=None), dict(d, metadata=None)  # frontmatter is free-form
    if name in ("bundles", "bundles-search"):
        assert shape(m["bundles"]) == shape(d["bundles"]), name
        m, d = {k: v for k, v in m.items() if k != "bundles"}, {k: v for k, v in d.items() if k != "bundles"}
    if name == "log":
        assert shape(m["entries"]) == shape(d["entries"]) or not d["entries"], name
        m, d = {"session": m["session"]}, {"session": d["session"]}
    assert shape(m) == shape(d), (name, shape(m), shape(d))
chat_keys = {"question", "answer", "facts", "recommendation", "citations", "citation_check", "sources", "usage", "model", "elapsed_ms", "estimate", "followups"}
for name in ("chat", "chat-citation-removed"):
    m = mock(name)
    assert set(m) == chat_keys and m["sources"] == len(m["citations"]) and set(m["citation_check"]) == {"removed", "note"}
    assert set(m["usage"]) == {"prompt_tokens", "completion_tokens", "total_tokens"}
    assert m["facts"] and m["recommendation"] and m["answer"]
    for cit in m["citations"]:
        assert P.resolve(cit["id"]) == cit["id"] and P.concepts[cit["id"]]["title"] == cit["title"] and cit["id"].startswith("portfolio/")
    assert (m["citation_check"]["removed"] > 0) == (name != "chat") and (m["citation_check"]["note"] is None) == (name == "chat")
assert {e["error"] for e in (v["body"] for v in mock("errors").values())} == {
    "not_logged_in", "bad_request", "bundle_not_selected", "not_found", "llm_error", "llm_not_configured"}
text = "".join(f.read_text(encoding="utf-8") for f in MOCK.glob("*.json"))
secret = [k for k, c in P.concepts.items() if c["sensitivity"] == "confidential" and c["bundle"].startswith("account/")]
assert not [k for k in secret if k in text or P.concepts[k]["title"] in text], "confidential concept in docs/mock"

# ---- token forecast (docs/API.md): shape + invariants only (exact numbers change with the prompt/limits on main)
import re

from estimate import estimate

EST = {"tokens_low", "tokens_high", "bundles", "basis"}


def check_shape(e, sel=None):
    assert set(e) == EST, e
    assert isinstance(e["tokens_low"], int) and isinstance(e["tokens_high"], int) and 0 < e["tokens_low"] <= e["tokens_high"], e
    assert all(set(b) == {"id", "tokens"} and isinstance(b["tokens"], int) and b["tokens"] >= 0 for b in e["bundles"]), e
    assert sel is None or [b["id"] for b in e["bundles"]] == sel, e
    fixed = re.search(r"[Ff]ixed prompt about ([\d,]+) tokens", e["basis"])
    assert e["basis"] and fixed and int(fixed.group(1).replace(",", "")) > 0, e["basis"]


def est_of(pid, sel):
    s, b, _ = call("POST", "/api/select", {"bundles": sel}, TOK[pid])
    assert s == 200, b
    check_shape(b["estimate"])
    assert call("GET", "/api/whoami", token=TOK[pid])[1]["estimate"] == b["estimate"]  # one place, same value
    return b["estimate"]


mock_sel = mock("whoami")["selected"]
live_est = est_of("claudia", mock_sel)
check_shape(live_est, mock_sel)
for name in ("whoami", "select", "chat", "chat-citation-removed"):
    check_shape(mock(name)["estimate"], mock_sel)
for name in ("chat", "chat-citation-removed"):
    m = mock(name)
    assert m["estimate"]["tokens_low"] <= m["usage"]["total_tokens"] <= m["estimate"]["tokens_high"], \
        f"docs/mock/{name}.json usage lies outside its own forecast"
nothing = est_of("claudia", [])
assert nothing["tokens_low"] == nothing["tokens_high"] and nothing["bundles"] == []  # fixed prompt only
prev = nothing["tokens_high"]
for i in range(1, len(P.bundles) + 1):  # adding bundles never lowers the forecast
    cur = est_of("claudia", list(P.bundles)[:i])["tokens_high"]
    assert cur >= prev, "tokens_high dropped after adding a bundle"
    prev = cur
allowed_levels = lambda pid, b: P.rule(pid, b)[0]
rich, poor, mixed = next((r, p, b) for r in P.personas for p in P.personas for b in P.bundles
                         if "confidential" in allowed_levels(r, b) and "confidential" not in allowed_levels(p, b))
shared = [b for b in P.bundles if allowed_levels(rich, b) == allowed_levels(poor, b)]  # same policy for both
assert shared and est_of(rich, shared) == est_of(poor, shared), "estimate differs between personas with equal access"
# a bundle with confidential concepts that only one of the two may read: the other's estimate counts allowed text only
poor_est = est_of(poor, [mixed])
levels = allowed_levels(poor, mixed)
want = sum(len(c["title"]) + len(k) + len(json.dumps(c["meta"], ensure_ascii=False)) + len(c["body"])
           for k, c in P.concepts.items() if c["bundle"] == mixed and c["sensitivity"] in levels)
assert poor_est["bundles"] == [{"id": mixed, "tokens": -(-want // 4)}], "estimate counts text the persona may not read"
assert est_of(rich, [mixed])["tokens_high"] >= poor_est["tokens_high"]
# denied content may change or vanish: the estimate for a persona who cannot read it stays identical
P.set_selection(poor, [mixed])
before = estimate(P, poor, [])
P2 = Platform()
for k, c in list(P2.concepts.items()):
    if c["bundle"] == mixed and c["sensitivity"] not in levels:
        if len(k) % 2:
            del P2.concepts[k]  # denied concept does not exist
        else:
            c["body"], c["meta"] = c["body"] * 20 + "x" * 100000, dict(c["meta"], extra="y" * 5000)  # denied text is huge
assert estimate(P2, poor, []) == before, "estimate changed with denied content"
assert "denied" not in json.dumps(before).lower()
print("forecast ok: shape, monotonic, no oracle, mock usage inside mock forecast")
for pid in P.personas:  # leave clean sessions behind: test_access.py asserts on the current session of teodoro
    P.new_session(pid)
print("api ok:", len(guarded), "guarded endpoints,", "denied == not found for", len(secret), "confidential concepts,",
      "mock shapes match, CORS", "on" if origins else "off")
