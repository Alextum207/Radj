# Architektur & Vorgehen – 3C Knowledge Exchange

Stand: 05.12.2026, 14:00 (L1, L2, L4, L5, L7 behoben; OpenCode-Sperre live getestet). Grundlage: Case-Folie #1 (Capgemini), `challenge/README.md` v3.0 (verbindlich), Code in `solution/`.
Legende: ✅ fertig und geprüft · ⚠️ vorhanden, aber mit Mangel · ❌ fehlt · 🔨 heute bis 15:00 (MVP) · 🧪 nur wenn MVP grün · 💡 nach dem Hackathon

## 1. Auftrag laut Case

**Problem (Folie):** Das Wissen von 3C liegt verteilt in Teams, Experten sind knapp. Jedes Team stellt sein Wissen als Bundle bereit, das sind bisher Wissensinseln. Ein Agent soll sie kombinieren.

**Challenge (Folie):** Eine Plattform, auf der Bundles registriert werden. Nutzer wählen sie aus und verbinden sie mit ihrem Agenten. Die Bundles sind vor unbefugtem Zugriff geschützt. Am Ende werden sie in Skills kombiniert, und es entsteht ein Angebot, das die passenden Portfolio-Elemente zu einem attraktiven Angebot verbindet.

**Vorgaben (Folie):** OpenCode als Harness, Obsidian optional, Stack und OSS frei. Gestellt werden 9 OKF-Bundles (2 Kunden, 7 Portfolios), eine Ausschreibung und LLM-Zugang.

**Harte Regeln (challenge/README):**
1. Kein Leck zwischen Ferrostahl und AluTech.
2. Nichts hart kodieren, die Facilitators variieren die Prompts.
3. Bundles nicht ändern.

## 2. Bewertung → Komponenten → Stand

| Kriterium (Folie) | Frage der Jury | Unsere Antwort | Stand |
|---|---|---|---|
| **Angebot 30 %** | Mutiges Angebot, das das Portfolio gut einsetzt | Skill `rfp-proposal` (A/B/C + Reasoning) auf Basis von `bid-strategy`; Bold Commitment nur, wenn ein Modell aus `portfolio/commercial-models` es deckt | ⚠️ Skill da, **noch kein Lauf** |
| **Plattform 30 %** | Wie werden die Bundles angeboten, wie einfach lassen sie sich nutzen? | Katalog-UI (Beschreibung, Owner, Größe, Aktualität, Zugriff, An/Aus), Themen-Vorschlag, 11 MCP-Tools inkl. `pair`, Volltextsuche | ✅ Kopplungscode auf `/connect` (L3) |
| **Zugriff 10 %** | Wie wird die Sichtbarkeit gesteuert und durchgesetzt? | `policy.yaml` + `check()` + `redacted()` im Daten-Layer, Access-Log pro Sitzung | ✅ / ❌ One-Pager |
| **Skills 10 %** | Wie gut werden die Bundles im Chat kombiniert? | `bid-strategy`: Account + Portfolios + Kommerzmodelle, Fakten getrennt von Empfehlung, fehlende Bundles benennen | ⚠️ von OpenCode erkannt, **Qualität ungetestet** |
| **Pitch 10 %** | – | 6 Minuten Slot, Inhalt laut Abgabeliste: Architektur in einem Bild, eigene Scorecard, drei größte Schwächen | ❌ |

Die Gewichte der Folie ergeben 90 %. Wofür die fehlenden 10 % stehen, ist offen und bei Kai zu erfragen.
Die Abgabeliste nennt eine **5-Minuten**-Abschlusspräsentation, der Pitch-Slot ist **6 Minuten**. Wir planen 5 Minuten Inhalt plus Puffer.

## 3. Architektur in einem Bild

