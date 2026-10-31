"""Finite original-source census: no DP arrays, optimization or ordinary solve."""

import csv
import json
from pathlib import Path

import discopt.modeling as dm
from discopt.solvers import reflection_rescue as rr

ROOT = Path('/home/sgusev/work/minlp-campaign/reflection-rescue/discopt')
NL = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
FULL = set(Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split())
assert 'minlp-discopt-reflection-rescue' in rr.__file__
assert 'Complete bounded Boolean search after an exact reflection section' in Path(rr.__file__).read_text()

class Admitted(Exception):
    pass

current = {}
records = []

def record_window(polynomial, n, width, budget):
    retained = min(max(width - 1, 1), n)
    size = 1 << retained
    forecast = 3 * size * 4 + size + (n - retained) * ((size + 7) // 8)
    if forecast > 160 << 20:
        raise rr.Refusal('DP memory')
    current.update(status='admitted', reduced_columns=n, reach=width, dp_bytes=forecast)
    raise Admitted

rr._window = record_window
metadata = list(csv.DictReader((NL.parent / 'instancedata.csv').open(), delimiter=';'))
for row in metadata:
    name = row['name']
    if name not in FULL:
        continue
    current = dict(instance=name)
    if not 25 <= int(row['nvars']) <= 37 or int(row['ncons']) > 1:
        current.update(status='header_skip')
        records.append(current)
        continue
    try:
        model = dm.from_nl(str(NL / (name + '.nl')))
    except Exception as error:
        # Reader failures remain explicit outcomes, not successful admissions.
        current.update(status='reader_error', error=type(error).__name__ + ': ' + str(error))
        records.append(current)
        print(json.dumps(current), flush=True)
        continue
    budget = rr.Budget()
    try:
        source = rr._capture(model, budget)
        current['binary_columns'] = len(source[1])
        current['source_terms'] = len(source[-1][-1])
        rr.minimize(source[-1][-1], len(source[1]), budget)
        raise AssertionError('source census unexpectedly optimized')
    except Admitted:
        pass
    except rr.Refusal as error:
        current.update(status='declined', reason=str(error))
    current.update(source_work=budget.source, pivot_work=budget.pivots)
    records.append(current)
    print(json.dumps(current), flush=True)

assert len(records) == len(FULL) == 1609
summary = {status: sum(r['status'] == status for r in records)
           for status in ('header_skip', 'reader_error', 'declined', 'admitted')}
summary['total'] = len(records)
summary['affected'] = [r['instance'] for r in records if r['status'] == 'admitted']
summary['method'] = 'exact original capture, full reflection rank/section and DP memory forecast; no DP or solve; no wall cutoff'
(ROOT / 'census-records.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in records))
(ROOT / 'census.json').write_text(json.dumps(summary, indent=2) + '\n')
(ROOT / 'affected.txt').write_text(''.join(name + '\n' for name in summary['affected']))
print(json.dumps(summary), flush=True)
