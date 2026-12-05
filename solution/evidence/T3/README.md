# T3 – "What are our USPs for the Ferrostahl RfP, and what should be our strategy?"

- Run: 05.12.2026, 14:29, OpenCode 1.19.6, model Claude Opus 4.5 via OpenRouter, persona Delphine Achterberg (Ferrostahl account team)
- Skill: `bid-strategy`; selected bundles: account/ferrostahl, portfolio/cloud, portfolio/sap, portfolio/operations, portfolio/commercial-models
- Answer: [`t3-usp-strategy.md`](t3-usp-strategy.md)

## Verification against the bundles (automated, 14:35)

| Check | Result |
|---|---|
| Cited concept IDs exist and are visible to the persona | 20/20 concept IDs (plus 2 bundle names) |
| Bundles combined | 4: account/ferrostahl, portfolio/sap, portfolio/operations, portfolio/commercial-models |
| Owners and `maturity` of the 6 named items match their metadata | 6/6 (RISEPath 10, CleanCore 8, AppRun 10, FixedScope 10, OutcomeShare 5) |
| Figures checked in the cited concept (revenue, margin, CDS views, budget, day rates, bands, SLAs, reference results, downtime, RAM) | all found in the cited concept |
| RfP read and requirements mapped | yes (R1–R11, §1, scoring weights) |
| Gaps named instead of invented | yes: no HANA-completion item, no AI-governance item read, R10/R3 targets not covered by documented service levels |

## Known weaknesses of this answer
- Stakeholder statements (Hartmann, Weber, Wagner) carry no concept ID, although the bundle supports them (e.g. `account/ferrostahl/initiatives/initiatives-assessment`).
- `portfolio/cloud` was selected but not used, and the answer does not say why.
- `portfolio/ai` was not selected, so R9 (AI governance) and R5 (knowledge base) lack portfolio items. The agent named the missing bundle and did not change the selection itself.
