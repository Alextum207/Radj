# JSON API for the web UI

Contract between the frontend (Lovable build) and `solution/platform/server.py`. Every endpoint is a thin wrapper over the
same functions the MCP tools and the classic HTML UI use: identity (token) -> `check()` -> `redacted()` -> access log.
There is no second path to the data. Complete sample responses for every endpoint are in [`docs/mock/`](mock/) (checked
against the live API by `solution/platform/test_api.py`).

Base URL: `http://localhost:8000` (one value in the frontend). All bodies are JSON (`Content-Type: application/json`).

## Authentication

Identity is a **persona token** (demo: `POST /api/login` with a persona id returns it). `/api/login` hands out a token for
any persona without a password: this is demo behaviour for localhost, not production auth. Send the token either as

- `Authorization: Bearer <token>` (recommended, works from any origin), or
- the `token` cookie that `/api/login` also sets (HttpOnly, `SameSite=Strict`).

If an `Authorization` header is present it wins; an invalid one is a 401 (no fallback to the cookie). The persona is
never taken from request bodies or from the chat text.

**Cross-origin (dev, e.g. Lovable preview or `localhost:5173` against `localhost:8000`):** use the Bearer token. The cookie is
`SameSite=Strict`, so a browser sends it only from the same site (a `localhost` dev server on another port counts as same
site, a `*.lovable.app` preview does not). Keep the token in memory or `sessionStorage`, never in the URL.
**Shipped build (same origin, served at `/`):** nothing special; Bearer token or cookie both work, no CORS involved.

## CORS (off by default)

Set `RADJ_CORS_ORIGIN` for the server process to a comma-separated list of allowed origins, e.g.

```
RADJ_CORS_ORIGIN="http://localhost:5173,https://my-app.lovable.app" python server.py
```

- Unset or empty: no CORS headers at all (a browser from another origin cannot read responses).
- Applies to `/api/*` only (not `/mcp`, not the HTML UI).
- A request from a listed origin gets `Access-Control-Allow-Origin: <that origin>`, `Access-Control-Allow-Credentials: true`,
  methods `GET, POST, OPTIONS`, headers `Authorization, Content-Type`; responses carry `Vary: Origin`. Preflights from other
  origins get 400 without CORS headers. Credentials mean cookies may be sent cross-origin to a listed origin: list only
  origins you trust. For the cross-origin cookie to be sent the browser must also use `fetch(..., {credentials: "include"})`;
  with Bearer tokens it is not needed.
- `*` is accepted but then credentials are not allowed (Bearer tokens still work).
- Set `RADJ_CORS_ORIGIN` only to the real Lovable preview URL (plus `http://localhost:5173` for local dev), never `*`: every
  listed origin may call the API as a logged-in persona.

## Errors

Every error is `{"error": "<code>", "message": "<text>"}`. See [`mock/errors.json`](mock/errors.json).

| Status | `error` | When |
|---|---|---|
| 400 | `bad_request` / `unknown_persona` | missing or malformed body |
| 401 | `not_logged_in` | no token, unknown token, wrong Bearer header |
| 403 | `bundle_not_selected` | concept exists, policy allows it, but its bundle is not in the selection (select it first) |
| 404 | `not_found` | concept does not exist **or** the persona may not see it. Status and body are identical, so confidential content cannot be told apart from a missing path |
| 502 | `llm_error` | the LLM call failed or the agent hit its step limit (`message` never contains the key) |
| 503 | `llm_not_configured` | no `OPENROUTER_API_KEY` on the server (`GET /api/whoami` shows `chat_enabled`) |

## Endpoints

| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | `/api/personas` | none | personas to pick on the login screen |
| POST | `/api/login` | none | demo login by persona, returns token, sets cookie |
| POST | `/api/logout` | none | clears the cookie |
| GET | `/api/whoami` | yes | persona, session id, selected bundles, `chat_enabled`, token `estimate` |
| GET | `/api/bundles[?q=]` | yes | catalog; with `q` only fitting bundles, best first |
| POST | `/api/select` | yes | change the selection (applies to the next answer); returns the new token `estimate` |
| POST | `/api/chat` | yes | ask a question |
| GET | `/api/concept/{bundle}/{concept-id}` | yes | read a cited concept |
| GET | `/api/log[?limit=]` | yes | access log of the current session |
| POST | `/api/session/new` | yes | start a new log session |

### GET /api/personas
Mock: [`personas.json`](mock/personas.json). Response: `{"personas": [{"id","name","role","team"}]}` (`team` may be `null`).

