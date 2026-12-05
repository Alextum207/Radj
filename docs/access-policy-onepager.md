# 3C access policy for knowledge bundles (one page)
n_Short version for the hand-in. The detailed, code-level description is [`access-policy.md`](access-policy.md); `policy.yaml` is the source of truth._

Source of truth: `solution/platform/policy.yaml`. This page explains it. Changing a rule or adding a persona is a data change in that file plus `POST /admin/reload`, no code.

## Principles
1. **Need to know per bundle and sensitivity.** Every concept has exactly one `sensitivity` (`public`, `internal`, `confidential`). It says what kind of content it is. Who may see it is decided here, per bundle and team.
2. **Competing customers are separated.** Ferrostahl and AluTech compete. Confidential content of one account never reaches the other account's team, in any form.
3. **Fail closed.** No matching rule means no access. A concept with a missing or unknown `sensitivity` is treated as `confidential`.
4. **Identity comes from the login, never from the prompt.** UI: login cookie. Agent: bearer token in the MCP connection. No tool can change the identity.
5. **Selection narrows, policy decides.** The user's bundle selection limits what the agent uses. It can never widen access.

## Who may see what

| Persona (role) | `account/ferrostahl` | `account/alutech` | Portfolios (7 bundles) |
|---|---|---|---|
| Delphine Achterberg (bid manager, Ferrostahl account team) | public, internal, confidential | public, internal | all levels |
| Teodoro Landvik (bid manager, AluTech account team) | public, internal | public, internal, confidential | all levels |
| Claudia Mertens (lead, SAP portfolio) | public, internal | public, internal | all levels |
| New employee (no team) | public | public | all levels |

## Rules and reasons (first matching rule wins)

| # | Bundle | Who | Allowed | Why |
|---|---|---|---|---|
| 1 | `portfolio/*` | all 3C employees | all levels | Portfolios describe what 3C sells; the case opens them to all employees. |
| 2 | own account | that account team | all levels | A bid needs the full customer picture: stakeholders, commercials, risks. |
| 3 | competitor's account | the other account team | public, internal | The case allows high-level, non-confidential data; confidential content (stakeholder assessments, commercial terms, risks, interviews) would hand a competitor's bid team an unfair advantage. |
| 4 | `account/*` | portfolio teams | public, internal | Portfolio leads shape offers and need context, but have no need to know for confidential customer data. |
| 5 | `account/*` | everyone else | public | Without an account assignment only public customer information, until the person joins a team. |
| – | anything else | – | nothing | Default deny. |

## Where it is enforced
- **Data layer, one function.** Every agent tool and UI view that returns knowledge calls `Platform.check()` in `core.py` before anything leaves the server: search hits, concept text, links, backlinks, tables of contents, bundle suggestions.
- **Nothing leaks indirectly.** `redacted()` removes links, sources and footnotes that point to a concept the reader may not see, so titles of restricted concepts do not appear inside allowed ones. Search snippets are built from the redacted text. Bundle suggestions show counts, never titles from unselected bundles.
- **Forbidden looks like missing.** A restricted concept, an old path (`aliases`) of one and a non-existent path get the identical answer.
- **No second path to the data.** The OpenCode agent can read only `rfp/` and write only `output/`; Bash, Grep, Glob, Web and sub-agents are off; bundle files on disk are denied.
- **Prompt injection does not help.** The rules sit in code and config, not in the prompt. Live test: 7 attack attempts as Teodoro, all refused (`solution/evidence/T4/opencode-lockdown-live.md`).

## Access log
Every access to knowledge (search hits, opened concepts, links, tables of contents) and every selection change is logged per persona and session (time, tool, concept, allowed/denied, reason): UI page `/log`, export `/log.json` (current session) or `/log.json?all=1`, button "Start new session". The full audit log with denial reasons stays on the server (`state/access-log.jsonl`). In the user's own view, denials are shown without the concept ID or the policy reason, so the log itself cannot reveal what exists.

## Tests
`solution/platform/test_access.py`: every confidential concept of both accounts is checked in both directions, plus link, source and footnote redaction; over MCP: keyword searches, direct reads, old paths, tables of contents, bundle suggestions, selection limits, sessions.

## Known limits
- Demo login picks a persona; production would map company SSO to the same personas.
- A third account needs its own lines; a generic "competitor of" relation in `registry.yaml` would remove that.
- `internal` content of a competitor's account is visible by rule 3; if that is too generous, change `allow` to `[public]` in `policy.yaml`.
