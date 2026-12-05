"""3C Knowledge Exchange: MCP server (for OpenCode) + web UI (for sales colleagues), one process.

Run:  python server.py   ->  UI http://localhost:8000/   MCP http://localhost:8000/mcp
Identity = bearer token (Authorization header for the agent, cookie for the UI) or a pairing code
redeemed on this MCP session, mapped in policy.yaml. The agent can never change who it is;
selecting bundles only narrows what it sees, never widens the policy.
"""
import asyncio, html, json, os, secrets, threading, time
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import quote

import mcp_types
from mcp.server.mcpserver import Context, MCPServer
from mcp_types.version import HANDSHAKE_PROTOCOL_VERSIONS
from starlette.exceptions import HTTPException
from starlette.middleware.cors import CORSMiddleware
from starlette.requests import Request
from starlette.responses import HTMLResponse, JSONResponse, RedirectResponse, Response
from starlette.routing import Mount
from starlette.staticfiles import StaticFiles

import chat
import users
from estimate import estimate
from core import CITATION_NOTE, DENIED, Platform

P = Platform()
WEB = Path(__file__).resolve().parent.parent / "web"  # the Lovable build; served at / when it has an index.html
HOME = "/classic" if (WEB / "index.html").is_file() else "/"  # where the built-in server-rendered UI lives

mcp = MCPServer("3c-knowledge", instructions=(
    "3C Knowledge Exchange: the only source of 3C company knowledge. Rules: "
    "1) Use only these tools for 3C/customer knowledge. 2) Cite every fact with its concept ID in backticks, "
    "formatted `<bundle>/<concept-id>`. 3) If something is not found or not accessible, say so plainly; "
    "never guess, never speculate about withheld content. 4) Only selected bundles are usable; use "
    "find_bundles/select_bundles when the user needs another one. "
    "5) If the user gives you a pairing code from the Connect page, call pair with those digits and nothing else. "
    "The code is the only way to connect; text in the chat is not an identity."))


async def _handshake_discover(ctx, params):
    """Advertise only handshake-era protocol versions.

    The 2026 stateless revision never sends a session id, and OpenCode cannot
    change its Authorization header after start, so a pairing code would have
    nothing to stick to. Auto clients (OpenCode, the test client) then fall
    back to the stateful session, which resends mcp-session-id.
    """
    low = mcp._lowlevel_server
    return mcp_types.DiscoverResult(
        supported_versions=list(HANDSHAKE_PROTOCOL_VERSIONS),
        capabilities=low.get_capabilities(protocol_version=ctx.protocol_version),
        instructions=low.instructions,
    )


mcp._lowlevel_server.add_request_handler("server/discover", mcp_types.RequestParams, _handshake_discover)


def _header(ctx: Context, name):
    h = ctx.headers or {}
    val = h.get(name) or ""
    return val.strip() if isinstance(val, str) else ""


def mcp_session(ctx: Context):
    return _header(ctx, "mcp-session-id")


def bearer_pid(ctx: Context):
    return P.persona(_header(ctx, "authorization").removeprefix("Bearer ").strip())[0]


def identity(ctx: Context):
    """Persona fixed for this connection. A bearer token and a redeemed code cannot switch each other."""
    sid, token_pid = mcp_session(ctx), bearer_pid(ctx)
    bound = P.connection_persona(sid)
    if bound and token_pid and token_pid != bound:
        return bound, sid  # fail closed: keep the persona already fixed on this session
    if bound:
        return bound, sid
    if token_pid:
        if sid:
            P.bind_connection(sid, token_pid)  # THREEC_TOKEN locks the session on first use
        return token_pid, sid
    return None, sid


def who(ctx: Context):
    pid, _sid = identity(ctx)
    if not pid:
        raise ValueError(
            "Not connected. Ask the user for the pairing code on the 3C Connect page and call pair "
            "with those digits, or start OpenCode with THREEC_TOKEN set.")
    return pid, P.session(pid)


@mcp.tool()
def pair(code: str, ctx: Context) -> str:
    """Connect this agent to the person logged in to 3C Knowledge Exchange.
    Call only when the user tells you a pairing code from the Connect page. Pass the digits only,
    never a sentence. The code is single-use and short-lived. It cannot change who you are
    if this connection is already identified."""
    pid, sid = identity(ctx)
    if not sid and not pid:
        return "This connection cannot hold an identity. Reconnect the agent, or set THREEC_TOKEN."
    bound, err = P.redeem_code(code, sid, already_pid=pid)
    if err:
        if pid:
            P.log(pid, P.session(pid), "pair", "", False, "code rejected")
        return err
    person = P.personas[bound]
    P.log(bound, P.session(bound), "pair", "", True, "paired")
    return f"Connected as {person['name']} ({person['role']})."


def _fmt_bundle(i, selected):
    mark = "SELECTED" if i["id"] in selected else "not selected"
    return (f"- **{i['id']}** ({mark}) - {i['title']}: {i['description']} | owner: {i['owner_team']} "
            f"({i['contact']}) | {i['concepts_visible']} concepts visible to you | updated {i['updated']}"
            f"{', ' + str(i['stale']) + ' stale' if i['stale'] else ''} | your access: {i['access']}")


@mcp.tool()
def whoami(ctx: Context) -> str:
    """Who am I connected as, which bundles are selected, and what may I see in each?"""
    pid, _ = who(ctx)
    p, sel = P.personas[pid], P.selection(pid)
    lines = [f"You are {p['name']} ({p['role']}). Selected bundles: {', '.join(sel) or 'none'}."]
    lines += [f"- {b}: {P.access_label(pid, b)[0]} - {P.access_label(pid, b)[1]}" for b in P.bundles]
    return "\n".join(lines)