```mermaid
flowchart LR
  subgraph Nutzer
    S["Sales / Bid Manager<br/>(Browser)"]
    OC["OpenCode Agent ✅<br/>Skills: bid-strategy, rfp-proposal<br/>Bash, Grep, Glob, Web gesperrt"]
  end

  subgraph Plattform["3C Knowledge Exchange (ein Python-Prozess, server.py)"]
    UI["Web-UI ✅<br/>Login · Katalog · Bundle an/aus · Access-Log"]
    CHAT["Web-Chat 🔨<br/>Agent-Loop, Skills als Systemprompt<br/>Antwort: Fakten / Empfehlung"]
    MCP["MCP-Server ✅<br/>pair · whoami · list/find/select_bundles<br/>search · search_many · read_concept · read_concepts · links · browse"]
    VC["verify_citations 🔨"]
    subgraph Kern["Zugriffsschicht core.py (einziger Weg zu den Daten)"]
      ID["Identität = Token/Cookie/Code ✅<br/>nie aus dem Prompt"]
      CHK["check() ✅: Policy × Auswahl<br/>verboten = nicht gefunden"]
      RED["redacted() ✅: Links, Quellen, Fußnoten<br/>auf Verbotenes entfernt"]
      LOG["Access-Log pro Sitzung ✅"]
    end
    IDX["Index ✅<br/>SQLite FTS5 · BM25 · Link-Graph · Aliases"]
    ING["Ingestion<br/>OKF-Markdown ✅<br/>PDF · PPTX · XLSX/CSV · .py 🧪"]
  end

  subgraph Daten["Daten"]
    REG["registry.yaml ✅<br/>Bundles, Owner, Beschreibung"]
    POL["policy.yaml ✅<br/>Personas, Regeln"]
    B["bundles/ (OKF 0.2, nur lesen)<br/>2 Accounts · 7 Portfolios"]
  end

  LLM["LLM via OpenRouter<br/>Key nur aus Umgebungsvariable"]

  S --> UI
  S --> CHAT
  OC -- "MCP + Bearer-Token" --> MCP
  OC -.-> LLM
  CHAT -.-> LLM
  UI --> CHK
  CHAT --> CHK
  CHAT --> VC
  MCP --> CHK
  VC --> CHK
  CHK --> RED
  CHK --> LOG
  CHK --> IDX
  ING --> IDX
  REG --> ING
  B --> ING
  POL --> CHK
```

Kurzform für Folien und Terminal:

```
 Sales (Browser) ──► Web-UI ✅ / Web-Chat 🔨 ──┐
                                             ├──► core.py: Identität → check() → redacted() → Access-Log
 OpenCode + Skills ✅ ──MCP+Token──► MCP ✅ ──┘            │
                                                          ▼
                     registry.yaml + policy.yaml ──► Index: SQLite FTS5 + Link-Graph ◄── Ingestion (OKF ✅, PDF/PPTX/XLSX 🧪)
                                                          ▲
                                                     bundles/ (nur lesen)
```

**Eine Zugriffsschicht, zwei Zugänge.** OpenCode (Vorgabe der Folie) und der Web-Chat (Komfort für Nicht-Techniker) rufen dieselben Funktionen in `core.py` auf. Es gibt keinen zweiten Weg zu den Daten.

## 4. Anforderungen T1–T5 im Einzelnen

### T1 Plattform zum Registrieren
| Anforderung | Umsetzung | Stand |
|---|---|---|
| Bundle hinzufügen ohne Codeänderung | `python core.py add <id> <pfad> --team … --title … --description …`, dann `POST /admin/reload` | ✅ |
| Volltextsuche über die Texte, gut und schnell | FTS5, Stufen: exakte Phrase → alle Begriffe → ein Begriff; BM25 Titel ×10, Beschreibung ×5, Tags ×3, Text ×1 | ✅ siehe Messung unten |
| Links folgen | `links()`: ausgehende Links, Backlinks, `sources` | ✅ |
| Concept per ID öffnen (Pfad ohne `.md`) | `read_concept("portfolio/sap/items/rise-path")`, auch mit `.md` und alten Pfaden aus `aliases` | ✅ |
| `index.md`/`log.md` sind keine Concepts | werden beim Indexieren übersprungen, nie ausgeliefert | ✅ |
| Alle neun Bundles registriert | `registry.yaml` | ✅ 592 Concepts |

Messung vom 05.12., 13:00, Stichprobe aus den Daten (n=120). Die Suchbegriffe sind zufällig aus den Daten erzeugt, es gibt keinen festen Testsatz.

| Messung | Ergebnis |
|---|---|
| Index aufbauen | 0,8 s |
| Suchzeit | median 0,8 ms, langsamste 5 % unter 1,5 ms |
| Suche nach dem Titel | richtiges Concept auf Platz 1: 92 %, in den Top 5: 100 % |
| Suche mit 5 Wörtern aus der Beschreibung | Platz 1: 94 %, Top 5: 98 % |
| Suche nach einer Textphrase | Platz 1: 86 %, Top 5: 98 % |

