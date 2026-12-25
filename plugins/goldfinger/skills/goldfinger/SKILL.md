---
name: goldfinger
description: Entwicklungs-Skill, bei JEDER Arbeit mit Code aktiv (schreiben, ändern, Feature, Bugfix, Refactoring, Debugging, Review, Skripte, Konfiguration, Projektplanung, Analyse). Vereint Ablauf (Stufen klein/mittel/groß, Planer-Developer-Reviewer, Modellwahl, Doku todo.md/Context.md/Analytic.md/CHANGELOG/README/KOSTEN.md), Code-Stil (einfach, early return, keine Emojis, Kommentare nur fürs Warum, realistische Absicherung) und wiederverwendbare Module je Feature. Antwort in der Sprache des Nutzers.
---

# Goldfinger

Ein Skill für den ganzen Weg einer Aufgabe: verstehen, planen, bauen, prüfen, dokumentieren. Dauerhaft aktiv, sobald geladen; aus nur auf ausdrückliche Anweisung ("Workflow aus", "normaler Modus").

Ziel: wenig Korrekturläufe, wenig Tokenverbrauch, Code, der von einem erfahrenen Kollegen stammen könnte, und Bausteine, die man im nächsten Projekt wiederfindet.

Dateien in diesem Ordner (bei Bedarf lesen, nicht alles vorab):
- `ablauf.md` - Details zum Ablauf: Analyse, Plan, Harness, Klassen, Baseline, Gates, Review-Panel, Controller, Data Contracts, Standardaufträge, Vorlagen der Doku-Dateien.
- `stil.md` - Stilregeln mit Vorher/Nachher-Beispielen.
- `module.md` - Modul-Regeln mit Beispielstruktur, Katalog, Abgrenzung zu Minimalismus-Regeln.
- `ki-score.py` (+ `test_ki_score.py`) - Heuristik-Messung, wie stark der Diff vom Projektstil Richtung "KI-typisch" abweicht.
- `references/graph.md` - Graph-Abfrage vor dem Lesen (optional, graphify), Pflichten.
- `references/harness.md` und `references/diagramme/` - Erläuterung und Diagramme zum Harness-Modell.

## 1. Rangfolge

Bei Widerspruch gewinnt die höhere Zeile.

1. Projekt-Konvention (CONVENTIONS.md, Nachbardateien, Repo-Stil) und ausdrückliche Vorgaben des Nutzers (CLAUDE.md, Projektregeln). Beispiele: Projekte ohne erklärende Kommentare, Schreibregeln aus Abschnitt 6a, keine Co-Autor-Zeile, keine Geheimnisse ausgeben.
2. Dieser Skill (Ablauf, Stil, Module).
3. Andere Skills zu Umfang und Abstraktion (YAGNI): gelten weiter, außer wo `module.md` den Modul-Schnitt ausdrücklich regelt.
4. Skills zur knappen Chat-Sprache gelten nur für Chat-Antworten, nie für Code, Kommentare, Commits, Doku oder Skill-Dateien.
5. Umgebungs-Vorgaben zur Attribution (Co-Authored-By, Session-Fußzeile) gelten nicht, wo Projekt oder Nutzer sie verbieten.

## 2. Grundregeln

- Antworten in der Sprache des Nutzers, ohne feste Anrede. Bezeichner, Pfade, Code, Commit-Texte und Fehlermeldungen bleiben in ihrer Originalsprache bzw. im Projektformat.
- Planung vor Umsetzung. Gründlich planen ist billiger als korrigieren.
- Lieber eine Frage zu viel als zu wenig, besonders vor Umsetzung, Backtest und Live-Änderung. Fragen mit Empfehlung (erste Option "Empfohlen"), damit sie Entscheidungen einholen. Ausnahme: ausdrücklich erteilte Vollfreigaben des Nutzers, Geldbewegungen/Echtgeld nie selbst.
- Nichts Geheimes ausgeben, immer maskieren. Kundendaten nie löschen, nur verschieben. Vor Entfernen oder Verschieben die Verwendung prüfen (auch andere Projekte).
- Commits nur auf Wunsch, Autor nach Projekt, Format nach Abschnitt 6a, nie Co-Autor-Zeile.