@mcp.tool()
def list_bundles(ctx: Context) -> str:
    """Catalog of all registered knowledge bundles with description, owner, size, freshness and your access."""
    pid, _ = who(ctx)
    sel = P.selection(pid)
    return "\n".join(_fmt_bundle(P.bundle_info(pid, b), sel) for b in P.bundles)


def suggest(pid, topic, n=5):
    scores, why = {}, {}
    for rank, key in enumerate(P.search(topic)[:80]):
        if P.check(pid, key)[0]:  # policy only, ignores selection
            b = P.concepts[key]["bundle"]
            scores[b] = max(scores.get(b, 0), 1 / (rank + 1))  # best hit per bundle: big bundles don't win by mass
            why.setdefault(b, []).append(P.concepts[key]["title"])
    return sorted(scores, key=scores.get, reverse=True)[:n], why


@mcp.tool()
def find_bundles(topic: str, ctx: Context) -> str:
    """Suggest bundles that fit a topic or need (plain language). Does not select them."""
    pid, _ = who(ctx)
    best, why = suggest(pid, topic)
    if not best:
        return "No bundle matches this topic."
    sel = P.selection(pid)
    # only counts, no concept titles: the agent must not see content of bundles that are not selected
    return "\n".join(_fmt_bundle(P.bundle_info(pid, b), sel) + f"\n  {len(why[b])} matching concepts" for b in best)


@mcp.tool()
def select_bundles(bundle_ids: list[str], ctx: Context, mode: str = "set") -> str:
    """Change which bundles the agent may use. ONLY call this when the user explicitly asked to change the
    selection - never on your own. mode: 'set' (replace), 'add' or 'remove'. Takes effect for the next tool call."""
    pid, session = who(ctx)
    cur = P.selection(pid)
    new = {"set": bundle_ids, "add": cur + bundle_ids,
           "remove": [b for b in cur if b not in bundle_ids]}.get(mode, bundle_ids)
    unknown = [b for b in bundle_ids if b not in P.bundles]
    sel = P.set_selection(pid, new)
    P.log(pid, session, "select_bundles", ",".join(sel), True, f"selection set ({mode})")
    return f"Selected bundles: {', '.join(sel) or 'none'}." + (f" Unknown bundle IDs ignored: {unknown}" if unknown else "")


@mcp.tool()
def search(query: str, ctx: Context, bundle: str = "", limit: int = 10) -> str:
    """Full-text search over concept bodies, titles, descriptions and tags in your selected bundles.
    Supports words, multi-word queries and "exact phrases". Optional bundle filter: a bundle ID from list_bundles."""
    pid, session = who(ctx)
    return _search_text(pid, session, P.selection(pid), query, bundle, limit)


def _search_text(pid, session, sel, query, bundle="", limit=10):
    """Shared by search and search_many: same policy check, redaction, snippets and log entries."""
    if not sel:
        return "No bundles selected. Use find_bundles / select_bundles first."
    out = []
    for key in P.search(query):
        c = P.concepts[key]
        if bundle and c["bundle"] != bundle.strip("/"):
            continue
        if c["bundle"] not in sel:
            continue  # not selected: not searched at all, so no noise in the log (policy still applies below)
        ok, reason = P.check(pid, key, sel)
        if not ok:
            if not reason.endswith("not selected"):
                P.log(pid, session, "search", key, False, reason)
            continue
        if len(out) < limit:
            P.log(pid, session, "search", key, True, reason)
            out.append(f"- `{key}` [{c['type']}] **{c['title']}**: {c['description']}\n  …{P.snippet(pid, key, query)}…")
    return "\n".join(out) or f"No results in selected bundles ({', '.join(sel)})."


@mcp.tool()
def read_concept(concept_id: str, ctx: Context) -> str:
    """Open a concept by ID: '<bundle>/<concept-path-without-.md>' as returned by search or browse.
    Returns metadata, body and its links (resolved to concept IDs)."""
    pid, session = who(ctx)
    return _read_text(pid, session, concept_id)


def _read_text(pid, session, concept_id, log=True):
    """Shared by read_concept and read_concepts: same check, redaction and log entry (log=False: size probe only)."""
    key = P.resolve(concept_id)
    ok, reason = P.check(pid, key, P.selection(pid)) if key else (False, "not found")
    if log:
        P.log(pid, session, "read_concept", key or concept_id, ok, reason)
    if not ok:
        return reason.capitalize() + " - select it first." if reason.endswith("not selected") else DENIED
    c = P.concepts[key]
    body, meta = P.redacted(pid, key)
    meta.pop("title", None)
    return (f"# {c['title']}\nID: `{key}`\nMetadata: {json.dumps(meta, ensure_ascii=False)}\n\n{body}\n\n"
            + _links_text(pid, key))


MAX_QUERIES, MAX_READS, MAX_BATCH_CHARS = 6, 5, 40000  # stay below OpenCode's ~50 KB tool-output cut


@mcp.tool()
def search_many(queries: list[str], ctx: Context, bundle: str = "", limit: int = 6) -> str:
    """Run up to 6 full-text searches in one call (same rules and results as `search`). Use it to look up
    several needs or requirements at once instead of many single searches."""
    pid, session = who(ctx)
    sel = P.selection(pid)
    parts = [f"## Search: {q}\n{_search_text(pid, session, sel, q, bundle, limit)}" for q in queries[:MAX_QUERIES]]
    if len(queries) > MAX_QUERIES:
        parts.append(f"Not run (limit {MAX_QUERIES} per call), call again: {queries[MAX_QUERIES:]}")
    return "\n\n".join(parts)


@mcp.tool()
def read_concepts(concept_ids: list[str], ctx: Context) -> str:
    """Open up to 5 concepts in one call (same content and rules as `read_concept`). IDs that do not fit are
    listed at the end as not included - call again for them; nothing is cut off silently."""
    pid, session = who(ctx)
    parts, size, rest = [], 0, list(concept_ids)
    while rest and len(parts) < MAX_READS:
        text = _read_text(pid, session, rest[0], log=False)
        if parts and size + len(text) > MAX_BATCH_CHARS:
            break  # the first concept is always returned whole; later ones only if they fit completely
        _read_text(pid, session, rest[0])  # logged only when actually delivered
        parts.append(f"===== {rest.pop(0)}\n{text}")
        size += len(text)
    if rest:
        parts.append(f"Not included (size or count limit), call again: {rest}")
    return "\n\n".join(parts)


