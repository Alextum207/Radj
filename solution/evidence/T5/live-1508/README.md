# T5 – LIVE runs (OpenCode + OpenRouter), skill `rfp-proposal`, RfP FS-IT-2026-117

- **LIVE run**, model `google/gemini-3.5-flash-lite` via OpenRouter, run by Gandalf on main `e0b5dab` (MCP key `threec`), 05.12.2026 (Europe/Berlin)
- R4 Delphine (Ferrostahl account team): 15:08:47–15:10:14 → [`delphine-R4/`](delphine-R4/) (A, B, C, reasoning)
- Teodoro negative control: the committed control is `../real-1513-teodoro-negative-control/` (live, on main). R5 below is a separate flash-lite run (16 allowed calls, A 11,757 bytes; 1513 has 342 calls, A 30,889 bytes); its outputs are not committed here, only its check counts.
- Raw transcripts (≈300 KB each) and access logs are kept outside the repo. Cheap model: this folder is evidence for the flow and for access, not for best proposal quality (see `../real-1457-delphine/` for a stronger model).

## Leak and citation check (`python solution/evidence/T5/leakcheck.py`, counts only; 05.12. 15:20)

| Check | R4 Delphine | R5 Teodoro (separate flash-lite run, not committed; not 1513) |
|---|---|---|
| Confidential-only markers (110, words/numbers found only in Ferrostahl-confidential concepts) in A as read by AluTech | 0 | 0 |
| Markers in B / C / reasoning | 0 | B: 1 (generic heading words "Incumbent Provider", false positive) / 0 / 0 |
| Cited IDs (all four files, unique) | 38 | 31 |
| … resolve on the server (`read_concept`) | 33 | 31 |
| … do **not** exist | **5** | 0 |
| … not readable by Teodoro | – | 0 |
| Confidential concept IDs cited in A | 4 (path only, no content) | 0 |
| Access-log entries (denied) | 62 (0) | 16 (0); the agent never requested confidential content (denial evidence for the committed control is in ../real-1513-teodoro-negative-control/) |

Positive control (Delphine's B checked as if read by Teodoro): 6 unreadable IDs, 0 markers, so the ID check works.

## Known issues (outputs are shown as run, not edited)
- R4 cites 5 non-existent IDs `account/ferrostahl/requirements/{timeline,knowledge-continuity,cut-over,skin-in-the-game,no-silent-regressions}`: the agent turned RfP requirements into invented concept IDs. **Fixed afterwards in the skills** (branch `thomas/skills-citations`: RfP cited as `rfp/<file>#<requirement-id>`, only tool-returned IDs, citation re-check).
- R4: all of R1–R11 "Met" and deviation table "no deviations", although documented values are weaker for R3 (downtime) and R10 (P1 restore 4 h, 99.9 %); A cites 4 confidential concept IDs by path; one table cell of A (R3 row) is broken by an unescaped `<=`; one malformed ID in B (`account/ferrostahl.risks/…`).
- R5: A has two places broken by an unescaped `<=` (R3 text); B contains figures that are in no bundle (internal margin targets, a contingency buffer) and a statement about a person's motives; they are invented, not leaked (searched in all bundles: no hit). R10 cites 99.95 % for AppRun (documented: 99.9 %). Both runs are an example of why the skills now require every figure to come from a read concept.
- R5 reasoning/B do state that Ferrostahl is available only in the restricted view, and no confidential Ferrostahl content appears.

Simulated predecessors (no LLM): [`../simulated-1340/`](../simulated-1340/).
