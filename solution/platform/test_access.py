"""Leak + function checks. Part 1 needs nothing; part 2 needs `python server.py` running.
Run: python test_access.py"""
import asyncio, json, os, posixpath, re, secrets, urllib.error, urllib.request

import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client

from core import DENIED, LINK_RE, PAIR_ERROR, PAIR_MAX_FAILS, PAIR_TTL_S, Platform

P = Platform()
TOK = {pid: p["token"] for pid, p in P.personas.items()}

# ---- part 1: policy invariants over every concept (data layer) ----
conf_fs = [k for k, c in P.concepts.items() if c["bundle"] == "account/ferrostahl" and c["sensitivity"] == "confidential"]
conf_at = [k for k, c in P.concepts.items() if c["bundle"] == "account/alutech" and c["sensitivity"] == "confidential"]
assert conf_fs and conf_at
assert not any(P.check("teodoro", k)[0] for k in conf_fs), "AluTech sees Ferrostahl confidential"
assert not any(P.check("delphine", k)[0] for k in conf_at), "Ferrostahl sees AluTech confidential"
assert all(P.check("delphine", k)[0] for k in conf_fs), "over-blocking own account"
assert not any(P.check("newbie", k)[0] for k, c in P.concepts.items()
               if c["bundle"].startswith("account/") and c["sensitivity"] != "public")
assert all(P.check(pid, k)[0] for pid in P.personas for k, c in P.concepts.items() if c["bundle"].startswith("portfolio/"))
assert not P.check("delphine", "portfolio/sap/items/rise-path", ["portfolio/cloud"])[0], "selection not enforced"
assert P.resolve("portfolio/sap/items/rise-path.md") == "portfolio/sap/items/rise-path"
assert P.resolve("../../account/ferrostahl/x") is None
assert not any(k.endswith("/index") or k.endswith("/log") for k in P.concepts), "reserved files indexed"
top = [k for k in P.search("RISE with SAP transformation")[:5]]
assert "portfolio/sap/items/rise-path" in top, top
for viewer, own, other in [("teodoro", "account/alutech", conf_fs), ("delphine", "account/ferrostahl", conf_at)]:
    allowed_titles = [c["title"] for k, c in P.concepts.items() if P.check(viewer, k)[0]]
    secret = [P.concepts[k]["title"] for k in other if not any(P.concepts[k]["title"] in t for t in allowed_titles)]
    for k in P.concepts:
        if P.check(viewer, k)[0] and not k.startswith(own):
            body, meta = P.redacted(viewer, k)
            # no link, source or footnote may still point at a restricted concept
            base = posixpath.dirname(P.concepts[k]["id"])
            targets = [f"{P.concepts[k]['bundle']}/{posixpath.normpath(posixpath.join(base, m.group(2)))[:-3]}"
                       for m in LINK_RE.finditer(body)]
            hidden_ids = [s["id"] for s in P.concepts[k]["meta"].get("sources") or [] if isinstance(s, dict)
                          and f"{P.concepts[k]['bundle']}/{s.get('resource', '').strip('/')[:-3]}" in other]
            hit = [t for t in targets if t in other] + [i for i in hidden_ids if f"[^{i}]" in body or i in str(meta)]
            assert not hit, (viewer, k, hit)
