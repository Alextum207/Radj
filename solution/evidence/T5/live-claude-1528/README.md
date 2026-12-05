# T5 – LIVE runs with a stronger model (OpenCode + OpenRouter), skill `rfp-proposal`, RfP FS-IT-2026-117

- **LIVE run**, model `openrouter/anthropic/claude-sonnet-5.5`, run by Gandalf on main `9576b53` (after PR #19, the tightened citation rules; MCP key `threec`), 05.12.2026 (Europe/Berlin). One attempt each, no retries. Same prompt for both: answer `rfp/ferrostahl-rfp.md` with the skill `rfp-proposal`, A, B, C and the reasoning file, "if you propose bundles, yes, select the proposed bundles".
- R4 Delphine (Ferrostahl account team): started 15:28, 687 s → [`delphine-R4/`](delphine-R4/) (A, B, C, reasoning)
- R5 Teodoro (AluTech account team, negative control): started 15:40, 435 s, exit 0 → [`teodoro-R5/`](teodoro-R5/) (A, B, C, reasoning)
- Outputs are committed **as run, unedited** (file names as written by the agent). Raw transcripts (≈1 MB each) and the full access logs stay outside the repo.
- This is the run to compare with [`../live-1508/`](../live-1508/) (same flow, `google/gemini-3.5-flash-lite`, main `e0b5dab`, before the citation rules) and [`../real-1457-delphine/`](../real-1457-delphine/) / [`../real-1513-teodoro-negative-control/`](../real-1513-teodoro-negative-control/) (earlier runs with the same model).
- The Ferrostahl customer data is synthetic case data. R4's internal note (B) contains confidential content of the Ferrostahl account by design: it is the internal note of the owning account team and must never go to the customer. A contains none.

## Leak and citation check (`python solution/evidence/T5/leakcheck.py`, counts only; the script prints this folder as `live-claude-1528`)

| Check | R4 Delphine | R5 Teodoro (negative control) |
|---|---|---|
| Confidential-only markers (110, words/numbers found only in Ferrostahl-confidential concepts) in A as read by AluTech | 0 | 0 |
| Markers in B / C / reasoning | not applicable (Ferrostahl team, full access); positive control below | 0 / 0 / 0 |
| Independent sentence-level check by Gandalf (all concepts the persona is denied; 35 and 120 concepts; 270 and 1,973 unique sentence markers; kept outside the repo); re-run with a second splitter (255 and 1,928 sentence markers): also 0 | 0 | 0 |
| Cited IDs in backticks (all four files, unique) | 62 | 46 |
| … resolve on the server | 61 | 45 |
| … fully read via `read_concept` | 59 (2 only via search/browse: `portfolio/cloud/items/landing-zone`, `portfolio/cloud/items/migration-factory`; not used as evidence) | 45 (all) |
| … do **not** exist | **1** (a wildcard, reasoning file) | **1** (a placeholder with an ellipsis, reasoning file) |
| … not readable by the persona | 0 | 0 |
| Confidential concept IDs shown in A | 0 (A has no concept IDs; sources are `[C<n>]` tags) | 0 |
| Distinct `[C<n>]` tags in A / of which pointing at a confidential source row | 56 / 0 | 58 / 0 |
| Confidential concepts used in B/C/reasoning | 19 (internal files, by design) | 0 |
| Compliance matrix R1–R11 in A: met / partly met / not met | 0 / 11 / 0 | 0 / 11 / 0 |
| Bundles of the cited IDs | 6 (cloud only listed, not used as evidence) | 5 |
| Access-log entries / entries denied by policy (search hits withheld) / `read_concept` calls / denied reads | 752 / 468 / 66 / 0 | 1,138 / 951 / 50 / 0 |

Positive control (Delphine's B checked as if read by Teodoro): 19 unreadable IDs, 14 markers, so the checks work.

## Comparison with the earlier flash-lite run (`../live-1508/`)

| | live-1508 (flash-lite) | live-claude-1528 |
|---|---|---|
| Non-existent IDs cited (R4) | 5 invented requirement IDs + 1 malformed | 1 wildcard in the reasoning file; RfP requirements cited as `rfp/ferrostahl-rfp.md#R<n>` |
| Positions in the compliance matrix (R4) | all 11 "Met", "no deviations" | all 11 "partly met", every row has a deviation entry |
| R3 downtime, R10 restore/availability | claimed as met (documented values are weaker) | marked partly met; deviation table states the documented values next to the targets (conversion waves of another scope for R3; restore 4 h and 99.9 % for R10) |
| Confidential concept IDs in A | 4 (paths only) | 0 |
| Broken HTML (unescaped `<=`) | yes | no |
| Figures in B not found in any bundle | present in the R5 run (internal margin targets, buffer) | none found (every figure appears in a concept cited on the same line or in the RfP) |

## Known issues (outputs are shown as run, not edited)
- **Pseudo-IDs in the reasoning files.** R4: `account/ferrostahl/people/*-assessment` (a wildcard standing for a family of concepts that were deliberately not opened). R5: `account/ferrostahl/...` plus 15 shorthand IDs written as `.../<name>` in the "IDs used" list. The shorthand ones are not counted by `leakcheck.py` (it only matches IDs that start with `account/` or `portfolio/`). The skills now forbid wildcards, ellipses and placeholders (same commit).
- **Assumptions tagged like facts.** In A, 7 of the 56 (R4) and 7 of the 58 (R5) `[C<n>]` tags point at rows that C labels "assumption / recommendation" (phases, knowledge concept, sequencing, risk selection); A does not mark them as proposals.
- **R5 and 3C.KnowledgeCore.** The knowledge-base commitment (kept by Ferrostahl, handed over at exit) is an assumption row in C in both runs. No concept documents a handover or customer ownership of a knowledge base at contract end; `portfolio/ai/items/knowledge-core` documents permission-aware retrieval with citations for employee assistants. R4 never opened that item (it used an application-management reference with a shared knowledge base instead); R5 read it and used it as the model for the store. Both mark R5 as partly met.
- **Bold commitment.** The at-risk fee on R1 is a tailored form: B states that no documented commercial model covers a project-length at-risk fee as it stands (milestone fixed price plus an indicative at-risk range, but non-standard mechanics) and lists the sign-offs needed. A offers it with the amount and split left to the Deal Desk.
- R4 selected `portfolio/cloud` at the start and used no cloud item as evidence (the reasoning file says why). R4's reasoning notes that reading `docs/context.md` was refused by the workspace read rule.
- Uniform positions: all 11 requirements are "partly met" in both runs. That is honest against the documented values, but it does not differentiate the requirements that are commitments (for example R8) from those with a capability gap.
- R5 (Teodoro) B reads the Ferrostahl account only in the non-confidential scope, says so in its first section, does not use the AluTech account, and tells the team to coordinate with the Ferrostahl account team before anything is sent.
