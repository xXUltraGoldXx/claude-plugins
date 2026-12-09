# Stil: Beispiele und Begründungen

Ergänzt Abschnitt 6 in `SKILL.md`. Ziel: Der Code liest sich, als hätte ihn ein erfahrener Kollege aus dem Team geschrieben. Nichts deutet auf maschinelle Erzeugung hin. Projekt-Konvention und ausdrückliche Vorgaben des Nutzers gehen vor.

## Aufgelöste Überschneidungen

- Andere Skills, die Marker-Kommentare für Vereinfachungen wollen: nur wenn der Kommentar ein echtes Warum oder eine Grenze nennt, normal formuliert und ohne Marker; in Projekten mit strenger Kommentarregel nie.
- Andere Skills, die einen kleinen Selbsttest bei nicht-trivialer Logik wollen: ja, aber als normaler Test im Testformat des Projekts, nie `demo()` oder `__main__` im Produktivcode.
- "Doku nachziehen": Workflow-Doku (todo.md, Context.md, Analytic.md, CHANGELOG, README, KOSTEN.md) wird immer im Umfang der Stufe geschrieben. Der Stil regelt dort nur den Ton. Keine erklärenden Code-Kommentare "für die Doku".
- "Auslagern erst beim dritten Vorkommen" gilt für Hilfsfunktionen innerhalb eines Moduls. Der Modul-Schnitt eines ganzen Features (`module.md`) ist keine Hilfsfunktion und wird gleich beim ersten Bauen gezogen.
- Commit-Nachrichten: Format aus `SKILL.md` 6a (`#<Ticket> <Verb> <was>`), Sprache des Projekts; Co-Authored-By entfällt immer.
- Projekte mit strengerer eigener Konvention (z. B. Kundenprojekte): keine erklärenden Kommentare im Produktivcode, nur ganz kurze funktionale Hinweise; keine Namen, keine Ticket- oder Entscheidungsverweise, kein "wie besprochen". Das ist strenger als "nur das Warum" und gewinnt dort.

## Beispiele

Einfache Bedingung (PHP)
```php
// vorher
if ($door !== null && $door->isLocked() === false && $door->hasKey() === false) {
    if ($door->getState() === 'closed' || $door->getState() === 'open') {
        return true;
    }
}
return false;
// nachher: die Logik braucht nur "offen?"
return $door->isOpen();
```

Early return statt Verschachtelung (Python)
```python
# vorher
def send(user):
    if user:
        if user.email:
            if not user.blocked:
                mail(user.email)
# nachher
def send(user):
    if user.blocked or not user.email:
        return
    mail(user.email)
```

Kommentar (Python)
```python
# vorher
# Berechnet die Summe der Preise
def total(items):
    # Initialisiere Summe mit 0
    s = 0
    for i in items:  # Schleife über alle Items
        s += i.price
    return s
# nachher
def total(items):
    return sum(i.price for i in items)
```

Kommentar, der bleiben darf (Warum)
```python
# Die API liefert bei Zeitumstellung doppelte Zeitstempel; nur den ersten behalten.
rows = dedupe_by_timestamp(rows)
```

Absicherung (Python): echt vs. eingebildet
```python
# vorher
def load(path):
    try:
        if path is None:
            return {}
        with open(path) as f:
            return json.load(f)
    except Exception:
        return {}
# nachher: fehlende Datei ist ein Normalfall, kaputtes JSON nicht
def load(path):
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
```

Logs (PHP); die Emojis stehen nur hier als Negativbeispiel
```php
// vorher
$logger->info("✅ Zahlung erfolgreich verarbeitet! 🎉");
// nachher
$logger->info("payment {$payment->id} captured", ['amount' => $payment->amount]);
```

Namen und Wrapper (TS)
```ts
// vorher
const enhancedDataHelper = (data: any) => processData(data);
const result = enhancedDataHelper(orders);
// nachher
const open = orders.filter(o => o.status === 'open');
```

Netzwerk, realistisch abgesichert (TS)
```ts
// vorher: schluckt alles, liefert Fake-Daten
try { return await (await fetch(url)).json(); } catch { return []; }
// nachher: Statuscode prüfen, Fehler weiterreichen, Aufrufer entscheidet
const res = await fetch(url, { signal: AbortSignal.timeout(10_000) });
if (!res.ok) throw new Error(`rates API ${res.status}`);
return res.json();
```

## Checkliste für den Abschluss-Pass

Eigenen Diff lesen und prüfen:
- Kommentare, die das Was erzählen, oder die Herleitung, Ticket, andere Dateien nennen: streichen.
- Guards für Werte, die der Aufrufer garantiert; `try` um ganze Funktionen; stilles Schlucken: streichen.
- Hilfsfunktionen, Klassen, Wrapper, Config-Schalter für Einmaliges: auflösen.
- Logs mit Deko, Bannern, Emojis: nüchtern mit Kontext.
- Marketingwörter, `data`/`result`/`helper`-Namen: umbenennen.
- Auskommentierter Code, TODO-Platzhalter, `demo()`, Hilfsdateien ohne Zweck: entfernen.
- Alle Funktionen gleich lang und gleich gegliedert: Struktur dem Inhalt anpassen.
- Danach Tests und Linter; Bericht in 1 bis 3 Sätzen.

## KI-Score

`python3 ki-score.py` (Ordner dieses Skills) misst im Abschluss-Pass, wie weit der Diff vom Stil der Nachbardateien abweicht: Emojis, Kommentaranteil, Was-Kommentare, Docstring-Floskeln, breite Ausnahmen, generische Namen, Marketingwörter, Log-Banner, Verschachtelung, Bedingungsketten, überflüssige None-Guards. Score 0-100, unter 20 unauffällig, 20-50 auffällig, über 50 deutlich. Exit-Code immer 0, mit `--grenze N` Exit 1 darüber. Tests: `python3 -m unittest test_ki_score`.