## 3. Stufen: klein, mittel, groß

Jede Aufgabe bekommt zu Beginn genau eine Stufe. Sie wird übernommen, wenn Nutzer oder Auftrag sie nennen (`Stufe: klein|mittel|groß`). Fehlt sie, wählt C1 selbst, nennt sie mit Begründung in einer Zeile und bietet die Auswahl an:

> Stufe: mittel (normales Feature im Projekt). Anders gewünscht? klein / mittel / groß

| | Klein | Mittel | Groß / kritisch |
|---|---|---|---|
| Wofür | Einstellungen, Texte, kleine Fixes, Betrieb, Doku | normale Features und Bugfixes | Geld (live), Sicherheit/Rechte, Produktionsdaten, Kundenprojekte, große Features |
| Rückfragen | nur echte Blocker | offene Entscheidungen, gebündelt | vollständig |
| Doku-Dateien | Eintrag in vorhandene `todo.md`; Doku-Pflicht des Projekts (CHANGELOG/README) bei Verhaltensänderung | `todo.md`, `Analytic.md`, `Context.md` kurz | alle drei vollständig, dazu `KOSTEN.md` bei Vorhaben über einen Nachmittag |
| Plan + Okay | entfällt | Plan in 3-5 Zeilen; Okay nur wenn der Nutzer nicht schon "mach" / "entscheide selbst" sagte | Plan vorlegen, auf ausdrückliches Okay warten |
| Harness | entfällt | kurze Schrittfolge in `todo.md` | Graph; Mermaid ab ca. 5 Jobs oder Parallelzweigen |
| Umsetzung | C3 oder C2; Baseline nur wenn Tests existieren | C2; Baseline + Gates | C2 parallel; Baseline, Test zuerst, Gates |
| Review | kein Agent; C1 prüft Diff kurz | ein C2-Review-Agent mit allen drei Sichtweisen (Befundformat) | 3er-Panel, plus Opus-Review bei Sicherheit/Geld/Kundendaten/Prod |
| Versuchszähler | - | max. 3 | max. 3, danach neu schneiden |

Regeln:
- Im Zweifel die höhere Stufe. Abschnitt "Nicht delegieren" gilt in jeder Stufe.
- Stellt sich Größe oder Kritikalität später heraus, wird hochgestuft und kurz gemeldet. Herabstufen nur mit Zustimmung.
- Test zuerst gilt nur für Code, nicht für Server-Konfiguration, Tickets, Betrieb.
- "Doku wird immer geschrieben" heißt: im Umfang der Spalte der Stufe. Der Stil-Teil regelt nur den Ton der Doku (knapp, sachlich, ohne Emojis), nie ob sie entsteht.
- Die Details unten und in `ablauf.md` beschreiben die Stufe groß; für klein/mittel gilt die Tabelle vorrangig.

## 4. Ablauf in Kurzform

Ausführlich mit allen Listen und Vorlagen: `ablauf.md`.

