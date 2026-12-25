#!/usr/bin/env python3
"""Heuristik: wie sehr weicht hinzugefuegter Code vom Stil des Projekts in Richtung "KI-typisch" ab.

Kein KI-Detektor. Zaehlt simple Muster in hinzugefuegten Zeilen und vergleicht ihre Dichte (pro 100 Zeilen)
mit unveraenderten Nachbardateien desselben Repos. Bewertet wird nur die Abweichung nach oben.

  ki-score.py                       Diff seit der Abzweigung von main/master (dort selbst: offene Aenderungen)
  ki-score.py --basis main..feat    beliebiger git-diff-Bereich
  ki-score.py --datei a.py b.php    ganze Dateien als "hinzugefuegt"
  ki-score.py --grenze 20           Exit 1, wenn Score darueber
  ki-score.py --keine-regeln        Schreibregeln (verbotene Woerter, Commit-Betreffe) nicht pruefen

Schreibregeln (SKILL.md 6a): verbotene Woerter in hinzugefuegten Zeilen und Commit-Betreff-Regeln der Commits
im Bereich. Jeder Treffer ist ein Fehler: Exit 1.
"""
import argparse, os, re, subprocess, sys

CODE = {'.py', '.php', '.js', '.ts', '.vue', '.sh', '.go', '.rb', '.java', '.rs', '.sql', '.jsx', '.tsx'}
HASH = {'.py', '.sh', '.rb'}
MAX_NACHBARN, MAX_NACHBAR_ZEILEN = 30, 600

EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿⭐⬆↔-↪⌀-⏿]')
MARKETING = re.compile(r'\b(robust\w*|seamless\w*|comprehensive\w*|enhanced?|nahtlos\w*|umfassend\w*|leistungsstark\w*|'
                       r'powerful|cutting.edge|state.of.the.art|production.ready)\b', re.I)
BANNER = re.compile(r'(success(fully)?|erfolgreich\w*)\b.*[!]|^\W*(log|print|echo|console\.\w+|logger\.\w+)\b.*(={4,}|-{4,}|\*{4,})|'
                    r'(log|print|echo|console\.\w+|logger\.\w+)\W.*\b(successfully|erfolgreich\w*)', re.I)
DOCFLOSKEL = re.compile(r'^\s*(Args?:|Returns?:|Raises?:|@param\b|@return\b|:param\b|:return\b)')
BREIT_EXC = re.compile(r'except\s*:|except\s+(Base)?Exception\b|catch\s*\(\s*(\\?Exception|Throwable|\w+\s*:\s*any)?\s*\w*\s*\)|catch\s*\{|catch\s*\(\s*\w+\s*\)\s*\{\s*\}')
GENERISCH = re.compile(r'\b(?:def|function|class|const|let|var)\s+(data|result|results|helper|manager|utils?|handler|'
                       r'handle[A-Z_]\w*|process[A-Z_]\w*|do_?stuff)\b|^\s*\$?(data|result|helper|manager|utils?)\s*=[^=]')
VERKETTUNG = re.compile(r'&&|\|\||\band\b|\bor\b')
COND = re.compile(r'^\s*(?:\}?\s*else\s+)?(if|elif|elseif|while)\b')
GUARD_ZUW = re.compile(r'^\s*\$?([A-Za-z_]\w*)\s*=\s*[^=]')
GUARD_PRUEF = re.compile(r'if\s*\(?\s*\$?(\w+)\s*(is not None|!==\s*null|!=\s*null|!==\s*undefined|!=\s*undefined)')

VERBOTEN = re.compile(r'\b(ensure[sd]?|ensuring|robust\w*|comprehensive\w*|seamless\w*|leverag\w+|improve consistency|'
                      r'for better\b|in order to|sicherstell\w+|gewährleist\w+|umfassend\w*|nahtlos\w*)', re.I)
TEXT = CODE | {'.md', '.txt', '.rst', '.twig', '.html', '.yml', '.yaml', '.json', '.css', '.scss'}
PRAEFIX = re.compile(r'^(#I?\d+\s+)?(fix|add|change|remove|refactor|feat|hotfix|docs|chore|update)\s*:', re.I)
BETREFF = re.compile(r'^(#I?\d+ )?[A-Z][a-z]+ \S')
DATEI_IM_BETREFF = re.compile(r'\b[\w/-]+\.(php|py|js|ts|vue|twig|css|scss|yml|yaml|md|sh|json)\b|\b\w+\(\)')
PIXEL_FARBE = re.compile(r'\b\d+px\b|\s#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b')

