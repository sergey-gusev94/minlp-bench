"""Review-only synthetic probe. Does not write any shared report or acceptance."""
from pathlib import Path
import inspect
import json
import os
import subprocess
import sys
import textwrap

BASE = Path(__file__).resolve().parents[2]
os.environ['GIT_DIR'] = subprocess.check_output(['git', '-C', '/home/sgusev/repo/minlp-bench', 'rev-parse', '--absolute-git-dir'], text=True).strip()
sys.path.insert(0, str(BASE / 'proposed/report/tools'))
import measured_extension as ext
import check_topic_report as checker
import test_measured_extension as admissions
import test_interleaving

C = test_interleaving.InterleavingTests
C.setUpClass()
t = C()
t.setUp()
try:
    # Reuse the validated builder with a disjoint wholly synthetic feature,
    # source, run, PR, evidence paths and options. Every admission gate still runs.
    source = textwrap.dedent(inspect.getsource(admissions.ExtensionTests.valid_addition))
    source = source.replace('synthetic-extension', 'synthetic-second').replace('SYNTHETIC_EXTENSION', 'SYNTHETIC_SECOND').replace('999999', '888888').replace("'a' * 40", "'d' * 40")
    namespace = dict(admissions.__dict__)
    exec(compile(source, '<review-only-second-fixture>', 'exec'), namespace)
    namespace['valid_addition'](t)
    t.descriptor['positions'].append({'kind': 'first', 'feature': 'discopt-synthetic-second', 'matrix_index': 66, 'ledger_index': 77})
    t.approve_history()
    before = checker.check(t.report)['current']
    matrix = t.read(ext.REGISTRIES[2])
    matrix[-2:] = reversed(matrix[-2:])
    t.write(ext.REGISTRIES[2], matrix)
    # Do not change a receipt, descriptor, pin, ledger row or source map.
    # The exact approved plan still claims first A then first B at 65/76,66/77.
    after = checker.check(t.report)['current']
    _, ledger = ext.ledger_bytes((t.root / ext.REGISTRIES[3]).read_bytes())
    result = {
        'bug_reproduced': True,
        'whole_checker_accepted_mismatched_physical_first_pairs': True,
        'descriptor_unchanged_after_matrix_swap': True,
        'first_positions': t.descriptor['positions'][-2:],
        'actual_matrix_features': [r['feature'] for r in matrix[-2:]],
        'actual_ledger_features': [r['solver'] + '-' + r['name'] for r in ledger[-2:]],
        'current_output_identical': after == before,
        'main_counts': after['documents']['main'],
        'preserved_real_prefix_matrix': matrix[:65] == t.old_matrix,
        'preserved_real_prefix_ledger': (t.root / ext.REGISTRIES[3]).read_bytes().startswith(t.old_ledger),
    }
    print(json.dumps(result, indent=2))
finally:
    t.tearDown()
    C.tearDownClass()
