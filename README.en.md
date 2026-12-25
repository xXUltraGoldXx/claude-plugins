# ultragold – Claude Code plugins

Plugin marketplace `ultragold` with three plugins. Skills and messages are written in German; Claude answers in the language you write in.

| Plugin | What you get | Source |
|---|---|---|
| `self-lern` | skill, SessionStart hook and CLI: an append-only lessons-learned file whose rules are loaded at every session start | [claude-self-lern](https://github.com/xXUltraGoldXx/claude-self-lern) |
| `goldfinger` | development workflow skill: task levels, planning, review panel, writing rules for commits and docs | [goldfinger](https://github.com/xXUltraGoldXx/goldfinger) |
| `stil` | skills `stil` and `projekt`: design styles and architectures from the public library | [stil-bibliothek](https://github.com/xXUltraGoldXx/stil-bibliothek) |

## Install

Inside Claude Code:

```
/plugin marketplace add xXUltraGoldXx/claude-plugins
/plugin install self-lern@ultragold
/plugin install goldfinger@ultragold
/plugin install stil@ultragold
```

In a shell, use `claude plugin ...` instead of `/plugin ...`. Each plugin works on its own.

## Notes

- **self-lern** writes to `~/.claude/self-lern/LERNEN.md` (override with `SELF_LERN_DATEI`). It needs Python 3 for the hook. claude.ai and Cowork do not install plugins that ship a `bin/` folder.
- **goldfinger** replaces `coding-workflow` and needs no setup.
- **stil** bundles no style data. The skills read the public library from `STIL_BIBLIOTHEK` or clone it to `~/.claude/stil-bibliothek` after asking.

## Update and remove

```
claude plugin marketplace update ultragold
claude plugin update <name>@ultragold
claude plugin uninstall <name>@ultragold
claude plugin marketplace remove ultragold
```

## Checks

```bash
python3 scripts/check.py
claude plugin validate --strict .
```

Both also run in GitHub Actions.

## License

MIT, see [LICENSE](LICENSE). `stil` adds CC BY 4.0 for texts from the library.
