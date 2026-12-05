# T5 – real run as Delphine Achterberg (Ferrostahl bid manager)

- Run: 05.12.2026, 14:46–14:57, OpenCode 1.19.6, model Claude Sonnet 5.5 via OpenRouter, skill `rfp-proposal`
- Bundles selected (asked by the agent, confirmed by the user): account/ferrostahl, portfolio/sap, portfolio/cloud, portfolio/operations, portfolio/commercial-models, portfolio/ai
- Outputs: A [`FS-IT-2026-117-A-bid-presentation.html`](FS-IT-2026-117-A-bid-presentation.html) · B [`FS-IT-2026-117-B-internal-bid-note.md`](FS-IT-2026-117-B-internal-bid-note.md) · C [`FS-IT-2026-117-C-source-map.md`](FS-IT-2026-117-C-source-map.md) · reasoning [`FS-IT-2026-117-reasoning.md`](FS-IT-2026-117-reasoning.md)
- This is the real LLM run. The folders `../simulated-*` were produced without an LLM and are not results.

## Automated verification (15:05)

| Check | Result |
|---|---|
| Cited concept IDs exist and are visible to the persona | A 24, B 32, C 58 – all |
| Sensitivity column of the source map matches concept metadata | no mismatch |
| Customer-facing A cites a confidential concept | none |
| Confidential facts in A (margin, day rates, competitor names, people assessments, contract values) | none found |
| RfP R1–R11 and the 8 response sections of RfP §5 in A | all |
| References in A | 7 (RfP asks for ≥ 3) |
| Bundles combined | 5 |

## Known weaknesses
- All prices in A are placeholders (`EUR [●]`): no effort estimate is documented, and rate details are confidential. B states that A must not go out before prices and Deal Desk approval are in place.
- No documented reference is a pure Oracle-to-HANA migration; A says so openly.
