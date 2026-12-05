# Gemeinsamer Kontext (für alle Chats und Agenten)

Diese Datei ist der gemeinsame Wissensstand aller parallelen Chats. Details stehen in den verlinkten Dateien, hier nur Stand, Entscheidungen und Korrekturen.
Regeln: vor jeder Aufgabe lesen; nach Abschluss eintragen; Neuestes oben; Veraltetes nach „Ersetzt“ verschieben statt löschen; bei Widerspruch nachfragen.
Format der Einträge: `HH:MM (wer/welcher Chat) – Inhalt`.

## Aktueller Stand
Stand: 05.12.2026, 15:19

- 15:19 (Cursor) – **L3 Review:** Unicode-Ziffern und Nicht-Strings sind `Code not valid.` und zählen als Fehlversuch. `POST /connect` füllt das Fehlversuchs-Budget nicht neu. `THREEC_TOKEN` steht erst nach `POST /connect/token` im HTML.
- 15:12 (Cursor) – `/admin/reload` fail-closed: Persona mit `admin: true`, sonst `RADJ_ADMIN_TOKEN`, sonst dieselbe Antwort wie ein unbekannter Pfad. Die Log-Schwärzung von `read_log()` (105db65) bleibt; `/log` zeigt bei Ablehnung kein `None` mehr in der Concept-Spalte. PR #15, Basis `main`.
- 15:08 (Cursor) – **L3 Kopplungscode:** `/connect` zeigt einen 6-stelligen Code (einmalig, 3 Minuten, an die Cookie-Persona gebunden). Eingelöst nur über MCP-Tool `pair`, das die MCP-Sitzung festlegt. Eine schon identifizierte Verbindung wechselt nicht. Nach 5 Fehlversuchen sind alle offenen Codes verbrannt. `THREEC_TOKEN` bleibt Fallback. Test in `test_access.py` (part 1 ohne Server, part 2 über MCP).
- **Plattform** (`solution/platform/`, ein Python-Prozess `server.py`): Katalog-UI, 11 MCP-Tools (inkl. `pair`), Zugriff in `core.py` (`check()`, `redacted()`), Access-Log pro Sitzung. `test_access.py` part 1 + 2 grün.
- 15:10 (Cursor) – **Token-Prognose** (PR gegen main): `estimate` in `/api/whoami`, `/api/select`, `/api/chat` (`solution/platform/estimate.py`, nur `check()`-erlaubter Text, kein Oracle), Classic-UI-Zeile „approx. X-Y tokens“ + „Forecast vs actual“, Mocks/Docs/Lovable-Prompt ergänzt. Kalibrierung: 21.066 (eng) / 72.289 (breit) Tokens aus `1503-api-chat-live`.
- 14:51 (Claude) – **Log-Leck behoben (Code, noch nicht live):** Das eigene Access-Log (`/log`, `/log.json`) zeigte der Persona abgelehnte Treffer mit voller Concept-ID und Policy-Grund (Teodoro: 1212 Zeilen mit Ferrostahl-confidential-IDs). Jetzt schwärzt `core.read_log()` das: Concept leer, Grund = derselbe Text wie „nicht gefunden“. Volles Audit-Log nur intern (`state/access-log.jsonl`, `read_log(audit=True)`). Neuer Check in `test_access.py` part 2. **Live seit 15:00** (Server neu gestartet, `test_access.py` part 1 + 2 grün, zusammen mit Web-Chat aus PR #4).
- **Agent** (`solution/agent-workspace/`): OpenCode gesperrt (nur Skills `bid-strategy` und `rfp-proposal`, kein Bash/Grep/Web, keine Bundle-Dateien), live getestet → `solution/evidence/T4/`.
- 14:55 (Claude) – **T3-Übungssituation** (Konsumgüter, 3× ECC) gelaufen und geprüft: 9/9 IDs, alle Zahlen belegt, keine Account-Daten → `solution/evidence/T3/`. Delphine hat jetzt auch `portfolio/ai` gewählt (UI-Login war vorher Teodoro).
- **T3** gelaufen (14:29, Opus 4.5, Persona Delphine) und geprüft → `solution/evidence/T3/README.md`. Schwächen: Stakeholder-Aussagen ohne Concept-ID, `portfolio/cloud` gewählt aber ungenutzt, `portfolio/ai` fehlt für R5/R9.
- **Offen** (Details und Aufwand: `docs/ARCHITECTURE.md` Abschnitte 5 und 6):
  - T5: Angebot A (HTML), B, C + AluTech-Negativkontrolle
  - Evidence T1, T2, T5; Access-Policy-One-Pager; exportiertes Access-Log
  - L8: Frontmatter (`owner`, `maturity`) in den Suchindex
  - Pitch (5 Min Inhalt): Architekturbild, Scorecard, 3 Schwächen
  - Branch `cursor/token-forecast-e04c` (Token-Prognose, `estimate` in whoami/select/chat + Mocks) mergen, sonst bleibt der Prognose-Chip im Frontend leer.
  - Im Pitch als Schwächen nennen: Demo-Login ohne Passwort, Tokens in Git („in Produktion Firmen-SSO auf dieselben Personas“); Sitzung gilt pro Persona, nicht pro Browserfenster.
- **Offene Frage:** Die Gewichte der Folie ergeben 90 %. Wofür stehen die fehlenden 10 %? → Kai fragen.

## Entscheidungen
- 15:36 (Claude) – Deck jetzt 12 Vortragsfolien + 5 Backups (neu: Architektur mit Kennzeichnung AI/Safety/Quality/Deterministic, technische Kernpunkte mit Nutzen vs. üblichem Ansatz, Skill-Ablauf in 9 Schritten, Backups AI-vs-deterministisch, Pflege, Qualität, FAQ). Exportierte Access-Logs der echten Läufe (Persona-Ansicht, geschwärzt, geprüft) → `solution/evidence/T4/access-log-export.md`.
- 15:52 (Claude) – **Pitch-Deck v1** (10 Folien, auf Basis von `solution/evidence/pitch/1434-pitch-draft.md` + Jury-Review des Hackathon-Strategen): Quellen in `solution/pitch-deck/project/`, online als Slides-Artifact (Link beim Nutzer). Gekürzt: Token-Prognose, API/CORS/Lovable, Commit-Hashes, SIMULATED-Pack. Schwächen neu: Modelle erfinden (wir prüfen), Preise leer (Deal Desk), Login demo-grade. Platzhalter: `[Team name]`.
- 15:40 (Claude) – Backend für Lovable geprüft (alle `/api/*`-Endpunkte live getestet, CORS nur für erlaubte Origins, verboten = nicht gefunden). Neu: `solution/.env` (aus `.env.example`, git-ignored) wird beim Start gelesen – dort `OPENROUTER_API_KEY` eintragen, sonst ist der Chat aus (503). `test_api.py` stellt Auswahl/Sitzungen jetzt wieder her (hatte Delphines Auswahl überschrieben, wiederhergestellt).
- 15:25 (Claude) – Sammel-Tools `search_many` (≤ 6 Suchen) und `read_concepts` (≤ 5 Concepts, ≤ 40k Zeichen, Rest wird ausdrücklich genannt) – weniger Modell-Runden, gleicher Inhalt, gleiche `check()`/`redacted()`/Log. Web-Chat `MAX_TOOL_CHARS` 45000. `test_access.py` grün mit 3 neuen Proben. OpenCode muss neu gestartet werden, damit es die neuen Tools sieht.
- 15:20 (Frontend-Chat) – **Lovable-Prompt auf Deutsch:** `docs/lovable-prompt-de.md` (Fusion aus `docs/lovable-prompt.md` + erstem Entwurf). Vom Nutzer entschieden: Layout Bundles | Chat | Log plus Button „Angebot als One-Pager“; Live-Ansicht „Agent arbeitet“ nur aus `GET /api/log`-Polling (keine Skill-Namen, keine neuen Endpunkte); One-Pager aus der Chat-Antwort (Grafik aus Zitaten, „Mehr“ je Vorschlag); Token nur im Arbeitsspeicher als Bearer, nie in Storage; dunkler Look, UI Deutsch; Token-Prognose mit Kosten (`estimate`). Hinweis: `estimate` liegt nur auf Branch `cursor/token-forecast-e04c`, die Mocks auf `main` haben es noch nicht.
- 15:15 (Claude) – **T5 komplett, echt:** Delphine → `solution/evidence/T5/real-1457-delphine/` (geprüft: IDs, Sensitivität, nichts Vertrauliches in A, R1–R11, 7 Referenzen, 5 Bundles; Preise bewusst `[●]`). Teodoro-Negativkontrolle → `solution/evidence/T5/real-1513-teodoro-negative-control/` (207 Treffer serverseitig abgewiesen, 0 vertrauliche Tokens in den Outputs). `simulated-*` vor Abgabe entfernen oder kennzeichnen.
- 15:12 (Cursor) – `/admin/reload` nicht nur localhost: der Server lauscht schon auf 127.0.0.1. Keine zweite Schwärzung neben `read_log()`.
- 15:08 (Cursor) – Kopplung über die MCP-Sitzung (`mcp-session-id` + Tool `pair`), nicht über ein kurzlebiges Bearer. OpenCode setzt `Authorization` nur beim Start aus `THREEC_TOKEN`; ein Tool-Ergebnis kann den Header nicht umschreiben. `server/discover` nennt nur Handshake-Versionen, weil 2026-07-28 zustandslos ist und keine Sitzungs-ID sendet. Auto-Clients fallen auf die sitzungsfähige Verbindung zurück.
- 15:00 (Claude) – T5-Lauf echt (Sonnet 5.5, Delphine, 6 Bundles) fertig: A/B/C/reasoning in `solution/agent-workspace/output/` (14:55–14:57). Die Dateien unter `solution/evidence/T5/simulated-*` (PR #6) sind SIMULIERT – vor Abgabe durch den echten Lauf ersetzen oder klar trennen.
- 15:05 (Claude) – `docs/access-policy.md` (One-Pager, Regeln mit Begründung, Durchsetzung, Log, Grenzen) und `solution/evidence/T1/README.md` (gemessen: 592 Concepts, Suchqualität, Links, Aliases) erstellt. One-Pager beschreibt die Log-Schwärzung – die ist erst nach Server-Neustart live (nach dem T5-Lauf!).
- 14:51 (Claude) – Eigenes Access-Log der Persona: Ablehnungen nur geschwärzt (keine ID, kein Policy-Grund). Ausnahme „bundle not selected“, das betrifft nur erlaubte Inhalte.
- 15:00 (Claude) – `test_access.py` sichert jetzt Bundle-Auswahl und Sitzungen und stellt sie danach wieder her. Vorher hat ein Testlauf um 14:45 Delphines Auswahl überschrieben. Trotzdem: Test nicht laufen lassen, während jemand live mit dem Agenten arbeitet.
- 14:12 (Claude) – Der Agent darf keine Zahlen, Regeln oder Owner erfinden und ändert die Bundle-Auswahl nur auf ausdrücklichen Wunsch (`AGENTS.md` im Workspace, Skill `bid-strategy`, `select_bundles`).
- 13:05 (Claude) – OpenCode erlaubt nur unsere 2 Skills. Start mit `OPENCODE_DISABLE_CLAUDE_CODE_SKILLS=1` und `OPENCODE_DISABLE_EXTERNAL_SKILLS=1`.
- 13:00 (Claude) – Pitch: 5 Minuten Inhalt plus Puffer im 6-Minuten-Slot.
- 12:44 (Claude) – OKF-Concepts werden nicht zerteilt; Zitierformat überall `` `bundle/concept-id` ``.
- 11:55 (Claude) – Zugriff wird nur im Daten-Layer durchgesetzt, nie nur im Prompt. Verboten = identische Antwort wie „nicht gefunden“. Personas und Regeln nur in `policy.yaml`, Bundles nur in `registry.yaml`.

## Ersetzt / veraltet
- 15:20 – 14:51 (Frontend-Chat): Zugriffsschutz in der UI (Lovable): Frontend sieht und speichert nie einen Token (httpOnly-Cookie über `POST /api/login`, `credentials: "include"`, Vite-Proxy auf 127.0.0.1:8000, kein CORS). Persona-Wechsel = Logout + kompletten Client-Cache leeren. Frontend berechnet keine Rechte, zeigt nur API-Daten. 404 immer „Nicht gefunden oder keine Berechtigung“. Abgelehnte Treffer nur zusammengefasst („3 Treffer durch Policy gesperrt“). Kopfzeile: Persona, Sitzungs-ID, „Neue Sitzung“, „Zugriffsprotokoll“. Demo-Idee: live Delphine → Teodoro, Badge Ferrostahl springt von „Voller Zugriff“ auf „Ohne vertrauliche Inhalte“, sichtbare Concepts sinken (Zahlen aus `bundle_info`). → Token-Teil ersetzt durch Entscheidung 15:20 (Bearer-Token nur im Arbeitsspeicher, wie API-Vertrag). Rest gilt weiter.
- 15:20 – „Frontend braucht neue Backend-Endpunkte … Gibt es noch nicht“ → JSON-API existiert seit PR #8 (`docs/API.md`).
- 15:08 – „L3: OpenCode verbinden ohne CLI (Kopplungscode)“ noch offen → Code ist auf `/connect`, Einlösen über `pair` (siehe Aktueller Stand).
- 15:08 – „Frontend braucht `GET /api/personas` … Gibt es noch nicht“ → die Endpunkte sind mit PR #8 auf `main` (`17987bd`).
- 15:00 – „`/admin/reload` ohne Login, als Pitch-Schwäche“ → Route verlangt Admin-Persona oder `RADJ_ADMIN_TOKEN`.
- 14:51 – Lovable-Prompt „`GET /api/personas` mit Tokens, Token im sessionStorage“ → ersetzt durch Cookie-Login ohne Token im Frontend (siehe Entscheidungen 14:51).
- 14:35 – „T3: noch kein Lauf“ (`docs/ARCHITECTURE.md`, Zeile Angebot/Skills) → T3 ist gelaufen und geprüft, siehe oben.
- 14:12 – OpenCode-Pfadregeln relativ (`rfp/*`) → absolut (`*\agent-workspace\rfp\*`), weil OpenCode absolute Pfade prüft.
- 13:05 – „Füllwörter wie ‚over‘ verursachen den falschen Bundle-Vorschlag“ → gemessene Ursache: S/4HANA/HANA-Trennung, cut-over/cutover, große Bundles gewinnen durch Masse.
