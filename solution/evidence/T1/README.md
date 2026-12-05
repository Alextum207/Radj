# T1 – Platform to register knowledge bundles

Generated 05.12.2026 from the running code (`solution/platform/core.py`). All numbers below are measured, not typed.

## Registered bundles (`python core.py list`)
```
account/ferrostahl                300 concepts  team=account-ferrostahl
account/alutech                    78 concepts  team=account-alutech
portfolio/cloud                    33 concepts  team=portfolio-cloud
portfolio/ai                       35 concepts  team=portfolio-ai
portfolio/robotics                 22 concepts  team=portfolio-robotics
portfolio/sap                      22 concepts  team=portfolio-sap
portfolio/web                      31 concepts  team=portfolio-web
portfolio/operations               37 concepts  team=portfolio-operations
portfolio/commercial-models        34 concepts  team=portfolio-commercial
```

- Concepts indexed: **592**, index build 1.66 s.
- Reserved OKF files counted as concepts: **0** (`index.md`/`log.md` are skipped).

## Add a bundle without code change
```powershell
cd solution\platform
..\.venv\Scripts\python core.py add <bundle-id> <path-to-okf-folder> --team <owner-team> --title "..." --description "..."
curl -X POST http://localhost:8000/admin/reload -H "Authorization: Bearer $RADJ_ADMIN_TOKEN"
```
Set RADJ_ADMIN_TOKEN in solution/.env before the demo, otherwise restart the server after setting it.
The command checks that the folder has an OKF `index.md`, writes `registry.yaml`, and the server re-indexes on reload. No code is touched.

## Open by ID and follow links

- `read_concept("portfolio/sap/items/rise-path")` resolves to `portfolio/sap/items/rise-path`; with `.md` suffix: `portfolio/sap/items/rise-path`.
- Outgoing links of `portfolio/sap/items/rise-path`: `portfolio/sap/overview/portfolio-overview`, `portfolio/sap/items/rise-path-use-cases`, `portfolio/sap/references/rise-path-automotive-global-template`, `portfolio/sap/references/rise-path-consumer-goods-ecc-consolidation`, `portfolio/sap/references/rise-path-pharma-validated-conversion`, `portfolio/sap/references/rise-path-retail-bluefield-waves`
- Backlinks: 7 concepts link to it, e.g. `portfolio/sap/items/rise-path-use-cases`, `portfolio/sap/overview/portfolio-overview`, `portfolio/sap/overview/portfolio-team`
- Old path from `aliases` resolves: `account/ferrostahl/decisions/decision_to_build_seq_master` → `account/ferrostahl/decisions/2026-07-15-build-seq-master`

## Search quality and speed (sample drawn at random from the data, n=120 per test, seed 1)

| Query type | right concept #1 | in top 5 | n |
|---|---|---|---|
| Title as query | 92% | 100% | 120 |
| 5 words from description | 93% | 98% | 120 |
| 4-word phrase from body (quoted) | 86% | 98% | 120 |

Search latency: median 1.4 ms, p95 2.7 ms.

Search tiers: exact phrase → all terms → any term; BM25 with title ×10, description ×5, tags ×3, body ×1. `S/4HANA` also matches `HANA`; `cut-over` also matches `cutover`.

_This measured version replaces the earlier pointer version of this file (which listed the figures as unverified claims); see git history._