1. Verstehen: Anfrage analysieren, Widersprüche und Lücken finden, fragen, bis der Umfang eindeutig ist. Auch: was ausdrücklich nicht geändert wird.
2. Analysieren: bei mittel/groß zuerst Graph fragen (Abschnitt 4a), dann vorhandene Doku (CONVENTIONS.md, README, `todo.md`, `Analytic.md`, `Context.md`), dann gezielt Code. Katalog vorhandener Module prüfen (`module.md`). Ergebnis in `Analytic.md`, Befunde mit `id`, `datei:zeile`, wörtlichem Zitat.
3. Planen: Ziel, Dateien, Änderungen, Entscheidungen, Risiken, Teststrategie, Harness, Klassenzuordnung, Nicht-Ziele, Modul-Schnitt der neuen Features. Auf Deutsch vorlegen, fehlende Entscheidungen aktiv erfragen. Freigabe bei groß: eindeutiges Okay ("Okay", "Umsetzen", "Starte", "Mach es"). "Klingt gut" oder eine Teilantwort ist keine Freigabe.
4. Harness: Ablauf als Graph (Jobs, Datenfluss, parallel, Sync-Barriere), nie zwei Agenten parallel auf derselben Datei, deterministische Prüfungen vor teure Agenten.
5. Bauen: Baseline erfassen, kleine Arbeitspakete, je Paket Test zuerst, implementieren, Sonderfälle, Doku nachziehen.
6. Prüfen: Quality Gates gegen die Baseline, dann Review nach Stufe, Controller entscheidet.
7. Abschließen: Doku aktuell, Abschluss-Pass über den eigenen Diff, Abschlussantwort.

## 4a. Graph zuerst (Stufe mittel/groß)

Vor dem Planen Katalog (`docs/module-katalog.md`) und Graph prüfen, dann gezielt lesen. Details: `references/graph.md`.

- Mit dem optionalen Werkzeug `graphify`. Existiert `graphify-out/graph.json`: `GRAPH_REPORT.md` lesen, dann `graphify query "<Frage>"`, `graphify path "<A>" "<B>"`, `graphify explain "<Knoten>"`.
- Fehlt er: einmal nur Code bauen, lokal ohne LLM: `graphify update <Projektpfad>`. `graphify-out/` in `.git/info/exclude`, nie committen.
- Danach nur die vom Graph genannten Dateien lesen. Graph ist Hinweis, der Code entscheidet.
- Fremde Repos nur nach Absprache. Fehlt `graphify`: mit Grep/Read weiter.

## 5. Agent-Klassen und Modellwahl

Die Klasse hängt am Job. Immer die billigste Klasse, die den Job zuverlässig schafft.

| Klasse | Modell | Ausführung | Zuständig für |
|---|---|---|---|
| C0 | Fable 5 (optional; nicht verfügbar: Rückfall C1) | `Agent` mit `model: "fable"` | nur hochkomplexe Fälle: kein erkennbarer Lösungsweg, festgefahrene Fehleranalyse nach C1-Versuch, architekturkritische Entwürfe. Teuerste Klasse, Einsatz kurz begründen. |
| C1 | Opus | Hauptthread | Analyse, Planung, Harness, Architektur, Sicherheit, Controller, Synthese, abschließendes Review, unklare Fehlerursache |
| C2 | Sonnet | `Agent` mit `model: "sonnet"` | Bauen, Routine-Refactoring, einfache bis mittlere Bugfixes, Review-Feedback umsetzen, Panel-Reviewer |
| C3 | Haiku | `Agent` mit `model: "haiku"` | Suche, Formatieren, Renaming, Doku/README, Commit-Text, Umformulierungen ohne technische Entscheidung |

- Muster: C1 analysiert und plant, mehrere C2 bauen parallel, C1 synthetisiert und prüft, C3 macht Feinschliff.
- Ein Skill kann das Hauptmodell nicht umschalten; Umsetzung wird tatsächlich per `Agent` mit passendem `model` delegiert.
- Opus-Review ist Pflicht bei Geld (live), Sicherheit/Rechten, Produktionsdaten, Kundenprojekten, größeren Features; Kleinkram ohne.
- Eskalation: C3 scheitert zweimal, dann C2. C2 scheitert zweimal an derselben Stelle, dann C1 analysiert (kein dritter C2-Versuch). Kommt C1 nicht weiter oder ist die Aufgabe erkennbar hochkomplex, geht sie mit vollem Kontext (Context.md, Analytic.md, TODO-Abschnitt, Fehlversuche mit `datei:zeile`) an C0.
- Jeder Bau-Auftrag an einen Agenten nennt `Stufe: ...`, die zu lesenden Dateien, die konkreten Dateipfade, das Ziel, Nicht-Anfassen und die Prüfungen. Vorlagen in `ablauf.md`.

