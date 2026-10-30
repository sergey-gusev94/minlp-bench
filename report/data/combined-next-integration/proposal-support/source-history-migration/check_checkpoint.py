"""Adversarial checks on the captured actual R1 authority, never shared data."""
import json
import os
from pathlib import Path
import sys

base = Path(__file__).resolve().parent
report = base / 'fixture/report'
sys.path.insert(0, str(report / 'tools'))
import check_topic_report as checker
import measured_extension as ext

cases = []
def rejects(name, mutate, expected):
    path = report.parent / name
    original = path.read_bytes()
    try:
        path.write_bytes(mutate(original))
        try: checker.check(report)
        except (ValueError, AssertionError) as exc:
            assert expected in str(exc), str(exc)
            cases.append({'path': name, 'result': 'REJECTED', 'reason': str(exc)})
        else: raise AssertionError('tampering accepted: ' + name)
    finally: path.write_bytes(original)

rejects(ext.REGISTRIES[2], lambda b: b.replace(b'e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c', b'f' * 40), 'R1 performance prefix')
rejects(ext.REGISTRIES[3], lambda b: b.replace(b'40995788260', b'99999999999'), 'R1 ledger byte prefix')
for name in (
    'report/data/measured-topic-extension/book-r1/acceptance.json',
    'report/data/measured-topic-extension/book-r1/data-review-a.json',
    'report/data/measured-topic-extension/book-r1/data-review-b.json',
    'report/data/measured-topic-extension/book-r1/qualification.json',
    'report/data/next-results-integration/root-integration.json',
): rejects(name, lambda b: b + b'\n', 'immutable R1 evidence')
rejects('report/data/discopt-book-star-cuts/40995788260/results.jsonl', lambda b: b + b'\n', 'bound input hash')
rejects('report/topics/theory/book-star-cuts.tex', lambda b: b + b'changed\n', 'source layer hash')
checker.check(report)
(base / 'receipts/checkpoint-tamper.json').write_text(json.dumps({'status': 'PASS', 'cases': cases, 'restored_check': 'PASS'}, indent=2) + '\n')
print('Actual captured a023455 history/evidence rejection and restored checker: PASS')