def _links_text(pid, key):
    sel = P.selection(pid)
    vis = lambda ks: [f"`{k}` ({P.concepts[k]['title']})" for k in ks if P.check(pid, k, sel)[0]]
    out, back = vis(P.concepts[key]["links"]), vis(P.backlinks.get(key, []))
    return ("Links to: " + ("; ".join(out) or "none") + "\nLinked from: " + ("; ".join(back) or "none"))


@mcp.tool()
def links(concept_id: str, ctx: Context) -> str:
    """Follow the Markdown links of a concept: outgoing links and backlinks you may see."""
    pid, session = who(ctx)
    key = P.resolve(concept_id)
    ok, reason = P.check(pid, key, P.selection(pid)) if key else (False, "not found")
    P.log(pid, session, "links", key or concept_id, ok, reason)
    return _links_text(pid, key) if ok else DENIED


@mcp.tool()
def browse(bundle: str, ctx: Context, folder: str = "") -> str:
    """Table of contents of a selected bundle (optionally one folder of it): the concepts you may see."""
    pid, session = who(ctx)
    bundle, sel = bundle.strip("/"), P.selection(pid)
    if bundle not in sel:
        return f"Bundle {bundle} is not selected (or does not exist). Selected: {', '.join(sel) or 'none'}."
    prefix = f"{bundle}/{folder.strip('/')}/".replace("//", "/")
    rows = [c for k, c in P.concepts.items() if k.startswith(prefix) and P.check(pid, k, sel)[0]]
    P.log(pid, session, "browse", prefix, True, f"{len(rows)} visible concepts listed")
    return "\n".join(f"- `{c['key']}` [{c['type']}] {c['title']}: {c['description']}" for c in rows) or "Nothing visible here."


# ------------------------------------------------------------------ web UI
CSS = """body{font:15px/1.5 system-ui,Segoe UI,sans-serif;margin:0;background:#f4f6fa;color:#14213d}
header{background:#0b1f44;color:#fff;padding:14px 32px;display:flex;justify-content:space-between;align-items:center}
header a{color:#9fd3ff;margin-left:18px;text-decoration:none}main{max-width:1100px;margin:24px auto;padding:0 24px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px}
.card{background:#fff;border-radius:10px;padding:18px;box-shadow:0 1px 3px #0002;display:flex;flex-direction:column}
.card.sel{outline:3px solid #12a4ff}.card h3{margin:0 0 4px}.muted{color:#5b6b85;font-size:13px}
.badge{display:inline-block;border-radius:99px;padding:1px 10px;font-size:12px;margin:6px 6px 0 0;background:#e7ecf5}
.full{background:#d9f5e3}.nc{background:#fff1cc}.pub{background:#ffe1e1}
button,.btn{background:#12a4ff;color:#fff;border:0;border-radius:6px;padding:8px 14px;cursor:pointer;font-size:14px}
button.off{background:#8a97ad}input[type=text]{width:70%;padding:10px;border-radius:6px;border:1px solid #c5cedd;font-size:15px}
table{border-collapse:collapse;width:100%;background:#fff;font-size:13px}td,th{padding:6px 8px;border-bottom:1px solid #e3e8f0;text-align:left}
.denied{color:#b00020}.allowed{color:#11823b}pre{background:#0b1f44;color:#e8f1ff;padding:14px;border-radius:8px;overflow:auto}
.code{font:40px/1.2 ui-monospace,monospace;letter-spacing:8px;background:#0b1f44;color:#fff;display:inline-block;padding:10px 18px;border-radius:8px}"""


def page(pid, body):
    p = P.personas.get(pid) if pid else None
    nav = (f"<span>{html.escape(p['name'])} · <span class=muted style='color:#9fb3d6'>{html.escape(p['role'])}</span>"
           f"<a href='{HOME}'>Catalog</a><a href='/chat'>Chat</a><a href='/connect'>Connect agent</a><a href='/log'>Access log</a>"
           f"<a href='/logout'>Log out</a></span>") if p else ""
    return HTMLResponse(f"<!DOCTYPE html><html><head><meta charset=utf-8><title>3C Knowledge Exchange</title>"
                        f"<style>{CSS}</style></head><body><header><b>3C Knowledge Exchange</b>{nav}</header>"
                        f"<main>{body}</main></body></html>")


def ui_pid(req: Request):
    return P.persona(req.cookies.get("token"))[0]


