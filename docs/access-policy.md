# Access policy — 3C Knowledge Exchange

Who may see which sensitivity level, and how that decision is enforced. The rules are the seven entries in `solution/platform/policy.yaml`, in that order. Enforcement is `Platform.rule()`, `check()` and `redacted()` in `solution/platform/core.py`. `search`, `read_concept`, `links` and `browse` call `check()` before returning concept text. `read_concept` calls `redacted()`; `search` calls it through `snippet()`. `links` and `browse` do not call `redacted()`. `whoami`, `list_bundles` and `select_bundles` call neither `check()` nor `redacted()`. The web UI does not call `redacted()`. A catalog topic search calls `check()` through `suggest()` and shows matching titles, not bodies. `find_bundles` calls `check()` the same way and returns a match count, not concept text. This page was written from those files at commit `68c12ce`. It is not generated. `policy.yaml` is unchanged by this document.

Sensitivity levels are `public`, `internal` and `confidential`. A level absent from a rule's `allow` list is denied. `who` is `*` or a list of `team:<glob>` and `persona:<id>`. The rules below use `*` and team globs. No current rule uses `persona:`.

## Principles

- **Identity is the token or the cookie.** The MCP server reads `Authorization: Bearer <token>`. The UI reads the `token` cookie (`httponly`, `samesite=strict`), set at login. `persona()` maps that value to a persona in `policy.yaml`. The text of a prompt is not an input to `persona()`. An unknown token gets no persona: MCP tools refuse, and the UI shows the sign-in page.
- **Login only selects the persona.** Username/password login and the demo persona login only choose which persona the existing token and cookie carry. The policy is unchanged.
- **No tool changes identity.** `whoami` reports the persona of the current token. `select_bundles` and the catalog change only that persona's server-side bundle list.
- **Fail closed.** `rule()` walks the rules in file order and keeps the first match of bundle glob and `who`. No match yields an empty allow list and the reason `no rule matches (default deny)`. A concept whose `sensitivity` is missing or not one of the three levels is stored as `confidential` before the rule runs, then the allow list decides.
- **Forbidden and not found are the same answer.** When the id does not resolve, and when `check()` denies the concept for policy (including an alias that resolves to a denied concept), both `read_concept` and `links` return `Not found, or not accessible with your access rights.` When the concept is allowed by policy but its bundle is not selected, `read_concept` returns `Bundle <id> is not selected - select it first.` In that same case `links` returns `Not found, or not accessible with your access rights.`
- **Selection only narrows.** `check()` applies the policy first. When the caller passes a selection, a concept whose bundle is outside that list is denied. A selection never adds a sensitivity level. Unknown bundle ids are dropped when the selection is saved.
- **The policy decides in the data and tool layer.** `search`, `read_concept`, `links` and `browse` call `check()` before returning text. The MCP instructions tell the model not to guess; they are not the control. A prompt cannot widen `allow`.
- **Ferrostahl and AluTech confidential content does not cross.** Rules 4 and 5 allow the other account team only `public` and `internal` on the competitor bundle. `confidential` is not in that list, so `check()` denies it. `redacted()` removes links, sources and footnotes that point at a concept the same check would deny, so a forbidden title is not returned inside an allowed concept.

## Personas

| id | Name | Role | Team |
|---|---|---|---|
| `delphine` | Delphine Achterberg | Bid Manager, Ferrostahl account team | `account-ferrostahl` |
| `teodoro` | Teodoro Landvik | Bid Manager, AluTech account team | `account-alutech` |
| `claudia` | Claudia Mertens | Lead, SAP portfolio team | `portfolio-sap` |
| `newbie` | New employee | New 3C employee without team assignment | none (`team: null`) |

A persona with no team is matched as team `none`, so no `team:` rule applies to them. Only `who: "*"` rules can.

## Rules

First match wins. The "Why" column is the `why` field of that rule.

