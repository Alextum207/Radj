# T3 – LIVE runs (OpenCode + OpenRouter), skill `bid-strategy`

- **LIVE run**, model `google/gemini-3.5-flash-lite` via OpenRouter, run by Gandalf on main `e0b5dab`, 05.12.2026, 15:08–15:12 (Europe/Berlin), persona Delphine Achterberg (Ferrostahl account team)
- Raw transcripts (≈150–190 KB each) are kept outside the repo; this folder holds the final answers verbatim.

| Run | File | Time | Verified (server read_concept, 05.12. 15:20) |
|---|---|---|---|
| R1-2 T3 USP question | [`R1-2-usp-strategy.md`](R1-2-usp-strategy.md) | 15:08 | 11 of 11 cited IDs exist and are readable |
| R2 owner question | [`R2-owner-question.md`](R2-owner-question.md) | 15:11 | 1 of 1; owner and ID correct |
| R3 practice situation | [`R3-practice-situation.md`](R3-practice-situation.md) | 15:11–15:12 | 7 of 7; owners and `maturity` of the 3 items match their metadata |

An earlier attempt (R1-Delphine, 14:58) failed with HTTP 400 (old MCP key name rejected by the Gemini function-name rule); it produced no answer and is not included. Key renamed to `threec` in #14.

## Known issues (not edited, shown as run)
- R1-2: names ManagedCloud and ShieldOps for the SAP run, and attributes "15-minute P1, 99.95 %" and "network segmentation adhering to TISAX" to concepts that do not say that for an SAP application run (AppRun documents 99.9 %); R3/R4 targets are taken over without a stated gap; no order/dependency table, no operating-model or watch-out section.
- R3: ManagedCloud (cloud-estate operations) chosen for the run phase and called a "commercial model"; AppRun (application management) was not read; "No gaps identified" although the run-phase price is not documented.
- Skills were tightened afterwards (branch `thomas/skills-citations`: scope-fit rule, side-by-side target check, no absolutes). These runs predate that change.

Simulated predecessor: [`../simulated-1335/`](../simulated-1335/) (no LLM). For answer quality with a stronger model see the earlier real run in `../README.md`.