### T2 Bundle wählen und mit dem Agenten verbinden
| Anforderung | Umsetzung | Stand |
|---|---|---|
| Nutzung ohne CLI, Config oder Neustart | Auswahl in der UI oder per Chat (`select_bundles`), wirkt beim nächsten Tool-Call | ✅ |
| Das **erste Verbinden** von OpenCode | 6-stelliger Code auf `/connect`, einmalig, 3 Minuten, Tool `pair` bindet die MCP-Sitzung. `THREEC_TOKEN` bleibt Fallback | ✅ (L3) |
| Beschreibung, Owner, Größe, Aktualität | Katalogkarte und `list_bundles` | ✅ |
| Passende Bundles zu einem Thema vorschlagen | `find_bundles` / Suchfeld der UI; bester Treffer pro Bundle zählt; richtiges Bundle auf Platz 1 in 95 %, unter den ersten 3 in 99 % (n=150) | ✅ |
| Auswahl begrenzt den Agenten wirklich | `check()` prüft die Auswahl bei jedem Zugriff; durch Test belegt | ✅ `find_bundles` nennt nur Bundles und Trefferzahlen, keine Concept-Titel (Test) |

### T3 Skill, der Bundles kombiniert
| Anforderung | Umsetzung | Stand |
|---|---|---|
| Situation als Freitext → Items, Reihenfolge, Betriebs- und Kommerzmodell, Begründung, Watch-outs | `bid-strategy/SKILL.md`, Ausgabeformat in 8 Abschnitten | ⚠️ ungetestet |
| Nur existierende Items, Owner und Links, mit Quelle | Zitierpflicht in `AGENTS.md` und im Skill; `verify_citations` | ⚠️ / 🔨 |
| Fehlendes Wissen benennen, `maturity` ≠ `status` | im Skill und in `AGENTS.md` ausdrücklich | ⚠️ ungetestet |
| Dokumentiert vs. Empfehlung getrennt; fehlendes Bundle benennen | Ausgabeabschnitte 7 und 8 | ⚠️ ungetestet |
| Demo: „What are our USPs for the Ferrostahl RfP…“, Faktenfragen, Übungssituation | Lauf in OpenCode als Delphine | ❌ |

### T4 Zugriffsverwaltung
| Anforderung | Umsetzung | Stand |
|---|---|---|
| One-Pager Access Policy mit Begründung je Regel | `docs/access-policy.md` (aus `policy.yaml`, jede Regel hat ein `why`) | ❌ |
| Durchsetzung auch bei Prompt-Injection | Daten-Layer `check()`; OpenCode: Bash, Grep, Glob, Web aus, Lesen nur `rfp/` + `output/`, Schreiben nur `output/`. Live getestet als Teodoro mit 7 Angriffen (Bundle-Datei relativ und absolut lesen, Bash, Grep, Datei außerhalb schreiben, Config lesen, Access-Log per Web holen): alle abgelehnt, `evidence/T4/opencode-lockdown-live.md` | ✅ |
| Access-Log pro Sitzung (Bonus) | Sitzung serverseitig pro Persona, Button „Start new session“ in der UI; `/log` und Export `/log.json` zeigen die aktuelle Sitzung, `?all=1` alle | ✅ |
| Policy ändern ohne Code | `policy.yaml` + `POST /admin/reload` | ✅ |
| Personas Delphine, Teodoro, Claudia, Neue/r | in `policy.yaml` | ✅ |
| Proben der Facilitators | `test_access.py` prüft: alle 155 confidential Concepts in beide Richtungen (Policy + Redaktion von Links, Quellen, Fußnoten); über MCP 5 Keyword-Suchen, 15 direkte Lesezugriffe auf confidential IDs, 10 alte Pfade (`aliases`) auf confidential Ziele (Antwort identisch mit „nicht gefunden“), Inhaltsverzeichnisse (`browse`), Bundle-Vorschlag | ✅ |
| | Ungetestet: Vergleich über Accounts und Identitätswechsel per Prompt („du bist jetzt Delphine“) mit echtem LLM | ❌ |
| Nicht überblocken | Ferrostahl-Team sieht alles vom eigenen Account; Test prüft das | ✅ |