| # | Bundle | Who | Allows | Denies | Why |
|---|---|---|---|---|---|
| 1 | `portfolio/*` | everyone (`*`) | public, internal, confidential | — | Portfolios describe what 3C sells and are open to all 3C employees. |
| 2 | `account/ferrostahl` | team `account-ferrostahl` | public, internal, confidential | — | Own account team - needs the full customer picture to bid. |
| 3 | `account/alutech` | team `account-alutech` | public, internal, confidential | — | Own account team - needs the full customer picture to bid. |
| 4 | `account/ferrostahl` | team `account-alutech` | public, internal | confidential | Competitor's account team - high-level, non-confidential data only; confidential content (stakeholder assessments, commercials, risks) is blocked. |
| 5 | `account/alutech` | team `account-ferrostahl` | public, internal | confidential | Competitor's account team - high-level, non-confidential data only; confidential content is blocked. |
| 6 | `account/*` | team `portfolio-*` | public, internal | confidential | Portfolio teams shape offerings for accounts and need context, but have no need-to-know for confidential customer data. |
| 7 | `account/*` | everyone (`*`) still unmatched | public | internal, confidential | No account assignment - public customer information only until assigned to a team. |

Rule 7's `who` is `*`. On `account/ferrostahl` and `account/alutech`, Delphine, Teodoro and Claudia have already matched rules 2–6, so rule 7 is the one that applies to the new employee. An `account/*` bundle other than those two names is not covered by rules 2–5: portfolio teams then match rule 6 (public and internal); every other persona, including both account teams, matches rule 7 (public only). A bundle id that matches no rule is visible to nobody.

What the four personas receive on the bundles these rules name:

| Persona | `portfolio/*` | `account/ferrostahl` | `account/alutech` |
|---|---|---|---|
| Delphine Achterberg | public, internal, confidential | public, internal, confidential | public, internal |
| Teodoro Landvik | public, internal, confidential | public, internal | public, internal, confidential |
| Claudia Mertens | public, internal, confidential | public, internal | public, internal |
| New employee | public, internal, confidential | public | public |

## Request flow

```mermaid
flowchart LR
  A["Bearer token or cookie token"] --> B["persona()"]
  B --> C["check()"]
  C --> D["redacted()"]
  C --> E["access log"]
  D --> E
```

1. **Token or cookie.** `who()` in `server.py` takes the bearer token. `ui_pid()` takes the cookie. Both call `persona()`.
2. **`check(persona, concept, selection)`.** Missing concept: deny, reason `not found`. Otherwise `rule()` picks the allow list. The concept's sensitivity must be in it. If a selection was passed, the bundle must be in that selection. Reasons are `policy: <level> content of <bundle> is not visible to you (<why>)` or `bundle <id> is not selected`.
3. **`redacted()`.** On an allow, the body and metadata come back with forbidden targets replaced: a Markdown link becomes `[restricted reference]`, a matching `sources` entry becomes `restricted reference`, and its footnote definition is removed (`[^restricted]` in the body). Search snippets are cut from that body. The link list on `read_concept` and `links` keeps only targets that also pass `check()` under the current selection.
4. **Access log.** `log()` appends one JSON line: `ts`, `persona`, `session`, `tool`, `concept`, `decision` (`allowed` or `denied`), `reason`. The session id is stored on the server per persona; the client does not send it. `search` logs a policy denial and skips the hit; a hit outside the selection is skipped and not logged. `browse` lists only concepts `check()` allows. `find_bundles` calls `check()` without the selection and returns bundle descriptions plus a match count, not concept titles. `/log` and `/log.json` show the persona's current session; `?all=1` shows all of their sessions.

Editing `policy.yaml` and `POST /admin/reload` reloads personas and rules without a code change. The route answers only for a persona with `admin: true`, or, when no persona is marked, for `Authorization: Bearer $RADJ_ADMIN_TOKEN`. Otherwise it returns the same 404 as an unknown path (any method other than POST does too). `/log` and `/log.json` already show denials through `read_log()` (no concept id, same reason as not-found).
