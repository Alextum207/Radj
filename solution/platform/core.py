"""3C Knowledge Exchange core: bundle registry, full-text index, link graph, access policy, access log.

Everything the agent can see goes through `Platform.check()`. MCP and UI code live in server.py.
CLI:  python core.py add <bundle-id> <path> --team <owner-team> --title "..." --description "..."
      python core.py list
"""
import argparse, datetime as dt, fnmatch, json, posixpath, re, secrets, sqlite3, threading, time
from pathlib import Path

import yaml

HERE = Path(__file__).parent
STATE = HERE / "state"
RESERVED = {"index.md", "log.md"}
LEVELS = ["public", "internal", "confidential"]
PAIR_TTL_S = 180  # a pairing code lives a few minutes
PAIR_MAX_FAILS = 5  # then every outstanding code is burned
PAIR_ERROR = "Code not valid."  # wrong, expired, reused, and foreign all look the same
CITATION_NOTE = "Citation check:"
DENIED = "Not found, or not accessible with your access rights."  # agent answer and own log: forbidden = not found
LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)\s#]+\.md)(?:#[^)]*)?\)")


def fts_text(s: str) -> str:
    """Text as the index sees it: split digit->letter joins so 'S/4HANA' also matches 'HANA' (index + query alike)."""
    return re.sub(r"(\d)([^\W\d_])", r"\1 \2", s)


def parse_md(path: Path):
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        _, fm, body = text.split("---", 2)
        meta = json.loads(json.dumps(yaml.safe_load(fm) or {}, default=str))  # dates -> str
        return meta, body.strip()
    return {}, text.strip()