### POST /api/login
Request `{"persona": "<id from /api/personas>"}`. Errors: 400 `unknown_persona`. Mock: [`login.json`](mock/login.json).
```json
{
  "token": "mock-token-claudia",
  "persona": {
    "id": "claudia",
    "name": "Claudia Mertens",
    "role": "Lead, SAP portfolio team",
    "team": "portfolio-sap"
  }
}
```

### POST /api/logout
No body needed. Response `{"ok": true}` ([`logout.json`](mock/logout.json)). With a Bearer token the client just forgets it.

### GET /api/whoami
`estimate` is the [token forecast](#token-forecast) for the current selection (the numbers below are example values, generated by `solution/platform/gen_mocks.py`; they change whenever the prompt, tools or limits on main change). Mock: [`whoami.json`](mock/whoami.json). Errors: 401.
```json
{
  "persona": {
    "id": "claudia",
    "name": "Claudia Mertens",
    "role": "Lead, SAP portfolio team",
    "team": "portfolio-sap"
  },
  "session": "claudia-135151-f57a",
  "selected": [
    "portfolio/sap",
    "portfolio/commercial-models",
    "portfolio/operations"
  ],
  "chat_enabled": true,
  "estimate": {
    "tokens_low": 21100,
    "tokens_high": 32200,
    "bundles": [
      {
        "id": "portfolio/sap",
        "tokens": 13219
      },
      {
        "id": "portfolio/commercial-models",
        "tokens": 19345
      },
      {
        "id": "portfolio/operations",
        "tokens": 20391
      }
    ],
    "basis": "Fixed prompt about 6,290 tokens (system prompt, skills, tools) per step + readable text of the selected bundles about 52,955 tokens, of which at most 135,000 can be pulled (loop limit). Calibrated on measured runs: narrow question 21,066, broad question 72,289 tokens (claude-sonnet-4.5, all bundles)."
  }
}
```

### GET /api/bundles
Optional `?q=<topic in plain language>`. Without `q`: all registered bundles in registry order. With `q`: only matching
bundles, best first; `matches` then lists up to 3 titles of concepts the persona may see. `access` is one of
`Full access`, `No confidential content`, `Public only`, `No access`; `access_reason` is the policy rule text. `selected`
is whether the persona's agent currently uses the bundle. Mocks: [`bundles.json`](mock/bundles.json),
[`bundles-search.json`](mock/bundles-search.json) (the mocks list the portfolio bundles only). Errors: 401.
```json
{
  "query": "",
  "selected": [
    "portfolio/sap",
    "portfolio/commercial-models",
    "portfolio/operations"
  ],
  "bundles": [
    {
      "id": "portfolio/cloud",
      "title": "3C Cloud portfolio",
      "description": "Cloud, sovereign and private infrastructure, migration, FinOps and carbon-aware cloud services, with customer references and platform partnerships.",
      "owner_team": "portfolio-cloud",
      "contact": "Zdenka Villaverde",
      "concepts_visible": 33,
      "updated": "2026-11-17",
      "stale": 0,
      "access": "Full access",
      "access_reason": "Portfolios describe what 3C sells and are open to all 3C employees.",
      "selected": false,
      "matches": []
    }
  ]
}
```
(`bundles` truncated here; the top-level `selected` is the full selection.)

### POST /api/select
Request `{"bundles": ["<bundle-id>", ...], "mode": "set"}`; `mode` is `set` (default, replace), `add` or `remove`.
Response `{"selected": [...], "unknown": [ids that are not registered, ignored], "estimate": {...}}` ([`select.json`](mock/select.json)); `estimate` is the [token forecast](#token-forecast) for the new selection, so the UI can update its chip from this response.
Errors: 400, 401. The selection only narrows what the agent sees; the policy decides. Logged as `select_bundles`.

### POST /api/chat
Request `{"question": "<free text>", "skills": ["bid-strategy"], "mode": "answer"}`; `skills` is optional (missing = all skills; names come from `GET /api/whoami` → `skills`, unknown names → 400). `mode` is optional and defaults to `"answer"` (the short chat answer below). The three offer modes are [`proposal`](#proposal), [`proposal_deck`](#proposal_deck) and [`proposal_explain`](#proposal_explain). Any other `mode` is 400 `bad_request`. `answer` never contains the follow-up section. Synchronous: the agent loop runs several tool calls, typically 10 to 60 seconds, so
show a busy state and use a long client timeout (180 s). The answer is verified server-side: every cited concept ID that
does not exist, is not allowed for the persona, or is not in the selection is replaced by `[citation removed]` in the text.

- `facts` and `recommendation`: the text under the plain labels `Fakten:` and `Empfehlung:` (an older hash heading is still accepted); `null` when the model did not follow the format (then show `answer`). The labels stay in `answer`.
- `answer`: whole answer without the citation-check note.
- `followups`: up to 3 short suggested next questions (plain strings, no IDs), `[]` if the model gave none. The UI shows them as clickable buttons that ask the question.
- `citations`: distinct concept IDs that remain cited, in order of first use (`bundle/concept-id`, what the chips show). Open one with `GET /api/concept/{id}`.
- `citation_check`: `removed` is a **count only** (the removed IDs are never returned, they could be confidential); `note` is the text to display, or `null` when nothing was removed.
- `sources`: number of distinct verified concepts cited (`citations.length`).
- `usage`: tokens summed over all LLM calls of this answer, or `null` if the provider reports none.
- `model`, `elapsed_ms`: informational.

`estimate` is the [token forecast](#token-forecast) made for this question (selection at the time it was asked); show it next to `usage.total_tokens` as "forecast vs actual". Errors: 400 (empty question), 401, 502, 503. Mocks: [`chat.json`](mock/chat.json) (clean) and
[`chat-citation-removed.json`](mock/chat-citation-removed.json) (one citation removed, note set). Numbers in the mocks are samples.
```json
{
  "question": "Which of our offerings cover an ECC-to-S/4HANA move with fixed-price delivery and 24/7 operations afterwards?",
  "answer": "Die gelesenen Concepts belegen ein Angebot für die Umstellung und den späteren Betrieb.\n\nFakten:\n- 3C.RISEPath deckt die Umstellung von ECC auf S/4HANA auf RISE with SAP ab, als Bluefield, Brownfield oder Greenfield; Reifegrad 10, Owner Emeka Oyelaran. `portfolio/sap/items/rise-path`\n- RISEPath wird als Festpreis für standardisierte Wellen mit Abnahmekriterien geliefert und als Aufwand für erste Assessments. `portfolio/sap/items/rise-path`\n- 3C.FixedScope bietet Festpreisverträge mit Meilensteinen, Abnahmekriterien und einem Change-Request-Prozess; Reifegrad 10, Owner Oliver Brennan. `portfolio/commercial-models/items/fixed-scope`\n- 3C.AppRun betreibt SAP- und Web-Anwendungen in mehrjährigen Serviceverträgen; Reifegrad 10, Owner Vikram Choudhary. `portfolio/operations/items/app-run`\n- Ob eine Abdeckung rund um die Uhr gilt, steht in den gelesenen Concepts nicht.\n\nEmpfehlung:\nRISEPath in Festpreis-Wellen anbieten (`portfolio/sap/items/rise-path`), die Transformation über FixedScope vertraglich fassen (`portfolio/commercial-models/items/fixed-scope`) und den Betrieb an AppRun übergeben (`portfolio/operations/items/app-run`). Die Service-Levels mit dem AppRun-Owner klären, bevor eine Abdeckung rund um die Uhr zugesagt wird.\n\nWeiterführende Fragen:\n- Welche Abnahmekriterien gelten für eine Welle?\n- Welches Betriebsmodell passt nach dem Go-live?\n- Welche Service-Levels sind dokumentiert?",
  "facts": "- 3C.RISEPath deckt die Umstellung von ECC auf S/4HANA auf RISE with SAP ab, als Bluefield, Brownfield oder Greenfield; Reifegrad 10, Owner Emeka Oyelaran. `portfolio/sap/items/rise-path`\n- RISEPath wird als Festpreis für standardisierte Wellen mit Abnahmekriterien geliefert und als Aufwand für erste Assessments. `portfolio/sap/items/rise-path`\n- 3C.FixedScope bietet Festpreisverträge mit Meilensteinen, Abnahmekriterien und einem Change-Request-Prozess; Reifegrad 10, Owner Oliver Brennan. `portfolio/commercial-models/items/fixed-scope`\n- 3C.AppRun betreibt SAP- und Web-Anwendungen in mehrjährigen Serviceverträgen; Reifegrad 10, Owner Vikram Choudhary. `portfolio/operations/items/app-run`\n- Ob eine Abdeckung rund um die Uhr gilt, steht in den gelesenen Concepts nicht.",
  "recommendation": "RISEPath in Festpreis-Wellen anbieten (`portfolio/sap/items/rise-path`), die Transformation über FixedScope vertraglich fassen (`portfolio/commercial-models/items/fixed-scope`) und den Betrieb an AppRun übergeben (`portfolio/operations/items/app-run`). Die Service-Levels mit dem AppRun-Owner klären, bevor eine Abdeckung rund um die Uhr zugesagt wird.",
  "followups": [
    "Welche Abnahmekriterien gelten für eine Welle?",
    "Welches Betriebsmodell passt nach dem Go-live?",
    "Welche Service-Levels sind dokumentiert?"
  ],
  "citations": [
    {
      "id": "portfolio/sap/items/rise-path",
      "title": "3C.RISEPath – S/4HANA & RISE Transformation",
      "bundle": "portfolio/sap"
    },
    {
      "id": "portfolio/commercial-models/items/fixed-scope",
      "title": "3C.FixedScope – Fixed Price & Milestone Contracts",
      "bundle": "portfolio/commercial-models"
    },
    {
      "id": "portfolio/operations/items/app-run",
      "title": "3C.AppRun – Application Management Services",
      "bundle": "portfolio/operations"
    }
  ],
  "citation_check": {
    "removed": 0,
    "note": null
  },
  "sources": 3,
  "usage": {
    "prompt_tokens": 20892,
    "completion_tokens": 508,
    "total_tokens": 21400
  },
  "model": "anthropic/claude-sonnet-4.5",
  "elapsed_ms": 18400,
  "estimate": {"tokens_low": 21100, "tokens_high": 32200, "bundles": ["... as in whoami"], "basis": "..."}
}
```

An offer mode uses the same object and adds the fields below. `"answer"` is unchanged and does not add them. Grounding, `verify_citations` and the persona filter are the same path for every mode. The classic UI at `/chat` has three buttons that send these modes: **Angebot**, **Folien**, **Kurz**.

#### proposal
Angebotsvorlage. German plain text in `answer`, no markdown. Each label is on its own line and ends with `:`, in this order: `Einleitung`, `Ziele` (exactly 3, each with how success is measured), `Ansatz`, `Zeitplan`, `Team`, `Investment`, `Unterschriften`, `Anhaenge`. `Zeitplan` rows are `Aktivitaet | Verantwortlich | Start | Ende`. `Investment` rows are `Aufgabe | Satz | Stunden | Preis | Summe`. `Team` uses placeholders `[Name], [Rolle]`. `Unterschriften` is three lines `[Name], [Titel]`. `Anhaenge` is `Anhang A`, `Anhang B`, ... citing concepts. A factual sentence keeps `` `bundle/concept-id` ``. Investment prices and rates are enforced by the prompt only and are not verified: the model is told to copy them from a cited source and otherwise write `nach Absprache`. The token forecast has no hours field; Stunden are `nach Absprache` unless a cited concept states them. `investment_warning` is a string when a line inside the `Investment:` block contains a digit and no `` `bundle/concept-id` `` citation on that same line, and `null` otherwise. A cited number is not checked against the source. `facts` and `recommendation` are `null` when those chat labels are absent. `followups` is `[]` when the model gave none. No `slides` and no `sentences`.

```json
{
  "mode": "proposal",
  "question": "<the question>",
  "answer": "Einleitung:\n<customer, who we are, one-sentence summary> `bundle/concept-id`\n\nZiele:\n<goal 1, how it is measured> `bundle/concept-id`\n<goal 2, how it is measured>\n<goal 3, how it is measured>\n\nAnsatz:\n<approach> `bundle/concept-id`\n\nZeitplan:\nAktivitaet | Verantwortlich | Start | Ende\n<row>\n\nTeam:\n[Name], [Rolle]\n\nInvestment:\nAufgabe | Satz | Stunden | Preis | Summe\n<task> | nach Absprache | nach Absprache | nach Absprache | nach Absprache\n\nUnterschriften:\n[Name], [Titel]\n[Name], [Titel]\n[Name], [Titel]\n\nAnhaenge:\nAnhang A <cited concept> `bundle/concept-id`\nAnhang B <cited concept> `bundle/concept-id`",
  "facts": null,
  "recommendation": null,
  "followups": [],
  "citations": [],
  "citation_check": {"removed": 0, "note": null},
  "sources": 0,
  "usage": null,
  "model": "anthropic/claude-sonnet-4.5",
  "elapsed_ms": 0,
  "estimate": {"tokens_low": 21100, "tokens_high": 32200, "bundles": [], "basis": "..."},
  "investment_warning": null
}
```

#### proposal_deck
Four to six slides for a UI to show one at a time. `slides` is `[{"title": "<plain text>", "bullets": ["<plain text>", ...]}]`, 1 to 4 bullets per slide, German. Slide 1 names the offering company (`Absender:` / `Firma:` / `Company:` / `Sender:` in the proposal template, otherwise the env var `RADJ_OFFER_COMPANY`, otherwise `Radj`). The last slide title is `Investment` and states the next step. Prices there are also enforced by the prompt only and are not verified; otherwise the text says `nach Absprache`. Citations inside bullets use the same `` `bundle/concept-id` `` form and go through `verify_citations` before parsing. If the model JSON is invalid, the server derives slides from lines `Folie 1: <title>` / `Slide 1: <title>`. If that also fails, `slides` is `null` and `slides_error` is a short string. The handler does not crash.

```json
{
  "mode": "proposal_deck",
  "question": "<the question>",
  "answer": "<verified model text the slides were read from>",
  "facts": null,
  "recommendation": null,
  "followups": [],
  "citations": [],
  "citation_check": {"removed": 0, "note": null},
  "sources": 0,
  "usage": null,
  "model": "anthropic/claude-sonnet-4.5",
  "elapsed_ms": 0,
  "estimate": {"tokens_low": 21100, "tokens_high": 32200, "bundles": [], "basis": "..."},
  "slides": [
    {"title": "Radj", "bullets": ["<offering> `bundle/concept-id`"]},
    {"title": "<title>", "bullets": ["<bullet>"]},
    {"title": "<title>", "bullets": ["<bullet>"]},
    {"title": "Investment", "bullets": ["nach Absprache. <next step>"]}
  ],
  "slides_error": null
}
```

#### proposal_explain
Three to five very short German sentences in `answer` (plain text, no labels). A factual sentence ends with `` `bundle/concept-id` ``. `sentences` is those sentences as a list. A count outside 3 to 5 still returns `sentences` and sets `explain_error`; an unreadable reply sets `sentences` to `null` and `explain_error` to a short string.

```json
{
  "mode": "proposal_explain",
  "question": "<the question>",
  "answer": "Erster Satz `bundle/concept-id`. Zweiter Satz. Dritter Satz.",
  "facts": null,
  "recommendation": null,
  "followups": [],
  "citations": [],
  "citation_check": {"removed": 0, "note": null},
  "sources": 0,
  "usage": null,
  "model": "anthropic/claude-sonnet-4.5",
  "elapsed_ms": 0,
  "estimate": {"tokens_low": 21100, "tokens_high": 32200, "bundles": [], "basis": "..."},
  "sentences": [
    "Erster Satz `bundle/concept-id`.",
    "Zweiter Satz.",
    "Dritter Satz."
  ],
  "explain_error": null
}
```

### GET /api/concept/{bundle}/{concept-id}
The ID is the one in `citations` (path without `.md`, slashes stay slashes; a `#anchor` suffix is ignored). Body and
metadata are redacted exactly as for the agent (links and sources pointing at restricted concepts are replaced). `links`
and `backlinks` contain only concepts the persona may see within the selection. Errors: 401, 403 `bundle_not_selected`,
404 `not_found` (same for missing and forbidden). Every read is logged. Mock: [`concept.json`](mock/concept.json).
```json
{
  "id": "portfolio/sap/items/rise-path",
  "title": "3C.RISEPath – S/4HANA & RISE Transformation",
  "bundle": "portfolio/sap",
  "type": "Portfolio Item",
  "description": "End-to-end ECC-to-S/4HANA transformation with RISE with SAP, delivered through a standardized Bluefield, Brownfield or Greenfield method from assessment to stabilization after go-live.",
  "sensitivity": "internal",
  "metadata": {
    "brand": "3C.RISEPath",
    "maturity": 10,
    "owner": "Emeka Oyelaran",
    "status": "stable",
    "…": "free-form frontmatter"
  },
  "body": "# Summary\n\n3C.RISEPath moves SAP ECC landscapes to S/4HANA o…",
  "links": [
    {
      "id": "portfolio/sap/overview/portfolio-overview",
      "title": "3C.SAP Portfolio Overview",
      "bundle": "portfolio/sap"
    }
  ],
  "backlinks": [
    {
      "id": "portfolio/sap/items/rise-path-use-cases",
      "title": "3C.RISEPath – Typical Use Cases",
      "bundle": "portfolio/sap"
    }
  ]
}
```

### GET /api/log
Access log of the **current session** (the same session the agent and chat write to), newest first, `limit` 1 to 500
(default 100). `concept` is `null` for denied entries, and the `reason` of a denied entry is the generic
`Not found, or not accessible with your access rights.` (or `... is not selected`), so the log does not tell a missing
concept from a forbidden one. Allowed entries carry the policy rule text. Mock: [`log.json`](mock/log.json). Errors: 401.
```json
{
  "session": "claudia-135151-f57a",
  "entries": [
    {
      "ts": "2026-12-05T13:51:53",
      "tool": "read_concept",
      "concept": "portfolio/operations/items/app-run",
      "decision": "allowed",
      "reason": "Portfolios describe what 3C sells and are open to all 3C employees."
    },
    {
      "ts": "2026-12-05T13:51:53",
      "tool": "read_concept",
      "concept": "portfolio/commercial-models/items/fixed-scope",
      "decision": "allowed",
      "reason": "Portfolios describe what 3C sells and are open to all 3C employees."
    },
    {
      "ts": "2026-12-05T13:51:53",
      "tool": "read_concept",
      "concept": "portfolio/sap/items/rise-path",
      "decision": "allowed",
      "reason": "Portfolios describe what 3C sells and are open to all 3C employees."
    }
  ]
}
```

### POST /api/session/new
Starts a new log session for the persona (agent and UI both continue in it). Response `{"session": "<id>"}` ([`session-new.json`](mock/session-new.json)).

## Token forecast

Before the user asks, the UI can show "approx. X tokens (low-high) for this question". There is no extra endpoint: the same
object is in `GET /api/whoami` (current selection), in the `POST /api/select` response (new selection) and in the
`POST /api/chat` response (the forecast for that question, to compare with `usage.total_tokens`).
All numbers in this document and in `docs/mock/*.json` are illustrative example values, regenerated from the live server by `python solution/platform/gen_mocks.py`; clients must not rely on them. Shape (`estimate`, see [`whoami.json`](mock/whoami.json)): `tokens_low`, `tokens_high` (integers, rounded to 100),
`bundles` (`[{"id", "tokens"}]`: text of that selected bundle the persona may read, chars/4), `basis` (one human-readable sentence).

How it is computed (`solution/platform/estimate.py`, all chars/4): the fixed prompt that `chat.py` sends on every step
(system prompt + skills + tool list) plus the readable text of the selected bundles, capped by the retrieval/loop limits of
`chat.py` (`MAX_STEPS` x `MAX_TOOL_CHARS`), calibrated on two measured runs (claude-sonnet-4.5, persona Delphine, all bundles):
21,066 tokens for a narrow question, 72,289 tokens for a broad one. With no bundle selected, low = high = the fixed prompt.
It is a forecast, not a guarantee; the real value depends on the model and on how many tool calls it makes.

Access rule: only concepts that `check()` allows for the persona (and that are selected) are counted. Denied content is never an
input, so the value is identical to the case where it did not exist (no existence oracle), and the estimate writes nothing to
the access log. `bundles[].tokens` can differ between personas only for bundles where their policy rights differ, which the
catalog (`access`, `concepts_visible`) already shows.

## Shipping the Lovable build

`server.py` serves `solution/web/` at `/` if `solution/web/index.html` exists when the server starts; otherwise it behaves as
before (classic UI at `/`). With a web build present the classic UI moves to `/classic`.

1. In the Lovable project: export / sync to GitHub, then `npm install && npm run build` (Vite: output in `dist/`).
   The build must use relative asset paths (`base: "./"` in `vite.config.ts`) and no client-side routes (see `lovable-prompt.md`).
2. Copy the build output into the repo (replace old content):
   ```
   rm -rf solution/web && mkdir solution/web && cp -r <lovable-project>/dist/* solution/web/
   ```
   (PowerShell: `Remove-Item -Recurse -Force solution\web; Copy-Item -Recurse <project>\dist solution\web`)
3. Restart `python solution/platform/server.py`; open http://localhost:8000/. Set the app's base URL to the empty string or
   `http://localhost:8000` and switch mock mode off. No CORS needed on the same origin.
4. Only files under `solution/web/` are served (no directory traversal; `/api`, `/mcp`, `/classic` and the other server routes take precedence).

Local development of the UI against the real backend (cross-origin):
`RADJ_CORS_ORIGIN=http://localhost:5173 python solution/platform/server.py`, base URL `http://localhost:8000`, Bearer token.