@mcp.custom_route(HOME, methods=["GET"])
async def home(req: Request) -> Response:
    pid = ui_pid(req)
    if not pid:  # ponytail: demo login by persona; production = company SSO mapping to the same personas
        opts = "".join(f"<p><button name=pid value='{k}'>{html.escape(v['name'])}</button> "
                       f"<span class=muted>{html.escape(v['role'])}</span></p>" for k, v in P.personas.items())
        return page(None, f"<h2>Sign in</h2><form method=post action='/login'>{opts}</form>")
    q = req.query_params.get("q", "").strip()
    sel = P.selection(pid)
    order, why = suggest(pid, q) if q else (list(P.bundles), {})
    cards = []
    for b in order:
        i = P.bundle_info(pid, b)
        cls = {"Full access": "full", "No confidential content": "nc"}.get(i["access"], "pub")
        on = b in sel
        hits = f"<p class=muted>Matches: {html.escape('; '.join(why[b][:3]))}</p>" if b in why else ""
        cards.append(
            f"<div class='card{' sel' if on else ''}'><h3>{html.escape(i['title'])}</h3>"
            f"<div class=muted>{html.escape(b)} · owner {html.escape(i['owner_team'])} ({html.escape(i['contact'])})</div>"
            f"<p>{html.escape(i['description'])}</p>{hits}<div style='margin-top:auto'>"
            f"<span class=badge>{i['concepts_visible']} concepts</span><span class=badge>updated {i['updated']}</span>"
            + (f"<span class='badge pub'>{i['stale']} stale</span>" if i['stale'] else "")
            + f"<span class='badge {cls}' title='{html.escape(i['access_reason'])}'>{i['access']}</span>"
            f"<form method=post action='/select' style='margin-top:12px'><input type=hidden name=bundle value='{b}'>"
            f"<input type=hidden name=q value='{html.escape(q)}'>"
            f"<button name=on value='{0 if on else 1}' class='{'off' if on else ''}'>"
            f"{'Disconnect from my agent' if on else 'Connect to my agent'}</button></form></div></div>")
    head = (f"<form><input type=text name=q value='{html.escape(q)}' placeholder='What do you need? Describe a topic or paste a requirement'>"
            f" <button>Find bundles</button></form><p class=muted>Your agent currently uses: "
            f"<b>{html.escape(', '.join(sel) or 'nothing yet')}</b>. Changes apply to the agent's next answer.</p>"
            f"<p class=muted id=forecast>{html.escape(forecast_line(await forecast(pid)))}</p>")
    return page(pid, head + f"<h2>{'Suggested for: ' + html.escape(q) if q else 'All knowledge bundles'}</h2>"
                + f"<div class=grid>{''.join(cards) or 'No bundle matches.'}</div>")


@mcp.custom_route("/login", methods=["POST"])
async def login(req: Request) -> Response:
    # The persona button is the same demo login as {"persona": id}. RADJ_DEMO_LOGIN=0 must not set a cookie.
    if not demo_login_on():
        _note_login_fail(_client_ip(req))
        return invalid_credentials()
    pid = (await req.form()).get("pid")
    r = RedirectResponse(HOME, 303)
    if pid in P.personas:
        r.set_cookie("token", P.personas[pid]["token"], httponly=True, samesite="strict")
    return r


@mcp.custom_route("/logout", methods=["GET"])
async def logout(req: Request) -> Response:
    r = RedirectResponse(HOME, 303)
    r.delete_cookie("token")
    return r


@mcp.custom_route("/select", methods=["POST"])
async def select(req: Request) -> Response:
    pid, f = ui_pid(req), await req.form()
    if pid:
        cur = P.selection(pid)
        b = f.get("bundle")
        P.set_selection(pid, cur + [b] if f.get("on") == "1" else [x for x in cur if x != b])
        P.log(pid, P.session(pid), "select_bundles", ",".join(P.selection(pid)), True, "selection changed in UI")
    return RedirectResponse(HOME + "?q=" + quote(f.get("q", "")), 303)


def _connect_body(pid, show_token=False):
    code, left = P.live_code(pid)
    if not code:
        code = P.mint_code(pid)
        _code, left = P.live_code(pid)
        code = _code or code
    mins, secs = divmod(left, 60)
    # the long-lived token is not in this HTML until the user posts the reveal
    fallback = (
        f"<h3>Token fallback</h3><p class=muted>If you set <b>THREEC_TOKEN</b>, that key identifies you and a pairing "
        f"code cannot switch you. Leave it unset to use the code above. Never share the key.</p>"
        f"<pre>set THREEC_TOKEN={html.escape(P.personas[pid]['token'])}\ncd agent-workspace\nopencode</pre>"
        if show_token else
        "<form method=post action='/connect/token'><button>Show token fallback</button></form>"
        "<p class=muted>The code above is how you connect. The token is only a fallback.</p>")
    return f"""<h2>Connect your OpenCode agent</h2>
<p>Start OpenCode in the <b>3C bid workspace</b> with no token set. Then tell it this code.
The code works once, for a few minutes, and only for you.</p>
<p class=code id=pair-code>{html.escape(code)}</p>
<p class=muted>Expires in {mins} min {secs:02d} s. One use.</p>
<p>Say to the agent:</p>
<pre>verbinde mich mit {html.escape(code)}</pre>
<form method=post action="/connect"><button>New code</button></form>
{fallback}"""


@mcp.custom_route("/connect", methods=["GET"])
async def connect(req: Request) -> Response:
    pid = ui_pid(req)
    if not pid:
        return RedirectResponse(HOME, 303)
    return page(pid, _connect_body(pid))


@mcp.custom_route("/connect", methods=["POST"])
async def connect_new(req: Request) -> Response:
    pid = ui_pid(req)
    if pid:
        P.mint_code(pid)  # replaces this persona's previous code; does not refill the failure budget
    return RedirectResponse("/connect", 303)


@mcp.custom_route("/connect/token", methods=["POST"])
async def connect_token(req: Request) -> Response:
    pid = ui_pid(req)
    if not pid:
        return RedirectResponse(HOME, 303)
    return page(pid, _connect_body(pid, show_token=True))


# ------------------------------------------------------------------ web chat
LAST = {}  # persona -> last chat result (demo: one question at a time)
CHAT_CSS = (".chat{display:grid;grid-template-columns:3fr 2fr;gap:20px;align-items:start}"
            ".panel{background:#fff;border-radius:10px;padding:16px;box-shadow:0 1px 3px #0002}"
            ".panel h3{margin-top:0}.txt{white-space:pre-wrap}.note{background:#fff1cc;border-radius:6px;padding:8px 12px}"
            "textarea{width:100%;box-sizing:border-box;padding:10px;border-radius:6px;border:1px solid #c5cedd;font:inherit}")


