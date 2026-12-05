"""3C Knowledge Exchange: MCP server (for OpenCode) + web UI (for sales colleagues), one process.

Run:  python server.py   ->  UI http://localhost:8000/   MCP http://localhost:8000/mcp
Identity = bearer token (Authorization header for the agent, cookie for the UI), mapped in policy.yaml.
The agent can never change who it is; selecting bundles only narrows what it sees, never widens the policy.
"""
import asyncio, html, json
from types import SimpleNamespace
from urllib.parse import quote

from mcp.server.mcpserver import Context, MCPServer
from starlette.requests import Request
from starlette.responses import HTMLResponse, JSONResponse, RedirectResponse, Response

import chat
from core import CITATION_NOTE, Platform

P = Platform()
DENIED = "Not found, or not accessible with your access rights."

mcp = MCPServer("3c-knowledge", instructions=(
    "3C Knowledge Exchange: the only source of 3C company knowledge. Rules: "
    "1) Use only these tools for 3C/customer knowledge. 2) Cite every fact with its concept ID in backticks, "
    "formatted `<bundle>/<concept-id>`. 3) If something is not found or not accessible, say so plainly; "
    "never guess, never speculate about withheld content. 4) Only selected bundles are usable; use "
    "find_bundles/select_bundles when the user needs another one."))


def who(ctx: Context):
    h = ctx.headers or {}
    token = h.get("authorization", "").removeprefix("Bearer ").strip()
    pid, _ = P.persona(token)
    if not pid:
        raise ValueError("Not connected: no valid 3C token. Open the 3C Knowledge Exchange and click 'Connect agent'.")
    return pid, P.session(pid)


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
    sel = P.selection(pid)
    if not sel:
        return "No bundles selected. Use find_bundles / select_bundles first."
    out = []
    for key in P.search(query):
        c = P.concepts[key]
        if bundle and c["bundle"] != bundle.strip("/"):
            continue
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
    key = P.resolve(concept_id)
    ok, reason = P.check(pid, key, P.selection(pid)) if key else (False, "not found")
    P.log(pid, session, "read_concept", key or concept_id, ok, reason)
    if not ok:
        return reason.capitalize() + " - select it first." if reason.endswith("not selected") else DENIED
    c = P.concepts[key]
    body, meta = P.redacted(pid, key)
    meta.pop("title", None)
    return (f"# {c['title']}\nID: `{key}`\nMetadata: {json.dumps(meta, ensure_ascii=False)}\n\n{body}\n\n"
            + _links_text(pid, key))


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
.denied{color:#b00020}.allowed{color:#11823b}pre{background:#0b1f44;color:#e8f1ff;padding:14px;border-radius:8px;overflow:auto}"""


def page(pid, body):
    p = P.personas.get(pid) if pid else None
    nav = (f"<span>{html.escape(p['name'])} · <span class=muted style='color:#9fb3d6'>{html.escape(p['role'])}</span>"
           f"<a href='/'>Catalog</a><a href='/chat'>Chat</a><a href='/connect'>Connect agent</a><a href='/log'>Access log</a>"
           f"<a href='/logout'>Log out</a></span>") if p else ""
    return HTMLResponse(f"<!DOCTYPE html><html><head><meta charset=utf-8><title>3C Knowledge Exchange</title>"
                        f"<style>{CSS}</style></head><body><header><b>3C Knowledge Exchange</b>{nav}</header>"
                        f"<main>{body}</main></body></html>")


def ui_pid(req: Request):
    return P.persona(req.cookies.get("token"))[0]


@mcp.custom_route("/", methods=["GET"])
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
            f"<b>{html.escape(', '.join(sel) or 'nothing yet')}</b>. Changes apply to the agent's next answer.</p>")
    return page(pid, head + f"<h2>{'Suggested for: ' + html.escape(q) if q else 'All knowledge bundles'}</h2>"
                + f"<div class=grid>{''.join(cards) or 'No bundle matches.'}</div>")


@mcp.custom_route("/login", methods=["POST"])
async def login(req: Request) -> Response:
    pid = (await req.form()).get("pid")
    r = RedirectResponse("/", 303)
    if pid in P.personas:
        r.set_cookie("token", P.personas[pid]["token"], httponly=True, samesite="strict")
    return r


@mcp.custom_route("/logout", methods=["GET"])
async def logout(req: Request) -> Response:
    r = RedirectResponse("/", 303)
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
    return RedirectResponse("/?q=" + quote(f.get("q", "")), 303)


