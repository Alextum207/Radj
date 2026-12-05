# Exported access logs (hand-in: "the exported access log")

Exported 05.12.2026 ~15:35 with `Platform.read_log(persona, session)` – exactly what `/log.json` returns to that persona.

| File | Persona | Session | Content |
|---|---|---|---|
| `access-log-delphine-delphine-130443-5413.json` | Delphine Achterberg (Ferrostahl team) | T3 and T5 runs 13:26–15:27, plus automated test probes | 1112 entries, 531 denied |
| `access-log-teodoro-teodoro-144518-9531.json` | Teodoro Landvik (AluTech team) | T5 negative control 15:06–15:13, plus automated test probes | 2962 entries, 2460 denied |

- Denied entries are redacted in this view: no concept ID, reason = "Not found, or not accessible with your access rights." Exception by design: "bundle not selected" keeps the ID, because it only concerns content the persona may see. Verified before export: every denial that still names a concept is policy-allowed for that persona (1 per file).
- The full audit log with denial reasons stays on the server (`state/access-log.jsonl`, not in Git); `access-log-summary.md` holds earlier aggregates.
- Both sessions also contain entries from `test_access.py` / `test_api.py`, which run as the same personas.