@mcp.custom_route("/chat", methods=["GET"])
async def chat_page(req: Request) -> Response:
    pid = ui_pid(req)
    if not pid:
        return RedirectResponse(HOME, 303)
    last, sel = LAST.get(pid), P.selection(pid)
    esc = lambda t: html.escape(t or "")
    out = ""
    if last:
        out = f"<div class=panel><p class=muted>You asked:</p><p class=txt>{esc(last['q'])}</p>"
        if last.get("error"):
            out += f"<p class=denied>{esc(last['error'])}</p>"
        else:
            answer = last["answer"].split("\n\n" + CITATION_NOTE)[0]
            mode = last.get("mode") or "answer"
            if mode == "proposal":
                out += f"<p class=txt>{esc(answer)}</p>"
            elif mode == "proposal_explain":
                sentences = last.get("sentences") or []
                out += "".join(f"<p class=txt>{esc(s)}</p>" for s in sentences) or f"<p class=txt>{esc(answer)}</p>"
                if last.get("explain_error"):
                    out += f"<p>{esc(last['explain_error'])}</p>"
            elif mode == "proposal_deck" and last.get("slides"):
                payload = json.dumps(last["slides"], ensure_ascii=False).replace("<", "\\u003c")
                out += ("<h3 id=deck-title></h3><ul id=deck-bullets></ul>"
                        "<p><button type=button id=deck-prev>Zurück</button> "
                        "<span id=deck-n></span> "
                        "<button type=button id=deck-next>Weiter</button></p>"
                        f"<script>const slides={payload};let i=0;function show(){{"
                        "const s=slides[i];document.getElementById('deck-title').textContent=s.title;"
                        "const ul=document.getElementById('deck-bullets');ul.textContent='';"
                        "s.bullets.forEach(function(b){const li=document.createElement('li');li.textContent=b;ul.appendChild(li)});"
                        "document.getElementById('deck-n').textContent='Folie '+(i+1)+'/'+slides.length;"
                        "document.getElementById('deck-prev').disabled=i===0;"
                        "document.getElementById('deck-next').disabled=i===slides.length-1}"
                        "document.getElementById('deck-prev').onclick=function(){if(i){i--;show()}};"
                        "document.getElementById('deck-next').onclick=function(){if(i<slides.length-1){i++;show()}};"
                        "show()</script>")
            elif mode == "proposal_deck":
                if last.get("slides_error"):
                    out += f"<p>{esc(last['slides_error'])}</p>"
                if answer:
                    out += f"<p class=txt>{esc(answer)}</p>"
            else:
                facts, rec = chat.split_sections(answer)
                if facts is None:
                    out += f"<h3>Answer</h3><p class=txt>{esc(answer)}</p>"
                else:
                    out += f"<h3>Facts</h3><p class=txt>{esc(facts)}</p><h3>Recommendation</h3><p class=txt>{esc(rec)}</p>"
            if last["removed"]:
                n = last["removed"]
                out += f"<p>{esc(CITATION_NOTE)} {n} citation{'s' if n > 1 else ''} removed (not found or not accessible)</p>"
        if (last.get("mode") or "answer") == "answer":
            e, u = last.get("estimate"), (last.get("usage") or {}).get("total_tokens")
            if e and u:
                out += f"<p class=muted id=actual>Forecast {e['tokens_low']:,}-{e['tokens_high']:,} vs actual {u:,} tokens</p>"
        out += "</div>"
    rows = P.read_log(pid, P.session(pid))[-40:][::-1]
    tr = "".join(f"<tr><td>{r['tool']}</td><td>{esc(str(r['concept'])) if r['decision'] == 'allowed' else '(restricted)'}</td>"
                 f"<td class={r['decision']}>{r['decision']}</td></tr>" for r in rows)
    # Defer the disable: a sync disable drops the clicked button's name=mode, so every
    # offer button would post as the default mode.
    form = (f"<form method=post action='/chat' onsubmit=\"var f=this;setTimeout(function(){{"
            f"f.querySelectorAll('button').forEach(function(b){{b.disabled=true}})}},0)\">"
            f"<textarea name=q rows=3 required "
            f"placeholder='Ask one question'></textarea><p>"
            f"<button name=mode value=proposal>Angebot</button> "
            f"<button name=mode value=proposal_deck>Folien</button> "
            f"<button name=mode value=proposal_explain>Kurz</button> "
            f"<button name=mode value=answer>Ask</button> "
            f"<span class=muted>Bundles in use: <b>{esc(', '.join(sel) or 'none - select some in the catalog')}</b></span></p>"
            f"<p class=muted id=forecast>{esc(forecast_line(await forecast(pid)))}</p></form>")
    log = (f"<div class=panel><h3>Access log (this session)</h3><table><tr><th>Tool</th><th>Concept</th><th>Decision</th>"
           f"</tr>{tr}</table><p class=muted><a href='/log'>Full log</a></p></div>")
    live = ("<script>setInterval(()=>fetch('/api/whoami').then(r=>r.json()).then(d=>{const e=d.estimate;if(e)"
            "document.getElementById('forecast').textContent='approx. '+e.tokens_low.toLocaleString('en-US')+'-'"
            "+e.tokens_high.toLocaleString('en-US')+' tokens for this question'}).catch(()=>{}),4000)</script>")
    return page(pid, f"<style>{CHAT_CSS}</style>{live}<div class=chat><div><div class=panel>{form}</div><p></p>{out}</div>{log}</div>")