@mcp.custom_route("/connect", methods=["GET"])
async def connect(req: Request) -> Response:
    pid = ui_pid(req)
    if not pid:
        return RedirectResponse("/", 303)
    tok = P.personas[pid]["token"]
    return page(pid, f"""<h2>Connect your OpenCode agent (one time)</h2>
<p>Open the <b>3C bid workspace</b> folder and start OpenCode with your personal key. You only do this once;
after that you pick knowledge bundles here or by asking the agent - no restart needed.</p>
<pre>set THREEC_TOKEN={tok}
cd agent-workspace
opencode</pre><p class=muted>Your key identifies you to the platform. It decides what your agent may read.
Never share it.</p>""")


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
        return RedirectResponse("/", 303)
    last, sel = LAST.get(pid), P.selection(pid)
    esc = lambda t: html.escape(t or "")
    out = ""
    if last:
        out = f"<div class=panel><p class=muted>You asked:</p><p class=txt>{esc(last['q'])}</p>"
        if last.get("error"):
            out += f"<p class=denied>{esc(last['error'])}</p>"
        else:
            answer = last["answer"].split("\n\n" + CITATION_NOTE)[0]
            facts, rec = chat.split_sections(answer)
            if facts is None:
                out += f"<h3>Answer</h3><p class=txt>{esc(answer)}</p>"
            else:
                out += f"<h3>Facts</h3><p class=txt>{esc(facts)}</p><h3>Recommendation</h3><p class=txt>{esc(rec)}</p>"
            if last["removed"]:
                n = last["removed"]
                out += f"<p class=note>{esc(CITATION_NOTE)} {n} citation{'s' if n > 1 else ''} removed (not found or not accessible)</p>"
        out += "</div>"
    rows = P.read_log(pid, P.session(pid))[-40:][::-1]
    tr = "".join(f"<tr><td>{r['tool']}</td><td>{esc(str(r['concept'])) if r['decision'] == 'allowed' else '(restricted)'}</td>"
                 f"<td class={r['decision']}>{r['decision']}</td></tr>" for r in rows)
    form = (f"<form method=post action='/chat' onsubmit=\"this.querySelector('button').disabled=true;"
            f"this.querySelector('button').textContent='Working...'\"><textarea name=q rows=3 required "
            f"placeholder='Ask one question'></textarea><p><button>Ask</button> <span class=muted>Bundles in use: "
            f"<b>{esc(', '.join(sel) or 'none - select some in the catalog')}</b></span></p></form>")
    log = (f"<div class=panel><h3>Access log (this session)</h3><table><tr><th>Tool</th><th>Concept</th><th>Decision</th>"
           f"</tr>{tr}</table><p class=muted><a href='/log'>Full log</a></p></div>")
    return page(pid, f"<style>{CHAT_CSS}</style><div class=chat><div><div class=panel>{form}</div><p></p>{out}</div>{log}</div>")


@mcp.custom_route("/chat", methods=["POST"])
async def chat_ask(req: Request) -> Response:
    pid, token = ui_pid(req), req.cookies.get("token")
    q = str((await req.form()).get("q", "")).strip()
    if pid and q:
        schemas = await mcp.list_tools()
        ctx = SimpleNamespace(headers={"authorization": f"Bearer {token}"})  # same identity path as the MCP tools

        def call_tool(name, args):
            if name not in {t.name for t in schemas}:
                return f"Unknown tool {name}"
            return globals()[name](ctx=ctx, **args)

        res = {"q": q, "removed": []}
        try:
            raw = await asyncio.to_thread(chat.run, q, schemas, call_tool)
            res["answer"], removed = P.verify_citations(pid, raw, P.selection(pid))
            res["removed"] = len(removed)  # count only: the IDs themselves are never shown
        except RuntimeError as e:
            res["error"] = str(e)
        LAST[pid] = res
    return RedirectResponse("/chat", 303)


@mcp.custom_route("/log", methods=["GET"])
async def log_page(req: Request) -> Response:
    pid = ui_pid(req)
    if not pid:
        return RedirectResponse("/", 303)
    sess, everything = P.session(pid), req.query_params.get("all") == "1"
    rows = P.read_log(pid, None if everything else sess)[-300:][::-1]
    tr = "".join(f"<tr><td>{r['ts']}</td><td>{html.escape(r['session'])}</td><td>{r['tool']}</td>"
                 f"<td>{html.escape(str(r['concept']))}</td><td class={r['decision']}>{r['decision']}</td>"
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


@mcp.custom_route("/admin/reload", methods=["POST"])
async def reload(req: Request) -> Response:
    P.reload()  # picks up new bundles (registry.yaml) and policy changes (policy.yaml) without code changes
    return JSONResponse({"bundles": len(P.bundles), "concepts": len(P.concepts)})


if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="127.0.0.1", port=8000)
