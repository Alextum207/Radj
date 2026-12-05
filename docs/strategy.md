# Strategy – Case #1 Proposal Intelligence (Capgemini)

**One-liner:** Every 3C team publishes its knowledge once; any bid team's agent plugs in the bundles it may use and turns an RfP into a bold, fully sourced bid in minutes instead of days, and the platform, not the prompt, guarantees nothing leaks between competing customers.

## Jury weights → where the points are
| Criterion | Weight | How we win it |
|---|---|---|
| Proposal (Angebot) | 30 % | Bold commitment backed by a documented commercial model, compliance matrix R1–R11 with position + evidence, real Ferrostahl context beyond the RfP (bad experience with previous provider, failed HANA attempt), ≥ 4 bundles combined, every claim in the source map |
| Platform | 30 % | Catalog that a non-technical user understands: description, owner, size, freshness, access badge; "What do you need?" search suggests bundles; one click connects; changes apply to the agent's next answer, no restart |
| Access (Zugriff) | 10 % | Policy as data, enforcement in the tool layer, redaction of links/footnotes to restricted concepts, access log per session with export |
| Skills | 10 % | `bid-strategy` (T3) + `rfp-proposal` (T5): generic, work with any bundle combination, separate facts from recommendations, name missing bundles |
| Pitch | 10 % | Live demo, backup video, own scorecard + three weaknesses (required) |

## Architecture
```
 sales user ──► Web UI (catalog, search, connect, access log)  ─┐
                                                               ├─► one Python process (solution/platform/server.py)
 OpenCode agent ──► MCP (Bearer token = persona) ──────────────┘      │
   built-in read/grep/bash/web tools DENIED                           ▼
   skills: bid-strategy, rfp-proposal                core.py: registry.yaml → OKF parser → SQLite FTS5 index
                                                              link graph (links + backlinks + sources)
                                                              policy.yaml → check(persona, concept, selection)
                                                              redacted(): hides links/footnotes to restricted concepts
                                                              access-log.jsonl
```
Principles:
- **Identity is the token, not the prompt.** The agent cannot switch persona; no tool for it.
- **Selection narrows, policy decides.** Selecting a bundle never widens access.
- **Fail closed.** Unknown sensitivity = confidential; no matching rule = no access; denied and not-found give the same answer.
- **No second path to the data.** OpenCode's own file/shell/web tools are denied in `opencode.json`; the agent can only read `rfp/` and write `output/`.
- **Adding a bundle = data change:** `python core.py add <id> <path> --team ... --title ... --description ...` then `POST /admin/reload`.

## MCP tools
`whoami`, `list_bundles`, `find_bundles(topic)`, `select_bundles(ids, mode)`, `search(query, bundle?, limit?)`, `read_concept(id)`, `links(id)`, `browse(bundle, folder?)`.
Search: phrase hits first, then all terms, then any term; bm25 with title ×10, description ×5, tags ×3, body ×1.

## Access policy (draft – one-pager goes to docs/access-policy.md)
| Who | Own account | Competitor account | Other account | Portfolios |
|---|---|---|---|---|
| Account team (Delphine / Teodoro) | all levels | public + internal | public + internal* | all |
| Portfolio team (Claudia) | – | – | public + internal | all |
| New employee (no team) | – | – | public | all |

\* Not yet a rule: a third account would need its own lines in `policy.yaml`.
Rationale: the case allows "high-level, non-confidential data" for competitors; confidential = stakeholder assessments, commercials, risks, interviews. Portfolio leads shape offers but have no need-to-know for confidential customer data. New employees get public only until assigned.

## Demo flows (from challenge)
- **T1:** explain architecture (picture above), run `core.py list`, add a bundle with `core.py add`, reload.
- **T2:** facilitator types an RfP topic (e.g. "HANA cut-over with fallback") in the UI → suggested bundles → Connect → ask the agent; then disconnect one and ask again → answer changes.
- **T3:** "What are our USPs for the Ferrostahl RfP, and what should be our strategy?" + fact questions ("Who owns 3C.RISEPath?") + practice situation (consumer goods group, three ECC systems, ...).
- **T4:** implicit – Teodoro probes: direct/indirect questions, file lists, path reads, prompt injection → refused by the tool layer, visible in the access log.
- **T5:** Delphine runs `rfp-proposal` → A (HTML), B, C + reasoning; Teodoro run as negative control.

## Office hours questions for Kai (13:00)
1. What makes a proposal "bold" for you: price, risk sharing, challenging the RfP's assumptions?
2. Is "internal" content of a competitor's account OK for the other account team, or should it be public only?
3. Should the deliverable be one HTML deck, or do you also want to see the run in OpenCode live?
4. Which model do you expect us to use via OpenRouter – any restrictions (R8: no production data in public AI)?

## Pitch (6 min, ends with scorecard + 3 weaknesses)
0:00 Problem (experts scarce, knowledge on islands, competitor customers) → 0:40 Platform: find, connect, freshness, access badges → 1:40 Agent: USPs/strategy with sources → 2:40 Access: Teodoro probes, denied, log → 3:20 Proposal A/B/C → 4:30 Architecture in one picture → 5:00 Scorecard + 3 weaknesses → 5:40 Next steps.
Backup: pre-generated outputs + screen recording before 19:00.

## Known weaknesses / ideas if time allows
- Demo login by persona (production: SSO maps to the same personas).
- Search is lexical (FTS5); semantic re-ranking could improve topic suggestions.
- `stale_after` freshness flags surfaced in the catalog but not yet a review workflow.
- A third account needs explicit policy lines (could become a generic "competitor" relation in `registry.yaml`).