KATEGORIEN = {  # name: (Gewicht je Befund pro 100 Zeilen Mehrdichte, Obergrenze Punkte, Gegenregel)
    'emoji': (10, 25, 'Keine Emojis, Haekchen oder Symbole in Code, Logs, Kommentaren'),
    'kommentaranteil': (0.4, 12, 'Kommentare nur fuers Warum; Standard ist keiner'),
    'was_kommentar': (4, 20, 'Kommentar wiederholt die Folgezeile: streichen'),
    'docstring_floskel': (3, 10, 'Kein Args/Returns fuer Offensichtliches'),
    'breite_ausnahme': (8, 20, 'Nur konkrete, real vorkommende Fehler abfangen; nichts verschlucken'),
    'generischer_name': (3, 10, 'Namen aus der Domaene statt data/result/helper/manager/utils'),
    'marketing': (8, 15, 'Keine Marketingwoerter in Code, Kommentaren, Logs'),
    'log_banner': (6, 12, 'Logs nuechtern mit konkretem Kontext (ID, Wert, Pfad)'),
    'verschachtelung': (4, 12, 'Early return statt mehr als 2 Ebenen Verschachtelung'),
    'bedingungskette': (4, 10, 'Nur die Bedingung pruefen, die die Logik braucht'),
    'ueberfluessiger_guard': (5, 10, 'Kein None-Guard direkt nach Zuweisung'),
}


def kommentar_text(zeile, ext):
    s = zeile.strip()
    if ext in HASH:
        return s[1:].strip() if s.startswith('#') and not s.startswith('#!') else None
    if s.startswith('//'):
        return s[2:].strip()
    if s.startswith('/*') or s.startswith('*') and not s.startswith('*/'):
        return s.strip('/* ').strip()
    if ext == '.sql' and s.startswith('--'):
        return s[2:].strip()
    if ext == '.php' and s.startswith('#'):
        return s[1:].strip()
    return None


def woerter(text):
    teile = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)
    return {w.lower() for w in re.findall(r'[A-Za-z]{4,}', teile)}


def analysiere(zeilen, ext):
    """zeilen: [(nr, text)] -> {kategorie: [(nr, text)]}"""
    f = {k: [] for k in KATEGORIEN}
    kommentare = 0
    stapel = []  # Einrueckung offener if-Zeilen
    for i, (nr, z) in enumerate(zeilen):
        s = z.strip()
        if not s:
            continue
        k = kommentar_text(z, ext)
        if k is not None:
            kommentare += 1
            if k and i + 1 < len(zeilen) and zeilen[i + 1][0] == nr + 1:
                kw, nw = woerter(k), woerter(zeilen[i + 1][1])
                if kw and len(k.split()) <= 8 and len(kw & nw) / len(kw) >= 0.5:
                    f['was_kommentar'].append((nr, z))
            if DOCFLOSKEL.match(k) or MARKETING.search(k):
                f['marketing' if MARKETING.search(k) else 'docstring_floskel'].append((nr, z))
            if EMOJI.search(k):
                f['emoji'].append((nr, z))
            continue
        if EMOJI.search(z):
            f['emoji'].append((nr, z))
        if DOCFLOSKEL.match(z):
            f['docstring_floskel'].append((nr, z))
        if MARKETING.search(z):
            f['marketing'].append((nr, z))
        if BANNER.search(z):
            f['log_banner'].append((nr, z))
        if BREIT_EXC.search(z):
            f['breite_ausnahme'].append((nr, z))
        if re.match(r'^\s*except\b.*:\s*pass\b', z) or (i + 1 < len(zeilen) and re.match(r'^\s*except\b.*:\s*$', z)
                                                       and zeilen[i + 1][1].strip() in ('pass', 'continue')):
            f['breite_ausnahme'].append((nr, z))
        if GENERISCH.search(z):
            f['generischer_name'].append((nr, z))
        m = COND.match(z)
        if m:
            ein = len(z) - len(z.lstrip())
            while stapel and stapel[-1] >= ein:
                stapel.pop()
            stapel.append(ein)
            if len(stapel) > 2:
                f['verschachtelung'].append((nr, z))
            if len(VERKETTUNG.findall(z)) >= 3:
                f['bedingungskette'].append((nr, z))
            g = GUARD_PRUEF.search(z)
            if g and i > 0 and zeilen[i - 1][0] == nr - 1:
                zw = GUARD_ZUW.match(zeilen[i - 1][1])
                if zw and zw.group(1) == g.group(1) and re.search(r'=\s*(\[|\{|"|\'|\d|\w+\()', zeilen[i - 1][1]):
                    f['ueberfluessiger_guard'].append((nr, z))
        elif stapel and (len(z) - len(z.lstrip())) <= stapel[-1] and not s.startswith(('}', 'else', 'elif', ')', 'except', 'catch', 'finally')):
            while stapel and stapel[-1] >= len(z) - len(z.lstrip()):
                stapel.pop()
    n = sum(1 for _, z in zeilen if z.strip()) or 1
    f['kommentaranteil'] = [(0, '')] * 0
    return f, n, kommentare


