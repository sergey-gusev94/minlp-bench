"""Independent final whole-checker probes; all writes are disposable fixtures."""
from pathlib import Path
import copy
import hashlib
import json
import os
import subprocess
import sys

BASE = Path(__file__).resolve().parents[2]
os.environ['GIT_DIR'] = subprocess.check_output(['git', '-C', '/home/sgusev/repo/minlp-bench', 'rev-parse', '--absolute-git-dir'], text=True).strip()
sys.path.insert(0, str(BASE / 'proposed/report/tools'))
import measured_extension as ext
import source_history as history
import check_topic_report as checker
from test_interleaving import InterleavingTests

results = []
InterleavingTests.setUpClass()

def run(name, action):
    case = InterleavingTests('test_schema2_identity_and_noop_schema3_migration')
    try:
        case.setUp()
        try:
            result = action(case)
            results.append({'probe': name, **result})
        finally:
            case.tearDown()
    except BaseException:
        print(json.dumps(results, indent=2))
        raise

def refused(case, message):
    try: checker.check(case.report)
    except ValueError as error:
        assert message in str(error), (message, str(error))
        return {'refused': True, 'reason': str(error)}
    raise AssertionError('Malformed fixture unexpectedly accepted')

def physical_pair(case):
    case.add_second_first()
    before = checker.check(case.report)
    pins = history.HISTORY_SHA256, ext.TRANCHE_SHA256
    matrix = case.read(ext.REGISTRIES[2]);matrix[-2:] = matrix[-2:][::-1]
    case.write(ext.REGISTRIES[2], matrix)
    ledger = (case.root / ext.REGISTRIES[3]).read_bytes().splitlines(keepends=True)
    case.write(ext.REGISTRIES[3], b''.join(ledger[:-2] + ledger[-2:][::-1]))
    assert pins == (history.HISTORY_SHA256, ext.TRANCHE_SHA256)
    assert case.read(ext.REGISTRIES[2])[:65] == case.old_matrix
    return refused(case, 'physical first row ownership')

def chain_order(case):
    case.add_successor()
    before = checker.check(case.report)
    campaign_before = ext.load_campaign(case.report)
    case.descriptor['chains'].reverse();case.approve_history()
    after = checker.check(case.report)
    campaign_after = ext.load_campaign(case.report)
    assert before == after
    assert campaign_before['current_sources'] == campaign_after['current_sources']
    assert campaign_before['current_decisions'] == campaign_after['current_decisions']
    return {'accepted': True, 'full_output_identical': True, 'current_source_projection_identical': True,
            'counts': after['current']}

def frozen_prefix(case):
    case.add_successor()
    name = ext.REGISTRIES[2]
    frozen = json.loads(case.snapshots['f' * 40][name]);assert frozen[-1]['merged'] is False
    frozen[-1]['merged'] = 0
    case.snapshots['f' * 40][name] = (json.dumps(frozen, indent=2) + '\n').encode()
    return refused(case, 'first snapshot physical prefix')

def successor_hash(case):
    case.add_successor()
    case.descriptor['positions'][-1]['acceptance']['sha256'] = '0' * 64
    # The same ref object is shared in the fixture builder; use a detached plan ref.
    case.chain['events'][-1]['acceptance'] = case.ref(case.chain['events'][-1]['acceptance']['path'], case.read(case.chain['events'][-1]['acceptance']['path']))
    case.chain['current'] = case.chain['events'][-1]['acceptance']
    case.approve_history()
    return refused(case, 'physical successor acceptance')

def review_gate(case):
    name = 'report/data/next-theory-im02-integration/actual-reviews/b/review.md'
    case.write(name, (case.root / name).read_bytes() + b' FORGED')
    return refused(case, 'immutable actual report gate')

try:
    run('unrepinned paired first-row reorder', physical_pair)
    run('schema3 physical positions independent of chain-list order', chain_order)
    run('frozen matrix bool/int alias forgery', frozen_prefix)
    run('successor physical acceptance hash mismatch', successor_hash)
    run('published whole-report review bytes immutable', review_gate)
finally:
    InterleavingTests.tearDownClass()
print(json.dumps(results, indent=2))
