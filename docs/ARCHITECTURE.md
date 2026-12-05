# Architektur & Vorgehen – 3C Knowledge Exchange

Stand: 05.12.2026, 12:45. Legende: ✅ fertig und getestet · 🔨 heute bis 15:00 (MVP) · 🧪 nur wenn MVP grün · 💡 nach dem Hackathon

## 1. Architektur in einem Bild

```mermaid
flowchart LR
  subgraph Nutzer
    S["Sales / Bid Manager<br/>(Browser)"]
    OC["OpenCode Agent ✅<br/>Skills: bid-strategy, rfp-proposal<br/>eigene Datei-/Shell-/Web-Tools gesperrt"]
  end

  subgraph Plattform["3C Knowledge Exchange (ein Python-Prozess, server.py)"]
    UI["Web-UI ✅<br/>Login · Katalog · Bundle an/aus · Access-Log"]
    CHAT["Web-Chat 🔨<br/>Agent-Loop, Skills als Systemprompt<br/>Antwort: Fakten | Empfehlung"]
    MCP["MCP-Server ✅<br/>whoami · list/find/select_bundles<br/>search · read_concept · links · browse"]
    VC["verify_citations 🔨"]
    subgraph Kern["Zugriffsschicht core.py ✅ (einziger Weg zu den Daten)"]
      ID["Identität = Token/Cookie<br/>nie aus dem Prompt"]
      CHK["check(): Policy × Auswahl<br/>verboten = nicht gefunden"]
      RED["redacted(): Links, Fußnoten,<br/>Snippets auf Verbotenes entfernt"]
      LOG["Access-Log pro Sitzung ✅"]
    end
    IDX["Index ✅<br/>SQLite FTS5 · BM25 · Link-Graph · Aliases"]
    ING["Ingestion<br/>OKF-Markdown ✅<br/>PDF · PPTX · XLSX/CSV · .py 🧪<br/>Power BI .pbit 💡"]
  end

  subgraph Daten["Daten (nur lesen)"]
    REG["registry.yaml ✅<br/>Bundles, Owner, Beschreibung"]
    POL["policy.yaml ✅<br/>Personas, Regeln"]
    B["bundles/ (OKF 0.2)<br/>2 Accounts · 7 Portfolios"]
  end

  LLM["LLM via OpenRouter<br/>Key nur aus Env"]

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

**Eine Zugriffsschicht, zwei Zugänge.** OpenCode (Pflicht laut Case) und der Web-Chat (Komfort für Nicht-Techniker) laufen über dieselben Funktionen in `core.py`. Es gibt keinen zweiten Weg zu den Daten.

## 2. Komponenten

| Komponente | Datei | Status | Zweck |
|---|---|---|---|
| Registry + CLI | `platform/registry.yaml`, `core.py add/list` | ✅ | Bundles ohne Codeänderung registrieren |
| OKF-Parser + Index | `core.py: Platform.reload()` | ✅ | 592 Concepts, FTS5 (Titel ×10, Beschreibung ×5, Tags ×3, Text ×1), Links, Backlinks, Aliases |
| Policy + Prüfung | `policy.yaml`, `core.py: rule()/check()` | ✅ | First match wins, Default-Deny, unbekannte Sensitivität = confidential |
| Redaktion | `core.py: redacted()/snippet()` | ✅ | Keine Titel/IDs verbotener Concepts über erlaubte Concepts |
| Auswahl | `core.py: selection()`, UI, `select_bundles` | ✅ | Serverseitig pro Persona, wirkt sofort |
| Access-Log | `state/access-log.jsonl`, `/log`, `/log.json` | ✅ | Erlaubt/verweigert mit Grund |
| MCP-Server | `server.py` | ✅ | 8 Tools für OpenCode |
| OpenCode-Workspace | `agent-workspace/` | ✅ Config / 🔨 Skills schärfen | Lockdown + Skills T3/T5 |
| Leck-Tests | `test_access.py` | ✅ / 🔨 erweitern | 155 confidential Concepts, 23 Probes; neu: Web-Chat |
| Web-Chat + `verify_citations` | `server.py` (+ `chat.py`) | 🔨 | Zweigeteilte Antwort, nur geprüfte Zitate |
| Format-Parser | `ingest.py` | 🧪 | PDF/PPTX/XLSX/CSV/.py → Abschnitte |
| Semantische Suche | – | 💡 | Bessere Bundle-Vorschläge |

## 3. Datenmodell

```text
Bundle   id, path, team (Owner), title, description, contact, [default_sensitivity 🧪]
Concept  key = "<bundle>/<concept-id>"   z. B. portfolio/sap/items/rise-path
         type, title, description, tags, sensitivity, meta (Frontmatter), body, links[], backlinks[]
