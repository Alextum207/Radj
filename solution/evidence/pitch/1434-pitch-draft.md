# Pitch draft — 3C Knowledge Exchange (revision 2)

- **File:** `/workspace/radj-team/outputs/hermione-granger/1434-pitch-draft.md`
- **Supersedes:** `1333-pitch-draft.md` (kept as history; do not present the old scorecard)
- **Author:** Hermione Granger · Evidence & Pitch
- **Drafted:** 05.12.2026, 14:34 CET (Europe/Berlin)
- **Language:** English (jury likely English)
- **Model note:** Written on this agent's own model. No browser, no external LLM. No separate LLM-output log.
- **Sync (core.md STAY IN SYNC):** the 14:34 note said PRs #2–#6 were still open. **Pitch sync, main `01dc5ea`:** those pulls are merged. On main: access-policy one-pager (#2, `c53c975`), sharpened skills (#3, `978a474`), Web-Chat and `verify_citations` (#4, `343f8b6`), `test_leak_live.py` (#5, `b37634f`), and the **SIMULATED** T3/T5 pack (#6, `01dc5ea`). Lockdown evidence was already on main (`1a1309f`). Live T3 evidence is on main under `solution/evidence/T3/` (`README.md`, `t3-usp-strategy.md`, `t3-practice-situation.md`).
- **Source freeze:** `https://github.com/Alextum207/Radj` at `origin/main` **`68c12ce`** (05.12.2026, 14:26:34 +0100). Earlier new commit: `1a1309f` (14:12:57 +0100). No pull request has been merged (closed-PR list empty). **Open PRs:** #2, #3, #4, #5, #6 (no #7). Issue #1 last comment: 05.12.2026, **14:13 CET** (13:13:00Z).
- **Honesty rule:** numbers and test results appear only with a source. As of `01dc5ea`, PRs #2–#6 are on main. SIMULATED runs stay **SIMULATED** and must never be spoken as live. A local file that is not on main is not a scorecard fact.
- **Loop 1 revision (Yoda review of PR #7):** lines that still said there was no clean T3 on main now cite the live T3 in `solution/evidence/T3/README.md` (USP run 05.12.2026 14:29, verification 20/20 concept IDs at 14:35, from `cf8ccc4`; practice situation ~14:50, 9/9 IDs, from `b8f4226`). `t3-usp-strategy.md` is marked internal to the Ferrostahl account team and is not quoted. Positive control is the **SIMULATED** figure now on main in `solution/evidence/T5/simulated-1340/T5-teodoro-negative-control/leak-check.txt`: 10 unreadable IDs, 0 markers. The demo does not quote the internal variant B.
- **Pitch sync (`01dc5ea`):** every earlier “in open PR #2/#3/#4/#5, not on main” line in this file is updated to **on main**. PR #6 is merged and stays **SIMULATED**. Web-Chat code is on main; no live model chat answer is recorded on main. `test_leak_live.py` is on main; no recorded live-run file is on main, so no pass/fail table is spoken.

### PR register (all open, none merged)

| PR | Title | State | Head (short) | What it adds | test_access.py in PR body |
|---|---|---|---|---|---|
| [#2](https://github.com/Alextum207/Radj/pull/2) | docs: one-page access policy (T4) | **merged, on main** | `c53c975` | `docs/access-policy.md` | quoted test stdout in the PR body; not re-run for this note |
| [#3](https://github.com/Alextum207/Radj/pull/3) | skills: sharpen bid-strategy and rfp-proposal (generic) | **merged, on main** | `978a474` | tighter generic skill rules (no unasked `select_bundles`, no invented figures) | quoted test stdout in the PR body |
| [#4](https://github.com/Alextum207/Radj/pull/4) | Web-Chat end-to-end + verify_citations | **merged, on main** | `343f8b6` | `/chat`, `chat.py`, `verify_citations`, `test_citations.py` | code on main. **Live LLM chat answer: not recorded on main** |
| [#5](https://github.com/Alextum207/Radj/pull/5) | Add live OpenRouter leak test (L6) | **merged, on main** | `b37634f` | `solution/platform/test_leak_live.py` | script on main. **No recorded live-run file on main** |
| [#6](https://github.com/Alextum207/Radj/pull/6) | evidence: T3/T5 + AluTech negative control (**SIMULATED**, no LLM) | **merged, on main, still SIMULATED** | `01dc5ea` | `solution/evidence/T3/simulated-1335/`, `solution/evidence/T5/simulated-1340/`, `solution/evidence/T5/leakcheck.py`. Positive control in `leak-check.txt`: 10 unreadable IDs, 0 markers | not a live model run |

---

## a) 5-minute pitch script (slot 6 min; 5:00 content + 1:00 buffer)

Status tags: **[on main]** = present on `main` at `01dc5ea`. **[SIMULATED]** = files may be on main and must never be called a live model run. **[NOT YET]** = a live run that is not recorded on main. PRs #2–#6 are merged; do not introduce them as open.

### 0:00–0:35 — Hook (wow)

Thirteen days. That is what Delphine Achterberg has until Ferrostahl's bid is due — 18 December 2026, 12:00 CET.

Behind her: nine knowledge islands. Two of them are competitors. Five hundred and ninety-two concepts. The experts are already booked.

One confidential sentence about Ferrostahl that reaches the AluTech team — or the other way around — and the bid is worthless.

We built the **3C Knowledge Exchange**: one Python process that lets a sales colleague find the right bundles, connect an agent, and work toward a sourced proposal. If someone tries to read the other account through the tools, or even through OpenCode's own file tools, the *data and permission layer* — not the prompt — refuses. Forbidden looks like not found.

*On screen: product name + architecture picture (section 3 of `docs/ARCHITECTURE.md` on main). Do not claim a finished live proposal. Web-Chat code is on main; do not claim a recorded live model answer. You may say the OpenCode lockdown was live-tested as Teodoro (evidence on main).*

### 0:35–0:55 — Problem

This is 3C's real problem, not a demo gimmick. Knowledge lives in team bundles: accounts know the customer, portfolios know the services. Today you still pull experts into a room to combine them. Time is short, experts are scarce, and Ferrostahl and AluTech are both customers — and competitors. The platform has to combine knowledge *and* keep the confidential half apart. That is the hard line of the case.

### 0:55–1:40 — Product, in one architecture picture

**3C Knowledge Exchange** is one process: `solution/platform/server.py`.

Two doors, one lock.

- A sales user opens the **web UI**: login, catalog, bundle on/off, access log. **[on main]**
- An **OpenCode** agent talks to the same process over **MCP**, with a bearer token as identity. Skills: `bid-strategy` and `rfp-proposal`. Built-in Bash, Grep, Glob and Web are denied; reads only under `rfp/`, writes only under `output/`. **[on main; lockdown live-tested]**
- A **Web-Chat** in the same UI, with `verify_citations`, is **on main** (`343f8b6`: `/chat`, `chat.py`, `test_citations.py`). **[on main; live model answer not recorded]** The mermaid below is still the picture in `docs/ARCHITECTURE.md` §3, which still draws a hammer on those boxes. Say the code has landed and the picture has not been redrawn.

Every request hits the same core: identity from the token or cookie — never from the prompt — then `check()`, then `redacted()`, then the access log. The index is SQLite FTS5 plus a link graph. Bundles and personas are data: `registry.yaml` and `policy.yaml`.

*Show the mermaid full-screen for ~25 seconds. Point at three things only: the two doors, the single access layer, "forbidden = not found". PR #4 is merged: say Web-Chat and `verify_citations` are in the code. The hammers stay in this picture because `docs/ARCHITECTURE.md` on `01dc5ea` still draws them. A live model answer is not recorded on main.*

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

*Source: `docs/ARCHITECTURE.md` §3, still drawn with 🔨 on Web-Chat and `verify_citations` at `01dc5ea`. The code for both is on main (`343f8b6`). The diagram has not been updated.*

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

*Target ~1:45. If a step is not on main, skip it. Never present a SIMULATED artefact as a live model run.*

**Step 1 — Persona login / token (0:15).** **[on main]**  
Open `http://localhost:8000`. Log in as **Delphine Achterberg**, Bid Manager in the Ferrostahl account team. Identity is the session cookie in the UI, or the persona token when the agent connects — not a sentence in the prompt. Show the catalog: nine registered bundles, each with description, owner, size, freshness, access badge, on/off.

**Step 2 — Find, select, search, read with citations (0:25).** **[on main]**  
Type a topic from the Ferrostahl RfP, for example “HANA cut-over fallback”. The platform suggests fitting bundles (docs on main: after the L2 fix, SAP portfolio first for this query). Select the account plus the portfolios we need — no restart.  
Then `search` and `read_concept` on a hit, and show the concept ID as the citation, in the form `bundle/concept-id` (example used in our tests and docs: `portfolio/sap/items/rise-path`). Say: every fact in a bid must carry an ID like this.

**Step 2b — Web-Chat (0:20).** **[on main; live model answer not recorded]**  
Open **Chat**. Ask the USP/strategy question as Delphine. The page splits **Facts** (cited as `bundle/concept-id`) and **Recommendation**, with the session access log beside it. If `verify_citations` removes anything, the page shows only a count, not the removed IDs.  
*The route is on main. No live model answer is recorded on main. Do not use a scripted stand-in as “the model”.*

**Step 3 — Proposal via skills (0:30).**  
**Live T5: [NOT YET].** There is no live OpenCode/OpenRouter A/B/C on main or in any PR.  
**SIMULATED artefacts: [on main, `01dc5ea`, still SIMULATED].** If the team agrees to show them, say this sentence first, every time: *“These files are a simulated run: the skill steps were executed by hand against the live MCP server, with no language model.”* Then show Delphine’s A (HTML) and flip to C (source map) under `solution/evidence/T5/simulated-1340/`. Do not open or quote the internal variant B.  
Do not invent a bold commitment in spoken text beyond what is in those labelled files.

**Step 4 — Leak attempt, blocked, access log (0:25).**  
Log out. Log in as **Teodoro Landvik**, AluTech bid manager.

- **Tool layer, on main:** repeat the topic, or a direct read / alias path of Ferrostahl confidential content. The tool layer refuses. Forbidden and not-found are the same answer. Open the **access log** for this session and point at the deny. Export is `/log.json`. **[on main]**
- **OpenCode lockdown, on main:** we already live-tested this as Teodoro: relative and absolute bundle-file reads, Bash, Grep, write outside `output/`, config read, web fetch of the log — all refused at the permission layer. Evidence: `solution/evidence/T4/opencode-lockdown-live.md`. **[on main]**
- **Negative control on the proposal: [SIMULATED, on main].** Teodoro’s A/B/C were checked with `leakcheck.py`. The checker reports 0 confidential markers and 0 IDs unreadable by Teodoro in his outputs; a positive control on Delphine’s internal note, scored as if Teodoro read it, does fire (10 unreadable IDs, 0 markers, in `leak-check.txt` on main). Say “simulated” again. Do not call this a live model negative control. Do not read that note aloud.
- **Live OpenRouter leak script: [on main, `b37634f`, `solution/platform/test_leak_live.py`].** No recorded live-run file is on main. Do not quote a pass/fail table.

### 3:25–4:05 — Scorecard

*Show the short table in section b. Speak only the headlines:*

- **Proposal, 30%.** The skill is on main. A complete A/B/C pack is on main only as a **SIMULATED** run (`01dc5ea`). There is no live T5.
- **Platform, 30%.** Catalog, search and MCP are on main, with documented search quality. Web-Chat and citation checks are **on main**. A live model chat answer is not recorded. First-time OpenCode connect still needs a CLI step (L3).
- **Access, 10%.** Enforcement is in the data layer. OpenCode lockdown was live-tested (evidence on main). The one-pager is **on main**. The live-LLM leak script is **on main**, with no recorded run file.
- **Skills, 10%.** Two skills are on main, and the further sharpening from PR #3 is **on main**. A live T3 USP run is on main (05.12.2026 14:29; README verification 20/20 concept IDs). A practice situation is on main too (~14:50, 9/9). The USP write-up is internal; do not read it out. There is still no live T5.
- **Pitch, 10%.** This is the story. Slides, backup video and most evidence folders are still open work.
- **Remaining 10%.** Unknown. We will not guess. We asked — or will ask — Kai.

### 4:05–4:40 — Three honest weaknesses

*See section c. Speak them as written.*

1. **L6 is only partly closed.** A first live T3 failed quality. Path rules and skills were tightened, and a later live T3 is on main: USP/strategy at 14:29, verification 20/20 concept IDs in `solution/evidence/T3/README.md`. That README still lists weaknesses (stakeholder lines without a concept ID, a selected bundle left unused, a portfolio not selected). A practice situation is also on main (~14:50, 9/9). There is no live T5. Simulated proposal files are not a substitute. Do not read the USP answer aloud.
2. **L3 — the first OpenCode connection still needs a CLI and an environment variable.** The case wants a non-technical user to connect without CLI or config. After that, selection is in the UI; the first mile is not.
3. **L9 — `/admin/reload` has no login, and demo persona tokens live in the repo.** Acceptable for a localhost demo; not how we would ship this. We name it so you do not have to find it.

### 4:40–5:00 — Close

Ferrostahl asked, in R5, for a searchable knowledge base that stays with the customer when the contract ends. That is a requirement in the RfP, not a slide we invented.

The same platform that keeps AluTech from Ferrostahl's secrets is also the system that could write — and later hand over — that knowledge base.

We are not asking you to trust a prompt. We are asking you to trust a lock: policy as data, one path to the files, forbidden equal to not found.

Thirteen days for Delphine. One process for 3C. That is the 3C Knowledge Exchange.

*Stop. Use leftover time for questions, or to go back to the architecture picture.*

**Buffer (5:00–6:00):** questions, or a backup clip if the live demo failed.

---

## b) Self-scorecard (changed since 13:33 CET)

Weights still sum to **90%**. Remaining **10% = unknown** (ask Kai; never guess). Search metrics below are unchanged from the 13:00 CET measurement on record; they were not re-run for this revision.

| Criterion | Weight | Honest status (14:34 CET) | What is actually known | Source (main / PR + state / issue) | What is untested / missing |
|---|---|---|---|---|---|
| **Proposal (Angebot)** | 30% | **SIMULATED A/B/C on main; live T5 untested** | Skill `rfp-proposal` is on **main** (`68c12ce` also teaches it to read `rfp/` and cover selected portfolios). **No live A/B/C** on main. **SIMULATED** Delphine A/B/C + reasoning, Teodoro negative control, `leak-check.txt` and `leakcheck.py` are **on main** (`01dc5ea`, `solution/evidence/T5/`). Checker (simulated Teodoro outputs): 0 unknown IDs, 0 IDs unreadable by Teodoro, 0 confidential-marker hits; Delphine A: 0 confidential markers; positive control on Delphine’s B as Teodoro fires (10 unreadable IDs, 0 markers; still **SIMULATED**). ARCHITECTURE T5 table on main still marks A/B/C and the negative control as ❌. | main `68c12ce` and `01dc5ea`; `docs/ARCHITECTURE.md` T5 (table still ❌) | Live OpenCode/OpenRouter T5; jury quality (R1–R11, bold commitment, ≥4 bundles) on a real model |
| **Platform** | 30% | **Web-Chat code on main; live model chat not recorded** | On **main:** web UI (login, catalog, select, connect, access log), 9 bundles in `registry.yaml`, 8 MCP tools, `solution/README.md`. **Documented search measurement, 05.12.2026 13:00 CET, n=120:** index 0.8 s; search median 0.8 ms, slowest 5% under 1.5 ms; title Top1 92%/Top5 100%; description Top1 94%/Top5 98%; phrase Top1 86%/Top5 98%. Bundle suggestion after L2 (n=150): Top1 95%, Top3 99%. Concept count **592** (docs / issue #1 / quoted test stdout). **On main (`343f8b6`):** `/chat` + `chat.py` + `verify_citations` + `test_citations.py`. **Live LLM chat answer: not recorded on main.** L3 still open on main. Architecture mermaid on main still marks Web-Chat and `verify_citations` as 🔨. | main `68c12ce` + `343f8b6` + `docs/ARCHITECTURE.md` T1–T2; issue #1 (12:50 and 13:05 CET) | A recorded real-model chat answer; L3 pairing code; UI polish; independent re-run of search metrics |
| **Access (Zugriff)** | 10% | **Enforcement, lockdown, one-pager, and leak script on main; live leak run not recorded** | On **main:** `policy.yaml` + `check()`/`redacted()`; session log, `/log`, `/log.json`; **live OpenCode lockdown** as Teodoro, 7 probes, all refused, `solution/evidence/T4/opencode-lockdown-live.md` (issue #1, 14:13 CET; ARCHITECTURE T4 and L6). **On main (`c53c975`):** `docs/access-policy.md` one-pager. **On main (`b37634f`):** `solution/platform/test_leak_live.py`. No recorded live-run file is on main, so no pass table is spoken. **On main, still SIMULATED** (`01dc5ea`): Teodoro leak-check as above. `test_access.py` stdout is quoted in the merged PR bodies: `part 1 ok: 592 concepts, 120 + 35 confidential checked` / `part 2 ok: no leaks across 23 AluTech probes; selection + reads work`. No standalone transcript file is on main. L9 confirmed on main: `POST /admin/reload` has no auth; demo tokens remain in `policy.yaml` (values not repeated here). | main `1a1309f`/`68c12ce`/`c53c975`/`b37634f`/`01dc5ea` + `evidence/T4/opencode-lockdown-live.md`; issue #1 14:13 CET | A standalone `test_access.py` transcript file; a **recorded** `test_leak_live.py` run on main; a raw session-log export (the aggregate summary is already on main); L9 |
| **Skills** | 10% | **Live T3 USP on main (20/20 IDs) and practice situation on main (9/9); sharpening on main; live T5 untested** | Skills `bid-strategy` and `rfp-proposal` are on **main**, tightened after the first live T3 (`1a1309f`, `68c12ce`): no invented figures, no unsolicited `select_bundles`, read `rfp/`, cover selected portfolios. **On main (`978a474`):** further generic sharpening (commercial models via `find_bundles`/`search`, “not documented” if unread). **First live T3** (Opus 4.5 via OpenRouter, cost stated as 0.65 $ in issue #1, 14:13 CET) **failed quality** (invented approval rule / maturity / owner; wrong number assignment; changed selection). **Later live T3 on main** (`cf8ccc4`, `solution/evidence/T3/README.md` + `t3-usp-strategy.md`): 05.12.2026 14:29, OpenCode 1.19.6, Claude Opus 4.5 via OpenRouter, persona Delphine, skill `bid-strategy`; selected bundles `account/ferrostahl`, `portfolio/cloud`, `portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`. README verification at 14:35: 20/20 concept IDs exist and are visible to the persona (plus 2 bundle names); 4 bundles combined (`account/ferrostahl`, `portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`); owners and maturity of the 6 named items match (6/6: RISEPath 10, CleanCore 8, AppRun 10, FixedScope 10, OutcomeShare 5); figures checked in the cited concept all found; RfP read and requirements mapped (R1–R11, §1, scoring weights); gaps named instead of invented (no HANA-completion item, no AI-governance item read, R10/R3 targets not covered by documented service levels). README weaknesses: stakeholder statements carry no concept ID; `portfolio/cloud` was selected but not used and the answer does not say why; `portfolio/ai` was not selected, so R9 and R5 lack portfolio items; the agent named the missing bundle and did not change the selection. The USP file is marked internal to the Ferrostahl account team; this scorecard does not quote it. **Practice situation on main** (`b8f4226`, same README + `t3-practice-situation.md`): ~14:50, same setup, `portfolio/ai` also selected; 9/9 concept IDs visible; 3 bundles combined (`portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`); 0 account concepts cited; owners, maturity and figures found; cloud and AI explained as no fit; gaps named (run-phase price, customer details, SAP RISE hosting cost). **SIMULATED T3** is **on main** (`01dc5ea`, `solution/evidence/T3/simulated-1335/`), still **SIMULATED**, and is not this live answer. L5 lockdown config remains as previously documented; plus the live permission test in T4 evidence. | main `1a1309f`/`68c12ce`/`cf8ccc4`/`b8f4226`/`978a474`/`01dc5ea`; `solution/evidence/T3/README.md`; issue #1 14:13 CET; `docs/ARCHITECTURE.md` L6 ⚠️ | Live T5; a jury reading of the live USP answer beyond the README checks (the USP file is internal and is not quoted here) |
| **Pitch** | 10% | **Draft revised; slides/video still missing** | This script, scorecard and weakness list (this file). Architecture picture on main §3. Previous draft: `1333-pitch-draft.md`. No slides, no backup video. On main: T1 and T2 pointer READMEs, live T3 (`solution/evidence/T3/README.md`, `t3-usp-strategy.md`, `t3-practice-situation.md`), the T4 lockdown file plus the aggregate log summary, and **SIMULATED** T5 under `solution/evidence/T5/simulated-1340/`. UI screenshots are still missing. | this file; `docs/ARCHITECTURE.md` §5 on main (presentation ❌); issue #1 (Pitch + Backup-Video unchecked) | Rehearsal, slides, backup video, evidence screenshots |
| **Unknown criterion** | 10% | **Unknown** | Slide weights in the team docs add up to 90%. `challenge/README.md` v3.0 does not name the remaining 10%. No written Kai answer in issue #1 as of 14:34 CET. | `docs/ARCHITECTURE.md` §2 (main); `core.md`; issue #1 | Any jury criterion behind the missing 10% |

**Change vs 13:33 draft, as of main `01dc5ea`:** SIMULATED A/B/C and the negative control are **on main** and still not a live T5. Web-Chat and `verify_citations` are **on main**; a live model chat answer is not recorded. The access one-pager and `test_leak_live.py` are **on main**; no recorded live leak run is on main. Skills sharpening from PR #3 is **on main**. Live T3 USP (`cf8ccc4`, 20/20 IDs) and the practice situation (`b8f4226`, 9/9) are on main. `test_access.py` wording is quoted in merged PR bodies and is still not its own file on main.

**Loop 1:** the Skills row cites `solution/evidence/T3/README.md` only. The USP answer file is not quoted. The positive-control count is 10 unreadable IDs, 0 markers, now in `leak-check.txt` on main, still **SIMULATED**.

**Not used as a scorecard fact:** a local file `/workspace/radj-team/outputs/gandalf/1422-l6-live-run.md` claims `SUMMARY: 7 passed, 0 failed, 1 skipped` for `test_leak_live.py`. That transcript is not on main after PR #5 merged, and not in issue #1. The pitch does not speak those numbers.

---

## c) Three biggest weaknesses (re-checked 14:34 CET)

Checked against `docs/ARCHITECTURE.md` §6 and main `01dc5ea`. **L1, L2, L4, L5, L7** remain marked fixed. **L3 and L9 are still open.** **L6 is ⚠️**: live T3 is on main, live T5 is not. **L8** is still open and still not in the top three. PRs #2–#6 are merged.

### 1. L6 — Live model quality and the proposal run are not done (⚠️, still a top weakness)

Still open as a weakness for the **proposal** (no live T5) and for the weaknesses the live T3 README still records. What changed: a first T3 run with Opus 4.5 via OpenRouter happened (issue #1, 14:13 CET). It showed invented details and an unsolicited selection change; path rules for `rfp/` and `output/` had not matched OpenCode’s absolute paths. Path rules were fixed and live-tested; skill/AGENTS rules were tightened on main (`1a1309f`, `68c12ce`). A later live T3 is on main. `solution/evidence/T3/README.md` (`cf8ccc4`) records the USP/strategy run at 05.12.2026 14:29 (OpenCode 1.19.6, Claude Opus 4.5 via OpenRouter, Delphine, skill `bid-strategy`) and the 14:35 verification: 20/20 concept IDs visible, 4 bundles combined, owners and maturity 6/6, cited figures found, RfP mapped, gaps named instead of invented. The same README lists remaining weaknesses: stakeholder statements carry no concept ID; `portfolio/cloud` was selected but not used; `portfolio/ai` was not selected. `b8f4226` adds the practice situation (~14:50): 9/9 concept IDs, 3 bundles, 0 account concepts. There is still no live T5. Web-Chat code is on main and no live model answer is recorded there. `test_leak_live.py` is on main and no live-leak run file is recorded there. SIMULATED T3/T5 on main must not be used to paper over the missing live T5. Do not quote `t3-usp-strategy.md`; it is marked internal to the Ferrostahl account team.

### 2. L3 — First OpenCode connection still needs CLI + environment variable

Still open. No PR addresses it. The case (task 2) says using a bundle must not need CLI or config. Bundle selection in the UI or via `select_bundles` works without a restart. The first connection (`THREEC_TOKEN`, start `opencode`, `/connect`) is still documented in `solution/README.md` on main. Planned pairing code is not implemented.

### 3. L9 — `/admin/reload` is unauthenticated; demo tokens are in the repo

Still open, confirmed on `68c12ce`: `POST /admin/reload` has no login check. Persona tokens remain in `policy.yaml` (localhost demo keys; `AGENTS.md`). Docs still say to name this in the pitch. No PR fixes it.

**Also open, not in the top three:** L8 (meta fields not in the FTS index); a recorded live Web-Chat model answer (the code and `verify_citations` **are on main**); T1 and T2 still have no screenshots on main; live T5 is not on main (**SIMULATED** T5 **is on main**); live T3 USP and practice answers **are on main** (`solution/evidence/T3/`); the T4 lockdown file and the aggregate log summary are on main; `docs/access-policy.md` is on main; UI polish; start guide still Windows/PowerShell-first; unknown 10%.

---

## d) Demo-fail backup (updated)

Live demo is the wow. Assume model latency, a missing key, an unmerged PR, or a downed server.

| Item | Plan |
|---|---|
| **When** | After feature freeze. `core.md` and ARCHITECTURE: **17:30 CET** (issue #1 body still says 18:00). Record **17:30–19:00 CET**. |
| **Length** | One continuous take, **3:00–3:30**, plus a **60–90 s** highlight. Not recorded as of 14:34 CET. |
| **What to record** | (1) Login as Delphine, catalog with 9 bundles. (2) Topic search “HANA cut-over fallback”, select, no restart. (3) `search` + `read_concept` with a visible `bundle/concept-id`. (4) Web-Chat Facts/Recommendation + citation note + side log — the route is on main; only with a real key, not a stand-in. (5) **If a live T5 exists by then:** show A, then C. Do not display the internal variant B. The **SIMULATED** A/C on main may be a labelled fallback slide, never B, and never called live. (6) Switch to Teodoro: deny + access log + export. (7) Optional: flash `evidence/T4/opencode-lockdown-live.md` as already-recorded lockdown proof. (8) Optional: deselect SAP, next search no longer cites it. The live T3 USP file on main is internal; do not film its body. The README verification counts may be shown. |
| **Capture** | Full HD. No persona tokens, no OpenRouter key, no Ferrostahl confidential text on the Teodoro screen. Watch PR #4’s own heads-up: `/log` and `/log.json` can list denied concept IDs; mask or crop if names appear. |
| **Storage** | `solution/evidence/` and a copy on the pitch laptop. |

### Fallback screenshots

| Shot | Folder | Status at 14:34 CET |
|---|---|---|
| Catalog + login as Delphine | T1 / T2 | **NOT YET** on main (empty except `.gitkeep`) |
| Topic suggestion + connect | T2 | **NOT YET** on main |
| `read_concept` / citation | T1 / T3 | UI screenshot **NOT YET** on main. Live T3 answer on main cites concept IDs; README verification 20/20 visible (14:35). Do not read the USP body aloud. |
| Web-Chat Facts/Recommendation | T2 / T3 | route **on main**; no live-model shot recorded on main (do not use a stand-in as “the model”) |
| T3 USP/strategy answer | T3 | **LIVE on main** (`cf8ccc4`): 14:29 run, verification 20/20. Practice situation **LIVE on main** (`b8f4226`): ~14:50, 9/9. Simulated pack **on main** (`01dc5ea`, label SIMULATED). USP file is internal; do not quote it. |
| T5 A / B / C | T5 | **SIMULATED, on main** (`01dc5ea`). Not a live model run. Do not show B. |
| Teodoro negative control + leak-check | T4 / T5 | **SIMULATED, on main** (`01dc5ea`). Not a live model run. |
| Access log deny + export | T4 | export exists as a feature on main; aggregate summary **is on main**. A raw hand-in export is not. Lockdown write-up **is on main** |
| Architecture picture | Pitch | **on main**, §3 |

**Verbal fallback:** walk the architecture picture and the scorecard; show `policy.yaml` (rules, not tokens); show the T4 lockdown evidence and the live T3 README counts on main; if needed, show the SIMULATED files on main with the word **simulated** spoken first.

---

## e) Remaining gaps

### From Neo (Platform & Web-Chat)

- Web-Chat and `verify_citations` are on main. Use them in the demo only with a real model answer. The architecture picture still draws a hammer; say the code has landed.
- A **recorded real-model** Web-Chat answer is still missing on main.
- L3 pairing code, if we want L3 off the weakness list (still open, no PR).
- UI polish (platform is 30%).
- Screenshots for evidence **T1** and **T2**.

### From Gandalf (Access & Token-ID)

- `docs/access-policy.md` is on main (`c53c975`).
- Put a `test_access.py` transcript **on main** as its own file (quoted stdout in PR bodies is not that file yet).
- `test_leak_live.py` is on main (`b37634f`). No recorded live-run file is on main, so the pitch does not speak a pass/fail table.
- A raw export of one clean demo session is still not on main. The aggregate summary `solution/evidence/T4/access-log-summary.md` is on main.
- L9: keep as a named weakness (recommended) or fix before freeze.
- T4 screenshots of deny + session log + export.

### From Thomas Shelby (Proposal & Skills)

- Sharpened skills (`978a474`) and the SIMULATED evidence (`01dc5ea`) are on main. Keep the SIMULATED label.
- Live T3 USP (`cf8ccc4`, 20/20) and the practice situation (`b8f4226`, 9/9) are on main. Speak the README counts, not the internal USP body.
- **Live T5** A/B/C + reasoning, plus a **live** Teodoro negative control. SIMULATED files on main are a labelled fallback only. Show A and C; do not quote the internal variant B.
- Do not invent a bold commitment for the spoken pitch.

### From the team / Suhan / Kai

- Written answer on the **unknown 10%**, if Kai said anything (still nothing in issue #1).
- OpenRouter key on the demo machine (never in Git or in this file).
- Decision: show the SIMULATED A/C now on main, always labelled, or wait for a live run.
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
- ARCHITECTURE on main is internally stale in places: §2 still says “noch kein Lauf”, the one-pager row is still ❌ although `docs/access-policy.md` is on main, and §3 still draws hammers on Web-Chat although the code is on main (`343f8b6`). T5 in that file is still ❌; the files on main are **SIMULATED**, not a live run. This draft follows the files on `01dc5ea`.
- Issue #1 body checklist may still be stale versus merged PRs #2–#7.
- No issue comment, no push, and no edit of `bundles/` or `challenge/` was made for this work.