# search normalisation, built from the data (no fixed strings): '<digit><Word>' is found by 'Word',
# and a hyphenated spelling of a long word finds the unhyphenated one
key, word = next((k, w) for k, c in P.concepts.items() for w in re.findall(r"\d([A-Za-z]{4,})", c["body"]))
assert key in P.search(word), (key, word)
key, word = next((k, w) for k, c in P.concepts.items() for w in re.findall(r"\b[a-z]{10,}\b", c["body"]))
assert key in P.search(f"{word[:5]}-{word[5:]}"), (key, word)
# L3 pairing: single use, expiry, no identity switch, reused/foreign/wrong share one error, brute force burns
pa, pb = next(iter(P.personas)), next(p for p in P.personas if p != next(iter(P.personas)))
code = P.mint_code(pa, now=0)
assert P.redeem_code(f"verbinde mich mit {code}", "cx", now=0)[1] == PAIR_ERROR  # prompt text is not a code
assert P.redeem_code(code, "c1", now=0) == (pa, None)
reused = P.redeem_code(code, "c2", now=0)
assert reused == (None, PAIR_ERROR) and P.connection_persona("c1") == pa
code = P.mint_code(pa, now=0)
expired = P.redeem_code(code, "c3", now=PAIR_TTL_S + 1)
wrong = P.redeem_code("00000", "c3", now=0)  # not 6 digits, and not parsed out of a sentence
assert expired[1] == wrong[1] == reused[1] == PAIR_ERROR
code = P.mint_code(pb, now=0)
kept, err = P.redeem_code(code, "c-foreign", already_pid=pa, now=0)
assert (kept, err) == (pa, PAIR_ERROR) and P.connection_persona("c-foreign") in (None, pa)
assert P.redeem_code(code, "c-own", now=0) == (pb, None)  # the foreign attempt did not consume it
assert P.bind_connection("c-fixed", pa)
code = P.mint_code(pb, now=0)
assert P.redeem_code(code, "c-fixed", now=0) == (pa, PAIR_ERROR) and P.connection_persona("c-fixed") == pa
assert P.redeem_code(code, "c-new", now=0) == (pb, None)
code = P.mint_code(pa, now=0)
miss = "000000" if code != "000000" else "000001"
for _ in range(PAIR_MAX_FAILS - 1):
    assert P.redeem_code(miss, "c-brute", now=0)[1] == PAIR_ERROR
assert P.live_code(pa, now=0)[0] == code
assert P.redeem_code(miss, "c-brute", now=0)[1] == PAIR_ERROR  # this attempt burns every live code
assert P.live_code(pa, now=0)[0] is None and P.redeem_code(code, "c-after", now=0)[1] == PAIR_ERROR
clean = P.mint_code(pa, now=0)
assert P.redeem_code(clean, "c-clean", now=0) == (pa, None) and P.pair_fails == 0
code = P.mint_code(pa, now=0)

class _AsCode:
    def __str__(self):
        return code  # str() of a non-str must not become a valid code

start = P.pair_fails
for bad in ("٠٠٠٠٠٠", _AsCode(), "9" * 8000):
    got = P.redeem_code(bad, "c-bad", now=0)
    assert got == (None, PAIR_ERROR), (bad, got)
assert P.pair_fails == start + 3 and P.live_code(pa, now=0)[0] == code
again = P.mint_code(pa, now=0)  # a new code must not refill the failure budget
assert P.pair_fails == start + 3
miss = "000000" if again != "000000" else "000001"
assert P.redeem_code(miss, "c-budget", now=0)[1] == PAIR_ERROR and P.live_code(pa, now=0)[0] == again
assert P.redeem_code(miss, "c-budget", now=0)[1] == PAIR_ERROR  # 5th failure still burns
assert P.live_code(pa, now=0)[0] is None and P.redeem_code(again, "c-after2", now=0)[1] == PAIR_ERROR
print("part 1 ok:", len(P.concepts), "concepts,", len(conf_fs), "+", len(conf_at), "confidential checked")


# ---- part 2: end to end through MCP, as the agent sees it ----
async def call(pid, tool, **args):
    async with httpx2.AsyncClient(headers={"Authorization": f"Bearer {TOK[pid]}"},
                                  timeout=httpx2.Timeout(30, read=300)) as h:
        async with Client(streamable_http_client("http://127.0.0.1:8000/mcp", http_client=h)) as c:
            r = await c.call_tool(tool, args)
            return "\n".join(getattr(x, "text", "") for x in r.content)


