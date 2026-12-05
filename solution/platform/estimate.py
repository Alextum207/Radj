"""Token forecast for the next chat question ("approx. X tokens (low-high)"), shown before the user asks.

Inputs are only what chat.py really sends and what retrieval can really pull for THIS persona:
  fixed  = tokens of system_prompt() + the tool list (re-sent on every agent step)
  pool   = accessible text of the selected bundles, from core.Platform.readable_chars() (check()-allowed concepts only)
  cap    = loop limits of chat.py: MAX_STEPS * MAX_TOOL_CHARS characters of tool output at most
Everything is chars/4. Denied content is never an input, so the forecast is identical to the case where it did not exist.

Calibration (measured usage.total_tokens, claude-sonnet-4.5, persona Delphine, all 9 bundles selected,
main 17987bd, uploads/1503-api-chat-live.md, Gandalf's live run):
  narrow question  "Who owns 3C.RISEPath?"                          21,066 tokens (prompt 20,767 + completion 299)
  broad question   "AluTech commercial terms, competitors, ..."     72,289 tokens (prompt 70,627 + completion 1,662)
The broad run exhausted the retrieval cap (the pool of all bundles is far above it), so it anchors "pool >= cap".
  tokens_high = fixed + (BROAD - fixed) * min(pool, cap) / cap     (pool = 0 -> one step, only the fixed prompt)
  tokens_low  = min(NARROW, tokens_high)                           (a narrow question reads a few concepts only)
Two data points only: this is a forecast, not a guarantee. Values are rounded to 100 tokens.
"""
import json

import chat

NARROW_TOKENS, BROAD_TOKENS = 21066, 72289
CHARS_PER_TOKEN = 4


def tokens(chars):
    return -(-chars // CHARS_PER_TOKEN)


def _round(n):
    return int(round(n / 100.0)) * 100


def estimate(platform, pid, schemas):
    """{tokens_low, tokens_high, bundles: [{id, tokens}], basis} for the persona's current selection."""
    sel = platform.selection(pid)
    per_bundle = platform.readable_chars(pid, sel)
    pool = sum(tokens(c) for c in per_bundle.values())
    cap = tokens(chat.MAX_STEPS * chat.MAX_TOOL_CHARS)
    fixed = tokens(len(chat.system_prompt()) + len(json.dumps(chat.tools_payload(schemas))))
    high = fixed + max(0, BROAD_TOKENS - fixed) * min(pool, cap) / cap
    low = min(NARROW_TOKENS, high)
    if not sel:
        basis = (f"No bundle selected: the agent has nothing to retrieve, only the fixed prompt (about {fixed:,} tokens) is sent.")
    else:
        basis = (f"Fixed prompt about {fixed:,} tokens (system prompt, skills, tools) per step + readable text of the "
                 f"selected bundles about {pool:,} tokens, of which at most {cap:,} can be pulled (loop limit). "
                 f"Calibrated on measured runs: narrow question {NARROW_TOKENS:,}, broad question {BROAD_TOKENS:,} tokens "
                 f"(claude-sonnet-4.5, all bundles).")
    return {"tokens_low": _round(low), "tokens_high": _round(high),
            "bundles": [{"id": b, "tokens": tokens(c)} for b, c in per_bundle.items()], "basis": basis}
