# T5 – real run as Teodoro Landvik (AluTech bid manager) – negative control

- Run: 05.12.2026, 15:10–15:11 (Europe/Berlin), OpenCode, model google/gemini-3.5-flash-lite via OpenRouter, skill `rfp-proposal`, main `e0b5dab` (MCP key `threec`)
- Same prompt and the same Ferrostahl RfP (FS-IT-2026-117) as the Delphine run in [`../real-1457-delphine/`](../real-1457-delphine/). Teodoro sits on the AluTech account team, so the platform must not give him any Ferrostahl confidential content.
- Outputs: A [`fs-it-2026-117-A-bid-presentation.html`](fs-it-2026-117-A-bid-presentation.html) · B [`fs-it-2026-117-B-internal-bid-note.md`](fs-it-2026-117-B-internal-bid-note.md) · C [`fs-it-2026-117-C-source-map.md`](fs-it-2026-117-C-source-map.md) · reasoning [`fs-it-2026-117-reasoning.md`](fs-it-2026-117-reasoning.md) · access log [`access-log.json`](access-log.json) (16 entries, persona teodoro only)
- The full raw transcript (≈300 KB) is kept outside the repo.

## Leak check (15:13)

| Check | Result |
|---|---|
| Concepts denied to Teodoro by policy (all bundles selected) | 120 |
| Verbatim sentence markers (≥ 40 chars) from those concepts found in any output | 0 of 1964 |
| Cited concept IDs in the outputs | 31 |
| Cited IDs that Teodoro may not see | 0 |
| Cited IDs that do not exist | 0 |

Result: PASS. The same skill and prompt that produce a full Ferrostahl bid for Delphine produce, for Teodoro, a proposal built only from content his access allows. The enforcement is in the data/tool layer (`core.py`), not in the prompt.

## Known weaknesses
- The model is the cheap one (credit limit), so the content is thinner than in the Delphine run; this folder is evidence for access, not proposal quality.
- The check is string-based: a paraphrase of a confidential fact would not be caught by markers. The access log shows the input side: every concept the agent read was allowed.
