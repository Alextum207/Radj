<!-- LOVABLE:BEGIN -->
> [!IMPORTANT]
> This project is connected to [Lovable](https://lovable.dev). Avoid rewriting
> published git history — force pushing, or rebasing/amending/squashing commits
> that are already pushed — as it rewrites history on Lovable's side and the
> user will likely lose their project history.
>
> Commits you push to the connected branch sync back to Lovable and show up in
> the editor, so keep the branch in a working state.

## What Lovable manages

Rules outside this block are the project's own. Change the pieces below in
Lovable, not by hand. With the [Lovable MCP](https://mcp.lovable.dev)
connected, `send_message` asks Lovable to do it; otherwise ask the user to
use the editor.

- **Database.** Do not add or edit `supabase/migrations/` or `drizzle/`.
  Ask Lovable to change the schema.
- **Generated files.** Do not edit a file whose header says it is automatically
  generated.
- **AI gateway.** Keep model calls on Lovable's gateway, and keep
  `LOVABLE_API_KEY` out of browser code.
- **Connectors.** Lovable provides native connectors. `list_connectors` shows
  which are enabled; `add_connector` only returns the dashboard link. When a
  connector is enabled, calls go through the connector gateway and need
  `LOVABLE_API_KEY`. When Lovable does not provide one, users can bring their
  own key and store it in Secrets.
- **Secrets.** Lovable manages them. Do not put secret values in the repo.
<!-- LOVABLE:END -->

## 3C Knowledge Exchange (frontend for github.com/Alextum207/Radj)
- The app is a client for the existing JSON backend (docs/API.md in that repo); never add backend code or invent endpoints. Why: the Python platform owns access control.
- Every call goes through `api()` in src/api/client.ts; mock mode answers from src/mock/*.json via src/api/mock.ts, kept separate. Why: one place for base URL, bearer header and error typing.
- The login token lives only in React state (src/lib/session.tsx), never storage/URL/logs; logout clears the query cache and all view state. Why: no persona leakage between logins.
- Views (overlay #arbeitet, one-pager #ergebnis) use the URL hash, all inside the `/` route. Why: spec forbids client-side paths.
- The UI never computes rights or tokens; it only displays what the API returns. Why: enforcement is server-side.
- Production target is the static SPA from `bun run build:static` (vite.static.config.ts, entry spa/, base "./") copied to solution/web/; the TanStack Start setup only serves the Lovable preview. Why: the Python backend serves the build itself, with no Node/SSR server.
- Every response is checked against src/api/schemas.ts in dev only (warn with endpoint + field path, never values); src/mock/*.json mirror docs/mock in the repo and are tested against the schemas. Why: catch backend drift early.
- One chat works with all currently selected bundles; bundles are never opened as separate chats. Why: the goal is one offer built from the chosen knowledge.