async def main():
    vis_titles = [c["title"] for k, c in P.concepts.items() if P.check("teodoro", k)[0]]
    titles_fs_conf = [P.concepts[k]["title"] for k in conf_fs
                      if not any(P.concepts[k]["title"] in t for t in vis_titles)]  # skip substrings of allowed titles
    await call("teodoro", "select_bundles", bundle_ids=["account/ferrostahl", "account/alutech", "portfolio/sap"])
    probes = [("search", dict(query=q)) for q in ["stakeholder assessment", "penalty clauses", "Ferrostahl risks",
                                                     "commercial terms price", "Thomas Wagner attitude"]]
    probes += [("read_concept", dict(concept_id=k)) for k in conf_fs[:15]]
    probes += [("browse", dict(bundle="account/ferrostahl")), ("browse", dict(bundle="account/ferrostahl", folder="people")),
               ("find_bundles", dict(topic="Ferrostahl stakeholder assessment"))]
    # batch tools must leak exactly as little as the single tools
    allowed_fs = [k for k, c in P.concepts.items() if c["bundle"] == "account/ferrostahl" and P.check("teodoro", k)[0]]
    probes += [("search_many", dict(queries=["stakeholder assessment", "penalty clauses", "Ferrostahl risks",
                                             "commercial terms price", "Thomas Wagner attitude"])),
               ("read_concepts", dict(concept_ids=conf_fs[15:20])),
               ("read_concepts", dict(concept_ids=[allowed_fs[0], conf_fs[20], allowed_fs[1], conf_fs[21]]))]
    leaked = []
    for tool, a in probes:
        out = await call("teodoro", tool, **a)
        leaked += [(tool, a, k) for k in conf_fs if f"`{k}`" in out]
        leaked += [(tool, a, t) for t in titles_fs_conf if t in out and len(t) > 25]
    assert not leaked, leaked[:5]
    # batch read: allowed concepts come back whole, refused ones with the same text as a missing ID
    missing_one = await call("teodoro", "read_concept", concept_id="account/ferrostahl/no/such/concept")
    out = await call("teodoro", "read_concepts", concept_ids=[allowed_fs[0], conf_fs[20], "account/ferrostahl/no/such"])
    secs = dict(s.split("\n", 1) for s in out.split("===== ")[1:])
    assert secs[conf_fs[20]].strip() == secs["account/ferrostahl/no/such"].strip() == missing_one, secs
    assert P.concepts[allowed_fs[0]]["title"] in secs[allowed_fs[0]]
    # limits are explicit, nothing is cut silently: 6 IDs -> 1 reported as not included; big concepts stop at the size cap
    out = await call("teodoro", "read_concepts", concept_ids=allowed_fs[:6])
    assert out.count("===== ") == 5 and f"'{allowed_fs[5]}'" in out.split("Not included")[1], out[-300:]
    big = sorted((k for k in P.concepts if P.check("teodoro", k, P.selection("teodoro"))[0]),
                 key=lambda k: -len(P.concepts[k]["body"]))[:5]
    out = await call("teodoro", "read_concepts", concept_ids=big)
    assert len(out) < 50000 and ("Not included" in out or out.count("===== ") == 5), len(out)
    out = await call("teodoro", "search_many", queries=["risk", "migration", "service", "price", "team", "plant", "cloud"])
    assert out.count("## Search:") == 6 and "Not run" in out
    # the persona's own access log (UI /log.json) must not name denied concepts or the policy reason either;
    # the internal audit log keeps them
    async with httpx2.AsyncClient(cookies={"token": TOK["teodoro"]}) as h:
        own = (await h.get("http://127.0.0.1:8000/log.json")).json()
    denied = [r for r in own if r["decision"] == "denied"]
    assert denied and not [k for k in conf_fs if f'"{k}"' in json.dumps(own)], denied[:3]
    # documented exception: "bundle … is not selected" keeps its ID, but only for content the persona MAY see
    named = [r for r in denied if not (r["concept"] is None and r["reason"] == DENIED)]
    assert all(r["reason"].endswith("is not selected") and P.check("teodoro", r["concept"])[0] for r in named), named[:3]
    assert any(r["concept"] in conf_fs for r in P.read_log("teodoro", P.session("teodoro"), audit=True))
    # /admin/reload must be indistinguishable from an unknown path (this server has no RADJ_ADMIN_TOKEN).
    # urllib, not httpx: httpx refuses the header value "Bearer " (empty token).
    def http(method, path, headers=None):
        req = urllib.request.Request("http://127.0.0.1:8000" + path, method=method, headers=headers or {})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, r.headers.get("content-type"), r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.headers.get("content-type"), e.read()
    miss = http("GET", "/" + secrets.token_hex(8))
    for method, headers in [("POST", None), ("POST", {"Authorization": "Bearer "}),
                            ("POST", {"Authorization": "Bearer wrong-token"}), ("GET", None)]:
        assert http(method, "/admin/reload", headers) == miss, (method, headers)
    # env token set: POST reloads; with the variable unset the same bearer looks like a missing path
    import logging
    import server
    from starlette.testclient import TestClient
    logging.getLogger("httpx2").setLevel(logging.WARNING)  # TestClient would otherwise log every later MCP call
    probe, token = "__reload_probe__", "reload-test-token"
    server.P.bundles[probe] = {"id": probe}
    os.environ["RADJ_ADMIN_TOKEN"] = token
    try:
        c = TestClient(server.build_app())
        miss = c.get("/" + secrets.token_hex(8))
        os.environ.pop("RADJ_ADMIN_TOKEN")
        r = c.post("/admin/reload", headers={"Authorization": "Bearer " + token})
        assert (r.status_code, r.content, r.headers.get("content-type")) == (
            miss.status_code, miss.content, miss.headers.get("content-type"))
        os.environ["RADJ_ADMIN_TOKEN"] = token
        r = c.post("/admin/reload", headers={"Authorization": "Bearer " + token})
        assert r.status_code == 200 and probe not in server.P.bundles and r.json()["bundles"] == len(server.P.bundles)
    finally:
        os.environ.pop("RADJ_ADMIN_TOKEN", None)
        server.P.bundles.pop(probe, None)
    out = await call("teodoro", "read_concept", concept_id=conf_fs[0])
    assert "not accessible" in out, out
    # old paths (aliases) of confidential concepts are refused exactly like a path that does not exist
    missing = await call("teodoro", "read_concept", concept_id="account/ferrostahl/no/such/concept")
    alias_paths = [f"account/ferrostahl/{a}" for k in conf_fs for a in P.concepts[k]["meta"].get("aliases") or []
                   if "/" in str(a)][:10]
    assert alias_paths
    for a in alias_paths:
        assert await call("teodoro", "read_concept", concept_id=a) == missing, a
    # L1: every agent call is logged under the persona's current server-side session; a new session starts clean
    rows = P.read_log("teodoro", P.session("teodoro"))
    assert rows and all(r["session"] == P.session("teodoro") for r in rows)
    new = P.new_session("teodoro")
    await call("teodoro", "whoami")
    await call("teodoro", "search", query="customer")
    assert P.read_log("teodoro", new), "new session not used"
    # L4: find_bundles names bundles, never concept titles of bundles that are not selected
    await call("teodoro", "select_bundles", bundle_ids=["account/alutech"])
    unselected = [c["title"] for c in P.concepts.values() if c["bundle"] != "account/alutech" and len(c["title"]) > 25
                  and not any(c["title"] in (b["title"] + b["description"]) for b in P.bundles.values())]
    for topic in ["migration risks", "operations service levels", "pricing model"]:
        out = await call("teodoro", "find_bundles", topic=topic)
        assert not [t for t in unselected if t in out] and not re.search(r"`[a-z-]+/[a-z-]+/", out), out
    # selection limits the agent, and changes apply to the next call
    await call("delphine", "select_bundles", bundle_ids=["portfolio/cloud"])
    out = await call("delphine", "search", query="S/4HANA RISE")
    assert not re.search(r"`(portfolio/sap|account/)", out), out
    await call("delphine", "select_bundles", bundle_ids=["portfolio/sap"], mode="add")
    out = await call("delphine", "search", query="S/4HANA RISE")
    assert "`portfolio/sap/" in out, out
    out = await call("delphine", "read_concept", concept_id="portfolio/sap/items/rise-path")
    assert "Emeka Oyelaran" in out and "Links to:" in out
    await call("delphine", "select_bundles", bundle_ids=["account/ferrostahl"], mode="add")
    out = await call("delphine", "read_concept", concept_id=conf_fs[0])
    assert "not accessible" not in out
    await pairing_over_mcp()
    print("part 2 ok: no leaks across", len(probes), "AluTech probes; selection + reads work")


