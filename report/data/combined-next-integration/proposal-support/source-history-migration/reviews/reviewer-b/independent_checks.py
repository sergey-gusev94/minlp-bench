import csv
import hashlib
import io
import json
import os
from pathlib import Path
import sys

BASE = Path('/home/sgusev/work/minlp-theory-speed-20261030/source-history-migration')
sys.path.insert(0, str(BASE / 'fixture/report/tools'))
import check_topic_report as checker
import measured_extension as ext
from test_source_history import SourceHistoryTests

manifest = json.loads((BASE / 'review-inputs.json').read_bytes())
for name, sha in manifest['files'].items():
    assert hashlib.sha256((BASE / name).read_bytes()).hexdigest() == sha, name
assert hashlib.sha256(json.dumps(manifest['files'],sort_keys=True,separators=(',',':')).encode()).hexdigest() == manifest['aggregate_sha256']

SourceHistoryTests.setUpClass()
t = SourceHistoryTests(methodName='test_two_sources_keep_first_and_project_explicit_successor_without_count_bump')
try:
    t.setUp()
    original_ledger = (t.root / ext.REGISTRIES[3]).read_bytes()
    t.successor()
    fields, rows = ext.ledger_bytes((t.root / ext.REGISTRIES[3]).read_bytes())
    row = rows[-1]
    row['solver'] = 'scip'
    row['name'] = 'wrong-feature-attribution'
    output = io.StringIO(newline='')
    csv.DictWriter(output, fields, lineterminator='\n').writerow(row)
    t.write(ext.REGISTRIES[3], original_ledger + output.getvalue().encode())
    t.reseal_receipt(lambda r: r.update(ledger_sha256=ext.object_hash(row)))
    try:
        checker.check(t.report)
    except Exception as exc:
        print('Wrong solver/feature successor ledger row rejected:', repr(exc))
    else:
        print('BUG: accepted successor ledger row attributed to scip-wrong-feature-attribution')
finally:
    t.tearDown()
    SourceHistoryTests.tearDownClass()
print('review aggregate', manifest['aggregate_sha256'])