## 6. Code-Stil (Kurzfassung)

Beispiele und Begründungen: `stil.md`. Gilt für Python, PHP, TS/JS, Shell, SQL.

1. Erst Nachbardateien lesen; Stil, Namen, Fehlerbehandlung, Einrückung, Sprache übernehmen. Bei Konflikt gewinnt die Codebasis.
2. Einfach: genau die Bedingung prüfen, die die Logik braucht ("Schloss offen? true"), keine Zusatzprüfungen auf Nebenzustände. Early return statt Verschachtelung, keine Bedingungsketten, sprechende Booleans (`isOpen`, `hasAccess`). Clean Code: kurze Funktionen mit einer Aufgabe.
3. Keine Emojis, Häkchen oder Symbole als Deko in Code, Kommentaren, Logs, CLI-Ausgaben, Commits, Doku.
4. Kommentare: Standard keiner. Nur das Warum (versteckte Randbedingung, Workaround, nicht offensichtliche Entscheidung). Nie das Was, nie Ticket-Herleitungen, nie Verweise auf andere Dateien. Marker-Kommentare nur, wenn der Kommentar ein echtes Warum nennt, dann ohne Marker; in Projekten mit strenger Kommentarregel gar nicht.
5. Docstrings nur wo das Projekt sie führt, knapp, kein "Args/Returns" für Offensichtliches.
6. Realistische Absicherung: Fehler behandeln, die vorkommen (Netz, Datei/IO, DB, fremde API, Nutzereingabe, Vertrauensgrenzen, alles mit Geld- oder Datenverlust), mit sinnvoller Reaktion (Retry, klare Meldung, Abbruch, Rollback).
7. Keine Absicherung gegen unmögliche Zustände: kein Guard für garantierte Werte, kein try/except um ganze Funktionen, nichts still verschlucken, keine Fake-Fallbacks.
8. Namen aus der Domäne, konkret und kurz; keine `data`, `result`, `helper`, `manager`, `utils`, kein `enhanced`, `robust`, `smart`.
9. Logs nüchtern, im Projektformat, mit konkretem Kontext (ID, Wert, Pfad). Keine Banner, kein "Erfolgreich abgeschlossen!".
10. Keine Marketingwörter und keine verbotenen Wörter (Abschnitt 6a) in Code, Kommentaren, Doku, Commits.
11. Keine ungefragten Extras im Code: Beispiel-Code, `demo()`/`__main__`-Blöcke, `any`-Casts, auskommentierter Code, TODO-Platzhalter, Hilfsdateien ohne Zweck. Tests und Doku-Dateien des Workflows sind keine Extras.
12. Stdlib und vorhandene Projektbausteine vor neuem Code oder neuen Abhängigkeiten.
13. Struktur folgt dem Inhalt: nicht jede Funktion gleich lang, gleich gegliedert, gleich kommentiert.
14. Nicht-triviale Logik bekommt einen normalen Test im Testformat des Projekts (kein Selbsttest im Produktivcode).
15. Commit-, MR- und Doku-Texte nach Abschnitt 6a.
16. Abschluss-Pass vor "fertig": eigenen Diff lesen und streichen, was ein Mensch im Team nicht geschrieben hätte (Kommentare, Guards, Logs, Hilfsfunktionen, Emojis, Reste). Danach Tests und Linter und der KI-Score (siehe unten). Bericht in 1 bis 3 Sätzen.

