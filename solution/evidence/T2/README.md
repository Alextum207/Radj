# T2 evidence — choose a bundle and connect the agent

Prepared: 2026-12-05 14:37 CET (Europe/Berlin) by Hermione Granger · Evidence & Pitch.

**No UI or OpenCode-connect screenshots** were found on `main`, in open PRs, or in team staging. This folder does not commit runtime `selection.json` (gitignored state, not a facilitator demo).

Checked against `origin/main` **`cf8ccc4`** and open PRs #2–#6.

## What the challenge requires (challenge/README.md v3.0, task 2)

A non-technical user finds a bundle and connects it to OpenCode without a manual. Using a bundle must not need CLI, config, or a restart. Help choosing (description, owner, size, freshness, topic suggestion). Selection must actually limit the agent. Demo: topic from the Ferrostahl RfP → right bundle → connect → a question.

## What is already in the repo or in an open PR

| Artefact | Where | Notes |
|---|---|---|
| Catalog UI, `select_bundles`, `find_bundles` | `main` (`solution/platform/server.py`, `core.py`) | Selection is server-side per persona and applies to the next tool call. Encoded in `test_access.py` part 2. |
| Connect instructions | `solution/README.md` on `main` | First OpenCode connect still needs `THREEC_TOKEN` + CLI + `/connect`. This is **L3**, still open. No PR among #2–#6 implements the pairing-code fix. |
| Claimed bundle-suggestion quality | `docs/ARCHITECTURE.md` §4; issue #1 (13:05 CET) | After the L2 fix: Top1 95%, Top3 99% (n=150). **No raw ranking output in Git.** |
| Web-Chat in the same UI | **open PR #4, not on main** | `/chat` + `verify_citations`. Live LLM run **not done**. A scripted stand-in screenshot is mentioned in the PR body and is **not committed**. Do not present it as a real-model demo. |

## Gaps (owner: Neo)

- Screenshot of a catalog card (description, owner, size, freshness, on/off)
- Screenshot of topic search suggesting the right bundle for an RfP topic
- Screenshot or recording: change the selection, next answer changes
- OpenCode connect demo (ideally after an L3 fix)
- If PR #4 merges: a **live** (not stand-in) Web-Chat screenshot

This folder has no SIMULATED runs.
