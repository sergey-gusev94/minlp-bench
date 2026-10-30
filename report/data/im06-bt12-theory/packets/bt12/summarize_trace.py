from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parent
rows=[]
for p in sorted((O/'diagnostics').glob('*/trace.json')):
 r=json.loads(p.read_text());s=r['sweeps'];finite={json.dumps(x['cutoff'],sort_keys=True) for x in s if x['cutoff'] is not None}
 continuous=rows_changed=stable_repeats=0
 for a,b in zip(s,s[1:]):
  aa=json.loads((p.parent/a['lp_file']).read_text());bb=json.loads((p.parent/b['lp_file']).read_text());mask=a['integer_mask']
  if mask==b['integer_mask'] and mask is not None:
   continuous+=any(aa['bounds'][i]!=bb['bounds'][i] for i,integer in enumerate(mask) if not integer)
  rows_changed+=any(aa[k]!=bb[k] for k in ['A','b','c','offset'])
  stable_repeats+=a['coefficients_sha256']==b['coefficients_sha256'] and a['cutoff']!=b['cutoff'] and a['cutoff'] is not None and b['cutoff'] is not None
 probes=r.get('probe_calls');rows.append({'trace':str(p.relative_to(O)),'error':r.get('error'),'outcome':r.get('outcome'),'root_calls':len(r['root_calls']),'sweeps':len(s),'distinct_finite_sweep_cutoffs':len(finite),'same_exact_sweep_LP_different_finite_cutoff_pairs':stable_repeats,'observed_adjacent_continuous_bound_changes':continuous,'observed_adjacent_row_or_objective_changes':rows_changed,'branch_invalidation_count':None,'new_cut_invalidation_count':None,'endpoint_LPs_reported':sum(x.get('result',{}).get('n_lp_solves',0) for x in s),'tracked_integer_probe_calls':sum(x['tracked_integer'] is True for x in probes) if probes is not None else None,'integer_widths_at_root_entries':[x['integer_widths'] for x in r['root_calls']]})
with (O/'diagnostics/summary.json').open('x') as f:json.dump({'scope':'No Rust inner-loop, tree branch/cut lifecycle or SCIP callback coverage; null means unobserved, not zero. R3 counts include observer overhead and binding time budgets. No performance comparison.','rows':rows},f,indent=2);f.write('\n')
for x in rows:print(x['trace'],x['endpoint_LPs_reported'],x['tracked_integer_probe_calls'],x['distinct_finite_sweep_cutoffs'],x['observed_adjacent_continuous_bound_changes'],x['observed_adjacent_row_or_objective_changes'])
