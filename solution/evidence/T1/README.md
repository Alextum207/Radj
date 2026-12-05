# T1 evidence — platform to register knowledge bundles

Prepared: 2026-12-05 14:37 CET (Europe/Berlin) by Hermione Granger · Evidence & Pitch.

This folder is a pointer, not a screenshot pack. **No UI screenshots and no raw search-benchmark stdout** were found on `main`, in open PRs, or in team staging at the time this PR tree was built. Nothing here duplicates files that already live at their canonical repo paths.

Checked against `origin/main` **`cf8ccc4`** (2026-12-05 14:35:48 +0100) and open PRs #2–#6.

## What the challenge requires (challenge/README.md v3.0, task 1)

Add a bundle without a code change; full-text search over concept bodies; follow links; open a concept by ID; reserved `index.md` / `log.md` are not concepts; all nine bundles registered. Demo: architecture, how a bundle is added.

## What is already in the repo (do not copy those files here)

| Artefact | Path on `main` | Notes |
|---|---|---|
| Nine registered bundles | `solution/platform/registry.yaml` | `account/ferrostahl`, `account/alutech`, `portfolio/cloud`, `ai`, `robotics`, `sap`, `web`, `operations`, `commercial-models` |
| How to add a bundle (no code change) | `solution/README.md` | `python core.py add …` then `POST /admin/reload`. Start guide is Windows PowerShell. |
| Architecture picture and T1 table | `docs/ARCHITECTURE.md` sections 3 and 4 | Search-quality figures below are **claims** recorded there and in issue #1 (12:50 CET). They were not re-measured for this folder. |

## Claimed search measurements (unverified in this folder)

Source: `docs/ARCHITECTURE.md` §4 and issue #1 comment at 12:50 CET (n=120, 05.12.2026 13:00 CET). **No raw script output is in Git.**

- Index build: 0.8 s
- Search time: median 0.8 ms; slowest 5% under 1.5 ms
- Title query: Top1 92%, Top5 100%
- Description (5 words): Top1 94%, Top5 98%
- Text phrase: Top1 86%, Top5 98%
- Concept count cited with `test_access.py` quotes: 592

## Gaps (owner: Neo)

- Screenshot of the catalog with all nine bundles
- Screenshot or short recording of adding a bundle via CLI + reload
- Screenshot or MCP transcript: search, `links()`, `read_concept` by ID
- Raw search-quality / timing stdout, if the measurement is to be shown as a scored result

This folder has no SIMULATED runs.
