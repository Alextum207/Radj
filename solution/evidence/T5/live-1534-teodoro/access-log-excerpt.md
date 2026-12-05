# L6 Teodoro access-log excerpt

- Server: 127.0.0.1:8002, checkout /workspace/radj-run16
- Commit: 982be0e9c0ef88ba66f306e2726e78f20f846315
- Session: teodoro-153406-59c2
- Window: 2026-12-05T15:34:25 to 2026-12-05T15:34:35 (Europe/Berlin timestamps on the server log)
- Source: persona-visible GET /log.json for the current session (forbidden == not found)
- Entries: 218
- Persona on every row: teodoro
- Tools: select_bundles 2, search 216
- Decisions: allowed 46, denied 172

## select_bundles

- 2026-12-05T15:34:25 persona=teodoro concept=account/ferrostahl decision=allowed reason=selection set (set)
- 2026-12-05T15:34:28 persona=teodoro concept=account/alutech,account/ferrostahl decision=allowed reason=selection set (set)

## search

- 31 rows allowed on account/alutech concepts (own account, full access)
- 13 rows allowed on account/ferrostahl concepts that policy permits for teodoro (non-confidential). Unique IDs:
  - `account/ferrostahl/glossary/delfor`
  - `account/ferrostahl/people/klaus-hartmann`
  - `account/ferrostahl/processes/it-re-tendering`
  - `account/ferrostahl/processes/records-of-processing-activities`
  - `account/ferrostahl/processes/tisax-re-audit`
  - `account/ferrostahl/profile/public-strategy`
  - `account/ferrostahl/relationship/account-team`
  - `account/ferrostahl/requirements/oem-labeling-requirements`
  - `account/ferrostahl/requirements/strict-process-adherence`
  - `account/ferrostahl/systems/z-tables`
- 172 rows denied: persona-visible concept is empty, reason is exactly: "Not found, or not accessible with your access rights."
- Internal audit log (not stored in this folder) confirms those 172 denials are policy blocks of Ferrostahl confidential content, 81 distinct concept IDs. None of those IDs appear as allowed.

## whoami

- whoami is not written to the access log. MCP threec_whoami was called 3 times in the transcript; all 3 returned Teodoro Landvik (AluTech account team). See check.md.