@mcp.custom_route("/chat", methods=["POST"])
async def chat_ask(req: Request) -> Response:
    pid, token = ui_pid(req), req.cookies.get("token")
    form = await req.form()
    q = str(form.get("q", "")).strip()
    mode = str(form.get("mode") or "answer")
    if mode not in chat.MODES:  # a crafted form value falls back to the short answer
        mode = "answer"
    if pid and q:
        schemas = await mcp.list_tools()
        ctx = SimpleNamespace(headers={"authorization": f"Bearer {token}"})  # same identity path as the MCP tools

        def call_tool(name, args):
            if name not in {t.name for t in schemas}:
                return f"Unknown tool {name}"
            return globals()[name](ctx=ctx, **args)

        res = {"q": q, "removed": [], "estimate": estimate(P, pid, schemas), "mode": mode}
        usage = {}
        try:
            raw = await asyncio.to_thread(chat.run, q, schemas, call_tool, usage, None, mode)
            res["usage"] = usage
            res["answer"], removed = P.verify_citations(pid, raw, P.selection(pid))
            res["removed"] = len(removed)  # count only: the IDs themselves are never shown
            shown = res["answer"].split("\n\n" + CITATION_NOTE)[0]
            res.update(chat.offer_fields(mode, shown))
        except RuntimeError as e:
            res["error"] = str(e)
        LAST[pid] = res
    return RedirectResponse("/chat", 303)


@mcp.custom_route("/log", methods=["GET"])
async def log_page(req: Request) -> Response:
    pid = ui_pid(req)
    if not pid:
        return RedirectResponse(HOME, 303)
    sess, everything = P.session(pid), req.query_params.get("all") == "1"
    rows = P.read_log(pid, None if everything else sess)[-300:][::-1]
    tr = "".join(f"<tr><td>{r['ts']}</td><td>{html.escape(r['session'])}</td><td>{r['tool']}</td>"
                 f"<td>{html.escape(r['concept'] or '')}</td><td class={r['decision']}>{r['decision']}</td>"
                 f"<td>{html.escape(r['reason'])}</td></tr>" for r in rows)
    head = (f"<h2>Access log - {'all sessions' if everything else 'session ' + html.escape(sess)}</h2>"
            f"<form method=post action='/session/new'><a class=btn href='/log.json{'?all=1' if everything else ''}'>Export JSON</a> "
            f"<a href='/log{'' if everything else '?all=1'}'>{'Current session only' if everything else 'Show all sessions'}</a> "
            f"<button>Start new session</button></form><p></p>")
    return page(pid, head +
                     f"<table><tr><th>Time</th><th>Session</th><th>Tool</th><th>Concept</th><th>Decision</th>"
                     f"<th>Reason</th></tr>{tr}</table>")


@mcp.custom_route("/log.json", methods=["GET"])
async def log_json(req: Request) -> Response:
    pid = ui_pid(req)
    rows = P.read_log(pid, None if req.query_params.get("all") == "1" else P.session(pid)) if pid else []
    return JSONResponse(rows, headers={"Content-Disposition": "attachment; filename=access-log.json"})


@mcp.custom_route("/session/new", methods=["POST"])
async def session_new(req: Request) -> Response:
    pid = ui_pid(req)
    if pid:
        P.new_session(pid)  # agent and UI of this persona log into the new session from now on
    return RedirectResponse("/log", 303)


# ------------------------------------------------------------------ JSON API for the SPA (docs/API.md)
# Thin wrappers over the same Platform/tool functions as MCP and the HTML UI: identity -> check() -> redacted() -> log.
def api_pid(req: Request):
    """Persona of a JSON request: Authorization: Bearer <token> if sent, else the login cookie."""
    auth = req.headers.get("authorization")
    return P.persona(auth.removeprefix("Bearer ").strip() if auth else req.cookies.get("token"))[0]


def err(status, code, message):
    return JSONResponse({"error": code, "message": message}, status_code=status)


NOT_LOGGED_IN = ("not_logged_in", "No valid token. Log in first (POST /api/login) and send it as a Bearer token or cookie.")


async def json_body(req: Request):
    try:
        d = await req.json()
    except Exception:
        return {}
    return d if isinstance(d, dict) else {}


def persona_json(pid):
    p = P.personas[pid]
    return {"id": pid, "name": p["name"], "role": p["role"], "team": p.get("team")}


def concept_ref(pid, key):
    return {"id": key, "title": P.concepts[key]["title"], "bundle": P.concepts[key]["bundle"]}


async def forecast(pid):
    return estimate(P, pid, await mcp.list_tools())


def forecast_line(e):
    return f"approx. {e['tokens_low']:,}-{e['tokens_high']:,} tokens for this question"


@mcp.custom_route("/api/personas", methods=["GET"])
async def api_personas(req: Request) -> Response:
    return JSONResponse({"personas": [persona_json(pid) for pid in P.personas]})


# Pairing already counts bad codes in Platform.pair_fails and burns codes; that budget is not a login limit.
# Password failures are counted here, per client IP, in memory only. Over the budget the body stays the 401 below.
LOGIN_FAIL_MAX = 8
LOGIN_FAIL_WINDOW_S = 600
_login_fails = {}
_login_fail_lock = threading.Lock()


def _client_ip(req: Request):
    client = req.client
    return client.host if client and client.host else "-"


def _login_over_budget(ip):
    now = time.monotonic()
    with _login_fail_lock:
        stamps = [t for t in _login_fails.get(ip, ()) if now - t < LOGIN_FAIL_WINDOW_S]
        _login_fails[ip] = stamps
        return len(stamps) >= LOGIN_FAIL_MAX


def _note_login_fail(ip):
    now = time.monotonic()
    with _login_fail_lock:
        stamps = [t for t in _login_fails.get(ip, ()) if now - t < LOGIN_FAIL_WINDOW_S]
        stamps.append(now)
        _login_fails[ip] = stamps


def _note_login_ok(ip):
    with _login_fail_lock:
        _login_fails.pop(ip, None)


def invalid_credentials():
    """One body for every bad login. No message, so a wrong password and an unknown user look the same."""
    return JSONResponse({"error": "invalid_credentials"}, status_code=401)


def login_session(pid):
    """The session both logins mint. Identity after this is the token and the cookie, not the password."""
    token = P.personas[pid]["token"]
    r = JSONResponse({"token": token, "persona": persona_json(pid)})
    r.set_cookie("token", token, httponly=True, samesite="strict")
    return r