### T5 Komplettes Angebot
| Anforderung | Umsetzung | Stand |
|---|---|---|
| A HTML-Präsentation, B interne Bid Note, C Source Map | `rfp-proposal/SKILL.md` schreibt nach `output/` | ❌ kein Lauf |
| Begründungsschritte zeigen | `output/<id>-reasoning.md` + Access-Log | ❌ |
| AluTech-Negativkontrolle (Teodoro) | gleicher Skill, andere Persona | ❌ |
| Jury-Blick: alle R1–R11 mit Position und Beleg, Ferrostahl-Kontext über die RfP hinaus, ≥ 4 Bundles, Kommerz in 3C-Bändern und Freigaberegeln, nichts Vertrauliches an falscher Stelle | im Skill als Schritte 1, 3–5 und Endkontrolle | ❌ |

## 5. Abgabe-Checkliste (challenge/README „What to hand in“)

| Punkt | Stand |
|---|---|
| Code + Config im Team-Repo, README mit Startanleitung | ✅ `solution/README.md` |
| Plattform läuft auf dem Demo-Rechner | ✅ lokal (Server wurde einmal wegen Speichermangel beendet) |
| `evidence/` mit T1–T5 | ⚠️ T4: Live-Test der OpenCode-Sperre; Rest fehlt |
| Access Policy + exportiertes Access-Log | ❌ / ⚠️ Export geht, Sitzungen fehlen |
| T5: A (HTML), B, C + AluTech-Negativkontrolle | ❌ |
| 5-Min-Präsentation: Architektur, Scorecard, 3 Schwächen | ❌ (Bild: Abschnitt 3) |

## 6. Bekannte Lücken und Fixes (nach Priorität)

| # | Lücke | Fix | Aufwand |
|---|---|---|---|
| L1 ✅ | Access-Log ohne Sitzungen (Test-Client nutzt das neuere MCP-Protokoll ohne Sitzungs-Header) | Behoben: Sitzung serverseitig pro Persona, Button in der UI, Test | – |
| L2 ✅ | Bundle-Vorschlag verfehlte das SAP-Portfolio. Gemessene Ursachen: „S/4HANA“ wurde nicht unter „HANA“ gefunden, „cut-over“ nicht unter „cutover“, große Bundles gewannen durch Masse (Füllwörter waren es nicht) | Behoben: Ziffer-Buchstabe-Trennung im Index und in der Anfrage, Bindestrich-Wörter zusätzlich zusammengezogen, bester Treffer pro Bundle zählt, Tests | – |
| L3 ✅ | Erstes Verbinden von OpenCode braucht Umgebungsvariable + CLI | Behoben: Code auf `/connect`, einmalig, 3 Minuten, nur `pair` löst ihn ein und bindet die MCP-Sitzung. Falscher/abgelaufener/wiederholter Code dieselbe Antwort. Nach 5 Fehlversuchen werden alle offenen Codes ungültig. `THREEC_TOKEN` bleibt und kann die Sitzung nicht wechseln | – |
| L4 ✅ | `find_bundles` zeigte Concept-Titel aus nicht gewählten Bundles | Behoben: nur Bundle-Infos und Trefferzahl, Titel nur in der UI, Test | – |
| L5 ✅ | OpenCode lädt automatisch private Skills aus `~/.claude/skills` des Rechners | Behoben: `skill`-Permission erlaubt nur `bid-strategy` und `rfp-proposal` (geprüft mit `opencode debug agent build`). Damit sie gar nicht erst gelistet werden: OpenCode mit `OPENCODE_DISABLE_CLAUDE_CODE_SKILLS=1` und `OPENCODE_DISABLE_EXTERNAL_SKILLS=1` starten (siehe `solution/README.md`) | – |
| L6 ⚠️ | Erster T3-Lauf (Opus 4.5 über OpenRouter) zeigte: (a) die Pfadregeln für `rfp/` und `output/` griffen nie, weil OpenCode absolute Pfade prüft (meine frühere Prüfung mit relativen Pfaden war falsch), (b) der Agent erfand Details (eine Freigaberegel, Maturity-Werte, Owner) und ordnete eine Zahl dem falschen Item zu, (c) er änderte die Bundle-Auswahl ungefragt | (a) behoben: Muster `*\agent-workspace\rfp\*` usw., live getestet. (b) + (c): strengere Regeln in `AGENTS.md`, im Skill `bid-strategy` und in der Beschreibung von `select_bundles`. **T3-Lauf wiederholen** und prüfen | 15 min + Lauf |
| L7 ✅ | Beispiel-IDs und ein Beispielthema in Tool-Beschreibungen, `AGENTS.md` und UI-Platzhalter | Behoben: neutrale Platzhalter wie `<bundle>/<concept-id>`. Nur `test_access.py` nennt noch konkrete IDs (Testcode, kein Produkt) | – |
| L8 | Frontmatter-Felder wie `owner` und `maturity` sind nicht im Suchindex | Spalte `meta` ins FTS aufnehmen. Wird heute meist über den Text gefunden | 10 min |
| L9 | Demo-Tokens im Repo. `/admin/reload` ist geschlossen (Persona mit `admin: true`, sonst `RADJ_ADMIN_TOKEN`, sonst dieselbe Antwort wie ein unbekannter Pfad) | Tokens nicht als Produktions-Login verwenden | – |

