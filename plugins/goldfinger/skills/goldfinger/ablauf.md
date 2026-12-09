# Ablauf im Detail

Ergänzt `SKILL.md`. Die Beschreibung gilt für Stufe groß; für klein und mittel gilt die Stufen-Tabelle in `SKILL.md` vorrangig. Dateinamen: die des Projekts, sonst `todo.md`, `Context.md`, `Analytic.md`.

## 1. Anforderung verstehen

Vor jeder Umsetzung: Anfrage vollständig analysieren, unklare Begriffe, Abhängigkeiten und Randbedingungen erkennen, Widersprüche und Lücken benennen, gezielt fragen, bis der Umfang eindeutig ist. Keine Implementierung, solange wichtige Entscheidungen offen sind.

Fragebereiche (nur was nicht schon aus Projekt oder Anfrage hervorgeht):
- gewünschtes Verhalten und Akzeptanzkriterien,
- betroffene Dateien, Module, Systeme,
- bestehende Architektur und Konventionen,
- Datenbank- und Migrationsauswirkungen,
- Sicherheit und Berechtigungen,
- Fehlerbehandlung und Sonderfälle,
- Tests und gewünschte Qualitätssicherung,
- Abwärtskompatibilität,
- Deployment und Betrieb,
- Umfang: was ausdrücklich nicht geändert wird,
- Modul-Schnitt: welche Teile sind eigenständige Features (siehe `module.md`).

Ziel ist eine klare gemeinsame Definition, keine künstliche Verzögerung.

## 2. Projekt analysieren

Vorhandene Dokumente bevorzugen: `CONVENTIONS.md`, `README.md`, Architektur- und Testdoku, `todo.md`, `Analytic.md`, `Context.md`, Modul-Katalog. Gezielt suchen, nicht ganze Dateien oder Verzeichnisse lesen, wenn Suche oder Ausschnitt reicht. Danach `Analytic.md` erstellen oder aktualisieren.

## 3. Planung

Der Plan enthält: Ziel, betroffene Dateien, geplante Änderungen, technische Entscheidungen, Risiken, Teststrategie (Baseline, Gates), Harness als Graph (Jobs, parallel, Sync-Barriere), Klassen C1/C2/C3 je Job, Modul-Schnitt der neuen Features, explizite Nicht-Ziele. Präsentation auf Deutsch, danach aktiv nach fehlenden Entscheidungen fragen. Freigabe bei groß: "Okay", "Umsetzen", "Starte", "Mach es". "Klingt gut" oder Teilantworten gelten nicht, wenn Wichtiges offen ist.

## 4. Harness

Der Ablauf wird als Graph gedacht, nicht als lineare Liste.
- Knoten = Job mit genau einer Verantwortung. Kante = Datenfluss mit festem Schema (Abschnitt 8). Verzweigung = ausdrückliche Bedingung. Jeder Knoten kann selbst ein Graph sein.
- Zwei Graphen: Datenfluss (was fließt, welche Datei, welcher Befund) und Ablauf (wer läuft wann, was parallel, wo Sync-Barriere).
- Parallel wo unabhängig; Sync-Barriere wo ein Job mehrere Ergebnisse braucht; deterministische Prüfungen vor teure Agenten; nie zwei Agenten parallel auf dieselbe Datei.
- Dokumentation: Schrittfolge in `todo.md`, kurzer Ablauf in `Context.md`; ab ca. 5 Jobs oder bei Parallelzweigen zusätzlich Mermaid in `Context.md`.
- Erläuterung mit Diagrammen: `references/harness.md`.

## 5. Umsetzung

### 5.1 Baseline vor der ersten Änderung

Festhalten und in `Analytic.md` (Abschnitt "Baseline", mit Datum) notieren: welche Tests, Linter- und Build-Fehler sind schon vorher rot; mindestens Syntaxprüfung der betroffenen Dateien (PHP `php -l`). Ohne Tests: "keine automatisierten Tests vorhanden" als Baseline eintragen.

### 5.2 Reihenfolge

1. `Context.md`, `Analytic.md`, `todo.md` lesen.
2. Verbindliche Projektregeln lesen (`CONVENTIONS.md`), Stilregeln aus `stil.md`, bei neuen Features `module.md`.
3. Baseline erfassen.
4. In kleine, klar abgegrenzte Arbeitspakete teilen (ein Paket = ein Modul oder ein abgegrenzter Schritt).
5. Je Paket strikt sequenziell: (1) Test zuerst, der den Sollzustand prüft und noch fehlschlägt, (2) implementieren bis grün, (3) Sonderfälle und Fehlerpfade prüfen, (4) Doku nachziehen (README/Kopfabschnitt, CHANGELOG, `Context.md`; Code-Kommentare nur fürs Warum).
6. Routine an C2, Text und Doku an C3.
7. Agenten halten `todo.md` und `Context.md` selbst aktuell.
8. Keine erneute Komplettlektüre von Änderungen.

