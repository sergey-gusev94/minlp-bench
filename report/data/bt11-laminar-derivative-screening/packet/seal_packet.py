"""Freeze a review core, or seal only after two final independent scoped reviews."""
from pathlib import Path
import json,hashlib,sys
from verify_packet import verify_core,verify_reviews
P=Path(__file__).resolve().parent
def rec(p):return dict(path=str(p.relative_to(P)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def allfiles():return sorted(p for p in P.rglob('*') if p.is_file())
if sys.argv[1:] == ['core']:
 assert not (P/'core-manifest.json').exists()
 files=[p for p in allfiles() if p.relative_to(P).parts[0] not in ['reviews','history'] and p.name not in ['core-manifest.json','seal.json'] and '__pycache__' not in p.parts]
 (P/'core-manifest.json').write_text(json.dumps(dict(scope='BT11 T0-T9 and affected new math/checker/source-cost/authority/render contracts only; unchanged antecedents retained as context, not wholesale re-review',files=[rec(p) for p in files]),indent=2)+'\n')
 print('core manifest '+hashlib.sha256((P/'core-manifest.json').read_bytes()).hexdigest())
else:
 assert not (P/'seal.json').exists();h=verify_core();verify_reviews(h)
 files=[p for p in allfiles() if p.name!='seal.json']
 (P/'seal.json').write_text(json.dumps(dict(family='BT11',core_manifest_sha256=h,ready_for_code=False,report_integration_pending=True,native_speed_established=False,discopt='DEFER',scip='DEFER independently',independent_scoped_reviews=['reviews/A/final.md','reviews/B/final.md'],files=[rec(p) for p in files]),indent=2)+'\n')
 print('sealed '+str(len(files))+' files; SHA256 '+hashlib.sha256((P/'seal.json').read_bytes()).hexdigest())
