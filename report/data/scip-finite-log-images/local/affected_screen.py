"""Prospective structural candidate subset; this does not prove native admission."""
import ast
import csv
import json
from pathlib import Path

root = Path('/home/sgusev/work/minlp-campaign/finite-log/scip')
full = set(Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split())
rows = list(csv.DictReader(open('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'), delimiter=';'))
names = sorted(r['name'] for r in rows if r['name'] in full
               and r['oplog'] == 'True' and int(r['nvars']) <= 128 and int(r['ncons']) <= 128
               and int(r['nnlbinvars']) + int(r['nnlintvars']) > 0
               and ast.literal_eval(r['nloperands']) <= {'log'})
(root/'affected.txt').write_text(''.join(n+'\n' for n in names))
print(json.dumps(names))
