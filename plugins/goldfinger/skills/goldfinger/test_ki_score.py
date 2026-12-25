import importlib.util, os, subprocess, tempfile, unittest

spec = importlib.util.spec_from_file_location('ki_score', os.path.join(os.path.dirname(__file__), 'ki-score.py'))
ks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ks)

KI = '''# Helper function to process the data
def process_data(data):
    """Process data.

    Args:
        data: the data
    Returns:
        result
    """
    try:
        # Initialize the result
        result = []
        if data is not None:
            if data.ok and data.valid and data.ready and data.open:
                if data.items:
                    print("Successfully processed all items! ✅")
        return result
    except Exception:
        pass
'''

SCHLICHT = '''def total(items):
    return sum(i.price for i in items)


def send(user):
    if user.blocked or not user.email:
        return
    mail(user.email)
'''


def bewerte_text(text, ext='.py'):
    zl = [(i + 1, t) for i, t in enumerate(text.splitlines())]
    return ks.bewerte({'x' + ext: zl}, {})[0]


class KiScore(unittest.TestCase):
    def test_ki_typisch_hoch(self):
        self.assertGreater(bewerte_text(KI), 50)

    def test_schlicht_niedrig(self):
        self.assertLess(bewerte_text(SCHLICHT), 20)

    def test_basis_verhindert_fehlalarm(self):
        zl = [(i + 1, t) for i, t in enumerate(KI.splitlines())]
        _, _, _, n = ks.bewerte({'x.py': zl}, {})
        f, n, c = ks.analysiere(zl, '.py')
        basis = ks.dichte(f, n, c)
        self.assertLess(ks.bewerte({'x.py': zl}, basis)[0], 5)

    def test_diff_ende_zu_ende(self):
        with tempfile.TemporaryDirectory() as d:
            def git(*a):
                subprocess.run(['git', '-C', d, '-c', 'user.name=t', '-c', 'user.email=t@t'] + list(a), check=True, capture_output=True)
            git('init', '-q')
            open(os.path.join(d, 'a.py'), 'w').write(SCHLICHT)
            git('add', '.')
            git('commit', '-qm', 'a')
            open(os.path.join(d, 'b.py'), 'w').write(KI)
            git('add', '.')
            git('commit', '-qm', 'b')
            nach, _ = ks.diff_zeilen(d, 'HEAD~1 HEAD')
            self.assertEqual(list(nach), ['b.py'])
            self.assertGreater(ks.bewerte(nach, ks.basiswert(d, {'b.py'})[0])[0], 50)


class Schreibregeln(unittest.TestCase):
    def test_gute_betreffe(self):
        for b in ('#123 Dark nav bar on wide screens', 'Drop unused cache', '#125 Move retry into client'):
            self.assertEqual(ks.pruefe_betreff(b, b), [], b)

    def test_schlechte_betreffe(self):
        faelle = {
            '#124 Fix: Block employer bookings': 'Praefix',
            'hotfix: cast value': 'Praefix',
            'add thing': 'Format',
            'Add cache, retry and logging': 'Aufzaehlung',
            'Rename Foo.php': 'Datei',
            'Set padding to 12px': 'Pixel',
            'Make it ' + 'x' * 70: '72',
            'Ensure the cache is valid': 'verbotenes',
        }
        for b, stichwort in faelle.items():
            f = ks.pruefe_betreff(b, b)
            self.assertTrue(any(stichwort.lower() in x.lower() for x in f), (b, f))

    def test_co_autor(self):
        self.assertTrue(ks.pruefe_betreff('Add cache', 'Add cache\n\nCo-Authored-By: X <x@y>'))

    def test_verbotene_woerter(self):
        zl = {'a.md': [(1, 'Das sorgt fuer nahtlos Betrieb'), (2, 'We leverage the cache in order to win'),
                       (3, 'Das Ticket wird umfassend geprueft'), (4, 'Alles gut'), (5, 'Please ensure it')]}
        self.assertEqual([n for _, n, _ in ks.verbotene_woerter(zl)], [1, 2, 3, 5])

    def test_commit_bereich_ende_zu_ende(self):
        with tempfile.TemporaryDirectory() as d:
            def git(*a):
                subprocess.run(['git', '-C', d, '-c', 'user.name=t', '-c', 'user.email=t@t'] + list(a), check=True, capture_output=True)
            git('init', '-q', '-b', 'main')
            open(os.path.join(d, 'a.py'), 'w').write(SCHLICHT)
            git('add', '.')
            git('commit', '-qm', 'Add base')
            git('checkout', '-qb', 'feat')
            open(os.path.join(d, 'b.py'), 'w').write(SCHLICHT + '\n')
            git('add', '.')
            git('commit', '-qm', '#1 Fix: a, b and c')
            v = ks.commit_verstoesse(d, None)
            self.assertEqual(len(v), 1)
            self.assertEqual(ks.main(['--repo', d]), 1)
            git('commit', '-q', '--amend', '-m', '#1 Cut dead branch')
            self.assertEqual(ks.main(['--repo', d]), 0)

    def test_basis_ist_abzweigpunkt_vom_hauptbranch(self):
        for haupt in ('main', 'master'):
            with self.subTest(haupt), tempfile.TemporaryDirectory() as d:
                def git(*a):
                    subprocess.run(['git', '-C', d, '-c', 'user.name=t', '-c', 'user.email=t@t'] + list(a), check=True, capture_output=True)

                def commit(datei, text, betreff):
                    open(os.path.join(d, datei), 'w').write(text)
                    git('add', datei)
                    git('commit', '-qm', betreff)

                git('init', '-q', '-b', haupt)
                commit('a.py', SCHLICHT, 'Add base')
                git('checkout', '-qb', 'feat')
                commit('b.py', SCHLICHT, 'Add copy')
                git('checkout', '-q', haupt)
                commit('a.py', 'x = 1\n', 'Shrink base')
                self.assertEqual(ks.standard_basis(d), 'HEAD')
                git('checkout', '-q', 'feat')
                nach, _ = ks.diff_zeilen(d, None)
                self.assertEqual(list(nach), ['b.py'])


if __name__ == '__main__':
    unittest.main()