def dichte(f, n, kommentare):
    d = {k: len(v) * 100 / max(n, 20) for k, v in f.items()}
    d['kommentaranteil'] = kommentare * 100 / max(n, 20)
    return d


def git(args, cwd):
    return subprocess.run(['git', '-C', cwd] + args, capture_output=True, text=True).stdout


def lies(pfad):
    try:
        return open(pfad, encoding='utf-8').read().splitlines()
    except (OSError, UnicodeDecodeError):
        return []


def standard_basis(wurzel):
    """Abzweigpunkt vom Hauptbranch; 'HEAD' auf dem Hauptbranch selbst oder wenn es keinen gibt.

    Der Abzweigpunkt statt der Branch-Spitze, sonst zaehlen neuere Commits des Hauptbranchs als eigene Zeilen.
    """
    ast = git(['rev-parse', '--abbrev-ref', 'HEAD'], wurzel).strip()
    origin = git(['symbolic-ref', '-q', '--short', 'refs/remotes/origin/HEAD'], wurzel).strip()
    if ast in ('main', 'master', origin.removeprefix('origin/')):
        return 'HEAD'
    for kandidat in ('main', 'master', origin):
        if kandidat:
            abzweig = git(['merge-base', kandidat, 'HEAD'], wurzel).strip()
            if abzweig:
                return abzweig[:10]
    return 'HEAD'


def diff_zeilen(wurzel, basis):
    """-> {datei: [(nr, text)]} nur hinzugefuegte Zeilen"""
    basis = basis or standard_basis(wurzel)
    out = git(['diff', '-U0', '--no-color', '--no-ext-diff'] + basis.split(), wurzel)
    ergebnis, datei, nr = {}, None, 0
    for z in out.splitlines():
        if z.startswith('+++ '):
            datei = z[6:] if z.startswith('+++ b/') else None
        elif z.startswith('@@'):
            nr = int(re.search(r'\+(\d+)', z).group(1)) - 1
        elif z.startswith('+') and datei:
            nr += 1
            ergebnis.setdefault(datei, []).append((nr, z[1:]))
    return ergebnis, basis


def basiswert(wurzel, dateien):
    exts = {os.path.splitext(d)[1] for d in dateien}
    verz = {os.path.dirname(d) for d in dateien}
    kandidaten = [p for p in git(['ls-files'], wurzel).splitlines()
                  if os.path.splitext(p)[1] in exts and p not in dateien]
    kandidaten.sort(key=lambda p: (os.path.dirname(p) not in verz, p))
    summe = {k: 0 for k in KATEGORIEN}
    gesamt, komm, anzahl = 0, 0, 0
    for p in kandidaten[:MAX_NACHBARN]:
        zl = [(i + 1, t) for i, t in enumerate(lies(os.path.join(wurzel, p))[:MAX_NACHBAR_ZEILEN])]
        if len(zl) < 10:
            continue
        f, n, c = analysiere(zl, os.path.splitext(p)[1])
        for k, v in f.items():
            summe[k] += len(v)
        gesamt += n
        komm += c
        anzahl += 1
    if not anzahl:
        return {k: 0 for k in KATEGORIEN}, 0
    d = {k: v * 100 / max(gesamt, 20) for k, v in summe.items()}
    d['kommentaranteil'] = komm * 100 / max(gesamt, 20)
    return d, anzahl


def bewerte(nach_datei, basis_d):
    alle = {k: [] for k in KATEGORIEN}
    n_ges, komm_ges = 0, 0
    for datei, zl in nach_datei.items():
        ext = os.path.splitext(datei)[1]
        if ext not in CODE:
            continue
        f, n, c = analysiere(zl, ext)
        n_ges += n
        komm_ges += c
        for k, v in f.items():
            alle[k] += [(datei, nr, t) for nr, t in v]
    if not n_ges:
        return 0, {}, alle, 0
    d = {k: len(v) * 100 / max(n_ges, 20) for k, v in alle.items()}
    d['kommentaranteil'] = komm_ges * 100 / max(n_ges, 20)
    punkte = {}
    for k, (gew, cap, _) in KATEGORIEN.items():
        mehr = max(0.0, d[k] - basis_d.get(k, 0))
        punkte[k] = min(cap, round(mehr * gew, 1))
    return min(100, round(sum(punkte.values()))), punkte, alle, n_ges


def verbotene_woerter(nach_datei):
    """-> [(datei, nr, text)] fuer alle hinzugefuegten Zeilen in Text- und Codedateien"""
    treffer = []
    for datei, zl in nach_datei.items():
        if os.path.splitext(datei)[1] not in TEXT or os.path.basename(datei) in ('ki-score.py', 'test_ki_score.py'):
            continue
        treffer += [(datei, nr, t) for nr, t in zl if VERBOTEN.search(t)]
    return treffer


