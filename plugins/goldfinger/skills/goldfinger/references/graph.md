# Graph vor dem Lesen (graphify)

Zweck: Bei Stufe mittel/groß zuerst die Struktur aus dem Graph holen, dann gezielt Dateien lesen. Spart Tokens und findet vorhandene Module. Optionales Werkzeug: `graphify`; die Befehle stehen in dessen Dokumentation.

## Ablauf

1. Prüfen: existiert `graphify-out/graph.json` im Projektstamm?
2. Ja: `graphify-out/GRAPH_REPORT.md` lesen (God Nodes, Communities), dann gezielt fragen:
   - `graphify query "<Frage>"` (breit; `--dfs` für einen Pfad, `--budget 1500` begrenzt die Ausgabe)
   - `graphify path "<A>" "<B>"` (kürzester Weg zwischen zwei Begriffen)
   - `graphify explain "<Knoten>"` (was ist das, wer ruft es)
3. Erst danach die genannten Dateien/Zeilen lesen. `source_location` des Graphen als Einstieg nehmen.
4. Nein: einmal nur Code bauen, lokal, ohne LLM-Schritte: `graphify update <Projektpfad>` (nur AST, kein Tokenverbrauch). Danach Schritt 2.
5. Nach größeren Änderungen am Ende der Aufgabe `graphify update <Projektpfad>` wiederholen, damit der Graph aktuell bleibt.

## Pflicht

- `graphify-out/` gehört nie in einen Commit. Beim ersten Anlegen in `.git/info/exclude` eintragen (`grep -qx 'graphify-out/' .git/info/exclude || echo 'graphify-out/' >> .git/info/exclude`), nicht in die `.gitignore`.
- Der Graph ersetzt nicht das Lesen der Datei, die geändert wird. Er sagt nur, wo man hinschauen muss.
- Graph-Treffer sind Hinweise (EXTRACTED sicher, INFERRED prüfen). Widerspricht der Code, gilt der Code.
- Fremde Repos: nur nach Absprache bauen (kein Graph-Ordner im fremden Repo, keine LLM-Schritte mit fremdem Code).
- Fehlt der Befehl `graphify` oder schlägt der Build fehl: kein Abbruch, mit Grep/Read weiterarbeiten und in der Abschlussantwort erwähnen.
