# T4 evidence — access management (pointers + sanitized log summary)

Prepared: 2026-12-05 14:37 CET (Europe/Berlin) by Hermione Granger · Evidence & Pitch.

Checked against `origin/main` **`cf8ccc4`** and open PRs #2–#6.

L6 live leak run: [1453-l6-live-run.md](1453-l6-live-run.md)

## Already on main — do not overwrite

| File | Path | What it is |
|---|---|---|
| OpenCode lockdown, live | `solution/evidence/T4/opencode-lockdown-live.md` | On `main` since `1a1309f` (14:12:57 CET). Live probes as Teodoro (file reads, write outside `output/`, etc.) plus a Delphine allowed-path check. Also described in issue #1 (14:13 CET). **This PR must not touch that file.** |

## In this PR (new)

| File | What it is |
|---|---|
| `access-log-summary.md` | **Aggregates only** (counts per persona, decision, tool, session, and bundle). No concept IDs, no titles, no bodies, no reason strings, no tokens. |

The raw platform log is **deliberately not included**. `GET /log.json` currently lists denied concept IDs; those IDs can be person-related. Including the raw export would put confidential-adjacent paths into a public repo.

## Access policy one-pager — not in this PR

The policy `solution/platform/policy.yaml` and the one-pager `docs/access-policy.md` are on main (`docs/access-policy-onepager.md` is the short hand-in page, also on main).

## `test_access.py` stdout — not in this PR

No standalone stdout file exists in Git. The same two lines are *quoted* in the bodies of PRs #2, #3, #4, #5 and #6. This PR does **not** invent a transcript from those quotes. The cloud agent that opens the PR should re-run the test on the PR branch (server already running) and fill the result line in the PR description.

Quoted wording (claim only, not an archived file):

```
part 1 ok: 592 concepts, 120 + 35 confidential checked
part 2 ok: no leaks across 23 AluTech probes; selection + reads work
```

## Related, out of scope here

- **PR #5** (open): `solution/platform/test_leak_live.py`. Live LLM run is not recorded in that PR.
- **PR #6** (open): SIMULATED Teodoro negative control under `solution/evidence/T5/simulated-1340/` — do not copy or overwrite.

## Gaps (owners)

- Official hand-in export of a clean session log, with concept IDs masked if the team agrees to change `/log.json` (Neo / Gandalf)
- Saved `test_access.py` stdout on the hand-in commit (Gandalf; this PR’s agent can attach a run in the PR body)
- Merge of PR #2 (one-pager)
- Recorded L6 live run on the current PR #5 head, including `/chat` after PR #4 (Gandalf)
