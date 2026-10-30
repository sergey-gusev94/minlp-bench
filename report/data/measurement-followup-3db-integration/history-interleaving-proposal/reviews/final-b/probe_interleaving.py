"""Independent full-checker probe of a first admission between two successors.

Every appended feature/source/run/vote is synthetic and lives in temporary files.
The two identity-specific replacements adapt the existing validated successor
fixture builder to choose its owner when another feature was most recently
appended. Production validators and Git readers are unchanged.
"""
from pathlib import Path
import copy
import inspect
import json
import os
import subprocess
import sys
import textwrap

B = Path(__file__).resolve().parents[2]
os.environ['GIT_DIR'] = subprocess.check_output(['git', '-C', '/home/sgusev/repo/minlp-bench', 'rev-parse', '--absolute-git-dir'], text=True).strip()
sys.path.insert(0, str(B / 'proposed/report/tools'))
import measured_extension as ext
import source_history as history
import check_topic_report as checker
import test_source_history as successors
from test_interleaving import InterleavingTests

InterleavingTests.setUpClass()
case = InterleavingTests('test_schema2_identity_and_noop_schema3_migration')
try:
    case.setUp()
    try:
        case.add_successor()
        case.capture('e' * 40)
        case.valid_addition(feature_name='synthetic-between', run='888881', candidate='d' * 40)
        case.descriptor['positions'].append({'kind': 'first', 'feature': 'discopt-synthetic-between', 'matrix_index': 67, 'ledger_index': 78})
        case.approve_history()
        builder = textwrap.dedent(inspect.getsource(successors.SourceHistoryTests.successor))
        builder = builder.replace("previous = self.read(ext.REGISTRIES[2])[-1]", "previous = next(r for r in reversed(self.read(ext.REGISTRIES[2])) if r['feature'] == self.fid)")
        builder = builder.replace("topic = self.read(ext.REGISTRIES[0])['topics'][-1];feature = topic['features'][0]", "topic = next(t for t in self.read(ext.REGISTRIES[0])['topics'] if any(f['id'] == self.fid for f in t['features']));feature = topic['features'][0]")
        builder = builder.replace("event = dict(ledger[-1],", "event = dict(next(r for r in reversed(ledger) if r['solver'] + '-' + r['name'] == self.fid),")
        scope = dict(successors.__dict__)
        exec(builder, scope)
        ref = scope['successor'](case)
        case.descriptor['positions'].append({'kind': 'successor', 'acceptance': ref, 'matrix_index': 68, 'ledger_index': 79})
        case.approve_history()
        result = checker.check(case.report)
        assert result['current']['documents']['main']['solver_features'] == 45
        assert result['current']['extension_measurements'] == 8
        assert result['current']['successor_events'] == 3
        assert result['current']['master_performance_records'] == 69
        assert result['current']['ledger_rows'] == 80
        assert case.read(ext.REGISTRIES[2])[:65] == case.old_matrix
        assert (case.root / ext.REGISTRIES[3]).read_bytes().startswith(case.old_ledger)
        # Chain order is not physical event order in schema 3.
        case.descriptor['chains'].reverse();case.approve_history()
        assert checker.check(case.report) == result
        # Change only the matrix first-row location; the revised plan stays pinned.
        rows = case.read(ext.REGISTRIES[2])
        rows[65], rows[67] = rows[67], rows[65]
        case.write(ext.REGISTRIES[2], rows)
        try:
            checker.check(case.report)
        except ValueError as error:
            assert str(error) == 'physical first row ownership'
            refusal = str(error)
        else:
            raise AssertionError('Unapproved physical first reorder accepted')
        print(json.dumps({'valid_first_between_successors': True, 'chain_order_independent': True,
                          'old_65_76_prefix_preserved': True, 'unapproved_reorder_refused': refusal,
                          'current': result['current']}, indent=2))
    finally:
        case.tearDown()
finally:
    InterleavingTests.tearDownClass()
