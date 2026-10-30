from pathlib import Path
B=Path(__file__).parent
p=B/'proposed/report/tools/test_measured_extension.py'
s=p.read_text().replace('import csv\n','import contextlib\nimport csv\n',1).replace('import tarfile\n','')
helper=(B/'private_validation.py').read_text()
a=helper.index('@contextlib.contextmanager');b=helper.index('\nadmission_tests.ExtensionTests.setUpClass',a)
helper=helper[a:b]
helper=helper.replace("BASE / 'proposed/report'", "Path(__file__).resolve().parents[1]")
helper=helper.replace("    cls.gitdir = GITDIR", "    cls.gitdir = os.environ.get('GIT_DIR') or subprocess.check_output(\n        ['git', '-C', str(cls.source.parent), 'rev-parse', '--absolute-git-dir'], text=True).strip()")
helper=helper.replace('def hydration(root, commit):','def hydration(root, commit, gitdir):').replace("'--git-dir', GITDIR", "'--git-dir', gitdir")
helper=helper.replace('ext.', 'extension.')
helper=helper.replace("    authority = BASE / 'original/report/data/measured-topic-extension/root-authorization.json'\n    (path.parent / 'root-authorization.json').write_bytes(authority.read_bytes())", "    authority_name = 'report/data/measured-topic-extension/root-authorization.json'\n    (path.parent / 'root-authorization.json').write_bytes(subprocess.check_output(\n        ['git', '--git-dir', cls.gitdir, 'show', history.INTERLEAVING_COMMIT + ':' + authority_name]))")
helper=helper.replace("{'GIT_DIR': GITDIR}), hydration(cls.root, commit)", "{'GIT_DIR': cls.gitdir}), hydration(cls.root, commit, cls.gitdir)")
helper=helper.replace("    print('Sparse fixture', commit, cls.fixture_bytes, 'bytes', file=sys.stderr)", "    print('Sparse fixture', commit, cls.fixture_bytes, 'bytes', file=sys.stderr)")
a=s.index('    @classmethod\n    def setUpClass');b=s.index('    @classmethod\n    def tearDownClass',a)
s=s[:a]+"    @classmethod\n    def setUpClass(cls):\n        fixture(cls, extension.HISTORICAL_COMMIT)\n\n"+s[b:]
pos=s.index('\n\nclass ExtensionTests')
s=s[:pos]+'\n\n'+helper+s[pos:]
p.write_text(s)
p=B/'proposed/report/tools/test_interleaving.py';s=p.read_text().replace("        from private_validation import fixture, PUBLISHED\n        fixture(cls, PUBLISHED)", "        admissions.fixture(cls, history.INTERLEAVING_COMMIT)")
p.write_text(s)
p=B/'private_validation.py';p.write_text('''"""Run only report-tooling regressions against private files and exact Git objects."""
from pathlib import Path
import os
import subprocess
import sys
import unittest

BASE = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/repo/minlp-bench')
os.environ['GIT_DIR'] = subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', '--absolute-git-dir'], text=True).strip()
sys.path.insert(0, str(BASE / 'proposed/report/tools'))
modules = ('test_measured_extension', 'test_source_history', 'test_decision_impact_table', 'test_interleaving')
suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromName(name) for name in modules)
result = unittest.TextTestRunner(verbosity=2).run(suite)
if not result.wasSuccessful(): raise SystemExit(1)
''')