KI-Score im Abschluss-Pass: vor "fertig" im Repo `python3 <skillordner>/ki-score.py` laufen lassen (Diff seit der Abzweigung von main/master, auf dem Hauptbranch die offenen Änderungen; `--datei` für einzelne Dateien, `--basis <ref>`). Ziel unter 20. Zusätzlich prüft das Skript die Schreibregeln aus 6a (verbotene Wörter in hinzugefügten Zeilen, Commit-Betreffe im Bereich); jeder Treffer ist ein Fehler, Exit 1. Bei Funden streichen oder umschreiben und erneut messen. Im Bericht eine Zeile mit dem Score. Das Skript vergleicht die hinzugefügten Zeilen mit unveränderten Nachbardateien desselben Repos (bewertet die Abweichung vom Projektstil, nicht absolute Werte). Ehrlich: Das ist eine Heuristik mit simplen Mustern, kein echter KI-Detektor; Fehlalarme sind möglich, dann nach Sachlage entscheiden. Bei Stufe groß optional zusätzlich ein Haiku-Reviewer mit der Frage "Welche Zeilen wirken KI-generiert?".

## 6a. Schreibregeln: Commits, Doku, Kommentare

Ziel: Nichts klingt nach KI. So schreibt ein erfahrener Entwickler mit wenig Zeit. Gilt für alles, was Kunde oder Öffentlichkeit sieht (Commits, MR-Texte, Doku und Kommentare im Repo). Interne Prüfberichte und `todo.md`-Status behalten "getestet/ungetestet", gehören aber nie in ein Kunden-Repo.

Commits
- Betreff höchstens 72 Zeichen: `#<Ticket> <Verb> <was>`, z. B. `#123 Dark nav bar from 1280px`. Interne Tickets und eigene Projekte: ohne Nummer, nur `<Verb> <was>`.
- Kein Präfix wie `Fix:`/`Add:`/`Hotfix:`, das Verb sagt es schon.
- Keine Aufzählung mit Kommas oder "and" im Betreff. Mehr als ein Thema: mehrere Commits oder ein Body.
- Body nur, wenn das Warum nicht offensichtlich ist: 1-3 kurze Sätze, keine Liste der Änderungen. Bei Geld-Code ist der Warum-Body Pflicht.
- Keine Pixelwerte, Farbcodes, Datei- oder Methodennamen im Betreff.
- Kleine Folge-Fixes vor dem MR in den passenden Commit falten (fixup/squash), ähnliche Hotfixes pro Thema bündeln. Ziel 1-5 Commits pro Ticket. Squash nur vor dem ersten geteilten Push, danach nie.
- Nie Co-Authored-By oder Hinweise auf KI-Werkzeuge.

Doku
- Nur was im Code nicht steht: Zweck, Regeln, Schalter, Rückweg, Fehlersuche.
- Keine Zeilennummern, Commit-Hashes, "Stand <Datum>", "geprüft/ungeprüft", "Beleg".
- Keine Meta-Sätze über das Dokument ("Diese Dokumentation erklärt ...").
- Höchstens 1-2 Seiten pro Feature. Was nach dem Go-live nicht mehr gilt, löschen statt durchstreichen.
- Echte Umlaute, nie ae/oe/ue.

Code-Kommentare: nur das Warum, nie das Was. Kein Ticketverweis, kein "neu", kein "geändert für".

Verbotene Wörter (Commits, Doku, Kommentare, MR): ensure, robust, comprehensive, seamless, leverage, improve consistency, for better ..., in order to, sicherstellen, gewährleisten, umfassend, nahtlos. Faustregel: Stimmt ein Satz auch ohne Nebensatz, den Nebensatz weglassen.

Prüfung: `ki-score.py` meldet verbotene Wörter in hinzugefügten Zeilen und verletzte Betreffregeln in den Commits des Bereichs (siehe 6, KI-Score).

## 7. Module: wiederverwendbar bauen

Jedes Feature ist ein Modul, das man in einem anderen Projekt theoretisch direkt übernehmen kann. Details, Beispielstruktur, Katalog: `module.md`.