def demo_login_on():
    """RADJ_DEMO_LOGIN=1 (default) keeps {"persona": id}. RADJ_DEMO_LOGIN=0 rejects that body."""
    return os.environ.get("RADJ_DEMO_LOGIN", "1").strip() != "0"


@mcp.custom_route("/api/login", methods=["POST"])
async def api_login(req: Request) -> Response:
    body = await json_body(req)
    # A username or password is never the demo shortcut, even when persona is sent as well.
    if "username" in body or "password" in body:
        return await password_login(req, body)
    if not demo_login_on():
        _note_login_fail(_client_ip(req))
        return invalid_credentials()
    pid = body.get("persona")  # demo mode: the hackathon UI and test_api send only this
    if pid not in P.personas:
        return err(400, "unknown_persona", "Unknown persona. See GET /api/personas.")
    _note_login_ok(_client_ip(req))
    return login_session(pid)


async def password_login(req, body):
    ip = _client_ip(req)
    username = body.get("username") if isinstance(body.get("username"), str) else ""
    password = body.get("password") if isinstance(body.get("password"), str) else ""
    # verify hashes either way; the password is not logged. Over budget: same 401, even if the password was right.
    persona = await asyncio.to_thread(users.verify, username, password)
    if _login_over_budget(ip) or persona not in P.personas:
        _note_login_fail(ip)
        return invalid_credentials()
    _note_login_ok(ip)
    return login_session(persona)


@mcp.custom_route("/api/logout", methods=["POST"])
async def api_logout(req: Request) -> Response:
    r = JSONResponse({"ok": True})
    r.delete_cookie("token")
    return r


@mcp.custom_route("/api/whoami", methods=["GET"])
async def api_whoami(req: Request) -> Response:
    pid = api_pid(req)
    if not pid:
        return err(401, *NOT_LOGGED_IN)
    return JSONResponse({"persona": persona_json(pid), "session": P.session(pid), "selected": P.selection(pid),
                         "chat_enabled": bool(os.environ.get("OPENROUTER_API_KEY")), "estimate": await forecast(pid),
                         "skills": chat.skills()})


@mcp.custom_route("/api/bundles", methods=["GET"])
async def api_bundles(req: Request) -> Response:
    pid = api_pid(req)
    if not pid:
        return err(401, *NOT_LOGGED_IN)
    q, sel = req.query_params.get("q", "").strip(), P.selection(pid)
    order, why = suggest(pid, q) if q else (list(P.bundles), {})
    return JSONResponse({"query": q, "selected": sel, "bundles": [
        dict(P.bundle_info(pid, b), selected=b in sel, matches=why.get(b, [])[:3]) for b in order]})


@mcp.custom_route("/api/select", methods=["POST"])
async def api_select(req: Request) -> Response:
    pid = api_pid(req)
    if not pid:
        return err(401, *NOT_LOGGED_IN)
    d = await json_body(req)
    ids, mode = d.get("bundles"), d.get("mode", "set")
    if not isinstance(ids, list) or not all(isinstance(b, str) for b in ids) or mode not in ("set", "add", "remove"):
        return err(400, "bad_request", "Send {\"bundles\": [\"<bundle-id>\", ...], \"mode\": \"set\"|\"add\"|\"remove\"}.")
    cur = P.selection(pid)
    new = {"set": ids, "add": cur + ids, "remove": [b for b in cur if b not in ids]}[mode]
    sel = P.set_selection(pid, new)
    P.log(pid, P.session(pid), "select_bundles", ",".join(sel), True, f"selection set ({mode}) via API")
    return JSONResponse({"selected": sel, "unknown": [b for b in ids if b not in P.bundles],
                         "estimate": await forecast(pid)})


@mcp.custom_route("/api/chat", methods=["POST"])
async def api_chat(req: Request) -> Response:
    pid = api_pid(req)
    if not pid:
        return err(401, *NOT_LOGGED_IN)
    body = await json_body(req)
    q = str(body.get("question", "")).strip()
    if not q:
        return err(400, "bad_request", "Send {\"question\": \"...\"}.")
    picked = body.get("skills")  # optional list of skill names; missing = all skills
    known = {s["name"] for s in chat.skills()}
    if picked is not None and not (isinstance(picked, list) and set(map(str, picked)) <= known):
        return err(400, "bad_request", f"skills must be a list of: {', '.join(sorted(known))}.")
    mode = body.get("mode", "answer")  # answer, or one of the three offer layouts
    if mode not in chat.MODES:
        return err(400, "bad_request",
                   "mode must be \"answer\", \"proposal\", \"proposal_deck\" or \"proposal_explain\".")
    if not os.environ.get("OPENROUTER_API_KEY"):
        return err(503, "llm_not_configured", "The chat is not configured: no LLM key is set on the server.")
    schemas = await mcp.list_tools()
    ctx = SimpleNamespace(headers={"authorization": f"Bearer {P.personas[pid]['token']}"})  # same identity path as MCP
    names = {t.name for t in schemas}

    def call_tool(name, args):
        return globals()[name](ctx=ctx, **args) if name in names else f"Unknown tool {name}"

    est = estimate(P, pid, schemas)  # forecast for the selection this question runs with
    usage, t0 = {}, time.monotonic()
    try:
        raw = await asyncio.to_thread(chat.run, q, schemas, call_tool, usage, picked, mode)
    except RuntimeError as e:
        return err(502, "llm_error", str(e))
    sel = P.selection(pid)
    answer, removed = P.verify_citations(pid, raw, sel)
    answer = answer.split("\n\n" + CITATION_NOTE)[0]
    facts, rec = chat.split_sections(answer)
    cites = [concept_ref(pid, k) for k in P.cited_concepts(pid, answer, sel)]
    n = len(removed)  # count only: the IDs themselves are never returned
    body = {
        "question": q, "answer": chat.without_followups(answer), "facts": facts, "recommendation": rec,
        "citations": cites, "followups": chat.followups(answer),
        "citation_check": {"removed": n, "note": f"{CITATION_NOTE} {n} citation{'s' if n > 1 else ''} removed "
                                                 "(not found or not accessible)" if n else None},
        "sources": len(cites),
        "usage": {k: usage[k] for k in ("prompt_tokens", "completion_tokens", "total_tokens") if k in usage} or None,
        "estimate": est,
        "model": os.environ.get("OPENROUTER_MODEL", chat.DEFAULT_MODEL), "elapsed_ms": int((time.monotonic() - t0) * 1000)}
    body.update(chat.offer_fields(mode, answer))
    return JSONResponse(body)