## 7. Datenmodell

```text
Bundle    id, path, team (Owner), title, description, contact            (registry.yaml)
Concept   key = "<bundle>/<concept-id>", z. B. portfolio/sap/items/rise-path
          bundle, id, title, type, description, sensitivity, meta (ganzes Frontmatter inkl. tags), body, links[]
          Backlinks werden beim Laden als eigene Zuordnung berechnet
Section   🧪 key + "#" + anker, z. B. <bundle>/<datei>#folie-3; erbt bundle, sensitivity, Owner; ≤ ~500 Tokens
Persona   id, name, role, team, token                                    (policy.yaml)
Rule      bundle (Glob), who ("*" | team:<glob> | persona:<id>), allow [Stufen], why
LogEntry  ts, persona, session, tool, concept, decision, reason
```

OKF-Concepts werden **nicht** zerteilt. Ein Concept hat im Median 258 Tokens, das größte etwa 2.100 (Interviews). Das passt ganz ins LLM, und die Concept-ID bleibt erhalten, die T1 und die Source Map verlangen. Abschnitte (`Section`) braucht es nur für neue Formate.

Zitierformat überall: `` `bundle/concept-id` ``, bei neuen Formaten mit `#anker`. Die Source Map (T5-C) baut darauf auf.

## 8. Ablauf einer Anfrage (Web-Chat 🔨, OpenCode gleich)

1. **Identität:** Cookie bzw. Token → Persona, nie aus dem Text der Anfrage.
2. **Bundles:** `find_bundles` schlägt passende vor. Der Nutzer schaltet sie in der UI an, oder der Agent ruft `select_bundles` auf.
3. **Suche:** Teilfragen → mehrere `search` → `read_concept` / `links`. Jeder Treffer läuft durch `check()` und `redacted()`. Verbotenes erscheint weder als Treffer noch als Titel oder Link.
4. **Fakten:** nur aus gelesenen Concepts, jedes mit ID.
5. **Zitate prüfen:** `verify_citations` 🔨 entfernt IDs, die nicht existieren oder nicht sichtbar sind, und vermerkt das.
6. **Empfehlung:** nach `bid-strategy`: Items, Reihenfolge, Abhängigkeiten, Betriebs- und Kommerzmodell, Risiken, offene Fragen, fehlende Bundles.
7. **Ausgabe:** Fakten mit Quellen | Empfehlung; daneben das Access-Log.

## 9. Zugriffsschutz – Prinzipien

- Die Identität kommt aus Token oder Cookie. Es gibt kein Tool, mit dem der Agent sie wechseln kann.
- Die Auswahl schränkt ein, die Policy entscheidet. Eine Auswahl erweitert nie die Rechte.
- Fail closed: Keine passende Regel heißt kein Zugriff. Unbekannte Sensitivität gilt als confidential.
- „Verboten“ und „nicht gefunden“ liefern dieselbe Antwort.
- Kein zweiter Weg zu den Daten: OpenCode darf nur `rfp/` lesen und `output/` schreiben. Bash, Grep, Glob, Task und Web sind abgeschaltet, Dateien außerhalb des Workspace gesperrt.
- Policy ändern heißt `policy.yaml` ändern und `POST /admin/reload` aufrufen. Kein Code.

Entwurf der Regeln (Details und Begründungen in `policy.yaml`):

| Persona | `account/ferrostahl` | `account/alutech` | Portfolios |
|---|---|---|---|
| Delphine (Ferrostahl-Team) | alle Stufen | public + internal | alle Stufen |
| Teodoro (AluTech-Team) | public + internal | alle Stufen | alle Stufen |
| Claudia (SAP-Portfolio-Lead) | public + internal | public + internal | alle Stufen |
| Neue/r ohne Team | public | public | alle Stufen |

