# Gemeinsamer Kontext (für alle Chats und Agenten)

Diese Datei ist der gemeinsame Wissensstand aller parallelen Chats. Details stehen in den verlinkten Dateien, hier nur Stand, Entscheidungen und Korrekturen.
Regeln: vor jeder Aufgabe lesen; nach Abschluss eintragen; Neuestes oben; Veraltetes nach „Ersetzt“ verschieben statt löschen; bei Widerspruch nachfragen.
Format der Einträge: `HH:MM (wer/welcher Chat) – Inhalt`.

## Aktueller Stand
Stand: 05.12.2026, 14:55

- **Plattform** (`solution/platform/`, ein Python-Prozess `server.py`): Katalog-UI, 8 MCP-Tools, Zugriff in `core.py` (`check()`, `redacted()`), Access-Log pro Sitzung. `test_access.py` part 1 + 2 grün.
- **Agent** (`solution/agent-workspace/`): OpenCode gesperrt (nur Skills `bid-strategy` und `rfp-proposal`, kein Bash/Grep/Web, keine Bundle-Dateien), live getestet → `solution/evidence/T4/`.
- 14:55 (Claude) – **T3-Übungssituation** (Konsumgüter, 3× ECC) gelaufen und geprüft: 9/9 IDs, alle Zahlen belegt, keine Account-Daten → `solution/evidence/T3/`. Delphine hat jetzt auch `portfolio/ai` gewählt (UI-Login war vorher Teodoro).
- **T3** gelaufen (14:29, Opus 4.5, Persona Delphine) und geprüft → `solution/evidence/T3/README.md`. Schwächen: Stakeholder-Aussagen ohne Concept-ID, `portfolio/cloud` gewählt aber ungenutzt, `portfolio/ai` fehlt für R5/R9.
- **Offen** (Details und Aufwand: `docs/ARCHITECTURE.md` Abschnitte 5 und 6):
  - T5: Angebot A (HTML), B, C + AluTech-Negativkontrolle
  - Evidence T1, T2, T5; Access-Policy-One-Pager; exportiertes Access-Log
  - L3: OpenCode verbinden ohne CLI (Kopplungscode)
  - L8: Frontmatter (`owner`, `maturity`) in den Suchindex
  - Pitch (5 Min Inhalt): Architekturbild, Scorecard, 3 Schwächen
- **Offene Frage:** Die Gewichte der Folie ergeben 90 %. Wofür stehen die fehlenden 10 %? → Kai fragen.

## Entscheidungen
- 15:00 (Claude) – `test_access.py` sichert jetzt Bundle-Auswahl und Sitzungen und stellt sie danach wieder her. Vorher hat ein Testlauf um 14:45 Delphines Auswahl überschrieben. Trotzdem: Test nicht laufen lassen, während jemand live mit dem Agenten arbeitet.
- 14:12 (Claude) – Der Agent darf keine Zahlen, Regeln oder Owner erfinden und ändert die Bundle-Auswahl nur auf ausdrücklichen Wunsch (`AGENTS.md` im Workspace, Skill `bid-strategy`, `select_bundles`).
- 13:05 (Claude) – OpenCode erlaubt nur unsere 2 Skills. Start mit `OPENCODE_DISABLE_CLAUDE_CODE_SKILLS=1` und `OPENCODE_DISABLE_EXTERNAL_SKILLS=1`.
- 13:00 (Claude) – Pitch: 5 Minuten Inhalt plus Puffer im 6-Minuten-Slot.
- 12:44 (Claude) – OKF-Concepts werden nicht zerteilt; Zitierformat überall `` `bundle/concept-id` ``.
- 11:55 (Claude) – Zugriff wird nur im Daten-Layer durchgesetzt, nie nur im Prompt. Verboten = identische Antwort wie „nicht gefunden“. Personas und Regeln nur in `policy.yaml`, Bundles nur in `registry.yaml`.

## Ersetzt / veraltet
- 14:35 – „T3: noch kein Lauf“ (`docs/ARCHITECTURE.md`, Zeile Angebot/Skills) → T3 ist gelaufen und geprüft, siehe oben.
- 14:12 – OpenCode-Pfadregeln relativ (`rfp/*`) → absolut (`*\agent-workspace\rfp\*`), weil OpenCode absolute Pfade prüft.
- 13:05 – „Füllwörter wie ‚over‘ verursachen den falschen Bundle-Vorschlag“ → gemessene Ursache: S/4HANA/HANA-Trennung, cut-over/cutover, große Bundles gewinnen durch Masse.