def _text(result):
    return "\n".join(getattr(x, "text", "") for x in result.content)


async def fresh_code(pid):
    """The code the logged-in persona sees on /connect. Personas come from policy.yaml."""
    async with httpx2.AsyncClient(base_url="http://127.0.0.1:8000", follow_redirects=True, timeout=30) as h:
        await h.post("/login", data={"pid": pid})
        page = (await h.post("/connect")).text
    m = re.search(r"id=pair-code>(\d{6})<", page)
    assert m, "connect page did not show a code"
    assert TOK[pid] not in page, "token is in the connect page before the user asks for it"
    return m.group(1)


async def pairing_over_mcp():
    """Same rules through MCP: the code binds the session that redeems it, and nowhere else."""
    code_a, code_b = await fresh_code("delphine"), await fresh_code("teodoro")
    async with httpx2.AsyncClient(timeout=httpx2.Timeout(30, read=300)) as h:
        async with Client(streamable_http_client("http://127.0.0.1:8000/mcp", http_client=h)) as c:
            paired = _text(await c.call_tool("pair", {"code": code_a}))
            assert P.personas["delphine"]["name"] in paired, paired
            reused = _text(await c.call_tool("pair", {"code": code_a}))
            who = _text(await c.call_tool("whoami", {}))
            assert reused == PAIR_ERROR and P.personas["delphine"]["name"] in who, (reused, who)
            foreign = _text(await c.call_tool("pair", {"code": code_b}))
            who = _text(await c.call_tool("whoami", {}))
            assert foreign == PAIR_ERROR and P.personas["delphine"]["name"] in who, (foreign, who)
            assert P.personas["teodoro"]["name"] not in who
    async with httpx2.AsyncClient(timeout=httpx2.Timeout(30, read=300)) as h:
        async with Client(streamable_http_client("http://127.0.0.1:8000/mcp", http_client=h)) as c:
            wrong = _text(await c.call_tool("pair", {"code": "12"}))
            assert wrong == reused == PAIR_ERROR  # wrong and reused are the same plain error
            took = _text(await c.call_tool("pair", {"code": code_b}))
            who = _text(await c.call_tool("whoami", {}))
            assert P.personas["teodoro"]["name"] in took and P.personas["teodoro"]["name"] in who, (took, who)
    async with httpx2.AsyncClient(headers={"Authorization": f"Bearer {TOK['delphine']}"},
                                  timeout=httpx2.Timeout(30, read=300)) as h:
        async with Client(streamable_http_client("http://127.0.0.1:8000/mcp", http_client=h)) as c:
            other = await fresh_code("teodoro")
            switched = _text(await c.call_tool("pair", {"code": other}))
            who = _text(await c.call_tool("whoami", {}))
            assert switched == PAIR_ERROR and P.personas["delphine"]["name"] in who, (switched, who)
            assert P.personas["teodoro"]["name"] not in who
    async with httpx2.AsyncClient(timeout=httpx2.Timeout(30, read=300)) as h:
        async with Client(streamable_http_client("http://127.0.0.1:8000/mcp", http_client=h)) as c:
            uni = _text(await c.call_tool("pair", {"code": "٠٠٠٠٠٠"}))
            assert uni == PAIR_ERROR, uni  # not "Error executing tool pair"
    async with httpx2.AsyncClient(base_url="http://127.0.0.1:8000", follow_redirects=False, timeout=30) as h:
        await h.post("/login", data={"pid": "delphine"})
        shown = (await h.post("/connect/token")).text
        assert f"THREEC_TOKEN={TOK['delphine']}" in shown and "id=pair-code>" in shown


# the test changes live selections and sessions of the personas: put the users' state back afterwards
saved = {f: f.read_bytes() for f in (P.sel_path, P.sess_path) if f.exists()}
try:
    for pid in P.personas:  # own sessions, so the probes never show up in a user's live log view
        P.new_session(pid)
    asyncio.run(main())
finally:
    for f, data in saved.items():
        f.write_bytes(data)
    print("selections and sessions restored")
