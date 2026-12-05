# T2 evidence — choose a bundle and connect it

Run: 2026-12-05 16:27:06 CET (Europe/Berlin).
Server: `python solution/platform/server.py` on `http://127.0.0.1:8000/`.
Git: `main` `b9e5c7b88f0f6b2706a23149f123a9863e947c57`, 0 behind `origin/main` when the run started.
Persona: Delphine Achterberg, Bid Manager, Ferrostahl account team. Signed in on the catalog page with the button that shows her name.

Headless Chrome, viewport 1400×1100. These files contain no token, cookie, or pairing code.

## Steps

1. Opened `http://127.0.0.1:8000/` and signed in as Delphine Achterberg.
2. Entered `S/4HANA cut-over` and chose Find bundles.
3. Saved `live-1627/search-suggestions.png`. The page heading was `Suggested for: S/4HANA cut-over`. Cards, in order:
   - Ferrostahl account (`account/ferrostahl`) — Connect to my agent
   - 3C SAP portfolio (`portfolio/sap`) — Connect to my agent
   - AluTech account (`account/alutech`) — Connect to my agent
   - 3C Operations portfolio (`portfolio/operations`) — Connect to my agent
   - 3C AI portfolio (`portfolio/ai`) — Connect to my agent
   Status line: `Your agent currently uses: nothing yet. Changes apply to the agent's next answer.`
   Forecast line: `approx. 6,700-6,700 tokens for this question`
4. Chose Connect to my agent on the `portfolio/sap` card.
5. Saved `live-1627/connected-bundle-forecast.png`. The page stayed on `/?q=S/4HANA cut-over`. The SAP card was marked selected and its button read `Disconnect from my agent`.
   Status line: `Your agent currently uses: portfolio/sap. Changes apply to the agent's next answer.`
   Forecast line: `approx. 21,100-21,100 tokens for this question`
6. Posted one question to `/api/chat`: `Who owns the S/4HANA cut-over offering?`
   The server process had `OPENROUTER_MODEL=google/gemini-3.5-flash-lite`.
   `OPENROUTER_API_KEY` was unset in the environment. The response was HTTP 503. The model was not called.

## Files

| File | What it is |
|---|---|
| `live-1627/search-suggestions.png` | Search suggestions, nothing connected yet |
| `live-1627/connected-bundle-forecast.png` | `portfolio/sap` connected, forecast line visible |
| `live-1627/answer.json` | HTTP status and body of that `/api/chat` call |

`1503-api-chat-live.md` is an earlier chat log. It is not this run.

## Forecast vs actual

`answer.json` body, verbatim:

```json
{
  "error": "llm_not_configured",
  "message": "The chat is not configured: no LLM key is set on the server."
}
```

HTTP status recorded in the same file: `503`.

That body has no `estimate` and no `usage`. This run has no actual token count. The forecast shown after `portfolio/sap` was connected is the line in `connected-bundle-forecast.png`: `approx. 21,100-21,100 tokens for this question`.

LLM step: blocked. No `OPENROUTER_API_KEY` in the environment, so no answer was produced.
