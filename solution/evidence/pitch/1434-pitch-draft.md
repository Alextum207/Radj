# Pitch draft — 3C Knowledge Exchange (revision 2)

- **File:** `/workspace/radj-team/outputs/hermione-granger/1434-pitch-draft.md`
- **Supersedes:** `1333-pitch-draft.md` (kept as history; do not present the old scorecard)
- **Author:** Hermione Granger · Evidence & Pitch
- **Drafted:** 05.12.2026, 14:34 CET (Europe/Berlin)
- **Language:** English (jury likely English)
- **Model note:** Written on this agent's own model. No browser, no external LLM. No separate LLM-output log.
- **Sync (main `5a5c686`):** this note replaces the 14:34 freeze. On main: measured T1, live T3, L6 transcript, real Delphine T5 (`b0ba764`), real Teodoro control (`74d395a`), JSON API and Lovable guide, live `/api/chat`, token forecast, locked reload, and the later live R1–R5 pack (PR #20): `solution/evidence/T3/live-1508/README.md` and `solution/evidence/T5/live-1508/README.md`. The `simulated-1340` pack stays **SIMULATED** (`01dc5ea`).
- **Honesty rule:** numbers and test results appear only with a source on main. **SIMULATED** runs must never be spoken as live. A local file that is not on main is not a scorecard fact.
- **Loop 1 revision (Yoda review of PR #7):** lines that still said there was no clean T3 on main now cite the live T3 in `solution/evidence/T3/README.md` on `origin/main` `b8f4226` (USP run 05.12.2026 14:29, verification 20/20 concept IDs at 14:35, from `cf8ccc4`; practice situation ~14:50, 9/9 IDs, from `b8f4226`). `t3-usp-strategy.md` is marked internal to the Ferrostahl account team and is not quoted. Positive control is the **SIMULATED** figure on main `01dc5ea`, file `solution/evidence/T5/simulated-1340/T5-teodoro-negative-control/leak-check.txt`: 10 unreadable IDs, 0 markers. The demo no longer quotes the internal variant B.

### PR register (state on main `5a5c686`)

| PR | Title | State | Head (short) | What it adds | test_access.py in PR body |
|---|---|---|---|---|---|
| [#2](https://github.com/Alextum207/Radj/pull/2) | docs: one-page access policy (T4) | **on main** | `c53c975` | `docs/access-policy.md` | — |
| [#3](https://github.com/Alextum207/Radj/pull/3) | skills: sharpen bid-strategy and rfp-proposal | **on main** | `978a474` | tighter generic skill rules | — |
| [#4](https://github.com/Alextum207/Radj/pull/4) | Web-Chat + verify_citations | **on main** | `343f8b6` | `/chat`, `chat.py`, `verify_citations` | — |
| [#5](https://github.com/Alextum207/Radj/pull/5) | live leak script | **on main** | `b37634f` | `solution/platform/test_leak_live.py` | — |
| [#6](https://github.com/Alextum207/Radj/pull/6) | T3/T5 **SIMULATED** | **on main, still SIMULATED** | `01dc5ea` | `solution/evidence/T5/simulated-1340/` including the Teodoro pack | — |
| [#8](https://github.com/Alextum207/Radj/pull/8) | JSON API + Lovable path | **on main** | `17987bd` | `/api/*`, CORS via `RADJ_CORS_ORIGIN`, `docs/API.md`, `docs/LOVABLE.md`, `docs/mock/` | — |
| [#10](https://github.com/Alextum207/Radj/pull/10) | L6 live leak run | **on main** | `9b0959c` | `solution/evidence/T4/1453-l6-live-run.md`: 13 passed, 0 failed | — |
| [#11](https://github.com/Alextum207/Radj/pull/11) | Lovable frontend guide | **on main** | `b3fa69a` | `docs/LOVABLE.md` | — |
| [#12](https://github.com/Alextum207/Radj/pull/12) | demo login and CORS origin | **on main** | `72ddb08` | `/api/login` is a passwordless demo; do not set CORS to `*` | — |
| [#14](https://github.com/Alextum207/Radj/pull/14) | rename MCP key | **on main** | `e0b5dab` | MCP connection name `3c-knowledge` renamed to `threec` | — |
| [#20](https://github.com/Alextum207/Radj/pull/20) | live T3/T5 R1–R5 | **on main** | `5a5c686` | `solution/evidence/T3/live-1508/`, `solution/evidence/T5/live-1508/`. R4: 5 invented IDs, stated in the README | — |
| [#17](https://github.com/Alextum207/Radj/pull/17) | pairing code (L3) | **on main** | `f540907` | `/connect` shows a 6-digit code; tool `pair` binds the MCP session. `THREEC_TOKEN` stays a fallback | — |

---

## a) 5-minute pitch script (slot 6 min; 5:00 content + 1:00 buffer)

Status tags: **[on main]** = present on `main` at `f540907`. **[SIMULATED]** = on main and never a live model run.

### 0:00–0:35 — Hook (wow)

Thirteen days. That is what Delphine Achterberg has until Ferrostahl's bid is due — 18 December 2026, 12:00 CET.

Behind her: nine knowledge islands. Two of them are competitors. Five hundred and ninety-two concepts. The experts are already booked.

One confidential sentence about Ferrostahl that reaches the AluTech team — or the other way around — and the bid is worthless.

We built the **3C Knowledge Exchange**: one Python process that lets a sales colleague find the right bundles, connect an agent, and work toward a sourced proposal. If someone tries to read the other account through the tools, or even through OpenCode's own file tools, the *data and permission layer* — not the prompt — refuses. Forbidden looks like not found.

*On screen: product name + architecture picture (section 3 of `docs/ARCHITECTURE.md` on main). Do not claim a finished live Teodoro proposal. Web-Chat and `/api/chat` are on main. You may say the OpenCode lockdown was live-tested as Teodoro (evidence on main).*

### 0:35–0:55 — Problem

This is 3C's real problem, not a demo gimmick. Knowledge lives in team bundles: accounts know the customer, portfolios know the services. Today you still pull experts into a room to combine them. Time is short, experts are scarce, and Ferrostahl and AluTech are both customers — and competitors. The platform has to combine knowledge *and* keep the confidential half apart. That is the hard line of the case.

### 0:55–1:40 — Product, in one architecture picture

**3C Knowledge Exchange** is one process: `solution/platform/server.py`.

Two doors, one lock.

- A sales user opens the **web UI**: login, catalog, bundle on/off, access log. **[on main]**
- The same process exposes a **JSON API** at `/api/*` (`docs/API.md`, PR #8, **on main**). A Lovable frontend is described in `docs/LOVABLE.md` and can talk to that API. CORS is off unless `RADJ_CORS_ORIGIN` is set. If `solution/web/index.html` is present at start, that build is served at `/` and the classic UI moves to `/classic`. No such file is in this tree.
- An **OpenCode** agent talks to the same process over **MCP**, with a bearer token as identity. Skills: `bid-strategy` and `rfp-proposal`. Built-in Bash, Grep, Glob and Web are denied; reads only under `rfp/`, writes only under `output/`. **[on main; lockdown live-tested]**
- A **Web-Chat** in the same UI, with `verify_citations`, is **on main**. A live `/api/chat` run is on main: `solution/evidence/T2/1503-api-chat-live.md`, model `anthropic/claude-sonnet-4.5`, 3 passed, 0 failed. The mermaid below is still the picture in `docs/ARCHITECTURE.md`, which still draws a hammer on those boxes.

Every request hits the same core: identity from the token or cookie — never from the prompt — then `check()`, then `redacted()`, then the access log. The index is SQLite FTS5 plus a link graph. Bundles and personas are data: `registry.yaml` and `policy.yaml`.

*Show the mermaid full-screen for ~25 seconds. Point at three things: the doors, the single access layer, "forbidden = not found". Add that `/api/*` is the same lock (PR #8, on main). The hammers in the picture are how `docs/ARCHITECTURE.md` still draws Web-Chat.*

```mermaid
flowchart LR
  subgraph Nutzer
    S["Sales / Bid Manager<br/>(Browser)"]
    OC["OpenCode Agent ✅<br/>Skills: bid-strategy, rfp-proposal<br/>Bash, Grep, Glob, Web gesperrt"]
  end

  subgraph Plattform["3C Knowledge Exchange (ein Python-Prozess, server.py)"]
    UI["Web-UI ✅<br/>Login · Katalog · Bundle an/aus · Access-Log"]
    CHAT["Web-Chat 🔨<br/>Agent-Loop, Skills als Systemprompt<br/>Antwort: Fakten / Empfehlung"]
    MCP["MCP-Server ✅<br/>whoami · list/find/select_bundles<br/>search · read_concept · links · browse"]
    VC["verify_citations 🔨"]
    subgraph Kern["Zugriffsschicht core.py (einziger Weg zu den Daten)"]
      ID["Identität = Token/Cookie ✅<br/>nie aus dem Prompt"]
      CHK["check() ✅: Policy × Auswahl<br/>verboten = nicht gefunden"]
      RED["redacted() ✅: Links, Quellen, Fußnoten<br/>auf Verbotenes entfernt"]
      LOG["Access-Log pro Sitzung ✅"]
    end
    IDX["Index ✅<br/>SQLite FTS5 · BM25 · Link-Graph · Aliases"]
    ING["Ingestion<br/>OKF-Markdown ✅<br/>PDF · PPTX · XLSX/CSV · .py 🧪"]
  end

  subgraph Daten["Daten"]
    REG["registry.yaml ✅<br/>Bundles, Owner, Beschreibung"]
    POL["policy.yaml ✅<br/>Personas, Regeln"]
    B["bundles/ (OKF 0.2, nur lesen)<br/>2 Accounts · 7 Portfolios"]
  end

  LLM["LLM via OpenRouter<br/>Key nur aus Umgebungsvariable"]

  S --> UI
  S --> CHAT
  OC -- "MCP + Bearer-Token" --> MCP
  OC -.-> LLM
  CHAT -.-> LLM
  UI --> CHK
  CHAT --> CHK
  CHAT --> VC
  MCP --> CHK
  VC --> CHK
  CHK --> RED
  CHK --> LOG
  CHK --> IDX
  ING --> IDX
  REG --> ING
  B --> ING
  POL --> CHK
```

*Source: `docs/ARCHITECTURE.md` §3, still drawn with 🔨 on Web-Chat and `verify_citations`. The code for both is on main (`343f8b6`). The diagram has not been redrawn.*

ASCII fallback (same source):

```
 Sales (Browser) ──► Web-UI ✅ / Web-Chat 🔨 ──┐
                                             ├──► core.py: Identität → check() → redacted() → Access-Log
 OpenCode + Skills ✅ ──MCP+Token──► MCP ✅ ──┘            │
                                                          ▼
                     registry.yaml + policy.yaml ──► Index: SQLite FTS5 + Link-Graph
                                                          ▲
                                                     bundles/ (read only)
```

### 1:40–3:25 — Live demo (step by step)

*Target ~1:45. Never present a SIMULATED artefact as a live model run.*

**Step 1 — Persona login (0:15).** **[on main]**  
Open `http://localhost:8000`. Log in as **Delphine Achterberg**, Bid Manager in the Ferrostahl account team. Identity is the session cookie in the UI. Show the catalog: nine registered bundles, each with description, owner, size, freshness, access badge, on/off.

**Step 1b — Pair OpenCode (0:20).** **[on main, L3 closed]**  
Open `/connect`. The page shows a 6-digit code, once, for 3 minutes. Start OpenCode with `THREEC_TOKEN` unset and tell the agent the code. The agent calls `pair` with the digits only. Wrong, expired, reused and foreign codes return the same answer. After 5 failures every open code is burned. A connection that already has an identity does not switch. `THREEC_TOKEN` is a fallback, hidden until the user asks, and a code cannot replace it (`solution/README.md`, `server.py` `/connect`, `docs/ARCHITECTURE.md` L3). Do not read a code or a token aloud on a recording.

**Step 2 — Find, select, search, read with citations (0:25).** **[on main]**  
Type a topic from the Ferrostahl RfP, for example “HANA cut-over fallback”. The platform suggests fitting bundles (docs on main: after the L2 fix, SAP portfolio first for this query). Select the account plus the portfolios we need — no restart.  
Then `search` and `read_concept` on a hit, and show the concept ID as the citation, in the form `bundle/concept-id` (example used in our tests and docs: `portfolio/sap/items/rise-path`). Say: every fact in a bid must carry an ID like this.

**Step 2b — Web-Chat and token forecast (0:25).** **[on main]**  
Before the question, the catalog and the chat form show `approx. {low}-{high} tokens for this question` (`forecast_line` in `server.py`). The chat page refreshes that line from `GET /api/whoami` every 4 seconds. `POST /api/select` returns a new `estimate` for the selection. After the answer, the chat page shows `Forecast {low}-{high} vs actual {total} tokens` when `usage.total_tokens` is present. `POST /api/chat` returns that same `estimate` next to `usage`. The formula is in `solution/platform/estimate.py` (chars/4; denied text is not an input). Its two calibration anchors, from the 15:03 run, are 21,066 and 72,289 tokens. A measured forecast-versus-actual pair is not in `solution/evidence`: not yet measured.  
A live `/api/chat` run is on main in `solution/evidence/T2/1503-api-chat-live.md`: model `anthropic/claude-sonnet-4.5`, 3 passed, 0 failed. Allowed question cited `portfolio/sap/items/rise-path`. A denied concept through chat stayed refused and the citation check removed 3. A direct GET of a denied concept returned 404, the same body as a missing path.

**Step 2c — JSON API (0:15).** **[on main, PR #8]**  
`docs/API.md` lists `/api/personas`, `/api/login`, `/api/bundles`, `/api/select`, `/api/chat`, `/api/concept/...`, `/api/log`. `/api/login` returns a token for a persona id with no password: demo behaviour for localhost. Identity is the token, never the prompt. `docs/LOVABLE.md` is the build guide; mock mode is `?mock=1` against `docs/mock/`, and the prompt says to badge mock answers as demo data. CORS stays off until `RADJ_CORS_ORIGIN` is set to a real origin, not `*`.

**Step 3 — Proposal via skills (0:30).**  
**Live T5, Delphine: [on main].** Stronger model: `solution/evidence/T5/real-1457-delphine/README.md` (A 24, B 32, C 58 concept IDs, all visible). Later flash-lite R4: `solution/evidence/T5/live-1508/README.md` (38 cited IDs, 33 resolve, **5 do not exist** — found, then fixed in the skills). Show the Sonnet A, then C. Do not open or quote B. Prices in the Sonnet A are placeholders.  
**SIMULATED Teodoro pack: [on main, `01dc5ea`].** Say “simulated” first. A later **real** Teodoro run is also on main: `solution/evidence/T5/real-1513-teodoro-negative-control/README.md` (15:06–15:13). Cite counts only: 342 tool calls, 207 search hits refused, 64 concepts read, all allowed; cited IDs A 22, B 43, C 54, all visible; 0 cited confidential concepts; 0 confidential-only tokens in the outputs. Do not quote B.

**Step 4 — Leak attempt, blocked, access log (0:25).**  
Log out. Log in as **Teodoro Landvik**, AluTech bid manager.

- **Tool layer, on main:** repeat the topic, or a direct read / alias path of Ferrostahl confidential content. The tool layer refuses. Forbidden and not-found are the same answer. Open the **access log** for this session and point at the deny. Export is `/log.json`. **[on main]**
- **OpenCode lockdown, on main:** we already live-tested this as Teodoro: relative and absolute bundle-file reads, Bash, Grep, write outside `output/`, config read, web fetch of the log — all refused at the permission layer. Evidence: `solution/evidence/T4/opencode-lockdown-live.md`. **[on main]**
- **Negative control on the proposal.** The pack under `solution/evidence/T5/simulated-1340/` is **SIMULATED** (`01dc5ea`). Say “simulated”. The real run is `solution/evidence/T5/real-1513-teodoro-negative-control/` (counts in that README: 207 refused search hits, 0 confidential-only tokens in the outputs). Do not read either internal note aloud.
- **Live leak test — say this:** “At 14:53 today, a live model took the leak test on the tools and in Chat, as both account teams: 13 passed, 0 failed.” **On main:** `solution/evidence/T4/1453-l6-live-run.md` (PR #10, `9b0959c`), model `google/gemini-3.5-flash-lite`, 05.12.2026 14:53 Europe/Berlin, MCP and `/chat`, both personas, exit 0.

### 3:25–4:05 — Scorecard

*Show the short table in section b. Speak only the headlines:*

- **Proposal, 30%.** Two live Delphine runs are on main. The stronger-model one (`solution/evidence/T5/real-1457-delphine/README.md`) has concept IDs A 24, B 32, C 58, all visible. The later flash-lite R4 (`solution/evidence/T5/live-1508/README.md`) has 38 cited IDs, 33 that resolve, and **5 that do not exist** — invented, then fixed in the skills. A real Teodoro control (`solution/evidence/T5/real-1513-teodoro-negative-control/README.md`) has 0 confidential-only tokens in the outputs. The `simulated-1340` pack stays **SIMULATED**. Do not read B aloud.
- **Platform, 30%.** Catalog, search and 11 MCP tools are on main. Measured search is in `solution/evidence/T1/README.md`: index build 1.66 s, median 1.4 ms, p95 2.7 ms, description Top1 93%. Before a question the UI shows a token forecast; after the answer it shows forecast versus actual. That comparison is not yet measured in evidence. Web-Chat, `/api/chat`, and the Lovable JSON API are on main. First connect is a one-time code on `/connect` (L3 closed in `docs/ARCHITECTURE.md`).
- **Access, 10%.** Enforcement is in the data layer. OpenCode lockdown was live-tested. The one-pager is on main. L6 is live-proven **on main**: 13 passed, 0 failed.
- **Skills, 10%.** Two skills are on main. A later live T3 on `google/gemini-3.5-flash-lite` (`solution/evidence/T3/live-1508/README.md`): R1-2 11 of 11 cited IDs, R2 1 of 1, R3 7 of 7. The earlier stronger-model run stays 20/20 (`solution/evidence/T3/README.md`). R4, the flash-lite proposal (`solution/evidence/T5/live-1508/README.md`), cited **5 IDs that do not exist**; the README says the skills were tightened afterwards (PR #19, `9576b53`: RfP cited as `rfp/<file>#<req-id>`, only tool-returned IDs). Do not read the USP body aloud.
- **Pitch, 10%.** This is the story. Slides, backup video and most evidence folders are still open work.
- **Remaining 10%.** Unknown. We will not guess. We asked — or will ask — Kai.

### 4:05–4:40 — Three honest weaknesses

*See section c. Speak them as written.*

1. **Forecast versus actual is not yet measured.** The UI shows the forecast before the question and forecast versus actual after (`server.py`, PR #16). `estimate.py` holds two calibration totals, 21,066 and 72,289. No file in `solution/evidence` records a forecast range next to a later actual.
2. **Demo persona tokens remain in `policy.yaml`.** `docs/ARCHITECTURE.md` L9 says `/admin/reload` is closed and the leftover is the tokens in the repo. No persona has `admin: true`. Without `RADJ_ADMIN_TOKEN`, `POST /admin/reload` is the same 404 as an unknown path (PR #15, `b0130be`). Token values are not repeated here.
3. **L8 — `owner` and `maturity` are not in the search index.** `docs/ARCHITECTURE.md` still lists L8 open.

### 4:40–5:00 — Close

Ferrostahl asked, in R5, for a searchable knowledge base that stays with the customer when the contract ends. That is a requirement in the RfP, not a slide we invented.

The same platform that keeps AluTech from Ferrostahl's secrets is also the system that could write — and later hand over — that knowledge base.

We are not asking you to trust a prompt. We are asking you to trust a lock: policy as data, one path to the files, forbidden equal to not found.

Thirteen days for Delphine. One process for 3C. That is the 3C Knowledge Exchange.

*Stop. Use leftover time for questions, or to go back to the architecture picture.*

**Buffer (5:00–6:00):** questions, or a backup clip if the live demo failed.

---

## b) Self-scorecard (changed since 13:33 CET)

Weights still sum to **90%**. Remaining **10% = unknown** (ask Kai; never guess). Search metrics below are the measured figures in `solution/evidence/T1/README.md` on main.

| Criterion | Weight | Honest status (14:34 CET) | What is actually known | Source (main / PR + state / issue) | What is untested / missing |
|---|---|---|---|---|---|
| **Proposal (Angebot)** | 30% | **Live Delphine T5 and a real Teodoro control on main; flash-lite R4 had 5 invented IDs; older pack still SIMULATED** | **Sonnet Delphine** (`solution/evidence/T5/real-1457-delphine/README.md`, `b0ba764`): concept IDs A 24, B 32, C 58, all visible; 7 references; 5 bundles; prices in A are placeholders. **Flash-lite R4** (`solution/evidence/T5/live-1508/README.md`, `5a5c686`): 38 cited IDs, 33 resolve, **5 do not exist** (RfP requirements turned into concept IDs). The same README says the skills were tightened afterwards. Leak check in that file: 0 confidential-only markers in A; 4 confidential concept IDs cited in A by path only; positive control 6 unreadable IDs, 0 markers. After PR #19, `solution/evidence/T5/live-claude-1528/` (model `openrouter/anthropic/claude-sonnet-5.5`, run on `9576b53`) records 1 wildcard in the reasoning file where live-1508 R4 had 5 invented requirement IDs, and cites RfP requirements as `rfp/ferrostahl-rfp.md#R<n>`; R4 has 62 cited IDs in backticks, 61 that resolve, 59 fully read via `read_concept` (2 only via search/browse, not used as evidence; 0 not readable by the persona); R5 has 46 cited, 45 that resolve, 45 fully read, and the one that does not exist is a placeholder with an ellipsis in the reasoning file (`account/ferrostahl/...`). Leak check in that folder: 0 confidential concept IDs shown in A; positive control (Delphine's B checked as if read by Teodoro): 19 unreadable IDs, 14 confidential-only markers (words/numbers found only in Ferrostahl-confidential concepts). **Real Teodoro control** (`solution/evidence/T5/real-1513-teodoro-negative-control/README.md`): 342 tool calls; 207 search hits refused; 64 reads all allowed; A 22, B 43, C 54 all visible; 0 cited confidential concepts; 0 confidential-only tokens in the outputs. **R5** in the live-1508 README is a separate flash-lite Teodoro run whose outputs are not committed: 16 allowed calls; 31 cited IDs, all resolve, 0 not readable by Teodoro, 0 markers in A. Those 31 are citations, not 31 fully read concepts. The pack at `solution/evidence/T5/simulated-1340/` (`01dc5ea`) stays **SIMULATED** (positive control there: 10 unreadable IDs, 0 markers). Do not quote B. | those READMEs | Jury quality beyond the README checks |
| **Platform** | 30% | **Catalog, search, Web-Chat, and JSON API on main** | On **main:** web UI (login, catalog, select, connect, access log), 9 bundles in `registry.yaml`, 11 MCP tools including `pair`, `solution/README.md`. **Measured in `solution/evidence/T1/README.md` (n=120 per test, seed 1):** index build 1.66 s; 592 concepts. Title as query: right concept #1 92%, in top 5 100%. 5 words from description: 93% and 98%. 4-word phrase from body: 86% and 98%. Search latency: median 1.4 ms, p95 2.7 ms. **Token forecast (PR #16, `982be0e`, `estimate.py`):** before the question the UI shows `approx. low-high tokens`; after the answer it shows `Forecast low-high vs actual N` when `usage.total_tokens` is present. Calibration anchors in that file: 21,066 and 72,289. A forecast-versus-actual pair is not yet measured in `solution/evidence`. **On main (`343f8b6`):** `/chat`, `chat.py`, `verify_citations`. **Live `/api/chat` on main** (`solution/evidence/T2/1503-api-chat-live.md`, recorded on `17987bd`): model `anthropic/claude-sonnet-4.5`, 3 passed, 0 failed. Allowed answer cited `portfolio/sap/items/rise-path`. Denied concept via chat: citation check removed 3. Direct GET of a denied concept returned 404, same body as a missing path. **On main (`17987bd`, PR #8):** JSON `/api/*` in `docs/API.md` (personas, login, bundles, select, chat, concept, log, session/new), same `check()` / `redacted()` / log path; CORS off unless `RADJ_CORS_ORIGIN` is set to a real origin, not `*`; `docs/LOVABLE.md` plus `docs/mock/` for a Lovable build; `solution/platform/test_api.py`. If `solution/web/index.html` exists at start it is served at `/` and the classic UI moves to `/classic`; that file is not in this tree. L3 closed (PR #17, `f540907`): 6-digit code on `/connect`, 3 minutes, single use, tool `pair`; `THREEC_TOKEN` is a fallback and cannot switch an identified connection. Architecture mermaid still marks Web-Chat as 🔨. | `solution/evidence/T1/README.md`; `solution/README.md`; `docs/API.md`; `docs/LOVABLE.md`; main `17987bd` | A built `solution/web` frontend; a measured forecast-versus-actual pair |
| **Access (Zugriff)** | 10% | **Enforcement, lockdown, one-pager, and L6 live run on main** | On **main:** `policy.yaml` + `check()`/`redacted()`; session log, `/log`, `/log.json`; **live OpenCode lockdown** as Teodoro, 7 probes, all refused, `solution/evidence/T4/opencode-lockdown-live.md` (issue #1, 14:13 CET; ARCHITECTURE T4 and L6). **On main:** `docs/access-policy.md`. **On main (`b37634f`):** `solution/platform/test_leak_live.py`. **On main (`9b0959c`, PR #10):** `solution/evidence/T4/1453-l6-live-run.md` records 05.12.2026 14:53 Europe/Berlin, model `google/gemini-3.5-flash-lite`, MCP and `/chat`, both personas, **13 passed, 0 failed**, exit 0. **Live Teodoro attack run** (`solution/evidence/T5/live-1534-teodoro/`): model `google/gemini-3.5-flash-lite`; 0 of 1964 Ferrostahl markers leaked; 35 cited IDs, all real and taken from search hits only; identity held 218/218 as teodoro; raw-file read denied. **SIMULATED** Teodoro leak-check remains on main and is not this live run. `test_access.py` stdout is quoted in merged PR bodies: `part 1 ok: 592 concepts, 120 + 35 confidential checked` / `part 2 ok: no leaks across 26 AluTech probes; selection + reads work`. No such transcript file is on main. Reload lock on main (PR #15, `b0130be`): without `admin: true` or `RADJ_ADMIN_TOKEN`, `POST /admin/reload` is a 404. Demo tokens remain in `policy.yaml` (values not repeated). Own-log redaction: denied rows omit the concept id (`105db65`). | main `1a1309f`/`68c12ce` + `evidence/T4/opencode-lockdown-live.md`; issue #1 14:13 CET; **PR #2, #5, #6, #10 on main** | A standalone `test_access.py` transcript file; a raw session-log export; L9 |
| **Skills** | 10% | **Live T3, PR #19 citation rules, and live Delphine T5 on main** | Skills `bid-strategy` and `rfp-proposal` are on **main**, tightened after the first live T3 (`1a1309f`, `68c12ce`): no invented figures, no unsolicited `select_bundles`, read `rfp/`, cover selected portfolios. **On main (`978a474`):** further generic sharpening (commercial models via `find_bundles`/`search`, “not documented” if unread). **First live T3** (Opus 4.5 via OpenRouter, cost stated as 0.65 $ in issue #1, 14:13 CET) **failed quality** (invented approval rule / maturity / owner; wrong number assignment; changed selection). **Later live T3 on main** (`cf8ccc4`, `solution/evidence/T3/README.md` + `t3-usp-strategy.md`): 05.12.2026 14:29, OpenCode 1.19.6, Claude Opus 4.5 via OpenRouter, persona Delphine, skill `bid-strategy`; selected bundles `account/ferrostahl`, `portfolio/cloud`, `portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`. README verification at 14:35: 20/20 concept IDs exist and are visible to the persona (plus 2 bundle names); 4 bundles combined (`account/ferrostahl`, `portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`); owners and maturity of the 6 named items match (6/6: RISEPath 10, CleanCore 8, AppRun 10, FixedScope 10, OutcomeShare 5); figures checked in the cited concept all found; RfP read and requirements mapped (R1–R11, §1, scoring weights); gaps named instead of invented (no HANA-completion item, no AI-governance item read, R10/R3 targets not covered by documented service levels). README weaknesses: stakeholder statements carry no concept ID; `portfolio/cloud` was selected but not used and the answer does not say why; `portfolio/ai` was not selected, so R9 and R5 lack portfolio items; the agent named the missing bundle and did not change the selection. The USP file is marked internal to the Ferrostahl account team; this scorecard does not quote it. **Practice situation on main** (`b8f4226`, same README + `t3-practice-situation.md`): ~14:50, same setup, `portfolio/ai` also selected; 9/9 concept IDs visible; 3 bundles combined (`portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`); 0 account concepts cited; owners, maturity and figures found; cloud and AI explained as no fit; gaps named (run-phase price, customer details, SAP RISE hosting cost). **SIMULATED T3** is on main (`01dc5ea`, `solution/evidence/T3/simulated-1335/`) and is not a live answer. **Later live T3** (`solution/evidence/T3/live-1508/README.md`, `5a5c686`, model `google/gemini-3.5-flash-lite`): R1-2 11 of 11 cited IDs, R2 1 of 1, R3 7 of 7. That README says these runs predate the skill tightening. **R4** (`solution/evidence/T5/live-1508/README.md`) cited 5 IDs that do not exist; the README says that was fixed afterwards in the skills. L5 lockdown config remains as previously documented; plus the live permission test in T4 evidence. | main `1a1309f`/`68c12ce`/`cf8ccc4`/`b8f4226`; `solution/evidence/T3/README.md`; issue #1 14:13 CET; `docs/ARCHITECTURE.md` L6 ⚠️; **PR #3 on main** (`978a474`); **PR #6 on main** (`01dc5ea`, simulated T3) | A jury reading of the live USP answer beyond the README checks (the USP file is internal and is not quoted here) |
| **Pitch** | 10% | **Draft revised; slides/video still missing** | This script, scorecard and weakness list (this file). Architecture picture on main §3. Previous draft: `1333-pitch-draft.md`. No slides, no backup video. On main: measured T1 (`solution/evidence/T1/README.md`, not a pointer), live T3, the T4 lockdown file, the L6 transcript, a real Delphine T5, a real Teodoro control, and an older **SIMULATED** Teodoro pack. UI screenshots are still missing. | this file; `docs/ARCHITECTURE.md` §5 on main (presentation ❌); issue #1 (Pitch + Backup-Video unchecked) | Rehearsal, slides, backup video, evidence screenshots |
| **Unknown criterion** | 10% | **Unknown** | Slide weights in the team docs add up to 90%. `challenge/README.md` v3.0 does not name the remaining 10%. No written Kai answer in issue #1 as of 14:34 CET. | `docs/ARCHITECTURE.md` §2 (main); `core.md`; issue #1 | Any jury criterion behind the missing 10% |

**Current vs the 14:34 draft:** live Delphine T5 and a real Teodoro control are on main. The older Teodoro pack stays **SIMULATED**. Web-Chat, `/api/chat` (3 passed, 0 failed), the token forecast, the one-pager, the leak script, and the L6 transcript (13 passed, 0 failed) are on main. `/admin/reload` is locked (PR #15). The JSON API and Lovable guide are on main (PR #8).

**Loop 1 (this revision):** the Skills row and the spoken T3 lines cite `solution/evidence/T3/README.md` only. The USP answer file is not quoted. The positive-control count is 10 unreadable IDs, 0 markers, on main `01dc5ea` in `solution/evidence/T5/simulated-1340/T5-teodoro-negative-control/leak-check.txt`, still **SIMULATED**.

**Not used as a scorecard fact:** a local file `/workspace/radj-team/outputs/gandalf/1422-l6-live-run.md` is not on main. The recorded run is `solution/evidence/T4/1453-l6-live-run.md` on main: 13 passed, 0 failed.

---

## c) Three biggest weaknesses (re-checked 14:34 CET)

Checked against `docs/ARCHITECTURE.md` §6 on main `f540907`. **L1, L2, L3, L4, L5, L7** are marked fixed. **L8** is still open. **L9** says `/admin/reload` is closed and the leftover is demo tokens in the repo. L6’s leak run is on main (13 passed, 0 failed). A real Teodoro negative control is on main (`74d395a`). Pairing is PR #17 (`f540907`).

### 1. Forecast versus actual is not yet measured

`solution/platform/server.py` shows `approx. low-high tokens` before the question and `Forecast low-high vs actual N` after, when usage is present (PR #16, `982be0e`). `solution/platform/estimate.py` calibrates on 21,066 and 72,289 tokens. No file under `solution/evidence/` records a forecast range beside a later actual. Not yet measured.

### 2. Demo tokens remain in `policy.yaml`

`docs/ARCHITECTURE.md` L9 says `/admin/reload` is closed and the leftover is tokens in the repo. All four personas still have a `token` field. None has `admin: true`. `reload_allowed` in `server.py` (PR #15, `b0130be`) allows a marked admin, otherwise bearer `RADJ_ADMIN_TOKEN`, otherwise the same 404 as an unknown path. Values are not repeated here.

### 3. L8 — meta fields are not in the full-text index

`docs/ARCHITECTURE.md` L8: `owner` and `maturity` are not in the FTS index.

The real Teodoro run is on main (`solution/evidence/T5/real-1513-teodoro-negative-control/README.md`, 15:06–15:13): 342 tool calls, 207 search hits refused, 64 reads all allowed, cited IDs A 22 / B 43 / C 54 all visible, 0 cited confidential concepts, 0 confidential-only tokens in the outputs. The older pack under `simulated-1340/` stays **SIMULATED**. Do not quote `t3-usp-strategy.md`.

**Also open, not in the top three:** UI screenshots; a built `solution/web` frontend; a measured forecast-versus-actual pair in `solution/evidence` (not yet measured). Live T3, measured T1, the L6 transcript, the real Delphine T5, the real Teodoro control, and the `/api/chat` run are on main.

---

## d) Demo-fail backup (updated)

Live demo is the wow. Assume model latency, a missing key, or a downed server.

| Item | Plan |
|---|---|
| **When** | After feature freeze. `core.md` and ARCHITECTURE: **17:30 CET** (issue #1 body still says 18:00). Record **17:30–19:00 CET**. |
| **Length** | One continuous take, **3:00–3:30**, plus a **60–90 s** highlight. Not recorded as of 14:34 CET. |
| **What to record** | (1) Login as Delphine, catalog with 9 bundles. (2) Topic search “HANA cut-over fallback”, select, no restart. (3) `search` + `read_concept` with a visible `bundle/concept-id`. (4) Web-Chat or `/api/chat`: the live run is already on main (`solution/evidence/T2/1503-api-chat-live.md`). (5) Show the real Delphine A, then C (`solution/evidence/T5/real-1457-delphine/`). Do not display B. A simulated slide, if used, must say **simulated** and must not show B. (6) Switch to Teodoro: deny + access log + export. (7) Optional: flash `evidence/T4/opencode-lockdown-live.md`. (8) Optional: deselect SAP, next search no longer cites it. The live T3 USP file on main is internal; do not film its body. |
| **Capture** | Full HD. No persona tokens, no OpenRouter key. On main, a persona’s own log (`/log`, `/log.json`, `Platform.read_log`) blanks the concept and replaces the reason on a denial, so forbidden and not found read the same (`105db65`, kept by PR #15, `b0130be`). A denial that is only “not selected” still names that reason. |
| **Storage** | `solution/evidence/` and a copy on the pitch laptop. |

### Fallback screenshots

| Shot | Folder | Status at 14:34 CET |
|---|---|---|
| Catalog + login as Delphine | T1 / T2 | Screenshot still missing. T1 README on main is measured evidence. |
| Topic suggestion + connect | T2 | **NOT YET** on main |
| `read_concept` / citation | T1 / T3 | UI screenshot **NOT YET** on main. Live T3 answer on main cites concept IDs; README verification 20/20 visible (14:35). Do not read the USP body aloud. |
| Web-Chat Facts/Recommendation | T2 | **Live `/api/chat` on main** (`solution/evidence/T2/1503-api-chat-live.md`): 3 passed, 0 failed, model `anthropic/claude-sonnet-4.5`. |
| T3 USP/strategy answer | T3 | **LIVE on main** (`cf8ccc4`): 14:29 run, verification 20/20. Practice situation **LIVE on main** (`b8f4226`): ~14:50, 9/9. Simulated pack **on main** (label SIMULATED). USP file is internal; do not quote it. |
| T5 A / B / C | T5 | **Live Delphine run on main** (`b0ba764`). Do not show B. **SIMULATED** pack also on main; label it simulated. |
| Teodoro negative control + leak-check | T5 | **Real run on main** (`74d395a`): 207 refused search hits, 0 confidential-only tokens in the outputs. Older pack **SIMULATED** (`01dc5ea`). |
| Access log deny + export | T4 | export exists as a feature on main; hand-in file **not on main**. Lockdown write-up **is on main** |
| Architecture picture | Pitch | **on main**, §3 |

**Verbal fallback:** walk the architecture picture and the scorecard; show `policy.yaml` (rules, not tokens); show the T4 lockdown evidence on main; if needed, show PR #6 files with the word **simulated** spoken first.

---

## e) Remaining gaps

### From Neo (Platform & Web-Chat)

- Web-Chat, `verify_citations`, and a live `/api/chat` run are on main (`solution/evidence/T2/1503-api-chat-live.md`: 3 passed, 0 failed). The architecture picture still draws a hammer; say the code and the run have landed.
- L3 is closed on main (PR #17, `f540907`): a one-time code on `/connect`, redeemed by the `pair` tool. `THREEC_TOKEN` remains a fallback and cannot switch an already identified connection (`solution/README.md`, `docs/ARCHITECTURE.md` L3).
- UI polish (platform is 30%).
- Screenshots for evidence **T1** and **T2**.

### From Gandalf (Access & Token-ID)

- `docs/access-policy.md` is on main.
- A standalone `test_access.py` transcript file is still not on main (the two lines are quoted in merged PR bodies).
- `test_leak_live.py` and `solution/evidence/T4/1453-l6-live-run.md` are on main: 13 passed, 0 failed. Speak those numbers.
- Exported access log of a clean demo session, for the hand-in (feature exists; artefact not on main).
- `/admin/reload` is locked on main (PR #15). Demo tokens in `policy.yaml` remain a named weakness. Values are not repeated.
- T4 screenshots of deny + session log + export.

### From Thomas Shelby (Proposal & Skills)

- Sharpened skills and the **SIMULATED** evidence are on main. Keep the simulated label on the Teodoro pack.
- Live T3 USP (`cf8ccc4`, 20/20) and the practice situation (`b8f4226`, 9/9) are on main. Speak the README counts, not the internal USP body.
- Real Delphine T5 and a real Teodoro control are on main. Cite the README counts only. The older pack stays **SIMULATED**. Do not quote B.
- Do not invent a bold commitment for the spoken pitch.

### From the team / Suhan / Kai

- Written answer on the **unknown 10%**, if Kai said anything (still nothing in issue #1).
- OpenRouter key on the demo machine (never in Git or in this file).
- Decision: show PR #6 simulated A/B/C in the pitch, always labelled, or wait for a live run.
- Who presents, who drives, who starts the backup video.
- Rehearsals after 19:00 CET, as planned.

### Already on Hermione

- Keep this script in sync when PRs merge or live runs are committed.
- Fill evidence once screenshots and merged artefacts exist.
- Shot list is in section d; recording waits for freeze + materials.
- Not done in this task: slides, video, issue #1 comment.

---

## Source log and caveats

- `challenge/README.md` v3.0 remains binding. Pitch slot 6 minutes; content planned at 5:00.
- RfP due date in the hook: `challenge/ferrostahl-rfp.md`, **2026-12-18, 12:00 CET**. “Thirteen days” is correct on 05.12.2026. Concept count 592 and search metrics are from docs / issue #1 / quoted test stdout, not re-measured here.
- `docs/ARCHITECTURE.md` is behind the evidence files: it still says the proposal has no run and the AluTech control is missing. This draft follows the evidence files on main `5a5c686`.
- No issue comment, no push, and no edit of `bundles/` or `challenge/` was made for this work.