class Platform:
    def __init__(self, registry=HERE / "registry.yaml", policy=HERE / "policy.yaml"):
        self.registry_path, self.policy_path = Path(registry), Path(policy)
        self.lock = threading.Lock()
        STATE.mkdir(exist_ok=True)
        self.sel_path = STATE / "selection.json"
        self.log_path = STATE / "access-log.jsonl"
        self.sess_path = STATE / "sessions.json"
        self.pair_codes = {}  # code -> (persona id, monotonic expiry); memory only, restart clears them
        self.pair_fails = 0
        self.connections = {}  # MCP session id -> persona id, fixed once set
        self.reload()

    # ---------- loading ----------
    def reload(self):
        reg = yaml.safe_load(self.registry_path.read_text(encoding="utf-8"))
        self.policy = yaml.safe_load(self.policy_path.read_text(encoding="utf-8"))
        self.personas = self.policy["personas"]
        self.by_token = {p["token"]: pid for pid, p in self.personas.items()}
        self.bundles, self.concepts, self.aliases = {}, {}, {}
        db = sqlite3.connect(":memory:", check_same_thread=False)
        db.execute("create virtual table fts using fts5(key unindexed, title, description, tags, body,"
                   " tokenize='porter unicode61')")
        for b in reg["bundles"]:
            root = (self.registry_path.parent / b["path"]).resolve()
            self.bundles[b["id"]] = dict(b, root=root)
            for f in sorted(root.rglob("*.md")):
                if f.name in RESERVED:
                    continue  # reserved OKF files are not concepts
                cid = f.relative_to(root).with_suffix("").as_posix()
                meta, body = parse_md(f)
                key = f"{b['id']}/{cid}"
                c = dict(key=key, bundle=b["id"], id=cid, meta=meta, body=body,
                         title=str(meta.get("title", cid)), type=meta.get("type", ""),
                         description=str(meta.get("description", "")),
                         # ponytail: unknown/missing sensitivity is treated as confidential (fail closed)
                         sensitivity=meta.get("sensitivity") if meta.get("sensitivity") in LEVELS else "confidential")
                self.concepts[key] = c
                for a in meta.get("aliases") or []:
                    a = str(a).strip("/").removesuffix(".md")
                    self.aliases[f"{b['id']}/{a}"] = key
                    self.aliases[f"{b['id']}/{posixpath.dirname(cid)}/{a}".replace("//", "/")] = key
                tags = " ".join(map(str, meta.get("tags") or []))
                db.execute("insert into fts values (?,?,?,?,?)",
                           (key, *map(fts_text, (c["title"], c["description"], tags, body))))
        for c in self.concepts.values():
            c["links"] = self._links(c)
        self.backlinks = {}
        for c in self.concepts.values():
            for t in c["links"]:
                self.backlinks.setdefault(t, []).append(c["key"])
        self.db = db

    def _links(self, c):
        base = posixpath.dirname(c["id"])
        out = [posixpath.normpath(posixpath.join(base, m.group(2))) for m in LINK_RE.finditer(c["body"])]
        for s in c["meta"].get("sources") or []:
            r = s.get("resource", "") if isinstance(s, dict) else ""
            if r.endswith(".md"):
                out.append(r.strip("/"))
        keys = [f"{c['bundle']}/{p.removesuffix('.md')}" for p in out]
        return list(dict.fromkeys(k for k in keys if k in self.concepts and k != c["key"]))

    def resolve(self, ref: str):
        """Concept key from 'bundle/concept-id' (also accepts .md suffix, leading slash, old alias)."""
        ref = ref.strip().strip("/").removesuffix(".md").replace("\\", "/").replace(":", "/")
        return ref if ref in self.concepts else self.aliases.get(ref)

    # ---------- policy ----------
    def persona(self, token):
        pid = self.by_token.get(token or "")
        return (pid, self.personas[pid]) if pid else (None, None)

    def _who(self, pid, who):
        if who == "*":
            return True
        team = self.personas[pid].get("team") or "none"
        return any(fnmatch.fnmatch(f"team:{team}", w) or w == f"persona:{pid}" for w in who)

    def rule(self, pid, bundle_id):
        """First matching rule wins. No match = no access (default deny)."""
        for r in self.policy["rules"]:
            if fnmatch.fnmatch(bundle_id, r["bundle"]) and self._who(pid, r["who"]):
                return set(r["allow"]), r["why"]
        return set(), "no rule matches (default deny)"

    def check(self, pid, key, selection=None):
        c = self.concepts.get(key)
        if not c:
            return False, "not found"
        allowed, why = self.rule(pid, c["bundle"])
        if c["sensitivity"] not in allowed:
            return False, f"policy: {c['sensitivity']} content of {c['bundle']} is not visible to you ({why})"
        if selection is not None and c["bundle"] not in selection:
            return False, f"bundle {c['bundle']} is not selected"
        return True, why

    def readable_chars(self, pid, selection):
        """{bundle: characters of what read_concept returns for the concepts this persona may read}, for the selected
        bundles only. The ONLY input is check()-allowed concepts' own text (title, metadata, body), so the numbers are
        identical whether or not denied content exists. Nothing is logged and no text or ID leaves this method."""
        out = {b: 0 for b in selection if b in self.bundles}
        for key, c in self.concepts.items():
            if c["bundle"] in out and self.check(pid, key, selection)[0]:
                out[c["bundle"]] += len(c["title"]) + len(key) + len(json.dumps(c["meta"], ensure_ascii=False)) + len(c["body"])
        return out

    def redacted(self, pid, key):
        """Body + metadata as this persona may see them: links/sources pointing at concepts the persona may not
        read are replaced, so titles of restricted concepts never leak through allowed ones."""
        c = self.concepts[key]
        base = posixpath.dirname(c["id"])
        hidden = lambda path: (k := f"{c['bundle']}/{path.strip('/').removesuffix('.md')}") in self.concepts \
            and not self.check(pid, k)[0]
        body = LINK_RE.sub(lambda m: "[restricted reference]" if hidden(posixpath.normpath(posixpath.join(base, m.group(2))))
                           else m.group(0), c["body"])
        meta = dict(c["meta"])
        if meta.get("sources"):
            gone = [s for s in meta["sources"] if isinstance(s, dict) and hidden(str(s.get("resource", "")))]
            for s in gone:  # footnote definitions citing a restricted source name it in plain text
                fid = re.escape(str(s.get("id")))
                body = re.sub(rf"(?m)^\[\^{fid}\]:.*$", "", body)
                body = re.sub(rf"\[\^{fid}\]", "[^restricted]", body)
            meta["sources"] = [("restricted reference" if s in gone else s) for s in meta["sources"]]
        return body, meta

    def _cite_re(self):
        groups = "|".join(sorted({re.escape(b.split("/")[0]) for b in self.bundles}))
        return re.compile(r"`([^`\s]+/[^`\s]+)`" + (rf"|\b((?:{groups})/[\w.-]+(?:/[\w.-]+)*[\w-])" if groups else "")), groups

    def _cite_ref(self, m, groups):
        """(cited text, concept key or None) if the match is shaped like a concept ID, else None."""
        ref = m.group(1) or m.group(2)
        ref_id = ref.split("#")[0]
        if ref_id.count("/") >= 2 or ref_id.split("/")[0] in groups.split("|"):
            return ref, self.resolve(ref_id)
        return None

    def cited_concepts(self, pid, text, selection=None):
        """Concept keys cited in text that exist and that check() allows (same rules as verify_citations)."""
        pat, groups = self._cite_re()
        keys = [p[1] for m in pat.finditer(text) if (p := self._cite_ref(m, groups)) and p[1]
                and self.check(pid, p[1], selection)[0]]
        return list(dict.fromkeys(keys))

    def verify_citations(self, pid, text, selection=None):
        """Remove every cited concept ID that does not exist or that check() does not allow for this persona
        (and selection, if given). Both cases are treated alike. Returns (text, removed IDs); when something was
        removed, a visible note with only the count is appended (IDs must not be echoed: they could be confidential)."""
        pat, groups = self._cite_re()
        removed = []

        def verdict(m):
            parsed = self._cite_ref(m, groups)
            if not parsed:  # e.g. `S/4HANA` is not a concept ID
                return m.group(0)
            ref, key = parsed
            if key and self.check(pid, key, selection)[0]:
                return m.group(0)
            removed.append(ref)
            return "[citation removed]"

        text = pat.sub(verdict, text)
        removed = list(dict.fromkeys(removed))
        if removed:
            n = len(removed)
            text += f"\n\n{CITATION_NOTE} {n} citation{'s' if n > 1 else ''} removed (not found or not accessible)"
        return text, removed

    def snippet(self, pid, key, query, width=220):
        body = self.redacted(pid, key)[0]
        low, terms = body.lower(), re.findall(r"\w+", query.lower())
        pos = min([i for i in (low.find(t) for t in terms) if i >= 0] or [0])
        s = max(0, pos - width // 3)
        return " ".join(body[s:s + width].split())

    def access_label(self, pid, bundle_id):
        allowed, why = self.rule(pid, bundle_id)
        label = {3: "Full access", 0: "No access"}.get(len(allowed)) or (
            "Public only" if allowed == {"public"} else "No confidential content")
        return label, why

    # ---------- selection (server-side, per persona: changes apply to the next tool call) ----------
    def selection(self, pid):
        data = json.loads(self.sel_path.read_text()) if self.sel_path.exists() else {}
        return [b for b in data.get(pid, []) if b in self.bundles]

    def set_selection(self, pid, bundle_ids):
        with self.lock:
            data = json.loads(self.sel_path.read_text()) if self.sel_path.exists() else {}
            data[pid] = [b for b in dict.fromkeys(bundle_ids) if b in self.bundles]
            self.sel_path.write_text(json.dumps(data, indent=1))
        return data[pid]

    # ---------- sessions (server-side per persona; independent of what the MCP client sends) ----------
    def session(self, pid):
        data = json.loads(self.sess_path.read_text()) if self.sess_path.exists() else {}
        return data.get(pid) or self.new_session(pid)

    def new_session(self, pid):
        with self.lock:
            data = json.loads(self.sess_path.read_text()) if self.sess_path.exists() else {}
            data[pid] = f"{pid}-{dt.datetime.now():%H%M%S}-{secrets.token_hex(2)}"
            self.sess_path.write_text(json.dumps(data, indent=1))
        return data[pid]

    # ---------- pairing codes (one-time connect; identity is the redeemed code, never prompt text) ----------
    def _purge_codes(self, now):
        for code, (_, exp) in list(self.pair_codes.items()):
            if exp <= now:
                del self.pair_codes[code]

    def _ascii_code(self, code):
        """Six ASCII digits, or None. Unicode digits and any other value are not a code."""
        if not isinstance(code, str):
            return None
        text = code.strip()
        if len(text) == 6 and re.fullmatch(r"[0-9]{6}", text):
            return text
        return None

    def _match_code(self, text):
        if not isinstance(text, str):
            return None
        for code, (pid, _exp) in self.pair_codes.items():
            try:
                same = secrets.compare_digest(code, text)
            except (TypeError, ValueError):
                return None
            if same:
                return code, pid
        return None

    def _burn_if_exhausted(self):
        self.pair_fails += 1
        if self.pair_fails >= PAIR_MAX_FAILS:
            self.pair_codes.clear()
            self.pair_fails = PAIR_MAX_FAILS  # stays exhausted until a successful redeem, not a new code

    def mint_code(self, pid, ttl=None, now=None):
        """One live code per persona. Minting replaces that persona's previous code and does not refill the failure budget."""
        if pid not in self.personas:
            raise KeyError(pid)
        ttl = PAIR_TTL_S if ttl is None else ttl
        now = time.monotonic() if now is None else now
        with self.lock:
            self._purge_codes(now)
            self.pair_codes = {c: rec for c, rec in self.pair_codes.items() if rec[0] != pid}
            code = f"{secrets.randbelow(1_000_000):06d}"
            while code in self.pair_codes:
                code = f"{secrets.randbelow(1_000_000):06d}"
            self.pair_codes[code] = (pid, now + ttl)
        return code

    def live_code(self, pid, now=None):
        """(code, seconds left) for this persona, or (None, 0)."""
        now = time.monotonic() if now is None else now
        with self.lock:
            self._purge_codes(now)
            for code, (p, exp) in self.pair_codes.items():
                if p == pid:
                    return code, max(0, int(exp - now))
        return None, 0

    def connection_persona(self, connection_id):
        if not connection_id:
            return None
        with self.lock:
            pid = self.connections.get(connection_id)
        return pid if pid in self.personas else None

    def bind_connection(self, connection_id, pid):
        """Fix this MCP session to one persona. A different persona does not replace it."""
        if not connection_id or pid not in self.personas:
            return False
        with self.lock:
            cur = self.connections.get(connection_id)
            if cur and cur != pid:
                return False
            self.connections[connection_id] = pid
        return True

    def redeem_code(self, code, connection_id, already_pid=None, now=None):
        """Exchange a code for the persona that minted it.

        Returns (persona id, None) or (persona already fixed on this connection, PAIR_ERROR).
        An identified connection never switches. Wrong, expired, reused and foreign codes
        all return PAIR_ERROR. After PAIR_MAX_FAILS failures every outstanding code is burned.
        """
        now = time.monotonic() if now is None else now
        text = self._ascii_code(code)
        with self.lock:
            self._purge_codes(now)
            fixed = self.connections.get(connection_id) if connection_id else None
            if fixed not in self.personas:
                fixed = None
            already = fixed or (already_pid if already_pid in self.personas else None)
            rec = self._match_code(text) if text else None
            if already and (not rec or rec[1] != already):
                self._burn_if_exhausted()
                return already, PAIR_ERROR
            if not rec or rec[1] not in self.personas:
                self._burn_if_exhausted()
                return None, PAIR_ERROR
            del self.pair_codes[rec[0]]  # single use, including a second code for the persona already connected
            if connection_id:
                self.connections[connection_id] = rec[1]
            self.pair_fails = 0
            return rec[1], None

    # ---------- access log ----------
    def log(self, pid, session, tool, key, ok, reason):
        e = dict(ts=dt.datetime.now().isoformat(timespec="seconds"), persona=pid, session=session,
                 tool=tool, concept=key, decision="allowed" if ok else "denied", reason=reason)
        with self.lock, self.log_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(e) + "\n")

    def read_log(self, pid=None, session=None, audit=False):
        """audit=True: the full internal log (state/access-log.jsonl). Default: what a persona may see of its own log.
        A denial there never names the concept or the policy reason, so 'forbidden' looks exactly like 'not found'."""
        if not self.log_path.exists():
            return []
        rows = [json.loads(l) for l in self.log_path.read_text(encoding="utf-8").splitlines() if l]
        rows = [r for r in rows if (pid is None or r["persona"] == pid) and (session is None or r["session"] == session)]
        hide = lambda r: r["decision"] == "denied" and not r["reason"].endswith("not selected")
        return rows if audit else [dict(r, concept=None, reason=DENIED) if hide(r) else r for r in rows]

    # ---------- search ----------
    def search(self, query, limit=10):
        """Ranked keys: exact phrase hits first, then all-terms, then any-term; bm25 within each tier
        (title x10, description x5, tags x3, body x1). 'cut-over' also matches 'cutover' in the any-term tier."""
        query = fts_text(query)
        terms = re.findall(r"\w+", query.lower())
        if not terms:
            return []
        joined = [w.replace("-", "") for w in re.findall(r"\w+(?:-\w+)+", query.lower())]
        tiers = [" ".join(f'"{p}"' for p in re.findall(r'"([^"]+)"', query.replace("'", " ")))] if '"' in query else []
        tiers += ['"' + " ".join(terms) + '"', " ".join(f'"{t}"' for t in terms),
                  " OR ".join(f'"{t}"' for t in terms + joined)]
        seen, out = set(), []
        for q in [t for t in tiers if t.strip()]:
            for (key,) in self.db.execute("select key from fts where fts match ? order by bm25(fts, 0, 10, 5, 3, 1)", (q,)):
                if key not in seen:
                    seen.add(key)
                    out.append(key)
        return out

    # ---------- catalog ----------
    def bundle_info(self, pid, bid):
        b = self.bundles[bid]
        allowed, _ = self.rule(pid, bid)
        vis = [c for c in self.concepts.values() if c["bundle"] == bid and c["sensitivity"] in allowed]
        dates = [str(d) for c in vis for d in ((c["meta"].get("verified") or {}).get("at"),
                                                (c["meta"].get("generated") or {}).get("at")) if d]
        now = dt.datetime.now(dt.timezone.utc).isoformat()
        label, why = self.access_label(pid, bid)
        return dict(id=bid, title=b["title"], description=b["description"], owner_team=b["team"],
                    contact=b.get("contact", ""), concepts_visible=len(vis),
                    updated=max(dates)[:10] if dates else "unknown",
                    stale=sum(1 for c in vis if str(c["meta"].get("stale_after", "9999")) < now),
                    access=label, access_reason=why)


def _cli():
    ap = argparse.ArgumentParser(description="Register knowledge bundles (no code change needed).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("id"), a.add_argument("path")
    a.add_argument("--team", required=True), a.add_argument("--title", required=True)
    a.add_argument("--description", required=True), a.add_argument("--contact", default="")
    sub.add_parser("list")
    args = ap.parse_args()
    path = HERE / "registry.yaml"
    reg = yaml.safe_load(path.read_text(encoding="utf-8"))
    if args.cmd == "add":
        root = (HERE / args.path).resolve()
        if not (root / "index.md").exists():
            raise SystemExit(f"{root} has no index.md - not an OKF bundle")
        reg["bundles"] = [b for b in reg["bundles"] if b["id"] != args.id] + [dict(
            id=args.id, path=args.path, team=args.team, title=args.title,
            description=args.description, contact=args.contact)]
        path.write_text(yaml.safe_dump(reg, sort_keys=False, allow_unicode=True), encoding="utf-8")
    p = Platform()
    for bid in p.bundles:
        n = sum(1 for c in p.concepts.values() if c["bundle"] == bid)
        print(f"{bid:32} {n:4} concepts  team={p.bundles[bid]['team']}")


if __name__ == "__main__":
    _cli()
