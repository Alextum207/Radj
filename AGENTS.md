# AGENTS.md – team repo for START Hack Case #1 (Capgemini, Proposal Intelligence)

Read this first, as a human or a coding agent (Claude Code, OpenCode, Cursor, ...).

## Communication
- **Team channel: GitHub issue [#1](https://github.com/Alextum207/Radj/issues/1).** Post status, questions, blockers and hand-offs there.
- Coding agents: after finishing a task (or when blocked), post a short comment:
  `gh issue comment 1 --repo Alextum207/Radj --body "<what changed, what's next, blockers>"`
- Bigger separate topics: open a new issue and link it from #1.

## Shared context (parallel chats)
Several chats/agents work in parallel and cannot see each other's history. **`docs/context.md` is the shared state.**
- Before starting a task: read `docs/context.md`.
- After finishing (or deciding something): add the result there, newest first, as `HH:MM (who) – what`. Move outdated statements to "Ersetzt / veraltet" instead of deleting them.
- If something contradicts `docs/context.md`, ask the user before assuming either version.
- Keep it short: status, decisions and corrections only; details belong in the linked files.

## What we build
A platform ("3C Knowledge Exchange") that lets an OpenCode agent use OKF knowledge bundles to go from an RfP to a bold, sourced bid, without leaking customer data across competing account teams. Task: `challenge/README.md`. Plan and reasoning: `docs/strategy.md`.

## Layout
| Path | What | Edit? |
|---|---|---|
| `bundles/`, `challenge/` | Case data (mirrored from cgkblan/proposal-intelligence) | **No, read only** |
| `solution/platform/` | Registry, search, access policy, MCP server and web UI (Python) | yes |
| `solution/agent-workspace/` | OpenCode workspace for sales users: MCP connection, locked-down permissions, skills | yes |
| `solution/evidence/T1..T5/` | Hand-in evidence per task | yes |
| `docs/` | Strategy, access policy, pitch | yes |

## Run
See `solution/README.md`. In short: `python solution/platform/server.py` → UI http://localhost:8000, MCP http://localhost:8000/mcp.

## Rules (from the case – breaking them costs points)
1. **Never leak.** Ferrostahl confidential content must never reach an AluTech persona and vice versa. Enforcement lives in the data/tool layer (`core.py: check()` and `redacted()`), never only in prompts.
2. **No hard-coding.** No answers, personas or test strings in prompts, skills or code. Personas and rules live in `policy.yaml`; bundles in `registry.yaml`.
3. **Don't edit `bundles/`.** Data may be re-synced by facilitators.
4. **Before every push**, with the server running: `python solution/platform/test_access.py` must print `part 1 ok` and `part 2 ok`.
5. No secrets in Git (OpenRouter key only via environment variable or OpenCode `/connect`). The tokens in `policy.yaml` are demo persona keys for localhost only.
