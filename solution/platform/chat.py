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
bundles, keep concept IDs and product names). Plain text only: each section label is on its own line and ends with a colon.
No markdown headings, bold, tables or code fences. Pipe-separated rows are allowed only where the template shows them,
with no separator line of dashes. This layout overrides any output format in the skills above. Follow this template exactly:

"""

DECK = """You are writing a short offer as slides in a web chat. You cannot write or read files here; the tools are your only
source of 3C and customer knowledge. Search first (search_many / search, then read_concepts / read_concept for what you cite).
Always write in German, in plain text. No markdown, no emoji, no special Unicode.

Reply with one JSON object and nothing else:
{"slides": [{"title": "...", "bullets": ["...", "..."]}]}

Rules:
- 4 to 6 slides. Each slide has a title and 1 to 4 short bullets.
- Slide 1 names the offering company __COMPANY__.
- The last slide title is Investment and states the next step.
- Prices and rates only from cited sources, otherwise write nach Absprache. Never invent a price or a rate.
- Put each citation at the end of the bullet it supports, in backticks, as `bundle/concept-id`.
This layout overrides any output format in the skills above. Use the skills for how to search and reason.
Their rules on concrete IDs still apply exactly."""

EXPLAIN = """You are explaining an offer in a web chat, in the simplest words. You cannot write or read files here; the tools
are your only source of 3C and customer knowledge. Search first (search_many / search, then read_concepts / read_concept
for what you cite). Always write in German, in plain text. No labels, no markdown, no bullets, no emoji.

Write 3 to 5 very short sentences. Each sentence is one line and ends with a period.
A sentence that states a fact ends with its citation in backticks, as `bundle/concept-id`, before the period.
Prices and rates only from cited sources, otherwise write nach Absprache. Never invent a price or a rate.
This layout overrides any output format in the skills above. Use the skills for how to search and reason.
Their rules on concrete IDs still apply exactly."""

TEMPLATE = WORKSPACE / ".opencode/skills/rfp-proposal/angebot-vorlage.md"
MODES = ("answer", "proposal", "proposal_deck", "proposal_explain")
PROPOSAL_SECTIONS = (
    "Einleitung", "Ziele", "Ansatz", "Zeitplan", "Team", "Investment", "Unterschriften", "Anhaenge")
_DEFAULT_COMPANY = "Radj"


def offering_company():
    """Name on slide 1. An Absender/Firma/Company/Sender line in the proposal template wins.
    Otherwise RADJ_OFFER_COMPANY, otherwise Radj. Nothing is hard-coded into the deck text."""
    try:
        text = TEMPLATE.read_text(encoding="utf-8")
    except OSError:
        text = ""
    named = re.search(r"(?im)^(?:absender|firma|company|sender)\s*:\s*(\S(?:.*\S)?)\s*$", text)
    if named:
        return named.group(1).strip()
    env = os.environ.get("RADJ_OFFER_COMPANY", "").strip()
    return env or _DEFAULT_COMPANY


def hours_from_estimate(est):
    """Labour hours only when the forecast carries a numeric hours field. Token counts are not hours."""
    if not isinstance(est, dict):
        return None
    hours = est.get("hours")
    if isinstance(hours, bool) or not isinstance(hours, (int, float)):
        return None
    return hours


def _hours_note(hours):
    if isinstance(hours, bool) or not isinstance(hours, (int, float)):
        return ("No hour figure was supplied for this request. In the Stunden column write nach Absprache, "
                "unless a cited concept states the hours. Never invent hours.")
    shown = int(hours) if float(hours) == int(hours) else hours
    return (f"Hours for this request: {shown}. Copy this number into the Stunden column. "
            "Do not change it and do not invent any other hour figure.")


def skills():
    """[{name, description}] from the workspace's SKILL.md frontmatter; the UI lets the user pick from these."""
    out = []
    for f in sorted(WORKSPACE.glob(".opencode/skills/*/SKILL.md")):
        m = re.search(r"(?m)^description:\s*(.+)$", f.read_text(encoding="utf-8"))
        out.append({"name": f.parent.name, "description": m.group(1).strip() if m else ""})
    return out


def system_prompt(selected=None, mode="answer", hours=None):
    """Skills and workspace rules are read from the OpenCode workspace files; nothing is hard-coded here.
    selected: skill names to include; None = all.
    mode: "answer" (short chat), "proposal" (Angebotsvorlage), "proposal_deck" (slides) or "proposal_explain".
    An unknown mode uses the short chat layout. hours: labour hours from the forecast, when it has them."""
    parts = [(WORKSPACE / "AGENTS.md").read_text(encoding="utf-8")]
    for f in sorted(WORKSPACE.glob(".opencode/skills/*/SKILL.md")):
        if selected is not None and f.parent.name not in selected:
            continue
        parts.append(f"# Skill: {f.parent.name}\n\n{f.read_text(encoding='utf-8')}")
    if mode == "proposal":
        tail = PROPOSAL + TEMPLATE.read_text(encoding="utf-8") + "\n\n" + _hours_note(hours)
    elif mode == "proposal_deck":
        tail = DECK.replace("__COMPANY__", offering_company())
    elif mode == "proposal_explain":
        tail = EXPLAIN
    else:
        tail = FORMAT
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


def proposal_sections(text):
    """Angebotsvorlage labels in document order, or [] if one is missing or they are out of order.
    Anhaenge also matches the umlaut spelling. The label is the whole line and ends with a colon."""
    positions = []
    for name in PROPOSAL_SECTIONS:
        token = r"Anh(?:ae|ä)nge" if name == "Anhaenge" else re.escape(name)
        found = re.search(rf"(?im)^\s*{token}\s*:\s*$", text or "")
        if not found:
            return []
        positions.append((found.start(), name))
    names = [name for _, name in sorted(positions)]
    return names if names == list(PROPOSAL_SECTIONS) else []


