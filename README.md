# ultragold – Claude-Code-Plugins

Marktplatz `ultragold` mit drei Plugins von Alexander (xXUltraGoldXx).

| Plugin | Inhalt | Quelle |
|---|---|---|
| `self-lern` | Skill, SessionStart-Hook und CLI `self-lern`: append-only Lerndatei, Merksätze werden beim Start geladen | [claude-self-lern](https://github.com/xXUltraGoldXx/claude-self-lern) |
| `goldfinger` | Skill: Entwicklungs-Workflow (klein/mittel/groß), Planung, Review-Panel, Schreibregeln für Commits und Doku | [coding-workflow](https://github.com/xXUltraGoldXx/coding-workflow) |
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

Lizenz: MIT, je Plugin als `LICENSE` im Plugin-Ordner (`stil` zusätzlich CC BY 4.0 für Texte der Bibliothek).

## English

Plugin marketplace `ultragold` with three plugins: `self-lern` (append-only lessons-learned file with SessionStart hook and CLI), `goldfinger` (development workflow skill with writing rules for commits and docs) and `stil` (design style and architecture skills backed by the public stil-bibliothek, fetched via git clone, no style data bundled).

```
/plugin marketplace add xXUltraGoldXx/claude-plugins
/plugin install self-lern@ultragold
```

MIT licensed (see each plugin's `LICENSE`).
