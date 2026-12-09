# Module: Features wiederverwendbar bauen

Ergänzt Abschnitt 7 in `SKILL.md`. Idee: Was als Feature einen eigenen Namen hat, wird so gebaut, dass man den Ordner in ein anderes Projekt kopieren und mit einem neuen Adapter betreiben könnte. Nicht mehr, nicht weniger.

## Regeln

1. Ein Ordner (oder bei kleinen Features eine Datei) je Feature. Name aus der Domäne: `rate-limit`, `invoice-pdf`, `csv-import`, nicht `utils`.
2. Kleine Schnittstelle: wenige öffentliche Funktionen oder eine Klasse, Eingabe rein, Ausgabe raus. Was nicht Teil der Schnittstelle ist, bleibt privat (Namenskonvention oder Sprachmittel).
3. Keine harten Abhängigkeiten auf Projektspezifisches: keine Globals, keine festen Pfade, kein direktes Lesen der Projekt-Config oder von Umgebungsvariablen im Modul. Alles kommt als Parameter oder Konstruktor-Argument herein (Pfad, DB-Handle, HTTP-Client, Uhrzeit, Optionen).
4. Eigene Tests im Modul-Ordner, lauffähig ohne das Restprojekt (Testdaten im Ordner, Abhängigkeiten per Parameter durch einfache Testdoppel ersetzt).
5. Kopfabschnitt oder kurze `README.md` im Ordner: Zweck, Einbindung (Importzeile, Abhängigkeiten), Parameter, Beispielaufruf, bekannte Grenzen.
6. Eine Stelle "Adapter": eine Datei (z. B. `adapter.py` oder im Projekt unter `integration/<modul>.php`), in der das Modul ans Projekt gebunden wird: Config lesen, Handles reichen, Routen oder Hooks anmelden, Ergebnisse ins Projektformat übersetzen. Projektspezifisches steht nur dort. Beim Wechsel des Projekts wird nur der Adapter neu geschrieben.
7. Externe Abhängigkeiten im Modul klein halten und im Kopfabschnitt nennen; Stdlib zuerst.

## Beispielstruktur

```
src/
  rate-limit/            Modul
    README.md            Zweck, Einbindung, Parameter
    limiter.py           Schnittstelle: Limiter(max, window).allow(key, now) -> bool
    test_limiter.py      läuft ohne Restprojekt
  integration/
    rate_limit.py        Adapter: liest Config, gibt max/window rein, hängt an die Routen
```

Aufruf im Adapter, nicht im Modul: `Limiter(config["limit"], config["window"])`. Das Modul kennt `config` nicht.

## Grenzen (gegen Over-Engineering)

- Kein Interface, keine abstrakte Basisklasse und keine Factory ohne zweite Implementierung.
- Kein Plugin-System, keine Registry, kein Dependency-Injection-Container, keine dynamische Modulerkennung.
- Keine Config-Schalter für Werte, die sich nie ändern. Parameter nur für das, was das Projekt wirklich unterschiedlich liefern kann (Pfad, Handle, Grenzwerte).
- Kein Modul für Einzeiler, reinen Glue-Code oder Konfiguration. Ein Feature, das sich nicht in einem Satz erklären lässt, wird erst geschnitten, wenn klar ist, was es ist.
- Keine Verallgemeinerung auf Fälle, die nur "vielleicht" kommen. Das Modul löst den heutigen Fall sauber; Wiederverwendbarkeit entsteht durch klare Grenzen, nicht durch Flexibilität.

## Abgrenzung zu Minimalismus-Regeln

Minimalismus-Regeln (YAGNI) sagen: keine Abstraktion für Einmaliges, kein Interface mit einer Implementierung. Das bleibt richtig. Der Modul-Schnitt ist keine Abstraktionsschicht: Er verlangt eine Ordnergrenze, Parameter statt Globals, Tests und einen Adapter, aber keine zusätzliche Indirektion im Code. Entscheidungsregel:
- Ordner, Parameter, Tests, README, Adapter: ja, immer bei Features.
- Interface, Factory, Basisklasse, Plugin, Registry, Event-Bus: nein, bis eine zweite Implementierung real existiert.
- Gibt es im Projekt schon ein passendes Modul, gilt das zuerst: vorhandenes Modul wiederverwenden schlägt neu bauen.

## Modul-Katalog

Damit vorhandene Module gefunden werden, bevor neu gebaut wird: eine Markdown-Tabelle in `docs/module-katalog.md` im Projekt (Kopf und Pflegeregel stehen in der Datei), eine Zeile je Modul:

```
| Name | Zweck | Pfad | Sprache | Abhängigkeiten | Projekt | Stand |
```

Gründe für eine Datei statt DB: Claude liest und greppt sie direkt, sie ist in Git/Backup trivial mitgeführt, und ein späteres UI parst die Tabelle ohne Zwischenschicht. Eine DB erst, wenn die Tabelle so groß wird, dass grep nicht mehr reicht.

Ablauf: Vor dem Planen eines neuen Features zuerst Katalog (`grep -i <stichwort> docs/module-katalog.md`), dann bei Stufe mittel/groß den Graph (`references/graph.md`). Treffer: Modul prüfen, übernehmen oder erweitern (im Plan nennen). Nach Abschluss eines neuen Moduls: Zeile ergänzen (Pfad, Stand), bei Änderung Stand aktualisieren.

## Review-Kriterien (Code Quality)

- Hat das Feature einen eigenen Ordner mit klarer Schnittstelle?
- Greift das Modul auf Globals, feste Pfade, Projekt-Config oder Umgebungsvariablen zu? (Befund)
- Laufen die Modul-Tests ohne Restprojekt?
- Gibt es Kopfabschnitt/README und genau eine Adapter-Stelle?
- Gibt es ein Interface/Factory/Plugin ohne zweite Implementierung? (Befund)
