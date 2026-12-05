"""Web-Chat agent loop: an OpenRouter model calls the same tool functions the MCP server exposes.

The model never sees an identity or data except through those tools (token -> persona -> check()).
Config via environment only: OPENROUTER_API_KEY (required), OPENROUTER_MODEL, OPENROUTER_BASE_URL.
"""
import json, os, re, urllib.error, urllib.request
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parent.parent / "agent-workspace"
DEFAULT_MODEL = "anthropic/claude-sonnet-4.5"
MAX_STEPS, MAX_TOOL_CHARS = 12, 45000  # batch tools return up to ~40k chars; never cut them

FORMAT = """You are answering in a web chat. You cannot write or read files here; the tools are your only source of
3C and customer knowledge. Use them first (search_many / search, then read_concepts / read_concept for what you cite).

Always answer in German, in plain readable text, like a colleague, whatever language the question uses.
Start with one short sentence that states the core answer. Then at most 3 or 4 short sentences.
Put these three labels on their own lines, with nothing else on that line:

Fakten:
Empfehlung:
Weiterführende Fragen:

Example:

Fakten:
Ein kurzer Satz, die Quelle am Ende. `bundle/concept-id`

Empfehlung:
Ein kurzer Satz mit dem Rat.

Weiterführende Fragen:
Eine kurze Frage.

Under Weiterführende Fragen, give exactly 3 short questions, one per line, with no concept IDs.
Do not use markdown headings, bold, tables, or code fences. No emoji and no special Unicode
(no arrows, no box-drawing characters, no curly quotes, no long dashes). Plain ASCII punctuation.
Normal umlauts are fine.

Citations: same format as required above. Put each citation at the end of the sentence it supports,
in backticks, as `bundle/concept-id` exactly as the tools return it. Nothing invented.
The concrete-ID rule stays exactly as written above: one full ID copied from a tool result of this conversation,
never a wildcard, an ellipsis, a placeholder or a pattern. If something is not documented or not accessible,
say so under Fakten the same way those rules already require (do not invent a substitute fact).

This layout overrides any output format in the skills above. Use the skills for how to search and reason,
not for headings, bold, tables or section marks. Their rules on concrete IDs and on what is not documented
still apply exactly."""

PROPOSAL = """You are writing a complete bid in a web chat. You cannot write or read files here; the tools are your only
source of 3C and customer knowledge. Search broadly first (search_many over the customer's needs, 3C items, operating and
commercial models, risks), then read_concepts for everything you cite. Always write in German (translate from the English
bundles, keep concept IDs and product names). This layout overrides any output format in the skills above. Follow this
template exactly:

"""

TEMPLATE = WORKSPACE / ".opencode/skills/rfp-proposal/angebot-vorlage.md"


def skills():
    """[{name, description}] from the workspace's SKILL.md frontmatter; the UI lets the user pick from these."""
    out = []
    for f in sorted(WORKSPACE.glob(".opencode/skills/*/SKILL.md")):
        m = re.search(r"(?m)^description:\s*(.+)$", f.read_text(encoding="utf-8"))
        out.append({"name": f.parent.name, "description": m.group(1).strip() if m else ""})
    return out


def system_prompt(selected=None, mode="answer"):
    """Skills and workspace rules are read from the OpenCode workspace files; nothing is hard-coded here.
    selected: skill names to include; None = all. mode: "answer" (short chat) or "proposal" (full bid from the template)."""
    parts = [(WORKSPACE / "AGENTS.md").read_text(encoding="utf-8")]
    for f in sorted(WORKSPACE.glob(".opencode/skills/*/SKILL.md")):
        if selected is not None and f.parent.name not in selected:
            continue
        parts.append(f"# Skill: {f.parent.name}\n\n{f.read_text(encoding='utf-8')}")
    tail = PROPOSAL + TEMPLATE.read_text(encoding="utf-8") if mode == "proposal" else FORMAT
    return "\n\n".join(parts + [tail])


def _label(heading, plain):
    """A section label: the old markdown heading, or a plain line (optional colon, any case)."""
    return re.compile(rf"(?im)^(?:{heading}|\s*{plain})\s*$")


