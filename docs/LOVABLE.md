# Building the frontend in Lovable

For a teammate working in **his own Lovable account, on his own computer**, against our Python backend (`solution/platform/server.py`). Self-contained: you only need this file plus the mock JSON files.

> The API contract ([`API.md`](API.md)) and the mock responses ([`mock/`](mock/)) are added in **PR #8** (branch `cursor/web-json-api-cors-0978`). Until it is merged, open them on that branch on GitHub (or `git fetch origin cursor/web-json-api-cors-0978`). The backend side of the API (`/api/*`, CORS, `solution/web/` serving) is part of the same PR.

## 1. Steps

1. In Lovable: **New project** (your own account/workspace).
2. Connect it to GitHub (Lovable: GitHub connector, "Connect project"). A repo of your own is fine, it does not need to be the Radj repo.
3. Put the files of `docs/mock/*.json` (from PR #8) into the project as `src/mock/<same file names>` (upload them in the chat, or add them to the repo and let Lovable sync).
4. Paste the prompt from section 2 as the first message.
5. Start in **mock mode**: open the preview with `?mock=1` (or flip the mock switch in the top bar). No backend needed.
6. Iterate with follow-up messages (design, polish). Keep the rules from section 4.

## 2. Prompt (paste everything inside the block)

````text
Build "3C Knowledge Exchange": a single-page web app where a sales colleague picks knowledge bundles and chats with an
AI agent that answers from those bundles with sourced facts and a recommendation. React + Vite + TypeScript + Tailwind +
shadcn/ui. It talks to an existing JSON backend (contract below). Do not build a backend and do not invent endpoints.

LOOK AND FEEL (wow, but clear)
- Dark theme by default, deep navy/near-black background with a soft radial gradient glow (blue to violet), shadcn/ui
  components and tokens, glass panels (bg-white/5, backdrop-blur-xl, 1px border-white/10, subtle shadow), rounded-2xl,
  Inter font, generous spacing, smooth 150-250 ms transitions, tasteful framer-motion fade/slide-in for answers and chips.
- Lucide icons. Accent color electric blue; green for allowed, amber for notes, red for denied. Good contrast, readable
  text sizes, keyboard accessible, responsive down to tablet width.
- Layout after login: top bar (logo, persona name + role badge, mock-mode switch, session id, Log out) and three areas:
  left = bundle picker, centre = chat, right = session access log panel (collapsible on small screens).

SCREENS AND BEHAVIOUR
1. Login: cards for the personas from GET /api/personas (name, role, team). Click = POST /api/login. Keep the returned
   token in memory + sessionStorage and send it on every call as `Authorization: Bearer <token>`. On any 401 go back to login.
2. Bundle picker (left): search box "What do you need? Describe a topic or paste a requirement" -> GET /api/bundles?q=
   (debounced; empty = all). Each bundle is a glass card: title, plain description, owner team + contact, "N concepts",
   "updated <date>", stale badge if stale > 0, access badge from `access` ("Full access" green, "No confidential
   content" amber, "Public only"/"No access" red, tooltip = access_reason), the top `matches` titles when searching, and a
   switch "Use in my chat" bound to `selected`. Toggling calls POST /api/select {bundles:[id], mode:"add"|"remove"} and
   updates from the response; show a small toast "Applies to the next answer". Show the current selection as chips above the chat.
   Token forecast chip next to the selection chips ("approx. <tokens_low/1000>k-<tokens_high/1000>k tokens for this question",
   tooltip = estimate.basis). Fill it from GET /api/whoami and update it from the `estimate` in every POST /api/select response,
   so it changes live when bundles are toggled. Show it before the user types; never compute it in the browser.
3. Chat (centre): composer with textarea, Ask button (Enter sends, Shift+Enter newline), example prompts are NOT hard-coded:
   show an empty state with the text "Select bundles on the left, then ask one question." Disable Ask when no bundle is
   selected. POST /api/chat {question}; it takes 10-60 s, so show an animated "Agent is searching the bundles..." state
   (shimmer, pulsing dots), timeout 180 s. Render the answer card as a split view:
   - left glass panel "Facts" (response.facts rendered as Markdown), right glass panel "Recommendation"
     (response.recommendation as Markdown), stacked on narrow screens. If facts is null, show one panel "Answer" with `answer`.
   - Citation chips: wherever the text contains a backticked `bundle/concept-id`, render a clickable monospace chip
     (also list all response.citations below the panels as chips with the concept title as tooltip). Clicking a chip opens
     a right-hand drawer/sheet that loads GET /api/concept/{concept-id} (id contains slashes, do not encode them) and shows
     title, type, bundle, sensitivity badge, selected metadata (owner, maturity, status, verified), the Markdown body, and
     links/backlinks as chips (click to navigate). "[citation removed]" in the text is shown as a muted struck-through pill
     with a tooltip "This citation could not be verified".
   - Counter bar under each answer (live feel: count-up animation when the answer arrives): "<usage.total_tokens> tokens"
     (if usage is null show "tokens n/a"), "<sources> sources", "<elapsed_ms/1000> s", model name small and muted.
   - Forecast vs actual on each answer card: "Forecast <estimate.tokens_low>-<estimate.tokens_high> vs actual <usage.total_tokens>
     tokens" (estimate comes with the chat response; if usage is null show only the forecast).
   - Citation-check note: if citation_check.removed > 0 show an amber alert with citation_check.note (exactly that text, never
     try to show which IDs were removed; the API does not return them). If 0, show a small green "All citations verified".
   - Keep the conversation history of this browser session (question + answer cards), newest at the bottom. After every answer
     refresh the access log.
4. Access-denied state: whenever GET /api/concept answers 404, show in the drawer a red glass card with a lock icon,
   title "Not available" and the API message verbatim ("Not found, or not accessible with your access rights."), nothing else,
   no guessing whether it exists. 403 `bundle_not_selected`: amber card with the message and a button "Select this bundle"
   (POST /api/select add, then retry). In the log panel denied rows get a red lock and the text from `reason`.
   Chat errors: 503 `llm_not_configured` -> friendly card "Chat is not configured on this server (no LLM key)";
   502 -> "The agent could not finish. Try again or ask a more specific question."; 401 -> login; network error -> retry hint.
5. Access log panel (right): GET /api/log?limit=60, refresh after every select/chat/concept read and via a refresh button
   (also a 10 s poll while the tab is visible). Header shows the session id; button "Start new session"
   (POST /api/session/new). Rows, newest first: time (HH:MM:SS), tool badge, concept (monospace; `null` shows
   "restricted"), decision pill (allowed green / denied red), reason as small muted text with truncation + tooltip.
   Summary line on top: "<n> allowed, <m> denied" for the visible rows.

CONFIGURATION (important)
- ONE config value for the backend base URL in `src/config.ts`: `export const BASE_URL = import.meta.env.VITE_API_BASE_URL ?? ""`
  (empty string = same origin, which is how it will ship). Provide a small settings popover (gear icon) to override the base
  URL at runtime (stored in localStorage); all fetches go through one `api()` helper that prefixes BASE_URL, adds the Bearer
  header, parses `{error, message}` errors into a typed ApiError, and never logs the token.
- MOCK MODE toggle in the top bar (default OFF, remembered in localStorage, automatically ON
  when the URL has ?mock=1). In mock mode the same `api()` helper answers from the
  JSON files in `src/mock/`: personas.json, login.json, logout.json, whoami.json, bundles.json, bundles-search.json (used when
  q is non-empty), select.json, chat.json (alternate with chat-citation-removed.json on every second question to show the
  amber note), concept.json (for any id that appears in a citation; any other id returns the 404 body from errors.json
  "404_not_found_or_denied" to show the denied state), log.json, session-new.json, errors.json. Add an artificial 600-1200 ms
  delay (chat: 2.5 s) so the loading states are visible. Mock mode needs no network and no login token.
  While mock mode is ON, show a clearly visible badge "DEMO DATA" in the top bar and on every answer card, so mock
  content can never be mistaken for real backend data.
- Build output must be static files: `vite build` to `dist/`, `base: "./"` in vite.config.ts (relative asset URLs), NO
  client-side routing (no react-router paths; use component state or the URL hash for tabs and drawers) so index.html works
  when served from any folder at `/`. No server-side code, no environment secrets, no external API keys, no CDN fonts
  (bundle fonts locally or use system-ui fallbacks) so it works offline.

BACKEND CONTRACT (JSON; errors are always {"error": "<code>", "message": "<text>"})
Auth: header `Authorization: Bearer <token>` on everything except personas/login/logout.
- GET  /api/personas -> {"personas":[{"id":"claudia","name":"Claudia Mertens","role":"Lead, SAP portfolio team","team":"portfolio-sap"}]}
- POST /api/login {"persona":"<id>"} -> {"token":"...","persona":{id,name,role,team}}   (400 unknown_persona)
- POST /api/logout -> {"ok":true}
- GET  /api/whoami -> {"persona":{...},"session":"claudia-135151-f57a","selected":["portfolio/sap"],"chat_enabled":true,"estimate":{"tokens_low":21100,"tokens_high":72300,"bundles":[{"id":"portfolio/sap","tokens":13219}],"basis":"..."}}
- GET  /api/bundles?q=<optional> -> {"query":"","selected":[...],"bundles":[{"id":"portfolio/sap","title":"3C SAP portfolio",
  "description":"...","owner_team":"portfolio-sap","contact":"Claudia Mertens","concepts_visible":22,"updated":"2026-11-17",
  "stale":0,"access":"Full access","access_reason":"...","selected":true,"matches":["3C.RISEPath ..."]}]}
- POST /api/select {"bundles":["portfolio/sap"],"mode":"set"|"add"|"remove"} -> {"selected":[...],"unknown":[],"estimate":{...same shape as in whoami}}
- POST /api/chat {"question":"..."} -> {"question":"...","answer":"markdown","facts":"markdown|null","recommendation":"markdown|null",
  "citations":[{"id":"portfolio/sap/items/rise-path","title":"3C.RISEPath ...","bundle":"portfolio/sap"}],
  "citation_check":{"removed":0,"note":null},   // removed = count only; note = text to show or null
  "sources":3,"usage":{"prompt_tokens":20892,"completion_tokens":508,"total_tokens":21400}|null,"model":"...","elapsed_ms":18400,"estimate":{...forecast made for this question}}
  errors: 400 bad_request, 401 not_logged_in, 502 llm_error, 503 llm_not_configured
- GET  /api/concept/<bundle>/<concept-id> -> {"id","title","bundle","type","description","sensitivity","metadata":{free-form},
  "body":"markdown","links":[{id,title,bundle}],"backlinks":[{id,title,bundle}]}
  errors: 401, 403 bundle_not_selected, 404 not_found (identical for "missing" and "not allowed")
- GET  /api/log?limit=60 -> {"session":"...","entries":[{"ts":"2026-12-05T13:51:27","tool":"read_concept",
  "concept":"portfolio/sap/items/rise-path"|null,"decision":"allowed"|"denied","reason":"..."}]}   (newest first)
- POST /api/session/new -> {"session":"<id>"}

RULES FOR THE UI
- Never hard-code answers, personas, bundle names or concept IDs in components; everything comes from the API or from the
  mock JSON files. Never display or request anything the API did not return. Do not try to reveal why something was denied.
- Treat all text from the API as untrusted: render Markdown safely (no raw HTML), no dangerouslySetInnerHTML.
- Provide clear empty, loading and error states everywhere, and make the whole app usable with the mock toggle alone.
````

## 3. API contract summary

Full contract with complete sample responses: [`API.md`](API.md). Mock responses for every endpoint: [`mock/`](mock/) (both added in PR #8).
Base URL `http://localhost:8000` (one value in the frontend). JSON in, JSON out. Errors are always `{"error": "<code>", "message": "<text>"}`.

| Method | Path | Auth | Purpose |
|---|---|---|---|
| GET | `/api/personas` | none | personas for the login screen |
| POST | `/api/login` | none | `{"persona": "<id>"}` -> token (also sets cookie) |
| POST | `/api/logout` | none | clears the cookie; with Bearer the client just forgets the token |
| GET | `/api/whoami` | Bearer | persona, session id, selected bundles, `chat_enabled` |
| GET | `/api/bundles[?q=]` | Bearer | catalog; with `q` only matching bundles, best first |
| POST | `/api/select` | Bearer | `{"bundles": [...], "mode": "set"\|"add"\|"remove"}`; applies to the next answer |
| POST | `/api/chat` | Bearer | `{"question": "..."}`; synchronous, 10-60 s |
| GET | `/api/concept/{bundle}/{concept-id}` | Bearer | read a cited concept (slashes stay slashes) |
| GET | `/api/log[?limit=]` | Bearer | access log of the current session, newest first |
| POST | `/api/session/new` | Bearer | start a new log session |

Auth header: `Authorization: Bearer <token>`.

Key response shapes:

```jsonc
// POST /api/login
{"token": "...", "persona": {"id": "...", "name": "...", "role": "...", "team": "..."}}

// POST /api/chat
{"question": "...", "answer": "markdown", "facts": "markdown|null", "recommendation": "markdown|null",
 "citations": [{"id": "<bundle>/<concept-id>", "title": "...", "bundle": "..."}],
 "citation_check": {"removed": 0, "note": null},      // removed = count only, note = text to show or null
 "sources": 3, "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},   // usage may be null
 "model": "...", "elapsed_ms": 18400}

// GET /api/concept/{id}
{"id": "...", "title": "...", "bundle": "...", "type": "...", "description": "...", "sensitivity": "...",
 "metadata": {}, "body": "markdown", "links": [{"id": "...", "title": "...", "bundle": "..."}], "backlinks": []}

// GET /api/log
{"session": "...", "entries": [{"ts": "...", "tool": "read_concept", "concept": "<id>|null",
                                "decision": "allowed|denied", "reason": "..."}]}
```

Errors: 400 `bad_request` / `unknown_persona`, 401 `not_logged_in`, 403 `bundle_not_selected`, 404 `not_found`, 502 `llm_error`, 503 `llm_not_configured`.

## 4. Gotchas

- **No client-side routing.** The app is served at `/` next to server routes (`/chat`, `/log`, `/connect`, ...). Use hash or component state for tabs/drawers, never paths like `/chat`.
- **Static build, relative assets.** `vite build` -> `dist/`, `base: "./"` in `vite.config.ts`. No server code, no secrets, no CDN fonts.
- **Bearer token, not cookie, across origins.** The login cookie is `SameSite=Strict`, so a `*.lovable.app` preview never sends it. Keep the token in memory/`sessionStorage`, never in the URL.
- **CORS is off by default.** For live mode the backend must be started with `RADJ_CORS_ORIGIN` set to your exact origin(s) (comma-separated). It only applies to `/api/*`. Set it **only to the real Lovable preview URL** (plus `http://localhost:5173` for local dev if needed), never `*` and never an origin you don't control: with credentials enabled, every listed origin may call the API as a logged-in persona.
- **Demo login, not production auth.** `/api/login` hands out a token for *any* persona without a password. That is intended demo behaviour for localhost; do not build real auth around it and do not expose the backend publicly longer than needed.
- **Mock mode must say so.** While mock mode is on, the UI shows a visible "DEMO DATA" label; never present mock answers as real.
- **404 = missing or denied.** Same status and body on purpose; never try to explain or guess why something is not available.
- **503 `llm_not_configured`** means the backend has no `OPENROUTER_API_KEY`; `GET /api/whoami` shows `chat_enabled`. Show a friendly card, not a crash.
- Chat needs a long client timeout (180 s). Render API text as safe Markdown only (no raw HTML).

## 5. Going live

1. **Base URL:** change the single config value (`BASE_URL` in `src/config.ts`; the prompt also adds a settings popover to override it at runtime). Empty string = same origin, which is how it ships.
2. **Run the backend** (key only via environment, never commit it):
   ```bash
   export OPENROUTER_API_KEY=<your key>
   export RADJ_CORS_ORIGIN=<exact origin of your Lovable preview, e.g. https://<name>.lovable.app>   # real preview URL only
   python solution/platform/server.py     # http://localhost:8000
   ```
   Several origins: comma-separated (e.g. add `http://localhost:5173` for local Vite dev).
3. **Backend on your machine, preview in the cloud?** The browser must reach it: expose it with a tunnel (e.g. cloudflared or ngrok pointing at `localhost:8000`), use the tunnel URL as base URL, and put the preview origin in `RADJ_CORS_ORIGIN`.
4. **Test with mocks off:** login as a persona, select bundles, ask, open a citation, check the access log.

### Handover to the Radj repo

1. Export/sync the Lovable project to GitHub, then `npm install && npm run build` (output in `dist/`).
2. Copy the build into the Radj repo:
   ```bash
   rm -rf solution/web && mkdir solution/web && cp -r <lovable-project>/dist/* solution/web/
   ```
3. Restart `python solution/platform/server.py`. The app is served at `/`, the old UI moves to `/classic`. Base URL empty (or `http://localhost:8000`), mock mode off. No CORS needed on the same origin.

**Deadlines:** feature freeze **17:30**, hand-in **19:45**.

## 6. Design brief

Wow/shiny, but clear.

- Dark theme, soft blue-to-violet radial glow, glass panels (translucent, blurred, 1px light border), shadcn/ui look, rounded corners, Inter, smooth short animations.
- **Facts | Recommendation** split view for every answer.
- **Citation chips** `bundle/concept-id` (monospace, clickable, open a concept drawer).
- **Live token + source counter** per answer (count-up animation, plus time and model).
- **Visible access-denied state** (red, lock icon, verbatim API message) and a **citation-check note** (amber alert when citations were removed, green "all verified" otherwise).
- **Bundle picker** with search, access badge and a "use in my chat" switch.
- **Session access-log panel** (allowed/denied rows, session id, refresh, new session).
- Colors: electric blue accent, green allowed, amber notes, red denied. Good contrast, keyboard accessible, usable down to tablet width.

## Follow-up prompt: token forecast (paste into Lovable on an existing build)

```
Add a token forecast to the existing chat UI. The backend already returns it; do not compute anything in the browser.
1. Next to the selection chips above the chat, add a small chip "Token forecast: approx. <tokens_low/1000>k-<tokens_high/1000>k
   tokens for this question" with `estimate.basis` as tooltip. Load it from GET /api/whoami -> estimate on start and replace it
   with `estimate` from every POST /api/select response (toggling a bundle must update the chip at once, with a short fade).
   With no bundle selected the chip still shows (low = high = the fixed prompt only).
2. On every answer card add the line "Forecast <estimate.tokens_low>-<estimate.tokens_high> vs actual <usage.total_tokens> tokens"
   using `estimate` and `usage` from the POST /api/chat response (if usage is null show only the forecast). Highlight the actual
   number green when it lies inside the forecast range, amber otherwise.
3. Mock mode: take `estimate` from whoami.json, select.json and chat.json. Do not show per-bundle token counts or any text that
   the API did not return.
```
