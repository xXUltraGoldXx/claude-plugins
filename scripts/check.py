#!/usr/bin/env python3
"""Prueft, was `claude plugin validate` offen laesst: Pfade, Namen, Versionen, Skills, README, Hook."""
import json, os, re, subprocess, sys, tempfile

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def lies(*teile):
    with open(os.path.join(WURZEL, *teile), encoding='utf-8') as f:
        return f.read()


def pruefe_skill(ordner, name):
    fehler = []
    kopf = re.match(r'---\n(.*?)\n---\n', lies(ordner, 'SKILL.md'), re.S)
    if not kopf:
        return [f'{ordner}: SKILL.md ohne Frontmatter']
    if not re.search(rf'(?m)^name: {re.escape(name)}$', kopf.group(1)):
        fehler.append(f'{ordner}: name im Frontmatter ist nicht "{name}"')
    if not re.search(r'(?m)^description: \S', kopf.group(1)):
        fehler.append(f'{ordner}: description fehlt')
    return fehler


def pruefe_plugin(eintrag, readme):
    name, quelle = eintrag['name'], os.path.normpath(eintrag['source'])
    if not os.path.isdir(os.path.join(WURZEL, quelle)):
        return [f'{name}: Ordner {quelle} fehlt']
    fehler = []
    manifest = json.loads(lies(quelle, '.claude-plugin', 'plugin.json'))
    for feld in ('name', 'version'):
        if manifest.get(feld) != eintrag.get(feld):
            fehler.append(f'{name}: {feld} in marketplace.json ({eintrag.get(feld)}) und plugin.json ({manifest.get(feld)}) verschieden')
    if not os.path.isfile(os.path.join(WURZEL, quelle, 'LICENSE')):
        fehler.append(f'{name}: LICENSE fehlt')
    for datei in ('README.md', 'README.en.md'):
        if f'/plugin install {name}@' not in readme[datei]:
            fehler.append(f'{name}: Installationszeile fehlt in {datei}')
    skills = os.path.join(quelle, 'skills')
    for skill in sorted(os.listdir(os.path.join(WURZEL, skills))):
        fehler += pruefe_skill(os.path.join(skills, skill), skill)
    return fehler


def pruefe_hook():
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run([sys.executable, os.path.join(WURZEL, 'plugins', 'self-lern', 'bin', 'self-lern'), 'hook'],
                           env={**os.environ, 'SELF_LERN_DATEI': os.path.join(tmp, 'LERNEN.md')},
                           capture_output=True, encoding='utf-8')
    if r.returncode or 'Noch keine Eintraege' not in r.stdout:
        return [f'self-lern: Hook schlaegt fehl ({r.returncode}) {r.stderr.strip()}']
    return []


def main():
    markt = json.loads(lies('.claude-plugin', 'marketplace.json'))
    readme = {d: lies(d) for d in ('README.md', 'README.en.md')}
    json.loads(lies('plugins', 'self-lern', 'hooks', 'hooks.json'))
    fehler = [f for eintrag in markt['plugins'] for f in pruefe_plugin(eintrag, readme)] + pruefe_hook()
    print('\n'.join(fehler) or f'ok: {len(markt["plugins"])} Plugins geprueft')
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())
