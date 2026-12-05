# solution – 3C Knowledge Exchange

## Start (Windows, PowerShell)
```powershell
cd solution
python -m venv .venv; .venv\Scripts\pip install -r requirements.txt
cd platform; ..\.venv\Scripts\python server.py      # UI http://localhost:8000  ·  MCP http://localhost:8000/mcp
```
Check that nothing leaks (with the server running, in a second terminal): `..\.venv\Scripts\python test_access.py`

## Connect OpenCode (one time per user)
```powershell
npm i -g opencode-ai
cd solution\agent-workspace
$env:THREEC_TOKEN = "<your key from the 'Connect agent' page in the UI>"
$env:OPENCODE_DISABLE_CLAUDE_CODE_SKILLS = 1; $env:OPENCODE_DISABLE_EXTERNAL_SKILLS = 1   # only the team's skills
opencode            # then /connect -> OpenRouter -> paste the team key; /models -> choose a model
```
After that, users pick bundles in the UI or by asking the agent. No restart needed.

## Register a bundle (no code change)
```powershell
cd solution\platform
..\.venv\Scripts\python core.py add account/newco ../../bundles/account/newco --team account-newco --title "NewCo account" --description "..."
curl -X POST http://localhost:8000/admin/reload
```
Access rules and personas: `platform/policy.yaml` (data, reload the same way).

## Contents
| Path | What |
|---|---|
| `platform/core.py` | Registry, OKF parsing, FTS5 search, link graph, access check, redaction, access log, CLI |
| `platform/server.py` | MCP tools for the agent + web UI |
| `platform/registry.yaml` / `policy.yaml` | Registered bundles / personas and access rules |
| `platform/test_access.py` | Leak and function tests |
| `agent-workspace/` | OpenCode workspace: MCP connection, locked-down permissions, skills `bid-strategy` and `rfp-proposal` |
| `evidence/T1..T5/` | Hand-in evidence |