# Headings stay as they were. Plain labels are the whole line, colon optional.
FACTS = _label(r"#{1,3}\s*facts?\b.*", r"(?:facts|fakten)\s*:?")
RECS = _label(r"#{1,3}\s*recommendations?\b.*", r"(?:recommendation|empfehlung)\s*:?")
FOLLOWUPS = _label(
    r"#{1,3}\s*(?:follow[- ]?ups?|nachfragen)\b.*",
    r"(?:follow-up questions|weiterführende\s+fragen)\s*:?")


def split_sections(text):
    """(facts, recommendation) from the two sections; (None, None) if the labels are missing or out of order.
    Accepts ## Facts / ## Recommendation and the plain labels Facts: / Fakten: and Recommendation: / Empfehlung:."""
    m, r = FACTS.search(text or ""), RECS.search(text or "")
    if not (m and r and m.start() < r.start()):
        return None, None
    f = FOLLOWUPS.search(text, r.end())
    return text[m.end():r.start()].strip(), text[r.end():f.start() if f else len(text)].strip()


def without_followups(text):
    """The answer text without its follow-up section (the UI shows those as buttons)."""
    f = FOLLOWUPS.search(text or "")
    return text[:f.start()].rstrip() if f else text


def followups(text, n=3):
    """The model's suggested next questions (plain strings, at most n); [] if it gave none.
    The label is a # heading (Follow-ups / Nachfragen) or a plain line (Follow-up questions: / Weiterführende Fragen:)."""
    f = FOLLOWUPS.search(text or "")
    if not f:
        return []
    out = []
    for line in text[f.end():].splitlines():
        if re.match(r"^#{1,3}\s", line) or FACTS.search(line) or RECS.search(line) or FOLLOWUPS.search(line):
            break
        q = re.sub(r"^\s*(?:[-*•]|\d+[.)])\s*", "", line).replace("`", "").strip()
        if q and len(q) <= 160 and "citation removed" not in q:  # never offer a question built on a removed source
            out.append(q)
    return out[:n]


def _post(payload):
    base = os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1").rstrip("/")
    req = urllib.request.Request(
        base + "/chat/completions", json.dumps(payload).encode(),
        {"Content-Type": "application/json", "Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"]})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"LLM request failed: HTTP {e.code} {e.read()[:300].decode('utf-8', 'replace')}") from None
    except Exception as e:
        raise RuntimeError(f"LLM request failed: {type(e).__name__}") from None


def tools_payload(schemas):
    """The tool list exactly as it is sent to the model on every step."""
    return [{"type": "function", "function": {"name": t.name, "description": t.description or "",
                                               "parameters": t.input_schema}} for t in schemas]


def run(question, schemas, call_tool, usage=None, skills_selected=None, mode="answer"):
    """Agent loop. schemas: MCP tool schemas; call_tool(name, args) -> str. Returns the model's final text.
    usage: optional dict that receives the summed token counts reported by the provider.
    Raises RuntimeError with a user-safe message (never contains the key)."""
    if not os.environ.get("OPENROUTER_API_KEY"):
        raise RuntimeError("The chat is not configured: set the OPENROUTER_API_KEY environment variable "
                           "(optionally OPENROUTER_MODEL) and restart the server.")
    tools = tools_payload(schemas)
    messages = [{"role": "system", "content": system_prompt(skills_selected, mode)}, {"role": "user", "content": question}]
    for _ in range(MAX_STEPS):
        data = _post({"model": os.environ.get("OPENROUTER_MODEL", DEFAULT_MODEL), "messages": messages, "tools": tools})
        if "choices" not in data:
            raise RuntimeError("LLM request failed: " + str(data.get("error", {}).get("message", "no response"))[:300])
        for k, v in (data.get("usage") or {}).items():
            if usage is not None and isinstance(v, int):
                usage[k] = usage.get(k, 0) + v
        msg = data["choices"][0]["message"]
        messages.append({k: v for k, v in msg.items() if v is not None})
        if not msg.get("tool_calls"):
            return msg.get("content") or ""
        for tc in msg["tool_calls"]:
            try:
                out = call_tool(tc["function"]["name"], json.loads(tc["function"]["arguments"] or "{}"))
            except Exception as e:
                out = f"Tool error: {e}"
            messages.append({"role": "tool", "tool_call_id": tc["id"], "content": str(out)[:MAX_TOOL_CHARS]})
    raise RuntimeError("The agent did not finish within the step limit. Try a more specific question.")
