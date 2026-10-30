"""Verify reviewed bytes and targeted results. Does not acquire or run solvers."""
from pathlib import Path
import json,hashlib,subprocess,sys
P=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=P/'content-manifest.json'
if manifest.exists():
 for r in json.loads(manifest.read_text())['files']:
  assert sha(P/r['path'])==r['sha256'],r['path']
m=json.loads((P/'inputs/source-manifest.json').read_text())
for r in m['records']:assert sha(P/r['path'])==r['sha256'],r['path']
N=P/'inputs/notes/research-20261026-decomposition'
for name,source,support in [('ellipsoid-resource-fptas','directions/ellipsoid-resource-fptas.md','checks/ellipsoid_resource_fptas/support_bits.md'),('tracking-resource-fptas','directions/tracking-resource-fptas.md',None)]:
 b=json.loads((N/f'checks/continuation_parent/{name}-bindings.json').read_text())
 assert sha(N/source)==b.get('source_sha256',b.get('current_sha256'))
 if support:assert sha(N/support)==b['support_sha256']
 for r in b['reports']+b.get('amendment_reports',[]):assert sha(N/r['path'])==r['sha256']
for cmd,result in [('check_math.py','math.json'),('source_audit.py','source-check.json')]:
 out=subprocess.check_output([sys.executable,str(P/'checks'/cmd)],cwd=P,text=True)
 assert json.loads(out)==json.loads((P/'results'/result).read_text()),result
c=json.loads((P/'results/census.json').read_text());assert c['count']==1609 and c['screen_count']==47
assert len(set(x['name'] for x in c['files']))==1609
assert (P/'report.tex').read_bytes()==subprocess.check_output(['pandoc',str(P/'development.md'),'-f','markdown','-t','latex','--lua-filter='+str(P/'checks/tex-code.lua')])
print(json.dumps({'status':'PASS','captured_inputs':len(m['records']),'official_files':1609,'candidate_screen':47,'fresh_math_and_source_replay':True,'historical_acceptance_hashes_checked':True,'no_native_execution':True}))