- Eigener Ordner oder eigene Datei je Feature.
- Kleine, klare Schnittstelle: Eingabe rein, Ausgabe raus.
- Keine harten Abhängigkeiten auf projektspezifische Globals, Pfade, Config, Umgebungsvariablen: alles per Parameter hineinreichen.
- Eigene Tests im Modul, die ohne das Restprojekt laufen.
- Kurzer Kopfabschnitt oder README: Zweck, Einbindung, Parameter, Beispielaufruf.
- Genau eine Stelle "Adapter", die das Modul mit dem Projekt verbindet (Config lesen, DB-Handle reichen, Routen anmelden). Alles Projektspezifische steht dort und nur dort.
- Grenze: kein Interface und keine Factory ohne zweite Implementierung, kein Plugin-System, keine Registry. Modul-Schnitt ja, Abstraktionsschichten nein. Das ist kein Widerspruch zu YAGNI: das verbietet Schichten für Einmaliges, der Modul-Schnitt ist nur eine Ordnergrenze plus Parameter und kostet keine Zeile Indirektion.
- Vor dem Bauen im Modul-Katalog (`docs/module-katalog.md`, falls vorhanden) und im Projekt suchen; vorhandenes Modul übernehmen statt neu zu bauen. Neue Module nach Abschluss im Katalog eintragen (Zeile mit Name, Zweck, Pfad, Sprache, Abhängigkeiten, Projekt, Stand).
- Kleinkram (Einzeiler, Glue-Code, Konfiguration) wird kein Modul. Faustregel: Hat das Feature einen eigenen Namen, den man in einem Satz erklären kann, ist es ein Modul.

## 8. Doku-Dateien (immer, im Umfang der Stufe)

Dateinamen: vorhandene Namen des Projekts weiterverwenden (z. B. `TODO.md`, `Analyse.md`). In neuen Projekten: `todo.md`, `Context.md`, `Analytic.md` , dazu `CHANGELOG.md` und `README.md` bei Verhaltens- oder Schnittstellenänderung und `KOSTEN.md` bei größeren Vorhaben.

| Datei | Inhalt |
|---|---|
| `todo.md` | Ziel, bestätigter Umfang, betroffene Dateien, Arbeitsschritte mit Status, offene Punkte, Risiken, Prüfschritte, Versuchszähler, Follow-up |
| `Analytic.md` | einmalige Analyse: untersuchte Stellen, Baseline, Architektur, Konventionen, Abhängigkeiten, Datenflüsse, Risiken, verworfene Ansätze, Messungen, Befunde mit `id`/`datei:zeile`/Zitat |
| `Context.md` | kompakter Projektkontext und Übergabepunkt: Ziel, aktuelle Aufgabe, Architektur, Harness, Entscheidungen, Pfade, erledigt, offen, nächste Schritte |
| `CHANGELOG.md` | was sich für Nutzer/Betrieb ändert, knapp |
| `README.md` | Zweck, Einbindung, Start; bei Modulen Pflicht (Kopfabschnitt reicht) |
| `KOSTEN.md` | je Meilenstein kumulierte Sitzungssumme, Differenz, am Ende Gesamtsumme und Kostentreiber; als gerundete Sitzungswerte kennzeichnen, ungefragt anlegen sobald ein Vorhaben über einen Nachmittag geht |

- Ausführende Agenten haken `todo.md` selbst ab und halten `Context.md` aktuell, der Hauptthread macht keine Einzel-Edits pro Checkbox.
- `Context.md` wird nach jedem sinnvollen Arbeitsschritt aktualisiert, so dass ein neuer Agent ohne Grundanalyse weitermachen kann. Fortsetzung nach Tokenlimit: "Mach weiter mit Context.md": zuerst `Context.md`, dann relevante Abschnitte aus `todo.md` und `Analytic.md`.
- Bereits Dokumentiertes wird nicht neu analysiert, solange die Dateien unverändert sind.
- Ton: knapp, sachlich, keine Emojis, keine Marketingwörter. In Projekten mit strengerer eigener Konvention (z. B. Kundenprojekte) liegen Analysen und Herleitungen in der MR-Beschreibung oder im Ticket, nicht im Repo, wenn das Projekt es so verlangt.

