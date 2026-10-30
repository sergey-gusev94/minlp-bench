from pathlib import Path
import hashlib,json,math
O=Path(__file__).resolve().parents[2];R=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
solvers=json.loads((O/'inputs/solver-manifest.json').read_text())
for row in solvers:
 data=(O/'inputs'/row['solver']/row['path']).read_bytes();assert len(data)==row['bytes'];assert sha(data)==row['sha256']
summary=json.loads((O/'diagnostics/summary.json').read_text());observed=[];probe_matrices=0
for name,expected in [('ex1221-r3',(2,3,18,10,1,2,2)),('nvs05-r3',(4,5,114,16,1,3,3))]:
 p=O/'diagnostics'/name;t=json.loads((p/'trace.json').read_text());assert not t.get('error');s=t['sweeps'];mats={};total=0;integer=0
 for a in s:
  data=(p/a['lp_file']).read_bytes();assert sha(data.removesuffix(b'\n'))==a['coefficients_sha256'];x=json.loads(data);assert all(k in x for k in ['c','A','b','bounds','offset'])
  total+=a['result']['n_lp_solves']
 for q in t['probe_calls']:
  h=q['matrix_sha256'];fn=p/('probe-matrix-'+h+'.json');data=fn.read_bytes();assert sha(data.removesuffix(b'\n'))==h
  x=mats.setdefault(h,json.loads(data));assert len(x['_indptr'])==x['_n']+x['_m']+1;assert len(x['_b'])==x['_m'];assert len(q['c'])==x['_n'];assert len(q['lb'])==x['_n'] and len(q['ub'])==x['_n']
  assert len(x['_data'])==len(x['_indices'])==x['_indptr'][-1]
  assert all(0<=i<x['_m'] for i in x['_indices'])
  assert all(math.isfinite(float.fromhex(v['float_hex'])) for v in x['_data'])
  integer+=q['tracked_integer'] is True
 assert total==len(t['probe_calls'])
 cont=changed=0
 for a,b in zip(s,s[1:]):
  aa=json.loads((p/a['lp_file']).read_text());bb=json.loads((p/b['lp_file']).read_text());mask=a['integer_mask'];assert mask==b['integer_mask']
  cont+=any(aa['bounds'][i]!=bb['bounds'][i] for i,v in enumerate(mask) if not v)
  changed+=any(aa[k]!=bb[k] for k in ['A','b','c','offset'])
 cutoffs={json.dumps(a['cutoff'],sort_keys=True) for a in s if a['cutoff'] is not None}
 actual=(len(t['root_calls']),len(s),total,integer,len(cutoffs),cont,changed);assert actual==expected,(name,actual)
 saved=next(x for x in summary['rows'] if x['trace']=='diagnostics/'+name+'/trace.json');assert saved['endpoint_LPs_reported']==total and saved['tracked_integer_probe_calls']==integer;assert saved['branch_invalidation_count'] is None and saved['new_cut_invalidation_count'] is None
 observed.append({'case':name,'counts':actual,'unique_probe_matrices':len(mats),'cutoff_values_hex':list(cutoffs),'outcome':t['outcome']});probe_matrices+=len(mats)
# Check full inventory metadata and selected trace binding, without substituting header identity for content.
inv=json.loads((O/'inputs/nl-complete-inventory.json').read_text());assert len(inv)==1609;assert sum(x['bytes'] for x in inv)==888949447;assert sum(x['format']=='g' for x in inv)==1557;assert sum(x['format']=='b' for x in inv)==52
for row in observed:
 t=json.loads((O/'diagnostics'/row['case']/'trace.json').read_text());a=next(x for x in inv if x['name']==t['instance']+'.nl');assert a['sha256']==t['nl_sha256']
# Output equality is stronger than simply seeing PASS labels.
assert json.loads((R/'antecedent-check.json').read_text())==json.loads((O/'diagnostics/antecedent-check.json').read_text())
assert json.loads((R/'contract-check.json').read_text())==json.loads((O/'diagnostics/contract-check-r2.json').read_text())
text=' '.join((R/'tex/readback.txt').read_text().split());assert 'previous' in text and 'speed unknown' in text and 'its integer coordinates survive rounding' in text
print(json.dumps({'status':'PASS','source_files':len(solvers),'observed':observed,'probe_matrices':probe_matrices,'nl_inventory_files':len(inv),'checker_json_equal':True,'tex_readback_check':True,'scope':'Stored-source and generated-coefficient inspection only. No native family qualification, exact numerical LP verification, full NL semantic parse, or speed judgment.'},indent=2))
