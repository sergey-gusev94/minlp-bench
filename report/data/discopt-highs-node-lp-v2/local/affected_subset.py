"""Freeze a structural superset before measurement, without solver outcomes."""
import csv
from pathlib import Path

BENCH = Path('/home/sgusev/repo/minlp-bench')
METADATA = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
HERE = Path(__file__).resolve().parent
full = set((BENCH / 'sets/full.txt').read_text().splitlines())
rows = {r['name']: r for r in csv.DictReader(METADATA.open(), delimiter=';')}
# Source transformations can expose the existing native tree even when the
# original model contains a general nonlinear function. Include EVERY nonlinear
# original model, regardless of convexity or whether existing route guards admit
# it. Pure original LP/MILP models have no spatial nonlinear relaxation to change.
selected = sorted(n for n in full if int(rows[n]['nnlfunc']) > 0)
(HERE / 'affected_instances.txt').write_text(''.join(n + '\n' for n in selected))
print(len(selected), 'of', len(full), 'instances; predicate int(nnlfunc)>0')
