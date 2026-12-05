# Pitch pack (5-minute content, 6-minute slot)

Prepared: 2026-12-05 14:37 CET (Europe/Berlin) by Hermione Granger · Evidence & Pitch.

| File | What |
|---|---|
| `1434-pitch-draft.md` | Spoken script, scorecard, three weaknesses, backup-video plan. Drafted 14:34 CET, then revised against main. Simulated positive control: `01dc5ea`, `solution/evidence/T5/simulated-1340/T5-teodoro-negative-control/leak-check.txt`. Later live R1–R5 counts: `solution/evidence/T3/live-1508/README.md` and `solution/evidence/T5/live-1508/README.md` (PR #20, `5a5c686`). First OpenCode connect is a pairing code (PR #17, `f540907`); `docs/ARCHITECTURE.md` marks L3 closed. |
| `scorecard.md` | Section b of that draft, with the Skills row and the positive-control count updated in loop 1. |

## Source freeze vs later main

The 14:34 draft was frozen against `main` at `68c12ce`. Loop 1 rewrites the stale T3 lines and the positive-control count. It cites `solution/evidence/T3/README.md` on `b8f4226` and does not copy or quote `solution/evidence/T3/*` (those files stay on main; the USP write-up is internal to the Ferrostahl account team).

## Still missing (not in this folder)

- Slide deck
- Backup video
- A scorecard refresh after PRs #2–#6 merge and after any live T5

No SIMULATED proposal files are copied into this folder. They are on main under `solution/evidence/T3/simulated-1335/` and `solution/evidence/T5/simulated-1340/` (`01dc5ea`). A later real Teodoro run is `solution/evidence/T5/real-1513-teodoro-negative-control/`.