Section  🧪 key + "#" + anchor            z. B. demo/formats/pricing#blatt-2, …/deck#folie-3
         erbt bundle, sensitivity, owner, generated/verified; text ≤ ~500 Tokens, entlang der Struktur
Persona  id, name, role, team, token      (policy.yaml)
Rule     bundle (glob), who ("*" | team:<glob> | persona:<id>), allow [Stufen], why
LogEntry ts, persona, session, tool, concept, decision, reason
```

Zitierformat überall gleich: `` `bundle/concept-id` `` bzw. mit `#anker` für Abschnitte, Folien und Blätter. Die Source Map (T5-C) baut darauf auf.

## 4. Ablauf einer Anfrage (Web-Chat 🔨, OpenCode analog)

1. **Identität:** Cookie → Persona (nie aus dem Text der Anfrage).
2. **Bundles:** `find_bundles(anfrage)` schlägt passende Bundles vor. Der Nutzer schaltet sie an oder lässt den Agenten `select_bundles` aufrufen.
3. **Suche:** Der Agent zerlegt die Anfrage in Teilfragen → mehrere `search` → `read_concept` / `links`. Jeder Treffer läuft durch `check()` und `redacted()`. Verbotenes taucht weder als Treffer noch als Zahl, Titel oder Link auf.
4. **Fakten:** nur aus gelesenen Concepts, jedes mit ID.
5. **Zitate prüfen:** `verify_citations` entfernt IDs, die nicht existieren oder nicht sichtbar sind, und vermerkt das.
6. **Empfehlung:** Skill `bid-strategy`: Items, Reihenfolge, Abhängigkeiten, Betriebs- und Kommerzmodell, Risiken, offene Fragen, fehlende Bundles.
7. **Ausgabe:** links Fakten mit klickbaren Quellen, rechts Empfehlung; daneben das Access-Log der Sitzung.

## 5. Zugriffsschutz – Prinzipien

- Die Identität kommt aus Token oder Cookie. Der Agent kann sie nicht wechseln, es gibt kein Tool dafür.
- Die Auswahl schränkt ein, die Policy entscheidet. Eine Auswahl erweitert nie die Rechte.
- Fail closed: keine passende Regel = kein Zugriff, unbekannte Sensitivität = confidential.
- Kein zweiter Weg zu den Daten: OpenCode darf nur `rfp/` lesen und `output/` schreiben, Bash, Grep, Glob und Web sind gesperrt.
- Policy ändern = `policy.yaml` ändern + `POST /admin/reload`. Kein Code.

## 6. Vorgehen bis 20:00