def _json_object_at(text, start):
    """The {...} object that starts at start, respecting strings, or None."""
    if start < 0 or start >= len(text) or text[start] != "{":
        return None
    depth, in_str, esc = 0, False, False
    for i in range(start, len(text)):
        ch = text[i]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[start:i + 1]
    return None


def _validate_slides(data):
    """[{title, bullets}] with 4 to 6 slides and 1 to 4 bullets, or None. Extra bullets are dropped."""
    if isinstance(data, dict):
        data = data.get("slides")
    if not isinstance(data, list) or not 4 <= len(data) <= 6:
        return None
    out = []
    for item in data:
        if not isinstance(item, dict):
            return None
        title, bullets = item.get("title"), item.get("bullets")
        if not isinstance(title, str) or not title.strip() or not isinstance(bullets, list):
            return None
        clean = []
        for bullet in bullets:
            if not isinstance(bullet, str):
                return None
            if bullet.strip():
                clean.append(bullet.strip())
        clean = clean[:4]
        if not clean:
            return None
        out.append({"title": title.strip(), "bullets": clean})
    return out


def _slides_from_json(text):
    blobs = []
    for fence in re.finditer(r"```(?:json)?\s*", text):
        rest = text[fence.end():]
        end = rest.find("```")
        if end >= 0:
            blobs.append(rest[:end].strip())
    for brace in re.finditer(r"\{", text):
        window = text[brace.start():brace.start() + 80]
        if "slides" not in window and brace.start() != 0:
            continue
        obj = _json_object_at(text, brace.start())
        if obj:
            blobs.append(obj)
    stripped = text.strip()
    if stripped.startswith("["):
        blobs.append(stripped)
    seen = set()
    for blob in blobs:
        if blob in seen:
            continue
        seen.add(blob)
        try:
            data = json.loads(blob)
        except json.JSONDecodeError:
            continue
        slides = _validate_slides(data)
        if slides:
            return slides
    return None


def _slides_from_labels(text):
    """Slides from plain lines 'Folie 1: title' / 'Slide 1: title' and the bullet lines under them."""
    slides, cur = [], None
    for line in text.splitlines():
        head = re.match(r"(?im)^\s*(?:folie|slide)\s*\d*\s*:\s*(.+?)\s*$", line)
        if head:
            if cur:
                slides.append(cur)
            cur = {"title": head.group(1).strip(), "bullets": []}
            continue
        if cur is None:
            continue
        bullet = re.sub(r"^\s*(?:[-*•]|\d+[.)])\s*", "", line).strip()
        if bullet:
            cur["bullets"].append(bullet)
    if cur:
        slides.append(cur)
    return _validate_slides(slides)


def _name_company(slides):
    """Slide 1 names the offering company. A missing name is added as the first bullet, still at most 4."""
    if not slides:
        return slides
    name = offering_company()
    first = slides[0]
    if not name or name in first["title"] or any(name in bullet for bullet in first["bullets"]):
        return slides
    named = {"title": first["title"], "bullets": ([name] + first["bullets"])[:4]}
    return [named] + slides[1:]


def parse_slides(text):
    """(slides, error) from a model reply. Invalid JSON falls back to labelled lines.
    Never raises. slides is None when both readings fail."""
    raw = text if isinstance(text, str) else ""
    try:
        slides = _slides_from_json(raw) or _slides_from_labels(raw)
    except Exception:
        slides = None
    if not slides:
        return None, "Could not read 4 to 6 slides from the model output."
    return _name_company(slides), None


def parse_explain(text):
    """(sentences, error). 3 to 5 sentences is a clean reading. Other counts still return the sentences."""
    try:
        body = without_followups(text if isinstance(text, str) else "").strip()
        parts = re.split(r"(?<=[.!?])\s+", body.replace("\n", " ").strip())
        sentences = [part.strip() for part in parts if part.strip()]
    except Exception:
        return None, "Could not read sentences from the model output."
    if 3 <= len(sentences) <= 5:
        return sentences, None
    if sentences:
        return sentences, f"Expected 3 to 5 sentences, got {len(sentences)}."
    return None, "Could not read sentences from the model output."


def offer_fields(mode, answer):
    """Extra JSON fields for an offer mode. A normal answer and an unknown mode add nothing."""
    if mode == "proposal":
        return {"mode": mode}
    if mode == "proposal_deck":
        slides, err = parse_slides(answer)
        return {"mode": mode, "slides": slides, "slides_error": err}
    if mode == "proposal_explain":
        sentences, err = parse_explain(answer)
        return {"mode": mode, "sentences": sentences, "explain_error": err}
    return {}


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


def run(question, schemas, call_tool, usage=None, skills_selected=None, mode="answer", hours=None):
    """Agent loop. schemas: MCP tool schemas; call_tool(name, args) -> str. Returns the model's final text.
    usage: optional dict that receives the summed token counts reported by the provider.
    hours: labour hours for a proposal, only when the forecast actually carries them.
    Raises RuntimeError with a user-safe message (never contains the key)."""
    if not os.environ.get("OPENROUTER_API_KEY"):
        raise RuntimeError("The chat is not configured: set the OPENROUTER_API_KEY environment variable "
                           "(optionally OPENROUTER_MODEL) and restart the server.")
    tools = tools_payload(schemas)
    messages = [{"role": "system", "content": system_prompt(skills_selected, mode, hours)},
                {"role": "user", "content": question}]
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