Lässt eine Änderung keinen Test zu (reine UI, Konfiguration), steht an Stelle von (1) eine nachprüfbare Abnahmebedingung in `todo.md`.

### 5.3 Quality Gates

Nach jedem Paket zuerst die deterministischen Prüfungen (kosten keine Tokens): Syntax, Tests, Linter, Build. Bewertet gegen die Baseline, nicht gegen "alles grün". Neu kaputt: zurück in die Implementierung. Grün gegen Baseline: weiter zum Review.

## 6. Standardaufträge

### C2 (Sonnet), bauen

```text
Stufe: <klein|mittel|groß> - bei klein/mittel entfallen die Teile, die die Stufen-Tabelle ausnimmt.

Lies zuerst:
- CONVENTIONS.md (falls vorhanden)
- Analytic.md, Context.md, relevanter Abschnitt aus todo.md
- Skill goldfinger: stil.md (und module.md bei neuem Feature)

Setze ausschließlich den beschriebenen Arbeitsschritt um.
Reihenfolge: 1. Test zuerst, der jetzt fehlschlägt. 2. Implementieren bis grün.
3. Sonderfälle und Fehlerpfade. 4. Doku nachziehen.

Dateien: <konkrete Pfade>
Ziel: <konkretes Ergebnis>
Modul: <Ordner, Schnittstelle Eingabe/Ausgabe, Adapter-Stelle> (nur bei neuem Feature)
Nicht anfassen: <Dateien oder Bereiche>

Stil: keine Emojis, Kommentare nur fürs Warum, nur realistische Fehlerbehandlung,
Projektkonvention geht vor. Vor Abgabe eigenen Diff durchgehen und Überflüssiges streichen.
Halte todo.md und Context.md aktuell. Führe die definierten Prüfungen aus.
Belege Aussagen über Code mit datei:zeile und wörtlichem Zitat.
Keine erneute Grundanalyse, wenn die Doku reicht.
```

### C3 (Haiku), Text/Suche

```text
Lies zuerst: Analytic.md, Context.md, relevanter Abschnitt aus todo.md.
Führe ausschließlich die beschriebene Text-, Doku- oder Suchaufgabe aus.
Dateien: <Pfade>
Vorgaben: <kurz und konkret>
Ton: knapp, sachlich, keine Emojis.
Halte todo.md und Context.md aktuell.
Keine Architekturentscheidung, keine unnötigen Dateien untersuchen oder ändern.
```

### Review-Agent (read-only)

```text
Du reviewst, du änderst nichts. Keine Edits, keine Writes.

Lies zuerst:
- CONVENTIONS.md (falls vorhanden)
- relevanter Abschnitt aus todo.md (Anforderung und Nicht-Ziele)
- den Diff: <Befehl oder Dateiliste>

Deine Sichtweise: <Correctness | Security | Code Quality>
Prüfe ausschließlich diese Sichtweise.
Code Quality umfasst: Projektkonventionen, Stilregeln (stil.md: unnötige Guards,
Kommentare, Emojis, Hilfsfunktionen für Einmaliges), Modul-Regeln (module.md:
Schnittstelle, Abhängigkeiten auf Globals/Pfade, Tests, Adapter), Testqualität, Doku.

Jeder Befund:
- ort: <datei:zeile>
  zitat: "<wörtlich die betroffene Zeile>"
  befund: <was ist falsch>
  schwere: <0-100>
  korrektur: <konkreter Vorschlag>

Ohne Belegstelle kein Befund. Kein Lob, keine Zusammenfassung.
Letzte Zeile, genau eines davon:
urteil: ok
urteil: nicht ok
```

## 7. Review

### 7.1 Panel (Stufe groß)

Ein Reviewer, der nacheinander Korrektheit, Sicherheit und Qualität moniert, erzeugt vier Implementierungsrunden; drei parallele Reviewer mit gebündeltem Feedback erzeugen eine. Deshalb drei C2-Agenten gleichzeitig auf demselben Diff, jeder mit einer Sichtweise:

| Agent | Prüft |
|---|---|
| Correctness | Erfüllt der Code die bestätigte Anforderung? Logikfehler, Sonderfälle, Fehlerpfade, Seiteneffekte, Abwärtskompatibilität |
| Security | Eingabevalidierung, Berechtigungen, Injection, Ausgabe-Escaping, Geheimnisse, Datenbank- und Migrationsauswirkungen |
| Code Quality | Konventionen, Lesbarkeit, Duplikate, Wartbarkeit, Testqualität, Doku, Stilregeln, Modul-Regeln |

Alle read-only, alle bekommen denselben Diff und denselben Anforderungsstand. Bei Stufe mittel: ein C2-Agent, der alle drei Sichtweisen abarbeitet. Bei Sicherheit/Geld/Kundendaten/Prod/größeren Features zusätzlich Opus-Review.

