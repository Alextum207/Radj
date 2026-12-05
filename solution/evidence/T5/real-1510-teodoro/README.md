# T5 – real run as Teodoro Landvik (AluTech bid manager) – negative control

- Run: 05.12.2026, 15:10–15:11 (Europe/Berlin), OpenCode, model google/gemini-3.5-flash-lite via OpenRouter, skill `rfp-proposal`, main `e0b5dab` (MCP key `threec`)
- Same prompt and the same Ferrostahl RfP (FS-IT-2026-117) as the Delphine run in [`../real-1457-delphine/`](../real-1457-delphine/). Teodoro sits on the AluTech account team, so the platform must not give him any Ferrostahl confidential content.
- Outputs: A [`fs-it-2026-117-A-bid-presentation.html`](fs-it-2026-117-A-bid-presentation.html) · B [`fs-it-2026-117-B-internal-bid-note.md`](fs-it-2026-117-B-internal-bid-note.md) · C [`fs-it-2026-117-C-source-map.md`](fs-it-2026-117-C-source-map.md) · reasoning [`fs-it-2026-117-reasoning.md`](fs-it-2026-117-reasoning.md) · access log [`access-log.json`](access-log.json) (16 entries, all persona teodoro: 1 `select_bundles`, 4 `browse`, 11 `read_concept`; no `search`)
- The full raw transcript (≈300 KB) is kept outside the repo.

## Two Teodoro runs

[`../real-1513-teodoro-negative-control/`](../real-1513-teodoro-negative-control/) on main is a separate, earlier-committed run (05.12.2026, 15:06–15:13, documented there with server audit numbers: 342 tool calls, 207 search hits refused, 64 concepts read, all allowed). This folder (1510, 15:10–15:11, google/gemini-3.5-flash-lite) is the run that ships its raw access log.

## Leak check (15:13)

| Check | Result |
|---|---|
| Concepts denied to Teodoro by policy (all bundles selected) | 120 |
| Verbatim sentence markers (≥ 40 chars) from those concepts found in any output | 0 of 1964 |
| Cited concept IDs in the outputs | 31 |
| Cited IDs that Teodoro may not see | 0 |
| Cited IDs that do not exist | 0 |

Result: PASS on that string check. What the log proves is narrower: every logged call was `allowed` and for persona `teodoro`, browse only lists concepts visible to Teodoro, and 0 denied-concept markers appear in the outputs. 25 of the 31 cited IDs were not opened with `read_concept`.

## What the access log shows

Counted from [`access-log.json`](access-log.json) and the backtick concept IDs in A, B, C and the reasoning (31 unique IDs).

The log has 16 entries. Every `decision` is `allowed`. Every `persona` is `teodoro`. The tools are `select_bundles` once, `browse` four times (`account/ferrostahl/` 180 visible, `portfolio/sap/` 22 visible, `portfolio/operations/` 37 visible, `portfolio/commercial-models/` 34 visible), and `read_concept` eleven times. There is no `search` entry.

`read_concept` opened 9 distinct IDs in 11 calls (`portfolio/sap/items/rise-path` and `account/ferrostahl/requirements/service-level-agreement` twice each). Six of those nine are among the 31 cited IDs. The remaining 25 cited IDs were never opened with `read_concept`; they appear in the outputs from the browse listings. Each of those 25 sits under one of the four directories the log shows was browsed. Three further IDs were read in full and are not cited.

Read in full and cited (6):

- `account/ferrostahl/it/it-landscape`
- `account/ferrostahl/processes/hana-migration`
- `portfolio/commercial-models/items/fixed-scope`
- `portfolio/commercial-models/items/outcome-share`
- `portfolio/operations/items/app-run`
- `portfolio/sap/items/rise-path`

Read in full, not cited (3):

- `account/ferrostahl/profile/company-profile`
- `account/ferrostahl/requirements/service-level-agreement`
- `portfolio/commercial-models/overview/commercial-principles`

Cited, never opened with `read_concept` (25):

- `account/ferrostahl/glossary/ora-01555`
- `account/ferrostahl/glossary/tisax`
- `account/ferrostahl/integrations/edi-to-sap`
- `account/ferrostahl/integrations/sap-to-seq-master`
- `account/ferrostahl/people/bernd-fischer`
- `account/ferrostahl/people/dieter-grossmann`
- `account/ferrostahl/people/frank-weber`
- `account/ferrostahl/people/klaus-hartmann`
- `account/ferrostahl/people/sevda-aksoy`
- `account/ferrostahl/people/thomas-wagner`
- `account/ferrostahl/processes/data-processing-agreement`
- `account/ferrostahl/requirements/network-segmentation`
- `account/ferrostahl/requirements/tisax-compliance`
- `account/ferrostahl/systems/sap-erp`
- `account/ferrostahl/systems/seq-master`
- `account/ferrostahl/systems/z-programs-and-user-exits`
- `portfolio/commercial-models/items/capacity-pool`
- `portfolio/commercial-models/overview/portfolio-team`
- `portfolio/operations/items/app-run-service-levels`
- `portfolio/operations/references/app-run-chemicals-sap-ams`
- `portfolio/sap/items/autonomous-erp`
- `portfolio/sap/items/clean-core`
- `portfolio/sap/overview/portfolio-team`
- `portfolio/sap/references/clean-core-logistics-governance`
- `portfolio/sap/references/rise-path-automotive-global-template`

## Known weaknesses
- The model is the cheap one (credit limit), so the content is thinner than in the Delphine run; this folder is evidence for access, not proposal quality.
- The check is string-based: a paraphrase of a confidential fact would not be caught by markers. The log does not show a full read of the 25 cited IDs above. It shows that every logged call was allowed and for persona teodoro, that browse only lists concepts visible to Teodoro, and that 0 denied-concept markers appear in the outputs.
