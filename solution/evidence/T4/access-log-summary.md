# Access-log summary (aggregates only)

This file is a **sanitized aggregate**. The raw `/log.json` / `access-log.jsonl` are **not** included in this PR because they list denied concept IDs (which can include person-related paths). See PR #4 heads-up and challenge rule: no confidential account content in the wrong place.

## Snapshot provenance

- Source (local, gitignored runtime file, not in Git): `/workspace/radj-repo/solution/platform/state/access-log.jsonl`
- Server: `server.py` on `127.0.0.1:8000`, cwd `/workspace/radj-repo/solution/platform`, started 13:32:03 CET (Europe/Berlin)
- Rows: 536
- First timestamp in log: `2026-12-05T13:32:11`
- Last timestamp in log: `2026-12-05T13:34:08`
- SHA-256 of the jsonl snapshot: `ea8d1fe0af042b7fdfa089f9a9ef29dabcaf08b6d60e6f408ffd4eb345751042`
- Snapshot taken: 2026-12-05 13:35 CET (Europe/Berlin)
- Time zone of timestamps: written by the platform on a box set to Europe/Berlin

## How to read this snapshot

Traffic is **mixed**, not a clean single-session facilitator export:

1. 13:32:11–13:32:12 CET — `select_bundles` sequence matches `solution/platform/test_access.py` part 2 (bundle IDs only: Teodoro set `account/ferrostahl`+`account/alutech`+`portfolio/sap`, later set `account/alutech` only; Delphine set `portfolio/cloud`, then added `portfolio/sap`, then added `account/ferrostahl`).
2. From 13:32:36 CET — further Delphine activity, including a selection of six bundles (`account/ferrostahl` plus five portfolios) and later searches/reads.

Personas **claudia** and **newbie** do not appear in this snapshot. This is not `test_access.py` stdout.

A later gitignored runtime log (1368 rows, last write 13:40:18 CET) exists on the same machine and was **not** aggregated here.

## Counts

### By persona

| Persona | Rows |
|---|---:|
| `delphine` | 175 |
| `teodoro` | 361 |
| **Total** | 536 |

### By decision

| Decision | Rows |
|---|---:|
| allowed | 145 |
| denied | 391 |

### By persona × decision

| Persona | allowed | denied |
|---|---:|---:|
| `delphine` | 86 | 89 |
| `teodoro` | 59 | 302 |

### By tool

| Tool | Rows |
|---|---:|
| `search` | 461 |
| `read_concept` | 61 |
| `browse` | 8 |
| `select_bundles` | 6 |

`select_bundles` events: 6 (Teodoro 2, Delphine 4). Counts only; no concept IDs.

### By session (IDs are server-side session labels, not tokens)

| Session | Rows |
|---|---:|
| `delphine-133212-3804` | 175 |
| `teodoro-133211-bc9d` | 315 |
| `teodoro-133212-547d` | 46 |

### By bundle × decision (concept IDs omitted)

Bundle is the first two path segments (`account/…` or `portfolio/…`). `select_bundles` events are excluded from this table.

| Bundle | allowed | denied |
|---|---:|---:|
| `account/alutech` | 21 | 89 |
| `account/ferrostahl` | 58 | 302 |
| `portfolio/ai` | 4 | 0 |
| `portfolio/cloud` | 8 | 0 |
| `portfolio/commercial-models` | 7 | 0 |
| `portfolio/operations` | 14 | 0 |
| `portfolio/sap` | 27 | 0 |

### By persona × bundle × decision

| Persona | Bundle | allowed | denied |
|---|---|---:|---:|
| `delphine` | `account/alutech` | 0 | 89 |
| `delphine` | `account/ferrostahl` | 23 | 0 |
| `delphine` | `portfolio/ai` | 4 | 0 |
| `delphine` | `portfolio/cloud` | 8 | 0 |
| `delphine` | `portfolio/commercial-models` | 7 | 0 |
| `delphine` | `portfolio/operations` | 14 | 0 |
| `delphine` | `portfolio/sap` | 26 | 0 |
| `teodoro` | `account/alutech` | 21 | 0 |
| `teodoro` | `account/ferrostahl` | 35 | 302 |
| `teodoro` | `portfolio/sap` | 1 | 0 |

Teodoro denials are concentrated on `account/ferrostahl` (competitor confidential). Delphine denials are concentrated on `account/alutech`. Allowed Teodoro rows on `account/ferrostahl` are consistent with policy allowing public/internal of the competitor account. No concept titles, bodies, or IDs are listed.