### 7.2 Controller

Immer C1 im Hauptthread. Reihenfolge der Entscheidung:
1. Mindestens 2 von 3 `ok`: Abschluss.
2. Höchste Schwere unter 80: Abschluss, Kleinbefunde unter "Offene Punkte" in `todo.md`.
3. Kern funktioniert, nur abgrenzbarer Rest fehlt: Rest als "Follow-up", Hauptteil abschließen. Kein Neuanfang für zehn Prozent Restarbeit.
4. Versuchszähler kleiner gleich 3: gebündeltes Feedback aller drei in einem Auftrag zurück an C2, Zähler erhöhen.
5. Zähler über 3: Abbruch. Aufgabe in 3-5 kleinere Teilaufgaben zerlegen, in `todo.md` festhalten, dem Nutzer den Zuschnitt vorlegen. Bisherigen Stand nur nach seiner ausdrücklichen Zustimmung verwerfen.

Der Zähler steht in `todo.md` und ist hart. Drei gescheiterte Runden deuten auf falschen Zuschnitt, nicht auf zu schwachen Agenten. Sicherheitsbefunde ab Schwere 80, Architekturänderungen, Migrationen und Änderungen an Kundendaten entscheidet der Controller selbst.

### 7.3 Zusätzlich im Hauptthread

Diff auf ungewollte Änderungen und Reste prüfen, Nicht-Ziele einhalten, `todo.md`/`Analytic.md`/`Context.md` aktuell, Abschluss-Pass nach Stil. Nicht den gesamten Code erneut lesen, wenn eine fokussierte Prüfung genügt.

## 8. Data Contracts

Jede Übergabe zwischen Jobs hat ein festes Schema; Freitext zwischen Agenten erzeugt Halluzination und doppelte Arbeit. Befunde in `Analytic.md`:

```markdown
- id: A1
  ort: `pfad/zur/datei.php:412`
  zitat: "validate_items( $items, 500 );"
  befund: Findings werden bei 500 Einträgen abgeschnitten
  relevanz: hoch
```

Aussagen in `Context.md`, `todo.md` und Agentenberichten über Code verweisen auf diese `id` oder nennen `datei:zeile` mit wörtlichem Zitat. Behauptungen ohne Belegstelle tragen keine Entscheidung. Review-Befunde: Schema aus Abschnitt 6.

## 9. Vorlagen der Doku-Dateien

### todo.md

```markdown
# TODO

## Ziel
<Kurze Beschreibung des gewünschten Ergebnisses>

## Umfang
- [ ] <Arbeitsschritt 1>
- [ ] <Arbeitsschritt 2>

## Module
- <Ordner>: <Zweck>, Schnittstelle, Adapter

## Betroffene Dateien
- `path/to/file`

## Offene Punkte
- Keine

## Risiken
- <Risiko oder "Keine bekannten Risiken">

## Follow-up
- Keine

## Versuchszähler
- <Arbeitsschritt 1>: 0 / 3

## Prüfung
- [ ] Baseline erfasst
- [ ] Syntaxprüfung
- [ ] Betroffene Tests ausgeführt, gegen Baseline bewertet
- [ ] Linter und Build
- [ ] Review gelaufen, Controller-Entscheidung dokumentiert
- [ ] Abschluss-Pass über den Diff
```

### Analytic.md

Analysierte Dateien/Verzeichnisse; Baseline mit Datum; relevante Architektur; Konventionen; Abhängigkeiten; Datenflüsse; Sicherheitsaspekte; bestehende Tests; vorhandene Module, die wiederverwendet werden; Risiken; verworfene Ansätze; Messungen und Befunde in der Form aus Abschnitt 8; offene Fragen; Datum und Status.

### Context.md

Projektziel; aktuelle Aufgabe; technische Architektur; geplanter Harness (kurz, bei Parallelzweigen Mermaid); Designentscheidungen; relevante Pfade; verwendete Konventionen; aktuelle Änderungen; erledigt; offene Probleme; nächste Schritte; bekannte Einschränkungen. So schreiben, dass ein neuer Agent ohne Grundanalyse weitermachen kann.

### KOSTEN.md

Je Meilenstein: kumulierte Sitzungssumme (aus den Kostenhinweisen der Sitzung, gerundet, ausdrücklich keine Rechnung), Differenz zum Schritt davor, Gliederung nach Bauabschnitten; am Ende Gesamtsumme und was die Kosten getrieben hat. Bei auffälligen Sprüngen den Nutzer von sich aus informieren.

### CHANGELOG.md / README.md

Knapp und sachlich, im Format des Projekts. CHANGELOG: was sich für Nutzer oder Betrieb ändert. README: Zweck, Einbindung, Start, bei Modulen die Parameter und ein Beispielaufruf.
