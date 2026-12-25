# ultragold – Claude-Code-Plugins

Marktplatz `ultragold` mit drei Plugins von xXUltraGoldXx. English: [README.en.md](README.en.md).

| Plugin | Inhalt | Quelle |
|---|---|---|
| `self-lern` | Skill, SessionStart-Hook und CLI `self-lern`: append-only Lerndatei, Merksätze werden beim Start geladen | [claude-self-lern](https://github.com/xXUltraGoldXx/claude-self-lern) |
| `goldfinger` | Skill: Entwicklungs-Workflow (klein/mittel/groß), Planung, Review-Panel, Schreibregeln für Commits und Doku | [goldfinger](https://github.com/xXUltraGoldXx/goldfinger) |
| `stil` | Skills `stil` und `projekt`: Design-Stile und Architekturen | [stil-bibliothek](https://github.com/xXUltraGoldXx/stil-bibliothek) |

## Installation

```
/plugin marketplace add xXUltraGoldXx/claude-plugins
/plugin install self-lern@ultragold
/plugin install goldfinger@ultragold
/plugin install stil@ultragold
```

Auf der Shell: `claude plugin marketplace add xXUltraGoldXx/claude-plugins` und `claude plugin install <name>@ultragold`.

## Hinweise

- **self-lern**: Lerndatei standardmäßig `~/.claude/self-lern/LERNEN.md` (änderbar per `SELF_LERN_DATEI`). Fehlt sie, läuft der Hook ohne Fehler und meldet nur „Noch keine Eintraege“. Die CLI liegt bei aktivem Plugin auf dem PATH (`bin/`); claude.ai/Cowork installieren Plugins mit `bin/` nicht.
- **goldfinger**: ersetzt `coding-workflow`, keine Einrichtung nötig.
- **stil**: enthält keine Stildaten. Die Skills nutzen die öffentliche [stil-bibliothek](https://github.com/xXUltraGoldXx/stil-bibliothek) (Umgebungsvariable `STIL_BIBLIOTHEK` oder `git clone` nach `~/.claude/stil-bibliothek`, nach Rückfrage).

Lizenz: MIT, siehe [LICENSE](LICENSE) und je Plugin im Plugin-Ordner (`stil` zusätzlich CC BY 4.0 für Texte der Bibliothek).

## Aktualisieren und entfernen

```
claude plugin marketplace update ultragold      # Katalog neu holen
claude plugin update <name>@ultragold           # Plugin aktualisieren, danach Sitzung neu starten
claude plugin uninstall <name>@ultragold
claude plugin marketplace remove ultragold      # entfernt den Marktplatz samt Plugins
```

## Prüfen

```bash
python3 scripts/check.py
claude plugin validate --strict .
```

Beides läuft auch in GitHub Actions. `plugins/self-lern` und `plugins/goldfinger` sind Kopien aus den oben verlinkten Repos; Änderungen dort zuerst.