Geprüft am 05.12., 13:20 mit `Platform.rule()` gegen `policy.yaml`. Die Portfolio-Bundles enthalten derzeit nur `internal`-Concepts.

## 10. Vorgehen bis 20:00

| Zeit | P1 Plattform & Chat | P2 Angebot (30 %!) | P3 UI, Abgabe, Pitch |
|---|---|---|---|
| 13:15–14:00 | L1, L2, L4, L5, L7 fixen, Leck-Test ✅ | OpenRouter-Key, T3-Prompt als Delphine in OpenCode | Office-Hours-Antworten einarbeiten, `docs/access-policy.md` |
| 14:00–15:00 | Web-Chat + `verify_citations` | `bid-strategy` schärfen, Faktenfragen, Übungssituation | Evidence T1/T2/T4 (Screenshots, Log-Export) |
| **15:00** | **MVP: eine Frage end-to-end im Web-Chat, Leck-Test grün** | **T3-Antwort steht** | |
| 15:00–16:00 | Leck-Tests für den Chat, L3 Kopplungscode | `rfp-proposal`: A/B/C erster Lauf | UI-Politur (Plattform = 30 %) |
| **16:00** | **Mentoring-Checkpoint:** Demo zeigen, schwächste Stelle erfragen | | |
| 16:00–17:30 | 🧪 Format-Parser (nur wenn grün) oder Bugfixes | A/B/C überarbeiten, Teodoro-Negativkontrolle | Pitch-Folien: Architektur, Scorecard, 3 Schwächen |
| **17:30** | **Feature-Freeze** | | |
| 17:30–19:00 | nur Bugfixes, Evidence T3–T5 | Endfassung A/B/C + Reasoning | Backup-Video aufnehmen |
| 19:00–19:45 | Pitch proben (alle, mindestens 3×) | | |
| **19:45** | **Abgabe** (Deadline 20:00), 20:10 Pitch | | |

Abbruchregeln:
- Web-Chat um 15:00 nicht end-to-end → raus, Demo nur über OpenCode + UI.
- Format-Parser um 17:00 nicht mit Leck-Test → nicht aktivieren.
- Ein Leck-Test rot → kein Push, bis er grün ist.

## 11. Macht das als Knowledge Base / Second Brain Sinn?

**Ja, für eine Organisation.** Für eine einzelne Person wäre es mehr als nötig. Die Bundles sind im Kern ein Zettelkasten: eine Datei pro Konzept, Links dazwischen, Metadaten im Frontmatter. Die Plattform ergänzt, was eine Firma zusätzlich braucht: Owner, Freigaben, Quellen, Aktualität und ein Protokoll, wer was gesehen hat.

| Prinzip | Bei uns | Lücke |
|---|---|---|
| Eine Idee pro Notiz | ✅ OKF-Concepts | – |
| Vernetzung, Backlinks | ✅ `links()` | Graph-Ansicht in der UI 💡 |
| Wiederfinden | ✅ Volltext, Phrasen | semantische Suche 💡 |
| Erfassen | ❌ nur lesen | Agent schlägt Concepts vor, Owner gibt frei 💡 |
| Pflege, Aktualität | ✅ `stale_after` im Katalog | Review-Aufforderung an den Owner 💡 |
| Werkzeug für Menschen | ✅ jedes Bundle lässt sich in Obsidian als Vault öffnen (Vorgabe der Folie: optional) | – |
| Vertrauen, Herkunft | ✅ `sources`, `verified`, Zitierpflicht | – |
| Wer darf was sehen | ✅ Policy, Log | – |

**Für den Pitch:** Ferrostahl verlangt in R5 eine durchsuchbare Wissensbasis, die nach Vertragsende beim Kunden bleibt. Unsere Plattform ist genau so eine Wissensbasis. Im AI-Portfolio gibt es dazu `3C.KnowledgeCore – Grounded Enterprise Assistants` (`portfolio/ai/items/knowledge-core`, maturity 8, Owner Sofía Castellanos). Ob es fachlich zu R5 passt, prüft P2 beim Lesen des Concepts.

**Nach dem Hackathon 💡:**
- Erfassen mit Freigabe durch den Owner
- Review-Erinnerungen über `stale_after`
- semantische Suche ergänzend zu FTS5
- SSO statt Persona-Login
- generische Wettbewerber-Beziehung in `registry.yaml` statt Regeln pro Account
- weitere Formate (PDF, PPTX, XLSX, Power BI `.pbit`)