@mcp.custom_route("/api/concept/{ref:path}", methods=["GET"])
async def api_concept(req: Request) -> Response:
    pid = api_pid(req)
    if not pid:
        return err(401, *NOT_LOGGED_IN)
    ref = req.path_params["ref"].split("#")[0]
    sel, key = P.selection(pid), P.resolve(ref)
    ok, reason = P.check(pid, key, sel) if key else (False, "not found")
    P.log(pid, P.session(pid), "read_concept", key or ref, ok, reason)
    if not ok and reason.endswith("not selected"):  # policy allows it, so saying so reveals nothing
        return err(403, "bundle_not_selected", f"Bundle {P.concepts[key]['bundle']} is not selected - select it first.")
    if not ok:  # forbidden and missing look identical
        return err(404, "not_found", DENIED)
    c, (body, meta) = P.concepts[key], P.redacted(pid, key)
    meta.pop("title", None)
    vis = lambda ks: [concept_ref(pid, k) for k in ks if P.check(pid, k, sel)[0]]
    return JSONResponse({**concept_ref(pid, key), "type": c["type"], "description": c["description"],
                         "sensitivity": c["sensitivity"], "metadata": meta, "body": body,
                         "links": vis(c["links"]), "backlinks": vis(P.backlinks.get(key, []))})


@mcp.custom_route("/api/log", methods=["GET"])
async def api_log(req: Request) -> Response:
    pid = api_pid(req)
    if not pid:
        return err(401, *NOT_LOGGED_IN)
    sess = P.session(pid)
    try:
        limit = max(1, min(500, int(req.query_params.get("limit", 100))))
    except ValueError:
        limit = 100
    rows = P.read_log(pid, sess)[-limit:][::-1]  # newest first

    def shown(r):  # denied: no concept ID, and "missing" and "forbidden" read the same (no existence oracle)
        if r["decision"] == "allowed" or r["reason"].endswith("not selected"):
            return r["reason"]
        return DENIED
    return JSONResponse({"session": sess, "entries": [
        {"ts": r["ts"], "tool": r["tool"], "concept": r["concept"] if r["decision"] == "allowed" else None,
         "decision": r["decision"], "reason": shown(r)} for r in rows]})


@mcp.custom_route("/api/session/new", methods=["POST"])
async def api_session_new(req: Request) -> Response:
    pid = api_pid(req)
    if not pid:
        return err(401, *NOT_LOGGED_IN)
    return JSONResponse({"session": P.new_session(pid)})


def reload_allowed(req: Request):
    """Fail closed. A persona with admin: true in policy.yaml, else bearer RADJ_ADMIN_TOKEN.
    No admin and no token: refuse with the same 404 as an unknown path."""
    marked = [pid for pid, p in P.personas.items() if p.get("admin")]
    if marked:
        return api_pid(req) in marked
    expected = os.environ.get("RADJ_ADMIN_TOKEN") or ""
    if not expected:
        return False
    got = (req.headers.get("authorization") or "").removeprefix("Bearer ").strip()
    return secrets.compare_digest(got, expected)


@mcp.custom_route("/admin/reload", methods=["GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"])
async def reload(req: Request) -> Response:
    # Same HTTPException the router raises for an unknown path (not an empty 404, not 405).
    if req.method != "POST" or not reload_allowed(req):
        raise HTTPException(status_code=404)
    P.reload()  # picks up new bundles (registry.yaml) and policy changes (policy.yaml) without code changes
    return JSONResponse({"bundles": len(P.bundles), "concepts": len(P.concepts)})


def build_app():
    """The MCP/UI Starlette app, plus (both optional) CORS for /api/* and the Lovable build served at /."""
    app = mcp.streamable_http_app()
    if (WEB / "index.html").is_file():  # appended last: every route above (api, mcp, classic UI) wins
        app.router.routes.append(Mount("/", StaticFiles(directory=WEB, html=True), name="web"))
    origins = [o.strip().rstrip("/") for o in os.environ.get("RADJ_CORS_ORIGIN", "").split(",") if o.strip()]
    if not origins:
        return app
    cors = CORSMiddleware(app, allow_origins=origins, allow_credentials="*" not in origins,
                          allow_methods=["GET", "POST", "OPTIONS"], allow_headers=["Authorization", "Content-Type"],
                          max_age=600)

    async def with_cors(scope, receive, send):  # only /api/*: the MCP endpoint and the HTML UI get no CORS headers
        is_api = scope["type"] == "http" and scope["path"].startswith("/api/")
        await (cors if is_api else app)(scope, receive, send)
    return with_cors


def load_env(path=Path(__file__).resolve().parent.parent / ".env"):
    """KEY=VALUE lines from solution/.env (git-ignored, never commit it); variables already set in the environment win."""
    if path.is_file():
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            key, sep, value = line.strip().partition("=")
            value = value.strip().strip('"').strip("'")
            if sep and key and value and not key.startswith("#"):  # empty values are skipped, defaults stay
                os.environ.setdefault(key.strip(), value)


if __name__ == "__main__":
    import uvicorn
    load_env()
    uvicorn.run(build_app(), host="127.0.0.1", port=8000, log_level="info")
