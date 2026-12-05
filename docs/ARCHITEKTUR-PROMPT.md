# Architektur-Prompt für den Coding-Agenten

Diesen Prompt an Claude Code oder OpenCode im Radj-Repo geben. Der Agent liefert zuerst nur den Architekturplan und wartet dann auf ein Go.

```text
Du bist Lead-Architekt in unserem Hackathon-Team (3 Personen, Abgabe heute 20:00).
Repo: Alextum207/Radj. Lies zuerst AGENTS.md, challenge/README.md, docs/strategy.md,
docs/STRATEGIE.md und solution/README.md. Halte dich an alle Regeln in AGENTS.md
(nichts in bundles/ ändern, nichts hart kodieren, Zugriffsschutz im Daten- und Tool-Layer, Leck-Test vor jedem Push).
Baue auf dem vorhandenen Code in solution/platform/ (core.py, server.py, policy.yaml, registry.yaml) auf,
statt ihn neu zu schreiben.

## Ziel
Eine Web-UI mit Chatbot. Ein Nutzer stellt eine Anfrage (z. B. eine Ausschreibung oder ein Kundenproblem).
Der Bot antwortet zweistufig:
1. Relevante Fakten: die wichtigsten Daten zum Problem, jede Aussage mit Quelle (Datei, Abschnitt oder Folie oder Tabellenblatt).
2. Strategie: ein Lösungsvorschlag mit passenden Portfolio-Elementen, Risiken und offenen Fragen.
   Belegte Fakten werden klar getrennt von eigenen Empfehlungen, und fehlendes Wissen wird ausdrücklich benannt.

## Datenquellen
- Strukturiert: PDF, PowerPoint (.pptx), Excel (.xlsx/.csv)
- Unstrukturiert: Markdown (inkl. der OKF-Bundles mit Frontmatter), Python-Code (.py),
  Power BI (.pbix/.pbit, mindestens Modellschema, Measures und Seitentitel), weitere Textformate
- Jede Quelle gehört zu einem Bundle mit Owner und Sensitivität (public, internal, confidential).
  Neue Quellen werden über die Registry registriert, ohne Codeänderung.

## Ingestion-Pipeline („Tokenisierung“ = Aufbereitung für effizientes Retrieval)
1. Parsen pro Format in ein gemeinsames Zwischenformat (Markdown + Metadaten):
   PDF → Text pro Seite, PPTX → pro Folie (Titel, Text, Notizen), XLSX → pro Blatt als Tabelle plus Zusammenfassung,
   .py → pro Funktion/Klasse mit Docstrings, Power BI → Tabellen, Measures (DAX), Berichtsseiten, MD → pro Überschrift.
2. Chunking entlang der natürlichen Struktur (Abschnitt, Folie, Blatt, Funktion) mit Token-Obergrenze
   (z. B. ~500 Tokens, Überlappung nur wo nötig). Jeder Chunk erbt Bundle, Sensitivität, Quelle, Position, Datum.
3. Index: SQLite FTS5 (BM25) als Basis. Embeddings nur, wenn bis 15:00 Zeit bleibt (hybride Suche).
   Inkrementell: Hash pro Datei, nur Geändertes neu indizieren (`reindex`).
4. Pro Dokument eine kurze, beim Indexieren erzeugte Zusammenfassung, damit der Bot erst grob und dann gezielt suchen kann.

## Zugriffsschutz (nicht verhandelbar)
- Die Identität kommt aus dem Login bzw. Token, nie aus dem Prompt.
- Die Filterung nach policy.yaml passiert in der Suchabfrage, bevor Treffer sortiert oder an das LLM gegeben werden.
  Auch Titel, Snippets, Trefferzahlen, Links und Inhaltsverzeichnisse werden gefiltert.
- Ein Zugriffsprotokoll pro Sitzung ist in der UI sichtbar. „Verboten“ und „nicht gefunden“ liefern dieselbe Antwort.
- Erweitere test_access.py um Leck-Tests für die neuen Formate.

## Chat-Ablauf (Agent mit Tools)
Anfrage → passende Bundles vorschlagen → Suche (mehrere Teilfragen) → Fakten mit Zitaten
→ Zitate prüfen (verify_citations: zitierte Chunks müssen existieren und für den Nutzer sichtbar sein)
→ Strategie entwickeln → Antwort strukturiert ausgeben. LLM-Zugang über die Umgebungsvariable, nie im Repo.

## UI
Login bzw. Persona-Auswahl, Bundle-Katalog (Beschreibung, Owner, Größe, Aktualität, Zugriffsstatus, An/Aus-Schalter),
Chatfenster mit zweigeteilter Antwort (Fakten mit klickbaren Quellen | Strategie), Seitenleiste mit Zugriffsprotokoll.
Eine geänderte Bundle-Auswahl wirkt sofort auf die nächste Antwort.

## Was ich von dir zuerst will (noch keinen Code)
1. Architekturdiagramm (ASCII) und Komponentenliste: was es schon gibt, was neu ist.
2. Konkrete Bibliotheken pro Format mit Begründung (leichtgewichtig, pip-installierbar, Windows-tauglich).
3. Datenmodell für Chunks und Metadaten sowie die Tool-Schnittstellen des Agenten.
4. Arbeitsplan bis 20:00, aufgeteilt auf 3 Personen, mit MVP bis 15:00 und Feature-Freeze 17:30.
5. Top-5-Risiken mit Fallback (z. B. Power BI zu aufwendig → nur .pbit/Export-JSON unterstützen).
Danach wartest du auf mein Go, bevor du implementierst.
```