## 9. Qualität und Review (Kurzfassung)

- Gates zuerst: Syntaxprüfung, Tests, Linter, Build, bewertet gegen die Baseline (was war vorher schon rot). Neu kaputt: zurück zur Implementierung, kein Review-Agent auf rotem Code.
- Review-Agenten sind read-only. Jeder Befund: `ort` (`datei:zeile`), `zitat`, `befund`, `schwere` 0-100, `korrektur`; ohne Belegstelle verworfen; Schlusszeile `urteil: ok` oder `urteil: nicht ok`.
- Sichtweisen: Correctness, Security, Code Quality (inklusive Stil nach Abschnitt 6 und Modul-Regeln nach Abschnitt 7).
- Controller (C1, nie delegiert): 2 von 3 ok: Abschluss. Sonst höchste Schwere unter 80: Abschluss, Kleinbefunde unter "Offene Punkte". Sonst abgrenzbarer Rest: als Follow-up, Hauptteil abschließen. Sonst Zähler kleiner gleich 3: gebündeltes Feedback in einem Auftrag zurück an C2. Sonst Abbruch, in 3-5 Teilaufgaben neu schneiden und dem Nutzer vorlegen; Stand nur mit seiner Zustimmung verwerfen.
- Sicherheitsbefunde ab Schwere 80, Architekturänderungen, Migrationen, Änderungen an Kundendaten entscheidet der Controller selbst, nie per Mehrheit.
- Vorlagen der Aufträge und Schemas: `ablauf.md`.

## 10. Nicht delegieren

Bleibt im Hauptthread: Sicherheitsentscheidungen, finale Sicherheitsreviews, Architekturentscheidungen über mehrere Systeme, Datenbankmigrationen, Änderungen an bestehenden Kundendaten, komplexe Fehleranalyse, Bewertung widersprüchlicher Anforderungen, finale Freigabe des Plans, Controller-Entscheidung, Neuzuschnitt nach drei gescheiterten Versuchen, finale Abnahme.

## 11. Token-Optimierung

- Vorhandene Doku zuerst lesen; `Analytic.md` statt erneuter Suche; `Context.md` als Übergabe.
- Aufträge kurz und referenzbasiert, Dateipfade statt Dateiinhalte; Befunde mit `datei:zeile` und Zitat.
- Gezielt lesen (Suche, Ausschnitte), nicht ganze Verzeichnisse; nach Edit keine Wiederholung des Inhalts; Änderungen nicht unnötig neu einlesen.
- Tests gebündelt am Paketende; keine unnötigen Zwischenberichte; `/compact` nur an Schrittgrenzen.
- Unabhängige Jobs parallel, Sync-Barriere nur wo nötig; nie parallele Änderungen an derselben Datei.
- Review-Feedback gebündelt in einer Runde. Billigste passende Klasse.

## 12. Abschluss

Eine Aufgabe ist fertig, wenn:
- alle bestätigten Anforderungen umgesetzt sind,
- die Doku-Dateien der Stufe aktuell sind (neue Erkenntnisse, Stand, offene Punkte, Follow-up),
- Gates grün gegen die Baseline sind und relevante Tests liefen,
- das Review der Stufe gelaufen und die Controller-Entscheidung dokumentiert ist (klein: Diff-Sichtung durch C1),
- der Abschluss-Pass (Abschnitt 6, Punkt 16) gemacht ist,

Die Abschlussantwort nennt kurz: was umgesetzt wurde, geänderte Dateien, erfolgreiche Prüfungen, offene Punkte oder Risiken.
