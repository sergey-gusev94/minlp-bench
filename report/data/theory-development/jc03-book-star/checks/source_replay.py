"""Read-only replay of accepted mathematical prototype; writes nothing in notes."""
import sys, runpy, json
from pathlib import Path
sys.dont_write_bytecode=True
source=Path('/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/directions/nearlinear-book-cut-separation')
sys.path.insert(0,str(source))
m=runpy.run_path(str(source/'check.py'),run_name='read_only_replay')
for name in ('test_radicals','test_envelopes','test_exhaustive','test_boundaries'):m[name]()
fixture=m['test_real_fixture']()
print(json.dumps({'status':'PASS','counts':m['COUNT'],'fixture':fixture,'scope':'Read-only source prototype replay; no production solver, no timing evidence'},indent=2))