| Zeit | P1 Plattform & Chat | P2 Angebot (30 %!) | P3 UI, Abgabe, Pitch |
|---|---|---|---|
| 12:45–13:00 | Plan lesen, OpenRouter-Key lokal setzen | RfP + Ferrostahl-Bundle lesen | Office-Hours-Fragen (strategy.md) |
| 13:00–13:30 | Web-Chat-Gerüst | T3-Prompt in OpenCode als Delphine | **Office Hours mit Kai** |
| 13:30–15:00 | Agent-Loop, `verify_citations`, Chat-UI | `bid-strategy` schärfen, Faktenfragen, Übungssituation | `docs/access-policy.md`, Evidence T1/T2/T4 |
| **15:00** | **MVP: eine Frage end-to-end im Web-Chat, Leck-Tests grün** | **T3-Antwort steht** | |
| 15:00–16:00 | Leck-Tests für Chat | `rfp-proposal`: A/B/C erster Lauf | UI-Politur (Plattform = 30 %) |
| **16:00** | **Mentoring-Checkpoint:** Demo zeigen, schwächste Stelle erfragen | | |
| 16:00–17:30 | 🧪 Format-Parser (wenn grün) oder Bugfixes | A/B/C überarbeiten, Teodoro-Negativkontrolle | Pitch-Folien: Architektur, Scorecard, 3 Schwächen |
| **17:30** | **Feature-Freeze** | | |
| 17:30–19:00 | nur Bugfixes, Evidence T3–T5 | Endfassung A/B/C + Reasoning | Backup-Video aufnehmen |
| 19:00–19:45 | Pitch proben (alle, mind. 3×) | | |
| **19:45** | **Abgabe** (Deadline 20:00), danach 20:10 Pitch | | |

Abbruchregeln:
- Web-Chat um 15:00 nicht end-to-end → Chat fliegt raus, Demo nur über OpenCode + UI.
- Format-Parser um 17:00 nicht mit Leck-Test → nicht aktivieren.
- Ein Leck-Test rot → nichts pushen, bis er grün ist.

## 7. Macht das als Knowledge Base / Second Brain Sinn?

**Ja, für eine Organisation.** Ein persönliches Second Brain würde ich anders bauen. Die Bundles sind im Kern ein Zettelkasten: eine Datei pro Konzept, Links dazwischen, Metadaten im Frontmatter. Die Plattform ergänzt genau das, was ein persönliches Second Brain nicht braucht, eine Firma aber schon: Owner, Freigaben, Nachvollziehbarkeit.

| Second-Brain-Prinzip | Bei uns | Lücke |
|---|---|---|
| Atomare Notizen, eine Idee pro Datei | ✅ OKF-Concepts | – |
| Vernetzung, Backlinks | ✅ Links + Backlinks im Tool | Graph-Ansicht in der UI |
| Wiederfinden | ✅ Volltext, Phrasen | Semantische Suche („meint dasselbe“) 💡 |
| Erfassen (Capture) | ❌ nur lesen | Agent schlägt neue Concepts vor, Owner gibt frei 💡 |
| Pflege, Aktualität | ✅ `stale_after` sichtbar | Review-Workflow an den Owner 💡 |
| Werkzeug für Menschen | ✅ Obsidian kann jedes Bundle als Vault öffnen | – |
| Vertrauen, Herkunft | ✅ `sources`, `verified`, Zitate | – |
| Wer darf was sehen | ✅ Policy, Log | persönliche Second Brains haben das gar nicht |

**Was es für den Pitch stark macht:** Ferrostahl verlangt in R5 eine durchsuchbare Wissensbasis, die nach dem Vertrag beim Kunden bleibt. Unsere Plattform ist genau diese Wissensbasis. Die Story: „Mit dem Werkzeug, mit dem wir das Angebot geschrieben haben, erfüllen wir auch R5.“ Ob 3C.KnowledgeCore im AI-Portfolio das passende Item ist, prüft P2 in den Bundles.

**Nach dem Hackathon (💡):** Capture mit Freigabe durch den Owner, Review-Erinnerungen über `stale_after`, semantische Suche ergänzend zu FTS5, SSO statt Persona-Login, generische Wettbewerber-Beziehung in `registry.yaml` statt Regeln pro Account, weitere Formate (PDF, PPTX, XLSX, Power BI `.pbit`).
