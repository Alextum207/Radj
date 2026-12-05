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

Write SHORT and plain, like a busy expert texting a colleague: short sentences, simple words, no intro, no filler.
Hard limit: about 150 words in total, exactly one sentence per bullet. Details belong in the follow-ups, not here.
Always answer in German (the bundles are English: translate, keep concept IDs and product names). This layout overrides any output format in the skills above: use the skills
for how to search and reason, not for the layout. Use exactly three markdown sections:

## Facts
At most 5 bullets. Each bullet is one short sentence (about 15 words) and ends with its source concept ID(s) in
backticks, formatted `<bundle>/<concept-id>` exactly as the tools return them. If something important is not
documented or not accessible, say so in one bullet.

## Recommendation
At most 5 bullets, one short sentence each. Your own advice, clearly separate from the facts; refer to facts by
their concept IDs.

## Follow-ups
Exactly 3 short questions (at most 10 words each) the user could ask next to go deeper. One per bullet, no concept
IDs, in German."""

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


def split_sections(text):
    """(facts, recommendation) from the model's two sections; (None, None) if it did not follow the format."""
    m = re.search(r"(?im)^#{1,3}\s*facts?\b.*$", text)
    r = re.search(r"(?im)^#{1,3}\s*recommendations?\b.*$", text)
    if not (m and r and m.start() < r.start()):
        return None, None
    f = FOLLOWUPS.search(text, r.end())
    return text[m.end():r.start()].strip(), text[r.end():f.start() if f else len(text)].strip()


FOLLOWUPS = re.compile(r"(?im)^#{1,3}\s*(follow[- ]?ups?|nachfragen)\b.*$")


def without_followups(text):
    """The answer text without its follow-up section (the UI shows those as buttons)."""
    f = FOLLOWUPS.search(text or "")
    return text[:f.start()].rstrip() if f else text


def followups(text, n=3):
    """The model's suggested next questions (plain strings, at most n); [] if it gave none."""
    f = FOLLOWUPS.search(text or "")
    if not f:
        return []
    out = []
    for line in text[f.end():].splitlines():
        if re.match(r"^#{1,3}\s", line):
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