def pruefe_betreff(betreff, text):
    """-> Liste von Regelverstoessen fuer eine Commit-Nachricht"""
    f = []
    if len(betreff) > 72:
        f.append(f'Betreff {len(betreff)} Zeichen, hoechstens 72')
    if PRAEFIX.search(betreff):
        f.append('Typ-Praefix (Fix:/Add:/Hotfix: ...) weglassen, das Verb sagt es schon')
    elif not BETREFF.match(betreff):
        f.append('Format "#<Ticket> <Verb> <was>" bzw. "<Verb> <was>" mit grossem Verb')
    if ', ' in betreff or re.search(r'\band\b|\bund\b| & ', betreff):
        f.append('Aufzaehlung im Betreff: mehrere Themen = mehrere Commits oder Body')
    if DATEI_IM_BETREFF.search(betreff) or PIXEL_FARBE.search(betreff):
        f.append('Datei-/Methodenname, Pixelwert oder Farbcode im Betreff')
    if re.search(r'co-authored-by|generated with|claude', text, re.I):
        f.append('Co-Autor-/KI-Hinweis in der Nachricht')
    if VERBOTEN.search(text):
        f.append('verbotenes Wort in der Nachricht')
    return f


def commit_verstoesse(wurzel, basis):
    """-> [(kurzhash, betreff, [verstoesse])] fuer Commits des Bereichs; nichts bei HEAD/leerem Bereich"""
    if basis is None:
        abzweig = standard_basis(wurzel)
        bereich = abzweig + '..HEAD'
    else:
        bereich = basis.split()[0] + '..HEAD' if len(basis.split()) == 1 and '..' not in basis else basis.replace(' ', '..')
    if not bereich or bereich == 'HEAD..HEAD':
        return []
    out = git(['log', '--no-merges', '--format=%h%x1f%s%x1f%B%x1e', bereich], wurzel)
    ergebnis = []
    for eintrag in out.split('\x1e'):
        teile = eintrag.strip('\n').split('\x1f')
        if len(teile) < 3:
            continue
        f = pruefe_betreff(teile[1], teile[2])
        if f:
            ergebnis.append((teile[0], teile[1], f))
    return ergebnis


def ascii_(s):
    return s.strip().encode('ascii', 'replace').decode()[:110]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--datei', nargs='+')
    p.add_argument('--basis')
    p.add_argument('--repo', default='.')
    p.add_argument('--grenze', type=int)
    p.add_argument('--keine-regeln', action='store_true')
    a = p.parse_args(argv)
    wurzel = git(['rev-parse', '--show-toplevel'], a.repo).strip() or a.repo
    if a.datei:
        nach = {os.path.relpath(os.path.abspath(d), wurzel): [(i + 1, t) for i, t in enumerate(lies(d))] for d in a.datei}
        quelle = 'Dateien'
    else:
        nach, quelle = diff_zeilen(wurzel, a.basis)
    verstoesse = 0
    if not a.keine_regeln:
        for datei, nr, t in verbotene_woerter(nach):
            verstoesse += 1
            print(f'Regel verbotenes Wort: {datei}:{nr}: {ascii_(t)}')
        if not a.datei:
            for h, betreff, f in commit_verstoesse(wurzel, a.basis):
                verstoesse += len(f)
                for text in f:
                    print(f'Regel Commit {h} "{ascii_(betreff)}": {text}')
    nach = {d: z for d, z in nach.items() if os.path.splitext(d)[1] in CODE}
    if not nach:
        print('KI-Score: 0 (keine hinzugefuegten Codezeilen gefunden)')
        return 1 if verstoesse else 0
    basis_d, nachbarn = basiswert(wurzel, set(nach))
    score, punkte, alle, n = bewerte(nach, basis_d)
    stufe = 'unauffaellig' if score < 20 else 'auffaellig' if score <= 50 else 'deutlich KI'
    print(f'KI-Score: {score}/100 ({stufe}); {n} Zeilen aus {len(nach)} Dateien, Quelle {quelle}')
    print(f'Basis: {nachbarn} unveraenderte Nachbardateien' + ('' if nachbarn else ' (keine gefunden, absolute Werte)'))
    print('Heuristik, kein KI-Detektor.')
    top = sorted(((v, k) for k, v in punkte.items() if v > 0), reverse=True)
    for v, k in top:
        print(f'\n{k}: {v} Punkte. Gegenregel: {KATEGORIEN[k][2]}')
        for datei, nr, t in alle[k][:3]:
            print(f'  {datei}:{nr}: {ascii_(t)}')
    return 1 if verstoesse or (a.grenze is not None and score > a.grenze) else 0


if __name__ == '__main__':
    sys.exit(main())
