"""Run only report-tooling regressions against private files and exact Git objects."""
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
