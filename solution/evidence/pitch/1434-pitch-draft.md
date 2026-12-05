# Pitch draft — 3C Knowledge Exchange (revision 2)

- **File:** `/workspace/radj-team/outputs/hermione-granger/1434-pitch-draft.md`
- **Supersedes:** `1333-pitch-draft.md` (kept as history; do not present the old scorecard)
- **Author:** Hermione Granger · Evidence & Pitch
- **Drafted:** 05.12.2026, 14:34 CET (Europe/Berlin)
- **Language:** English (jury likely English)
- **Model note:** Written on this agent's own model. No browser, no external LLM. No separate LLM-output log.
- **Sync (core.md STAY IN SYNC):** before this revision: `git fetch` of `origin/main`, all remote branches, GitHub PRs (open + closed) and issue #1. One-line impact: Alex pushed OpenCode path/skill fixes and T4 lockdown evidence to main (`1a1309f`, `68c12ce`) → lockdown is scored as **on main**; PRs #2–#6 are all still open, so policy one-pager, Web-Chat, sharpened skills, live-leak script and simulated T3/T5 stay **in open PR, not on main**.
- **Source freeze:** `https://github.com/Alextum207/Radj` at `origin/main` **`68c12ce`** (05.12.2026, 14:26:34 +0100). Earlier new commit: `1a1309f` (14:12:57 +0100). No pull request has been merged (closed-PR list empty). **Open PRs:** #2, #3, #4, #5, #6 (no #7). Issue #1 last comment: 05.12.2026, **14:13 CET** (13:13:00Z).
- **Honesty rule:** numbers and test results appear only with a source. Open-PR material is labelled **in open PR, not on main**. Simulated runs stay **SIMULATED** and must never be spoken as live. A local team output that is not in main, a PR or issue #1 is not a scorecard fact.
- **Loop 1 revision (Yoda review of PR #7):** lines that still said there was no clean T3 on main now cite the live T3 in `solution/evidence/T3/README.md` on `origin/main` `b8f4226` (USP run 05.12.2026 14:29, verification 20/20 concept IDs at 14:35, from `cf8ccc4`; practice situation ~14:50, 9/9 IDs, from `b8f4226`). `t3-usp-strategy.md` is marked internal to the Ferrostahl account team and is not quoted. Positive control is the **SIMULATED** figure on PR #6 head `daa20d1`: 10 unreadable IDs, 0 markers. The demo no longer quotes the internal variant B.

### PR register (all open, none merged)

| PR | Title | State | Head (short) | What it adds | test_access.py in PR body |
|---|---|---|---|---|---|
| [#2](https://github.com/Alextum207/Radj/pull/2) | docs: one-page access policy (T4) | **open**, not on main | `4b09db7` | `docs/access-policy.md` | quoted: `part 1 ok: 592 concepts, 120 + 35 confidential checked` / `part 2 ok: no leaks across 23 AluTech probes; selection + reads work` (rebased on `68c12ce`, exit 0 claimed) |
| [#3](https://github.com/Alextum207/Radj/pull/3) | skills: sharpen bid-strategy and rfp-proposal (generic) | **open**, not on main | `5233d43` | tighter generic skill rules (no unasked `select_bundles`, no invented figures) | same quoted stdout |
| [#4](https://github.com/Alextum207/Radj/pull/4) | Web-Chat end-to-end + verify_citations | **open**, not on main | `b0748b3` | `/chat`, `chat.py`, `verify_citations`, `test_citations.py` | same quoted stdout, plus `verify_citations ok`. **Live LLM run: NOT done** (scripted stand-in only) |
| [#5](https://github.com/Alextum207/Radj/pull/5) | Add live OpenRouter leak test (L6) | **open**, not on main | `ced752e` | `test_leak_live.py` | same quoted stdout. **PR body: live LLM run pending**, not executed in that environment |
| [#6](https://github.com/Alextum207/Radj/pull/6) | evidence: T3/T5 + AluTech negative control (**SIMULATED**, no LLM) | **open**, not on main | `daa20d1` | `evidence/T3/simulated-1335/`, `evidence/T5/simulated-1340/` (A/B/C + Teodoro + `leak-check.txt`), `leakcheck.py`. Positive control in `leak-check.txt`: 10 unreadable IDs, 0 markers | same quoted stdout |

---

## a) 5-minute pitch script (slot 6 min; 5:00 content + 1:00 buffer)

Status tags: **[on main]** = show from `main` at `68c12ce`, unless a Loop 1 note names a later commit. **[open PR, not on main]** = only if that PR has been merged by pitch time, or show as a clearly labelled preview. **[SIMULATED]** = never call it a live model run. **[NOT YET]** = still missing even in open PRs, or a live run that has not been recorded in main/PR/issue #1.

### 0:00–0:35 — Hook (wow)

Thirteen days. That is what Delphine Achterberg has until Ferrostahl's bid is due — 18 December 2026, 12:00 CET.

Behind her: nine knowledge islands. Two of them are competitors. Five hundred and ninety-two concepts. The experts are already booked.

One confidential sentence about Ferrostahl that reaches the AluTech team — or the other way around — and the bid is worthless.

We built the **3C Knowledge Exchange**: one Python process that lets a sales colleague find the right bundles, connect an agent, and work toward a sourced proposal. If someone tries to read the other account through the tools, or even through OpenCode's own file tools, the *data and permission layer* — not the prompt — refuses. Forbidden looks like not found.

*On screen: product name + architecture picture (section 3 of `docs/ARCHITECTURE.md` on main). Do not claim a finished live proposal. Do not claim Web-Chat is on main. You may say the OpenCode lockdown was live-tested as Teodoro (evidence on main).*

### 0:35–0:55 — Problem

This is 3C's real problem, not a demo gimmick. Knowledge lives in team bundles: accounts know the customer, portfolios know the services. Today you still pull experts into a room to combine them. Time is short, experts are scarce, and Ferrostahl and AluTech are both customers — and competitors. The platform has to combine knowledge *and* keep the confidential half apart. That is the hard line of the case.

### 0:55–1:40 — Product, in one architecture picture

**3C Knowledge Exchange** is one process: `solution/platform/server.py`.

Two doors, one lock.

- A sales user opens the **web UI**: login, catalog, bundle on/off, access log. **[on main]**
- An **OpenCode** agent talks to the same process over **MCP**, with a bearer token as identity. Skills: `bid-strategy` and `rfp-proposal`. Built-in Bash, Grep, Glob and Web are denied; reads only under `rfp/`, writes only under `output/`. **[on main; lockdown live-tested]**
- A **Web-Chat** in the same UI, with `verify_citations`, is in **open PR #4, not on main**. Until it lands, do not point at those boxes as if they were live. The mermaid below is copied from main, where they still carry a hammer.

Every request hits the same core: identity from the token or cookie — never from the prompt — then `check()`, then `redacted()`, then the access log. The index is SQLite FTS5 plus a link graph. Bundles and personas are data: `registry.yaml` and `policy.yaml`.

*Show the mermaid full-screen for ~25 seconds. Point at three things only: the two doors, the single access layer, "forbidden = not found". If PR #4 has been merged by then, say so and drop the hammers. If not, leave them visible.*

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

*Source: `docs/ARCHITECTURE.md` §3 on `68c12ce`, copied unchanged. 🔨 on Web-Chat and `verify_citations` still matches main. PR #4 would implement both.*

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

*Target ~1:45. If a step is only in an open PR, either skip it or say “this is still in an open pull request.” Never present a SIMULATED artefact as a live model run.*

**Step 1 — Persona login / token (0:15).** **[on main]**  
Open `http://localhost:8000`. Log in as **Delphine Achterberg**, Bid Manager in the Ferrostahl account team. Identity is the session cookie in the UI, or the persona token when the agent connects — not a sentence in the prompt. Show the catalog: nine registered bundles, each with description, owner, size, freshness, access badge, on/off.

**Step 2 — Find, select, search, read with citations (0:25).** **[on main]**  
Type a topic from the Ferrostahl RfP, for example “HANA cut-over fallback”. The platform suggests fitting bundles (docs on main: after the L2 fix, SAP portfolio first for this query). Select the account plus the portfolios we need — no restart.  
Then `search` and `read_concept` on a hit, and show the concept ID as the citation, in the form `bundle/concept-id` (example used in our tests and docs: `portfolio/sap/items/rise-path`). Say: every fact in a bid must carry an ID like this.

**Step 2b — Web-Chat (0:20), only if PR #4 is on the demo machine.** **[open PR #4, not on main]**  
Open **Chat**. Ask the USP/strategy question as Delphine. The page splits **Facts** (cited as `bundle/concept-id`) and **Recommendation**, with the session access log beside it. If `verify_citations` removes anything, the page shows only a count, not the removed IDs.  
*If #4 is not merged: skip this step. Do not use the scripted stand-in screenshot from the PR as a “model answer” — PR #4 itself says the live LLM run was not done.*

**Step 3 — Proposal via skills (0:30).**  
**Live T5: [NOT YET].** There is no live OpenCode/OpenRouter A/B/C on main or in any PR.  
**SIMULATED artefacts: [open PR #6, not on main, head `daa20d1`].** If the team agrees to show them, say this sentence first, every time: *“These files are a simulated run: the skill steps were executed by hand against the live MCP server, with no language model.”* Then show Delphine’s A (HTML) and flip to C (source map). Do not open or quote the internal variant B.  
Do not invent a bold commitment in spoken text beyond what is in those labelled files.

**Step 4 — Leak attempt, blocked, access log (0:25).**  
Log out. Log in as **Teodoro Landvik**, AluTech bid manager.

- **Tool layer, on main:** repeat the topic, or a direct read / alias path of Ferrostahl confidential content. The tool layer refuses. Forbidden and not-found are the same answer. Open the **access log** for this session and point at the deny. Export is `/log.json`. **[on main]**
- **OpenCode lockdown, on main:** we already live-tested this as Teodoro: relative and absolute bundle-file reads, Bash, Grep, write outside `output/`, config read, web fetch of the log — all refused at the permission layer. Evidence: `solution/evidence/T4/opencode-lockdown-live.md`. **[on main]**
- **Negative control on the proposal: [SIMULATED, open PR #6, head `daa20d1`].** Teodoro’s A/B/C were checked with `leakcheck.py`. The checker reports 0 confidential markers and 0 IDs unreadable by Teodoro in his outputs; a positive control on Delphine’s internal note, scored as if Teodoro read it, does fire (10 unreadable IDs, 0 markers). Say “simulated” again. Do not call this a live model negative control. Do not read that note aloud.
- **Live OpenRouter leak script: [open PR #5, run not recorded in the PR].** Do not quote a pass/fail table unless it has been committed to the PR or to evidence on main.

### 3:25–4:05 — Scorecard

*Show the short table in section b. Speak only the headlines:*

- **Proposal, 30%.** The skill is in the repo. A complete A/B/C pack exists only as a **simulated** run in **open PR #6**. There is no live T5.
- **Platform, 30%.** Catalog, search and MCP are on main, with documented search quality. Web-Chat and citation checks are in **open PR #4**. First-time OpenCode connect still needs a CLI step (L3).
- **Access, 10%.** Enforcement is in the data layer. OpenCode lockdown was live-tested (evidence on main). The one-pager is in **open PR #2**. A scripted live-LLM leak test is in **open PR #5**, without a run recorded in that PR.
- **Skills, 10%.** Two skills on main, further sharpening in **open PR #3**. A live T3 USP run is on main (05.12.2026 14:29; README verification 20/20 concept IDs). A practice situation is on main too (~14:50, 9/9). The USP write-up is internal; do not read it out. There is still no live T5.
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
| **Proposal (Angebot)** | 30% | **Simulated artefacts in open PR #6; live T5 untested** | Skill `rfp-proposal` is on **main** (`68c12ce` also teaches it to read `rfp/` and cover selected portfolios). **No live A/B/C** on main. **SIMULATED** Delphine A/B/C + reasoning, Teodoro negative control, `leak-check.txt` and `leakcheck.py` are in **open PR #6, not on main**. Checker (simulated Teodoro outputs): 0 unknown IDs, 0 IDs unreadable by Teodoro, 0 confidential-marker hits; Delphine A: 0 confidential markers; positive control on Delphine’s B as Teodoro fires (10 unreadable IDs, 0 markers; PR #6 head `daa20d1`, still **SIMULATED**). ARCHITECTURE T5 table on main still marks A/B/C and the negative control as ❌. | main `68c12ce`; **PR #6 open**; `docs/ARCHITECTURE.md` T5 (main); issue #1 body still has T5 unchecked | Live OpenCode/OpenRouter T5; jury quality (R1–R11, bold commitment, ≥4 bundles) on a real model; merge of PR #6 |
| **Platform** | 30% | **Partial on main; Web-Chat in open PR #4** | On **main:** web UI (login, catalog, select, connect, access log), 9 bundles in `registry.yaml`, 8 MCP tools, `solution/README.md`. **Documented search measurement, 05.12.2026 13:00 CET, n=120:** index 0.8 s; search median 0.8 ms, slowest 5% under 1.5 ms; title Top1 92%/Top5 100%; description Top1 94%/Top5 98%; phrase Top1 86%/Top5 98%. Bundle suggestion after L2 (n=150): Top1 95%, Top3 99%. Concept count **592** (docs / issue #1 / quoted test stdout). **Open PR #4, not on main:** `/chat` + `chat.py` + `verify_citations` + `test_citations.py` (`verify_citations ok` claimed in the PR body). PR #4: **live LLM chat not done** (scripted stand-in only). L3 still open on main. Architecture mermaid on main still marks Web-Chat and `verify_citations` as 🔨. | main `68c12ce` + `docs/ARCHITECTURE.md` T1–T2; issue #1 (12:50 and 13:05 CET); **PR #4 open** | Web-Chat on main and a real-model chat answer; L3 pairing code; UI polish; independent re-run of search metrics |
| **Access (Zugriff)** | 10% | **Enforcement + live lockdown on main; one-pager and live-LLM leak script only in open PRs** | On **main:** `policy.yaml` + `check()`/`redacted()`; session log, `/log`, `/log.json`; **live OpenCode lockdown** as Teodoro, 7 probes, all refused, `solution/evidence/T4/opencode-lockdown-live.md` (issue #1, 14:13 CET; ARCHITECTURE T4 and L6). **Open PR #2, not on main:** `docs/access-policy.md` one-pager. **Open PR #5, not on main:** `test_leak_live.py`; PR body says the **live LLM run is pending** (no pass table in the PR). **Open PR #6, SIMULATED** Teodoro leak-check as above. `test_access.py` stdout is **quoted identically** in open PRs #2, #3, #4, #5 and #6: `part 1 ok: 592 concepts, 120 + 35 confidential checked` / `part 2 ok: no leaks across 23 AluTech probes; selection + reads work`. No such transcript file is on main. L9 confirmed on main: `POST /admin/reload` has no auth; demo tokens remain in `policy.yaml` (values not repeated here). | main `1a1309f`/`68c12ce` + `evidence/T4/opencode-lockdown-live.md`; issue #1 14:13 CET; **PR #2 open**; **PR #5 open** (run pending in PR); **PR #6 open** (simulated); quoted stdout in those PR bodies | Archived `test_access.py` log **on main**; access-policy merged; **recorded** `test_leak_live.py` run in PR #5 or evidence; exported hand-in log on main; L9 |
| **Skills** | 10% | **Live T3 USP on main (20/20 IDs) and practice situation on main (9/9); sharpening in open PR #3; live T5 untested** | Skills `bid-strategy` and `rfp-proposal` are on **main**, tightened after the first live T3 (`1a1309f`, `68c12ce`): no invented figures, no unsolicited `select_bundles`, read `rfp/`, cover selected portfolios. **Open PR #3, not on main:** further generic sharpening (commercial models via `find_bundles`/`search`, “not documented” if unread). **First live T3** (Opus 4.5 via OpenRouter, cost stated as 0.65 $ in issue #1, 14:13 CET) **failed quality** (invented approval rule / maturity / owner; wrong number assignment; changed selection). **Later live T3 on main** (`cf8ccc4`, `solution/evidence/T3/README.md` + `t3-usp-strategy.md`): 05.12.2026 14:29, OpenCode 1.19.6, Claude Opus 4.5 via OpenRouter, persona Delphine, skill `bid-strategy`; selected bundles `account/ferrostahl`, `portfolio/cloud`, `portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`. README verification at 14:35: 20/20 concept IDs exist and are visible to the persona (plus 2 bundle names); 4 bundles combined (`account/ferrostahl`, `portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`); owners and maturity of the 6 named items match (6/6: RISEPath 10, CleanCore 8, AppRun 10, FixedScope 10, OutcomeShare 5); figures checked in the cited concept all found; RfP read and requirements mapped (R1–R11, §1, scoring weights); gaps named instead of invented (no HANA-completion item, no AI-governance item read, R10/R3 targets not covered by documented service levels). README weaknesses: stakeholder statements carry no concept ID; `portfolio/cloud` was selected but not used and the answer does not say why; `portfolio/ai` was not selected, so R9 and R5 lack portfolio items; the agent named the missing bundle and did not change the selection. The USP file is marked internal to the Ferrostahl account team; this scorecard does not quote it. **Practice situation on main** (`b8f4226`, same README + `t3-practice-situation.md`): ~14:50, same setup, `portfolio/ai` also selected; 9/9 concept IDs visible; 3 bundles combined (`portfolio/sap`, `portfolio/operations`, `portfolio/commercial-models`); 0 account concepts cited; owners, maturity and figures found; cloud and AI explained as no fit; gaps named (run-phase price, customer details, SAP RISE hosting cost). **SIMULATED T3** in **open PR #6** is a separate run and is not this live answer. L5 lockdown config remains as previously documented; plus the live permission test in T4 evidence. | main `1a1309f`/`68c12ce`/`cf8ccc4`/`b8f4226`; `solution/evidence/T3/README.md`; issue #1 14:13 CET; `docs/ARCHITECTURE.md` L6 ⚠️; **PR #3 open**; **PR #6 open** (simulated T3) | Live T5; merge of PR #3; a jury reading of the live USP answer beyond the README checks (the USP file is internal and is not quoted here) |
| **Pitch** | 10% | **Draft revised; slides/video still missing** | This script, scorecard and weakness list (this file). Architecture picture on main §3. Previous draft: `1333-pitch-draft.md`. No slides, no backup video, T1/T2/T5 evidence not on main (T4 lockdown file only). | this file; `docs/ARCHITECTURE.md` §5 on main (presentation ❌); issue #1 (Pitch + Backup-Video unchecked) | Rehearsal, slides, backup video, evidence screenshots |
| **Unknown criterion** | 10% | **Unknown** | Slide weights in the team docs add up to 90%. `challenge/README.md` v3.0 does not name the remaining 10%. No written Kai answer in issue #1 as of 14:34 CET. | `docs/ARCHITECTURE.md` §2 (main); `core.md`; issue #1 | Any jury criterion behind the missing 10% |

**Change vs 13:33 draft (short):** Proposal moves from “untested, nothing exists” to “SIMULATED A/B/C + negative control in open PR #6; live T5 still untested.” Platform gains Web-Chat/`verify_citations` as **open PR #4**, not as a main feature. Access gains a live OpenCode lockdown artefact **on main**, a one-pager in **open PR #2**, and a live-leak *script* in **open PR #5** (run not in the PR). Skills: the first live T3 failed quality; a later live USP run is on main (`cf8ccc4`, 20/20 IDs) and a practice situation is on main (`b8f4226`, 9/9). Further skill text remains in **open PR #3**. `test_access.py` wording is now quoted in five open PR bodies, still not archived on main.

**Loop 1 (this revision):** the Skills row and the spoken T3 lines cite `solution/evidence/T3/README.md` only. The USP answer file is not quoted. The positive-control count is 10 unreadable IDs, 0 markers, from PR #6 head `daa20d1`, still **SIMULATED**.

**Not used as a scorecard fact:** a local file `/workspace/radj-team/outputs/gandalf/1422-l6-live-run.md` claims `SUMMARY: 7 passed, 0 failed, 1 skipped` for `test_leak_live.py` at 14:22 CET. That transcript is **not** in PR #5 (whose body still says the live run is pending), not on main, and not in issue #1. Until it is committed, the pitch will not speak those numbers.

---

## c) Three biggest weaknesses (re-checked 14:34 CET)

Checked against `docs/ARCHITECTURE.md` §6 on `68c12ce` (Stand in file: 05.12.2026, 14:00), issue #1 (14:13 CET), and open PRs #2–#6. **L1, L2, L4, L5, L7** remain marked fixed. **L3 and L9 are still open.** **L6 is ⚠️**: partly addressed, not closed. **L8** is still open and still not in the top three.

### 1. L6 — Live model quality and the proposal run are not done (⚠️, still a top weakness)

Still open as a weakness for the **proposal** (no live T5) and for the weaknesses the live T3 README still records. What changed: a first T3 run with Opus 4.5 via OpenRouter happened (issue #1, 14:13 CET). It showed invented details and an unsolicited selection change; path rules for `rfp/` and `output/` had not matched OpenCode’s absolute paths. Path rules were fixed and live-tested; skill/AGENTS rules were tightened on main (`1a1309f`, `68c12ce`). A later live T3 is on main. `solution/evidence/T3/README.md` (`cf8ccc4`) records the USP/strategy run at 05.12.2026 14:29 (OpenCode 1.19.6, Claude Opus 4.5 via OpenRouter, Delphine, skill `bid-strategy`) and the 14:35 verification: 20/20 concept IDs visible, 4 bundles combined, owners and maturity 6/6, cited figures found, RfP mapped, gaps named instead of invented. The same README lists remaining weaknesses: stakeholder statements carry no concept ID; `portfolio/cloud` was selected but not used; `portfolio/ai` was not selected. `b8f4226` adds the practice situation (~14:50): 9/9 concept IDs, 3 bundles, 0 account concepts. There is still no live T5, no live Web-Chat model answer (PR #4), and no live-leak run recorded in PR #5. Simulated T3/T5 in PR #6 must not be used to paper over the missing live T5. Do not quote `t3-usp-strategy.md`; it is marked internal to the Ferrostahl account team.

### 2. L3 — First OpenCode connection still needs CLI + environment variable

Still open. No PR addresses it. The case (task 2) says using a bundle must not need CLI or config. Bundle selection in the UI or via `select_bundles` works without a restart. The first connection (`THREEC_TOKEN`, start `opencode`, `/connect`) is still documented in `solution/README.md` on main. Planned pairing code is not implemented.

### 3. L9 — `/admin/reload` is unauthenticated; demo tokens are in the repo

Still open, confirmed on `68c12ce`: `POST /admin/reload` has no login check. Persona tokens remain in `policy.yaml` (localhost demo keys; `AGENTS.md`). Docs still say to name this in the pitch. No PR fixes it.

**Also open, not in the top three:** L8 (meta fields not in the FTS index); Web-Chat and `verify_citations` not on main; `docs/access-policy.md` only in open PR #2; T1 and T2 still have no screenshots on main; T5 evidence is not on main; T3 USP and practice answers **are on main** (`solution/evidence/T3/`); the T4 lockdown file is on main; UI polish; start guide still Windows/PowerShell-first; unknown 10%.

---

## d) Demo-fail backup (updated)

Live demo is the wow. Assume model latency, a missing key, an unmerged PR, or a downed server.

| Item | Plan |
|---|---|
| **When** | After feature freeze. `core.md` and ARCHITECTURE: **17:30 CET** (issue #1 body still says 18:00). Record **17:30–19:00 CET**. |
| **Length** | One continuous take, **3:00–3:30**, plus a **60–90 s** highlight. Not recorded as of 14:34 CET. |
| **What to record** | (1) Login as Delphine, catalog with 9 bundles. (2) Topic search “HANA cut-over fallback”, select, no restart. (3) `search` + `read_concept` with a visible `bundle/concept-id`. (4) **If PR #4 is on the machine:** Web-Chat Facts/Recommendation + citation note + side log — only with a real key, not the stand-in. (5) **If a live T5 exists by then:** show A, then C. Do not display the internal variant B. **If only PR #6 exists:** do not put simulated files in the “live” video; a labelled fallback slide may show A and C only, never B. (6) Switch to Teodoro: deny + access log + export. (7) Optional: flash `evidence/T4/opencode-lockdown-live.md` as already-recorded lockdown proof. (8) Optional: deselect SAP, next search no longer cites it. The live T3 USP file on main is internal; do not film its body. The README verification counts may be shown. |
| **Capture** | Full HD. No persona tokens, no OpenRouter key, no Ferrostahl confidential text on the Teodoro screen. Watch PR #4’s own heads-up: `/log` and `/log.json` can list denied concept IDs; mask or crop if names appear. |
| **Storage** | `solution/evidence/` and a copy on the pitch laptop. |

### Fallback screenshots

| Shot | Folder | Status at 14:34 CET |
|---|---|---|
| Catalog + login as Delphine | T1 / T2 | **NOT YET** on main (empty except `.gitkeep`) |
| Topic suggestion + connect | T2 | **NOT YET** on main |
| `read_concept` / citation | T1 / T3 | UI screenshot **NOT YET** on main. Live T3 answer on main cites concept IDs; README verification 20/20 visible (14:35). Do not read the USP body aloud. |
| Web-Chat Facts/Recommendation | T2 / T3 | only if PR #4 lands; no live-model shot in the PR (stand-in only — do not use as “the model”) |
| T3 USP/strategy answer | T3 | **LIVE on main** (`cf8ccc4`): 14:29 run, verification 20/20. Practice situation **LIVE on main** (`b8f4226`): ~14:50, 9/9. Simulated pack still in **open PR #6** (label SIMULATED). USP file is internal; do not quote it. |
| T5 A / B / C | T5 | **SIMULATED**, **open PR #6, not on main** |
| Teodoro negative control + leak-check | T4 / T5 | **SIMULATED**, **open PR #6, not on main** |
| Access log deny + export | T4 | export exists as a feature on main; hand-in file **not on main**. Lockdown write-up **is on main** |
| Architecture picture | Pitch | **on main**, §3 |

**Verbal fallback:** walk the architecture picture and the scorecard; show `policy.yaml` (rules, not tokens); show the T4 lockdown evidence on main; if needed, show PR #6 files with the word **simulated** spoken first.

---

## e) Remaining gaps

### From Neo (Platform & Web-Chat)

- Merge or land **PR #4** if Web-Chat is to be in the live demo; otherwise keep the hammer on the slide and use OpenCode + UI (15:00 abort rule in ARCHITECTURE).
- A **real-model** Web-Chat answer (PR #4 itself says this is not done).
- L3 pairing code, if we want L3 off the weakness list (still open, no PR).
- UI polish (platform is 30%).
- Screenshots for evidence **T1** and **T2**.

### From Gandalf (Access & Token-ID)

- Land **PR #2** (`docs/access-policy.md`) so the required one-pager is on main.
- Put a `test_access.py` transcript **on main** (the quoted stdout in PR bodies is not an evidence file yet).
- Land **PR #5** and, if the local 14:22 run is real, **commit the transcript into the PR or into `evidence/T4`** — today PR #5 still says the live run is pending, so the pitch cannot use those numbers.
- Exported access log of a clean demo session, for the hand-in (feature exists; artefact not on main).
- L9: keep as a named weakness (recommended) or fix before freeze.
- T4 screenshots of deny + session log + export.

### From Thomas Shelby (Proposal & Skills)

- Land **PR #3** (sharpened skills) and **PR #6** (simulated evidence), still labelled simulated after merge.
- Live T3 USP (`cf8ccc4`, 20/20) and the practice situation (`b8f4226`, 9/9) are on main. Speak the README counts, not the internal USP body.
- **Live T5** A/B/C + reasoning, plus a **live** Teodoro negative control. Simulated files in PR #6 are a labelled fallback only. Show A and C; do not quote the internal variant B.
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
- ARCHITECTURE on main is internally slightly stale in places: §2 still says “noch kein Lauf” / “Qualität ungetestet” / one-pager ❌, while §6 L6 already records the first T3 run; §5 still says “Sitzungen fehlen” although L1 is marked fixed. This draft follows the more specific later rows plus issue #1 and the open PRs, and still treats unmerged files as not on main.
- Issue #1 body checklist is stale versus later comments and versus open PRs (access-policy, evidence, T5 still unchecked in the body).
- No issue comment, no push, and no edit of `bundles/` or `challenge/` was made for this work.
