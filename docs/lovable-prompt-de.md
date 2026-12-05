# Lovable-Prompt (Deutsch, fusioniert)

Fusion aus `docs/lovable-prompt.md` (API-Vertrag, Look, Mock-Modus) und dem ersten Entwurf (One-Pager, Live-Ansicht, Abgabe-Button).
Entscheidungen: Hybrid-Layout · Live-Ansicht und Grafik nur aus vorhandenen API-Daten · Token nur im Arbeitsspeicher · dunkler Look, deutsche UI.
Den Block unten komplett in Lovable einfügen. Die Mock-Dateien aus `docs/mock/` als `src/mock/` hochladen (siehe `docs/LOVABLE.md`).

```text
Baue „3C Knowledge Exchange“: eine Single-Page-Web-App, in der ein Bid-Manager der Beratungsfirma Cumulus Cloud
Consulting (3C) Wissens-Bundles auswählt, einem KI-Agenten eine Kundenanfrage oder Ausschreibung erklärt und eine Antwort
mit belegten Fakten und einer Empfehlung bekommt, die sich als Angebots-One-Pager anzeigen und drucken lässt.
Stack: React + Vite + TypeScript + Tailwind + shadcn/ui. Die App spricht mit einem bestehenden JSON-Backend (Vertrag unten).
Baue KEIN Backend und erfinde KEINE Endpunkte. Alle UI-Texte auf Deutsch; Texte, die die API liefert, werden wörtlich
(also oft Englisch) angezeigt.

## LOOK & FEEL (beeindruckend, aber klar)
- Standardmäßig dunkles Theme: tiefes Navy bis Fast-Schwarz, weicher radialer Verlauf (Blau → Violett) im Hintergrund,
  shadcn/ui-Komponenten und -Tokens, Glas-Panels (bg-white/5, backdrop-blur-xl, 1px border-white/10, dezenter Schatten),
  rounded-2xl, Schrift Inter (lokal gebündelt, sonst system-ui), großzügige Abstände, weiche Übergänge (150–250 ms),
  dezente framer-motion-Einblendungen für Antworten und Chips.
- Lucide-Icons. Akzentfarbe Elektroblau; Grün = erlaubt, Bernstein = Hinweis, Rot = verweigert.
  Kontrast nach WCAG AA, gut lesbare Schriftgrößen, komplett per Tastatur bedienbar mit sichtbarem Fokus.
- Desktop zuerst (1440 px), auf 1280 px ohne horizontales Scrollen, bis Tablet-Breite responsiv.

## LAYOUT NACH DEM LOGIN
- Kopfzeile: Logo „3C Knowledge Exchange“, Persona-Name + Rollen-Badge, Sitzungs-ID, Mock-Schalter, Zahnrad
  (Einstellungen), Button „Zugriffsprotokoll“ (klappt das rechte Panel auf/zu), „Persona wechseln“ und „Abmelden“.
- Drei Bereiche: LINKS Bundle-Auswahl, MITTE Chat, RECHTS Zugriffsprotokoll der Sitzung (auf kleinen Bildschirmen einklappbar).
- UNTEN RECHTS ein fest positionierter Button „Angebot als One-Pager“ (öffnet die Ergebnis-Ansicht für die neueste Antwort).
  Deaktiviert, solange es noch keine Antwort gibt (Tooltip: „Stelle zuerst eine Frage“). Er darf keine Inhalte des
  Protokoll-Panels verdecken (Panel bekommt unten genügend Innenabstand).

## ANSICHTEN UND VERHALTEN

### 1. Login
Karten für die Personas aus GET /api/personas (Name, Rolle, Team). Klick = POST /api/login. Hinweis unter den Karten:
„Demo-Anmeldung – in Produktion Firmen-SSO“. „Persona wechseln“ und „Abmelden“ = POST /api/logout, danach zurück zum Login.

### 2. Bundle-Auswahl (links)
- Suchfeld „Was brauchst du? Beschreibe ein Thema oder füge eine Anforderung ein“ → GET /api/bundles?q= (mit Debounce;
  leer = alle). Ohne Suche werden die Karten nach dem ersten Teil der Bundle-ID (Text vor dem ersten „/“) gruppiert, mit
  diesem Teil als Gruppenüberschrift; mit Suche in der Reihenfolge der API.
- Jedes Bundle ist eine Glas-Karte: Titel, Beschreibung, Owner-Team + Kontakt, „N Konzepte“, „aktualisiert <Datum>“,
  Badge „veraltet: N“ wenn stale > 0, Zugriffs-Badge aus `access` mit deutscher Anzeige:
  „Full access“ → „Voller Zugriff“ (grün), „No confidential content“ → „Ohne vertrauliche Inhalte“ (bernstein),
  „Public only“ → „Nur öffentlich“ (rot), „No access“ → „Kein Zugriff“ (rot, Karte ausgegraut, Schalter deaktiviert).
  Tooltip am Badge = `access_reason` (wörtlich). Bei aktiver Suche die ersten `matches`-Titel unter der Karte.
- Schalter „In meinem Chat verwenden“, gebunden an `selected`. Umschalten → POST /api/select {bundles:[id], mode:"add"|"remove"},
  Zustand aus der Antwort übernehmen, kleiner Toast „Gilt ab der nächsten Antwort“.
- Bundle-Vorschläge aus dem Chat: Sobald im Chat-Eingabefeld Text steht (Debounce ~800 ms), GET /api/bundles?q=<Text>
  aufrufen und die gelieferten Bundles links mit Badge „Vorschlag“ markieren. NIE automatisch auswählen.

### 3. Chat (Mitte)
- Über dem Chat die aktuelle Auswahl als Chips.
- Eingabe: mitwachsendes Textfeld (lange Ausschreibungstexte müssen einfügbar sein), Button „Fragen“
  (Enter sendet, Umschalt+Enter = neue Zeile). Keine fest eingebauten Beispielfragen. Leerer Zustand:
  „Wähle links Bundles aus und stelle dann eine Frage.“ „Fragen“ ist deaktiviert, solange kein Bundle ausgewählt ist
  (Hinweis, was fehlt).
- POST /api/chat {question}. Dauert 10–60 s, Timeout 180 s. Währenddessen öffnet sich automatisch die Ansicht
  „Agent arbeitet“ (Abschnitt 4); im Chat steht ein Platzhalter „Der Agent durchsucht die Bundles …“ (Shimmer, pulsierende Punkte).
- Antwortkarte als geteilte Ansicht: links Glas-Panel „Fakten“ (response.facts als Markdown), rechts „Empfehlung“
  (response.recommendation als Markdown); auf schmalen Bildschirmen untereinander. Ist facts null, ein Panel „Antwort“ mit `answer`.
- Zitat-Chips: Jede Stelle im Text mit einem `bundle/concept-id` in Backticks wird ein klickbarer Monospace-Chip.
  Unter den Panels zusätzlich alle response.citations als Chips (Tooltip = Konzepttitel). Klick öffnet rechts ein
  Drawer/Sheet, das GET /api/concept/{concept-id} lädt (die ID enthält Schrägstriche – NICHT encodieren) und zeigt:
  Titel, Typ, Bundle, Sensitivitäts-Badge, ausgewählte Metadaten (owner, maturity, status, verified), den Markdown-Text
  sowie links/backlinks als Chips (Klick = dorthin navigieren).
  „[citation removed]“ im Text wird als gedämpfte, durchgestrichene Pille mit Tooltip
  „Dieses Zitat konnte nicht verifiziert werden“ dargestellt.
- Zählerleiste unter jeder Antwort (Hochzähl-Animation beim Eintreffen): „<usage.total_tokens> Tokens“
  (bei usage = null „Tokens n/v“), „<sources> Quellen“, „<elapsed_ms/1000> s“, Modellname klein und gedämpft.
  Direkt darunter der Vergleich Prognose vs. tatsächlich (Abschnitt 8).
- Zitatprüfung: Wenn citation_check.removed > 0, bernsteinfarbener Hinweis mit citation_check.note (genau dieser Text;
  nie versuchen anzuzeigen, welche IDs entfernt wurden – die API liefert sie nicht). Bei 0 ein kleines grünes
  „Alle Zitate verifiziert“.
- Jede Antwortkarte hat zusätzlich einen Button „Als One-Pager öffnen“ (Ergebnis-Ansicht für genau diese Antwort).
- Den Gesprächsverlauf dieser Browsersitzung behalten (Frage + Antwortkarte), neueste unten.
  Nach jeder Antwort das Zugriffsprotokoll neu laden.

### 4. Ansicht „Agent arbeitet“ (Overlay, öffnet sich beim Absenden einer Frage)
Großes Glas-Overlay über dem Chat (minimierbar auf einen kleinen Statusbalken; Zustand über den URL-Hash, z. B. #arbeitet).
Die API liefert keine Live-Events und keine Skill-Namen. Deshalb kommen alle Live-Daten aus GET /api/log:
- Beim Absenden den aktuellen Stand von GET /api/log merken. Während die Chat-Anfrage läuft, alle 1,5 s GET /api/log?limit=60
  abfragen und nur Einträge zeigen, die vorher noch nicht da waren (Abgleich über ts + tool + concept + reason).
- Oben vier Phasen-Karten mit Status (wartet / läuft / erledigt), abgeleitet aus dem `tool`-Feld der neuen Einträge:
  „Bundles finden“ (list_bundles, find_bundles, whoami), „Suchen“ (search, browse), „Lesen“ (read_concept, links),
  „Antwort prüfen“ (läuft ab dem ersten gelesenen Konzept, erledigt, sobald die Antwort da ist). Keine Skill-Namen erfinden.
- Darunter eine Zeitleiste der Schritte: Uhrzeit, Tool-Badge, Konzept (Monospace; `null` → „gesperrt“),
  Entscheidung (erlaubt grün / verweigert rot mit Schloss), `reason` gedämpft. Neue Einträge animiert unten anhängen,
  automatisch mitscrollen.
- Seitlich Zähler: gelesene Konzepte, beteiligte Bundles, verweigerte Zugriffe.
- Button „Abbrechen“ bricht die Anfrage im Browser ab (AbortController) und schließt das Overlay mit dem Hinweis
  „Abgebrochen – der Server kann die Anfrage noch zu Ende rechnen.“ Es gibt keinen Abbruch-Endpunkt.
- Kommt die Antwort, schließt sich das Overlay und die Antwortkarte erscheint im Chat. Bei einem Fehler zeigt das
  Overlay die passende Fehlerkarte (Abschnitt 6) mit „Erneut versuchen“.

### 5. Ergebnis-Ansicht „Angebot als One-Pager“ (Vollbild, URL-Hash #ergebnis)
Wird aus einer vorhandenen Chat-Antwort gebaut, ohne neue API-Aufrufe (außer GET /api/concept beim Klick auf Quellen).
WICHTIG: Alles passt auf eine Seite (One-Pager), auch beim Drucken.
1. Oben: Frage als Titel, darunter die Grafik „Lösungslandkarte“, gerendert aus den Daten (z. B. mit @xyflow/react oder
   eigener SVG-Komponente, kein Bild):
   - Links die Vorschläge (siehe Punkt 2), rechts die zitierten Konzepte aus response.citations, farblich nach Bundle gruppiert.
   - Verbindungslinien: Ein Vorschlag ist mit jedem Konzept verbunden, dessen ID in seinem Text in Backticks vorkommt.
     Im Fall 2b (ein Vorschlag pro Konzept) zeigt die Karte stattdessen die Frage in der Mitte, die Bundles als Gruppen
     und die zitierten Konzepte als Knoten darin.
   - Klick auf ein Konzept öffnet den Konzept-Drawer.
2. Darunter eine kompakte Liste der Vorschläge, abgeleitet aus response.recommendation (ist sie null, aus `answer`):
   a) Hat der Text Überschriften (##/###) oder eine Liste auf oberster Ebene, ist jeder Abschnitt bzw. Listenpunkt ein
      Vorschlag. Kurzbeschreibung = erster Satz; „Mehr“ = der vollständige Abschnitt als Markdown.
   b) Ist es Fließtext, ist jedes darin zitierte Konzept ein Vorschlag: Titel aus response.citations, Kurzbeschreibung =
      der Satz, in dem es zitiert wird; „Mehr“ lädt GET /api/concept/{id} und zeigt description und body
      (404/403 wie in Abschnitt 6). Darüber steht die Empfehlung einmal vollständig als kurzer Einleitungstext.
   Rechts neben jedem Punkt ein „Mehr“-Button (Chevron), der den Punkt als Akkordeon aufklappt; Zitat-Chips bleiben klickbar.
3. Eigener Block „Belegte Fakten“ (response.facts, zusammenklappbar, standardmäßig zu), optisch klar getrennt von den
   Vorschlägen, die das Badge „Unsere Empfehlung“ tragen.
4. Fußleiste: Zitatprüfung (Text aus citation_check.note oder „Alle Zitate verifiziert“), Anzahl Quellen, Modell, Persona,
   Token-Prognose vs. tatsächlich mit geschätzten Kosten (Abschnitt 8).
5. Buttons: „Als PDF drucken“ (window.print mit eigenem Print-CSS: A4, eine Seite, helles Druckbild, Drawer, Panels und
   Buttons ausgeblendet, alle Akkordeons zu) und „Zurück zum Arbeitsbereich“.
   Im Mock-Modus steht auch hier und im Druck sichtbar „DEMO-DATEN“.

### 6. Zugriff verweigert und Fehler
- GET /api/concept antwortet 404: Im Drawer eine rote Glas-Karte mit Schloss-Icon, Titel „Nicht verfügbar“ und der
  API-Meldung wörtlich („Not found, or not accessible with your access rights.“), sonst nichts. Nie raten, ob es existiert.
- 403 `bundle_not_selected`: bernsteinfarbene Karte mit der Meldung und Button „Dieses Bundle auswählen“
  (POST /api/select mode "add", danach erneut laden).
- Chat-Fehler: 503 `llm_not_configured` → freundliche Karte „Der Chat ist auf diesem Server nicht eingerichtet (kein LLM-Schlüssel).“;
  502 → „Der Agent konnte nicht fertig werden. Versuche es erneut oder stelle eine konkretere Frage.“;
  401 → zurück zum Login; Netzwerkfehler → Hinweis mit „Erneut versuchen“.

### 7. Zugriffsprotokoll (rechts)
- GET /api/log?limit=60. Neu laden nach jedem Auswählen, jeder Chat-Antwort und jedem Konzeptaufruf, per Button
  „Aktualisieren“ und alle 10 s, solange der Tab sichtbar ist (während einer laufenden Chat-Anfrage übernimmt das
  1,5-s-Polling aus Abschnitt 4).
- Kopf: Sitzungs-ID, Button „Neue Sitzung starten“ (POST /api/session/new), Button „Als JSON exportieren“
  (lädt die angezeigten Einträge als Datei herunter, rein im Browser).
- Zeilen, neueste zuerst: Uhrzeit (HH:MM:SS), Tool-Badge, Konzept (Monospace; `null` → „gesperrt“),
  Entscheidungs-Pille (erlaubt grün / verweigert rot mit Schloss), `reason` klein und gedämpft, gekürzt mit Tooltip.
- Zusammenfassung oben: „<n> erlaubt, <m> verweigert“ für die sichtbaren Zeilen.

### 8. Token-Prognose und geschätzte Kosten
- Das Backend liefert ein Objekt `estimate`: {tokens_low, tokens_high, bundles:[{id, tokens}], basis}.
  Es kommt mit GET /api/whoami (aktuelle Auswahl), mit jeder Antwort von POST /api/select (neue Auswahl) und mit jeder
  Antwort von POST /api/chat (Prognose, die für genau diese Frage galt). Tokens NIE im Browser berechnen oder schätzen.
- Prognose-Chip neben den Auswahl-Chips über dem Chat:
  „≈ <tokens_low/1000>k–<tokens_high/1000>k Tokens · ≈ $<kosten_low>–$<kosten_high> (Schätzung)“.
  Tooltip: estimate.basis (wörtlich) plus eine kleine Liste pro Bundle (bundles[].id + tokens).
- Beim Laden aus GET /api/whoami füllen und mit dem `estimate` aus jeder POST /api/select-Antwort aktualisieren, sodass
  sich der Chip beim An- und Abwählen von Bundles live ändert (Hochzähl-Animation). Ist kein Bundle ausgewählt, liefert
  das Backend den festen Grundwert; diesen einfach anzeigen. Fehlt `estimate` in einer Antwort, den Chip ausblenden.
- Geschätzte Kosten = Tokens × Preis:
  kosten_low/high = tokens_low/high / 1.000.000 × PRICE_PER_1M_TOKENS_USD, mit 2–3 Nachkommastellen,
  Zahlen im deutschen Format (Intl.NumberFormat "de-DE"). Immer als „Schätzung“ beschriften.
- Auf jeder Antwortkarte unter der Zählerleiste:
  „Prognose <low>–<high> vs. tatsächlich <usage.total_tokens> Tokens“ plus die tatsächlichen Kosten
  (usage.total_tokens / 1.000.000 × PRICE_PER_1M_TOKENS_USD). Grüner Haken, wenn der tatsächliche Wert im Bereich liegt,
  bernsteinfarben, wenn nicht. Grundlage ist das `estimate` aus derselben Chat-Antwort.
  Ist usage null, nur die Prognose zeigen.
- Im One-Pager (Abschnitt 5) steht dieselbe Zeile klein in der Fußleiste.

## ZUGRIFFSSCHUTZ IN DER UI (Teil der Bewertung)
- Identität nur über das Login: POST /api/login liefert einen Token. Diesen NUR im Arbeitsspeicher (React-State/Context)
  halten – NICHT in localStorage oder sessionStorage, nicht in URLs, nie loggen. Er wird bei jedem Aufruf als
  `Authorization: Bearer <token>` gesendet. Nach einem Neuladen der Seite meldet man sich neu an.
  Jede 401-Antwort → zurück zum Login.
- Persona wechseln oder abmelden = POST /api/logout, Token verwerfen und den gesamten Client-Zustand leeren
  (Query-Cache, Chatverlauf, Ergebnis-Ansicht, offene Drawer, Live-Ansicht, Bundle-Vorschläge). Nichts von der vorherigen
  Persona darf sichtbar bleiben.
- Das Frontend berechnet keine Rechte und filtert nichts selbst. Es zeigt nur, was die API liefert.
  (Die Übersetzung der `access`-Werte in deutsche Badge-Texte ist reine Anzeige.)
- Nie anzeigen oder anfragen, was die API nicht geliefert hat. Nie versuchen offenzulegen, warum etwas verweigert wurde.

## KONFIGURATION (wichtig)
- EIN Wert für die Backend-Adresse in `src/config.ts`:
  `export const BASE_URL = import.meta.env.VITE_API_BASE_URL ?? ""` (leerer String = gleicher Origin, so wird ausgeliefert).
  Ein kleines Einstellungs-Popover (Zahnrad) erlaubt, die Adresse zur Laufzeit zu überschreiben (in localStorage gespeichert).
- Ebenfalls in `src/config.ts` genau eine Preis-Konstante:
  `export const PRICE_PER_1M_TOKENS_USD = 3` (Input-Preis des Standardmodells). Im Einstellungs-Popover änderbar
  (in localStorage gespeichert); alle Kostenanzeigen nutzen nur diesen Wert.
- Alle Aufrufe laufen über EINEN Helfer `api()`: stellt BASE_URL voran, setzt den Bearer-Header, wandelt
  `{error, message}`-Fehler in einen typisierten ApiError um und loggt den Token nie.
- MOCK-MODUS: Schalter in der Kopfzeile (Standard AUS, in localStorage gemerkt, automatisch AN bei ?mock=1 in der URL).
  Im Mock-Modus beantwortet derselbe `api()`-Helfer alle Aufrufe aus den JSON-Dateien in `src/mock/`:
  personas.json, login.json, logout.json, whoami.json, bundles.json, bundles-search.json (wenn q nicht leer ist),
  select.json, chat.json (bei jeder zweiten Frage abwechselnd chat-citation-removed.json, um den bernsteinfarbenen Hinweis
  zu zeigen), concept.json (für jede ID, die in einem Zitat vorkommt; jede andere ID liefert den 404-Body
  „404_not_found_or_denied“ aus errors.json, um den Verweigert-Zustand zu zeigen), log.json, session-new.json, errors.json.
  whoami.json, select.json und chat.json enthalten bereits `estimate`; diese Werte für die Token-Prognose verwenden.
  Künstliche Verzögerung 600–1200 ms (Chat: 2,5 s), damit Ladezustände und die Ansicht „Agent arbeitet“ sichtbar sind;
  im Mock-Modus spielt die Live-Ansicht die Einträge aus log.json nacheinander ab.
  Der Mock-Modus braucht kein Netzwerk und keinen Login-Token.
  Solange er AN ist, steht in der Kopfzeile und auf jeder Antwortkarte gut sichtbar „DEMO-DATEN“, damit Mock-Inhalte nie
  mit echten Daten verwechselt werden. Mock-Schicht strikt von der echten API-Schicht trennen.
- Build-Ausgabe sind statische Dateien: `vite build` nach `dist/`, `base: "./"` in vite.config.ts (relative Asset-URLs),
  KEIN clientseitiges Routing (keine react-router-Pfade; Komponenten-State oder URL-Hash für Ansichten, Tabs und Drawer),
  damit index.html aus jedem Ordner unter `/` funktioniert. Kein Server-Code, keine Secrets, keine externen API-Keys,
  keine CDN-Schriften (lokal bündeln oder system-ui), damit alles offline läuft.

## BACKEND-VERTRAG (JSON; Fehler immer {"error": "<code>", "message": "<text>"})
Auth: Header `Authorization: Bearer <token>` bei allem außer personas/login/logout.
- GET  /api/personas -> {"personas":[{"id":"claudia","name":"Claudia Mertens","role":"Lead, SAP portfolio team","team":"portfolio-sap"}]}
- POST /api/login {"persona":"<id>"} -> {"token":"...","persona":{id,name,role,team}}   (400 unknown_persona)
- POST /api/logout -> {"ok":true}
- Gemeinsames Objekt ESTIMATE = {"tokens_low":21100,"tokens_high":72300,"bundles":[{"id":"portfolio/sap","tokens":13219}],
  "basis":"<Erklärung der Schätzung als Text>"}
- GET  /api/whoami -> {"persona":{...},"session":"claudia-135151-f57a","selected":["portfolio/sap"],"chat_enabled":true,
  "estimate":ESTIMATE}
- GET  /api/bundles?q=<optional> -> {"query":"","selected":[...],"bundles":[{"id":"portfolio/sap","title":"3C SAP portfolio",
  "description":"...","owner_team":"portfolio-sap","contact":"Claudia Mertens","concepts_visible":22,"updated":"2026-11-17",
  "stale":0,"access":"Full access","access_reason":"...","selected":true,"matches":["3C.RISEPath ..."]}]}
- POST /api/select {"bundles":["portfolio/sap"],"mode":"set"|"add"|"remove"} -> {"selected":[...],"unknown":[],"estimate":ESTIMATE}
- POST /api/chat {"question":"..."} -> {"question":"...","answer":"markdown","facts":"markdown|null","recommendation":"markdown|null",
  "citations":[{"id":"portfolio/sap/items/rise-path","title":"3C.RISEPath ...","bundle":"portfolio/sap"}],
  "citation_check":{"removed":0,"note":null},   // removed = nur Anzahl; note = anzuzeigender Text oder null
  "sources":3,"usage":{"prompt_tokens":14080,"completion_tokens":508,"total_tokens":14588}|null,"model":"...","elapsed_ms":18400,
  "estimate":ESTIMATE}   // Prognose für genau diese Frage
  Fehler: 400 bad_request, 401 not_logged_in, 502 llm_error, 503 llm_not_configured
- GET  /api/concept/<bundle>/<concept-id> -> {"id","title","bundle","type","description","sensitivity","metadata":{frei},
  "body":"markdown","links":[{id,title,bundle}],"backlinks":[{id,title,bundle}]}
  Fehler: 401, 403 bundle_not_selected, 404 not_found (identisch für „fehlt“ und „nicht erlaubt“)
- GET  /api/log?limit=60 -> {"session":"...","entries":[{"ts":"2026-12-05T13:51:27","tool":"read_concept",
  "concept":"portfolio/sap/items/rise-path"|null,"decision":"allowed"|"denied","reason":"..."}]}   (neueste zuerst)
- POST /api/session/new -> {"session":"<id>"}
Die Beispielwerte oben dienen nur zur Erklärung des Formats und dürfen NICHT in Komponenten übernommen werden.

## REGELN FÜR DIE UI
- Nie Antworten, Personas, Bundle-Namen oder Konzept-IDs in Komponenten fest einbauen; alles kommt aus der API oder den
  Mock-JSON-Dateien.
- Alle Texte aus der API als nicht vertrauenswürdig behandeln: Markdown sicher rendern (kein rohes HTML),
  kein dangerouslySetInnerHTML.
- Klare Leer-, Lade- und Fehlerzustände überall; die ganze App muss allein mit dem Mock-Schalter benutzbar sein.
- Saubere Komponenten, z. B.: TopBar, LoginScreen, BundlePicker, BundleCard, SelectionChips, ChatPanel, Composer,
  AnswerCard, CitationChip, CounterBar, ForecastChip, ForecastVsActual, AgentWorkingOverlay, PhaseCard, ToolTimeline, ResultOnePager, SolutionMap,
  ProposalItem, ConceptDrawer, AccessLogPanel, SettingsPopover, api/client.ts, api/mock.ts, config.ts.
```
