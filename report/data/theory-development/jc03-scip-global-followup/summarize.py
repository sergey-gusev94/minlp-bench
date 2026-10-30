"""Recompute concise evidence aggregates; all rows remain in the full packet."""
import sys
sys.dont_write_bytecode=True
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json
import cached as c
P=Path(__file__).resolve().parent

def main():
 qs=json.loads((P/'queries.json').read_text());rs=json.loads((P/'results.json').read_text())['results'];ss=json.loads((P/'tolerant-envelope-results.json').read_text())['records'];summary={}
 for mode in ('strict','tolerant'):
  qr=[q for q in qs if q['mode']==mode];rr=[r for r in rs if qs[r['query_id']]['mode']==mode];neg=[r for r in rr if r['status'].startswith('NEGATIVE')]
  summary[mode]={'queries':len(qr),'families':len(rr),'statuses':dict(Counter(r['status'] for r in rr)),'query_count_with_negative':len({r['query_id'] for r in neg}),'returned_support':dict(Counter(r['active_physical_leaves'] for r in neg)),'source_models':sorted({q['name'] for q in qr}),'max_selected_leaves':max(len(q['leaves']) for q in qr),'any_raw_64_leaf_cap_active':any(q['available_before_64_cap']>64 for q in qr),'max_elapsed_per_family_s':max(r['elapsed_s'] for r in rr),'sum_elapsed_per_family_s':sum(r['elapsed_s'] for r in rr),'max_checkpoints':max(r['checkpoints'] for r in rr),'max_checked_rational_bits':max(r['max_checked_rational_bits'] for r in rr)}
 supp={'families':len(ss),'statuses':dict(Counter(r['status'] for r in ss)),'repricings':sum(r['repriced'] for r in ss),'sum_elapsed_per_family_s':sum(r['elapsed_s'] for r in ss),'max_elapsed_per_family_s':max(r['elapsed_s'] for r in ss),'max_checked_rational_bits':max(r['max_checked_rational_bits'] for r in ss),'max_checkpoints':max(r['checkpoints'] for r in ss),'best_by_support':{}}
 for s in ('1','2','3','4'):
  candidates=[(r,r['best_by_support'][s]) for r in ss if s in r['best_by_support']]
  if not candidates:continue
  r,b=max(candidates,key=lambda rb:F(rb[1]['relative_reserve']));q=qs[r['query_id']]
  supp['best_by_support'][s]={'candidate_records':len(candidates),'query_id':q['id'],'name':q['name'],'point':q['point'],'center':q['center'],'thresholds':r['thresholds'],'constant':r['constant'],'flipped':r['flipped'],'relative_reserve':b['relative_reserve'],'relative_reserve_float':float(F(b['relative_reserve'])),'value':b['value'],'support_source_ids':b['support_source_ids'],'physical_rounding_probe':b['physical']['binary64_graph_rounding_probe'],'selected_query_slacks':q['slacks']}
 summary['supplementary']=supp
 hist=json.loads((P/'historical-repriced.json').read_text())['records']
 best4=max((r for r in hist if r['active_physical_leaves']==4),key=lambda r:F(r['relative_reserve']))
 summary['historical_replay']={'rows':len(hist),'support':dict(Counter(r['active_physical_leaves'] for r in hist)),'best4_query_id':best4['query_id'],'best4_relative_reserve':best4['relative_reserve'],'best4_relative_reserve_float':float(F(best4['relative_reserve'])),'best4_physical_rounding_probe':best4['physical']['binary64_graph_rounding_probe']}
 summary['limits']=['Only the saved selected query identities and their individually screened leaves; no source-global absence.','Complete repeated-role fixed finite menu; not distinct-only optimization or hull membership.','No row-norm/reserve optimization over every possible assignment/scale.','No native solve, closure exhaustion, production mapping/export/tolerance or root-bound/speed qualification.','Budget counts predicate/loop checkpoints and sampled intermediate bits, not every rational primitive or hard OS memory/timeout.']
 c.dump(P/'summary.json',summary)
 print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
