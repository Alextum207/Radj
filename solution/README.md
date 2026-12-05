# solution – 3C Knowledge Exchange

## Start (Windows, PowerShell)
```powershell
cd solution
python -m venv .venv; .venv\Scripts\pip install -r requirements.txt
cd platform; ..\.venv\Scripts\python server.py      # UI http://localhost:8000  ·  MCP http://localhost:8000/mcp
```
Check that nothing leaks (with the server running, in a second terminal): `..\.venv\Scripts\python test_access.py`

## Web chat (optional, needs an LLM key)
Set `OPENROUTER_API_KEY` (and optionally `OPENROUTER_MODEL`, default `anthropic/claude-sonnet-4.5`) in the environment of the server process, then open **Chat** in the UI.
Easier: copy `solution/.env.example` to `solution/.env` (git-ignored) and fill in the key; `server.py` reads it at start. `RADJ_CORS_ORIGIN` can go there too. Real environment variables win over `.env`. Without the key the chat page shows a hint instead of an answer.
`python platform/test_citations.py` tests `verify_citations` and needs neither server nor key.

## JSON API, CORS and the Lovable web build
`docs/API.md` documents the `/api/*` endpoints for the web UI (`docs/mock/*.json` = sample responses, `docs/lovable-prompt.md` = the Lovable prompt).
`RADJ_CORS_ORIGIN=http://localhost:5173 python server.py` allows that origin for `/api/*` (default: CORS off).
If `solution/web/index.html` exists at start, that build is served at `/` and the classic UI moves to `/classic`.
`python platform/test_api.py` (server running) checks the API, denied == not found, CORS and the mock files.
`python platform/test_login.py` checks username/password login against a temporary `RADJ_USERS_DB`.

## Accounts and login

A username maps to a persona in `platform/policy.yaml`. Login only selects that persona and then issues the same token and cookie as the demo login. Every later request still takes identity from the token or the cookie. `check()` and `redacted()` are unchanged. There is no registration endpoint and no request that creates a user or picks a persona for someone who is not already that user.

Create accounts with the CLI. The password is prompted twice and is not stored in the shell history. The persona id must already exist in `policy.yaml`.

```powershell
cd solution\platform
python users.py add <username> <persona>
python users.py list
python users.py remove <username>
```

`list` prints username, persona and created_at. It does not print the hash or the salt.

Environment (see `solution/.env.example`). Do not commit real values:

- `RADJ_USERS_DB` — sqlite file. Default `solution/data/users.db`, which is git-ignored.
- `RADJ_DEMO_LOGIN` — `1` (default) keeps demo login working: `POST /api/login` with `{"persona": ...}` and the classic `POST /login` persona button. `0` rejects both with the same 401 as a bad password and sets no cookie. Password login stays available either way.
- `RADJ_USERS_SEED` — optional, for a local demo only: `user:persona:password;user2:persona2:password2`. Missing usernames are inserted the next time the database is opened. **Never commit this value.**

After 8 failed attempts from the same IP within 10 minutes, further attempts get that same 401 until the window passes, including a correct password. A successful login clears the count. Passwords are not written to the log.

### POST /api/login

Password login (the frontend can send this; the response shape is the demo login's shape):

```http
POST /api/login
Content-Type: application/json

{"username": "ada", "password": "the-password"}
```

Success `200`. The `token` cookie is HttpOnly and SameSite=Strict. `token` and `persona` are the persona's existing record in `policy.yaml`:

```json
{"token":"<persona token from policy.yaml>","persona":{"id":"delphine","name":"Delphine Achterberg","role":"Bid Manager, Ferrostahl account team","team":"account-ferrostahl"}}
```

Unknown user and wrong password are the same `401`, with no `message` and no other body:

```json
{"error":"invalid_credentials"}
```

Demo mode (`RADJ_DEMO_LOGIN` unset or `1`), which the current UI uses. Unknown persona stays `400` with `{"error":"unknown_persona","message":"Unknown persona. See GET /api/personas."}`:

```http
POST /api/login
Content-Type: application/json

{"persona": "delphine"}
```

The `200` body and the cookie are the same as for a password login of a user mapped to that persona. With `RADJ_DEMO_LOGIN=0` this body, and the classic `POST /login` form, is `401` `{"error":"invalid_credentials"}` with no cookie.

## Connect OpenCode
```powershell
npm i -g opencode-ai
cd solution\agent-workspace
$env:OPENCODE_DISABLE_CLAUDE_CODE_SKILLS = 1; $env:OPENCODE_DISABLE_EXTERNAL_SKILLS = 1   # only the team's skills
opencode            # leave THREEC_TOKEN unset; then /connect -> OpenRouter -> paste the team key; /models -> choose a model
```
Sign in on http://localhost:8000/connect and read the 6-digit code. Tell the agent `verbinde mich mit <code>`.
The code works once, for 3 minutes, and only for the person who is signed in. OpenCode sends an empty bearer when
`THREEC_TOKEN` is unset, so the MCP session starts anonymous and the `pair` tool binds it. Setting `THREEC_TOKEN`
to the key on that page still works; a pairing code cannot switch that connection to someone else.
After that, users pick bundles in the UI or by asking the agent. No restart needed.

## Register a bundle (no code change)
```powershell
cd solution\platform
..\.venv\Scripts\python core.py add account/newco ../../bundles/account/newco --team account-newco --title "NewCo account" --description "..."
curl -X POST http://localhost:8000/admin/reload -H "Authorization: Bearer $RADJ_ADMIN_TOKEN"
```
Set RADJ_ADMIN_TOKEN in solution/.env before the demo, otherwise restart the server after setting it.
Access rules and personas: `platform/policy.yaml` (data, reload the same way). Reload answers only for a persona with `admin: true`, or for that bearer token when none is marked. Otherwise, and for any method other than POST, the response is the same 404 as an unknown path.

## Contents
| Path | What |
|---|---|
| `platform/core.py` | Registry, OKF parsing, FTS5 search, link graph, access check, redaction, access log, CLI |
| `platform/server.py` | MCP tools for the agent + web UI |
| `platform/users.py` | Local username/password accounts mapped to a persona (CLI only) |
| `platform/test_login.py` | Password-login checks (temporary `RADJ_USERS_DB`) |
| `platform/registry.yaml` / `policy.yaml` | Registered bundles / personas and access rules |
| `platform/test_access.py` | Leak and function tests |
| `platform/chat.py` | Web-chat agent loop (OpenRouter, calls the same tool functions as MCP) |
| `platform/test_api.py` | JSON API, CORS and mock-file checks (server running) |
| `platform/test_citations.py` | `verify_citations` test (no key needed) |
| `agent-workspace/` | OpenCode workspace: MCP connection, locked-down permissions, skills `bid-strategy` and `rfp-proposal` |
| `evidence/T1..T5/` | Hand-in evidence |
