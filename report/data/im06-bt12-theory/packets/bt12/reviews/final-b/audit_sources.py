from pathlib import Path
import json,hashlib,subprocess
O=Path(__file__).resolve().parents[2];rows=[]
for item in json.loads((O/'inputs/solver-manifest.json').read_text()):
 data=(O/'inputs'/item['solver']/item['path']).read_bytes();actual=subprocess.check_output(['git','-C','/home/sgusev/repo/'+item['solver']+'-dev','show',item['commit']+':'+item['path']]);assert data==actual;assert hashlib.sha256(data).hexdigest()==item['sha256'];rows.append(item['path'])
inv=json.loads((O/'inputs/nl-complete-inventory.json').read_text());assert len(inv)==1609;assert sum(r['bytes'] for r in inv)==888949447
# Recheck selected original NL complete bytes, not mutable filename alone.
selected=[];tracechecks=[]
for name in ['ex1221-r3','nvs05-r3']:
 p=O/'diagnostics'/name;r=json.loads((p/'trace.json').read_text());assert 'error' not in r
 nl=Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(r['instance']+'.nl');assert hashlib.sha256(nl.read_bytes()).hexdigest()==r['nl_sha256'];selected.append(r['instance'])
 for s in r['sweeps']:
  raw=(p/s['lp_file']).read_bytes();data=json.loads(raw);assert hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()==s['coefficients_sha256']
  a=data['A'];assert len(a['data'])==len(a['indices']);assert len(a['indptr'])==a['shape'][0]+1;assert a['indptr'][-1]==len(a['data']);assert len(data['c'])==a['shape'][1]==len(data['bounds']);assert len(data['b'])==a['shape'][0]
  for val in a['data']+data['b']+data['c']:[float.fromhex(val['float_hex'])]
 for probe in r['probe_calls']:
  raw=(p/('probe-matrix-'+probe['matrix_sha256']+'.json')).read_bytes();a=json.loads(raw);assert hashlib.sha256(json.dumps(a,sort_keys=True).encode()).hexdigest()==probe['matrix_sha256']
  assert len(a['_data'])==len(a['_indices']);assert len(a['_indptr'])==a['_n']+a['_m']+1;assert a['_indptr'][-1]==len(a['_data']);assert len(a['_b'])==a['_m'];assert len(probe['c'])==len(probe['lb'])==len(probe['ub'])==a['_n']
  nz=[i for i,c in enumerate(probe['c']) if float.fromhex(c['float_hex'])!=0];assert len(nz)==1;assert abs(float.fromhex(probe['c'][nz[0]]['float_hex']))==1
 total=sum(s['result']['n_lp_solves'] for s in r['sweeps']);assert total==len(r['probe_calls'])
 cuts=set(json.dumps(s['cutoff'],sort_keys=True) for s in r['sweeps'] if s['cutoff'] is not None);assert len(cuts)==1
 tracechecks.append({'name':name,'root_calls':len(r['root_calls']),'sweeps':len(r['sweeps']),'endpoint_probes':total,'integer_probes':sum(p['tracked_integer'] is True for p in r['probe_calls']),'finite_cutoffs':len(cuts)})
assert json.loads((O/'reviews/final-b/antecedent-check.json').read_text())==json.loads((O/'diagnostics/antecedent-check.json').read_text())
assert json.loads((O/'reviews/final-b/contract-check.json').read_text())==json.loads((O/'diagnostics/contract-check-r2.json').read_text())
result={'status':'PASS','frozen_git_membership_files':len(rows),'paths':rows,'complete_inventory_count':len(inv),'selected_original_NL_hashes':selected,'actual_CSR_CSC_and_objective_bound_coefficient_checks':tracechecks,'checker_reproductions_equal':True,'scope':'Independent byte membership and data structure/identity checks, not native validity or speed qualification'}
print(json.dumps(result,indent=2))
