"""Targeted exact checks of saved source/census/trace facts; no solver import."""
from pathlib import Path
from fractions import Fraction as F
import ast,hashlib,json
P=Path(__file__).parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((P/'immutable-source-manifest.json').read_text())
for e in manifest:assert sha(P/'frozen'/e['repo']/e['path'])==e['sha256']
prov=json.loads((P/'runtime-provenance.json').read_text())
for rel,h in prov['runtime_files'].items():assert sha(P/rel)==h,rel
assert not list((P/'runtime').rglob('__pycache__'))
c=json.loads((P/'header-census.json').read_text());assert c['all_official_files_match_pinned_archive'];assert c['full_names']==1609 and sum(c['format_counts'].values())==1609
assert c['screen_counts']=={'zero_nlc_nonlinear_obj':316,'explicit_finite_text_box':169,'explicit_finite_text_quadratic_metadata':118}
summary={}
for name in ['st_iqpbk1','ex2_1_8','st_bpaf1a']:
 r=json.loads((P/(name+'-baseline-trace.json')).read_text());assert 'error' not in r
 assert r['package'].startswith(str(P/'runtime'));assert r['extension'].startswith(str(P/'runtime'))
 assert r['extension_sha256']==prov['extension_sha256'];assert r['nl_sha256']==c['all_official_nl_sha256'][name]
 assert r['outcome']['algorithm_route'].startswith('native-spatial:');assert len(r['root_calls'])==1
 assert r['probe_count']==sum(s['result']['n_lp_solves'] for s in r['sweeps'])
 summary[name]={'sweeps':len(r['sweeps']),'directional_probes':r['probe_count'],'tightenings_by_sweep':[s['result']['n_tightened'] for s in r['sweeps']]}
r=json.loads((P/'st_bpaf1a-baseline-trace.json').read_text());assert summary['st_bpaf1a']=={'sweeps':2,'directional_probes':40,'tightenings_by_sweep':[6,0]}
assert r['model']['nvar']==10 and r['model']['ncons']==10
expected_c=[2,-4,8,4,9,3,-1,-2,-4,5]+[1]*5
expected_affine=[[-8,0,-6,7,-7,0,0,0,0,0],[-6,2,-3,9,-3,0,0,0,0,0],[6,0,-7,-8,2,0,0,0,0,0],[-1,1,-8,-7,-5,0,0,0,0,0],[4,-7,4,5,1,0,0,0,0,0],[0,0,0,0,0,0,5,-4,9,-7],[0,0,0,0,0,7,4,3,7,5],[0,0,0,0,0,6,1,-8,8,0],[0,0,0,0,0,-3,2,7,0,1],[0,0,0,0,0,-2,-3,8,5,-2]]
expected_rhs=[1,3,5,4,0,0,7,3,6,2];slacks=[]
for build in [*r['builds'],r['post_solve_checkpoint']]:
 lp=build['lp'];assert not lp['build_truncated'];assert lp['c']==expected_c and lp['obj_offset']==0
 assert len(lp['bounds'])==15 and len(lp['A_ub'])==30
 assert all(row[:10]==a and not any(row[10:]) for row,a in zip(lp['A_ub'][20:],expected_affine));assert lp['b_ub'][20:]==expected_rhs
 for term,col in build['varmap']['bilinear'].items():
  i,j=ast.literal_eval(term);li,ui=map(F,lp['bounds'][i]);lj,uj=map(F,lp['bounds'][j]);alo,ahi=map(F,lp['bounds'][col]);assert alo<=li*lj and ahi>=ui*uj
  specs=[(lj,li,F(-1),li*lj),(uj,ui,F(-1),ui*uj),(-lj,-ui,F(1),-ui*lj),(-uj,-li,F(1),-li*uj)]
  for k,(ai,aj,aw,rhs) in enumerate(specs):
   row=[F(0)]*15;row[i]+=ai;row[j]+=aj;row[col]=aw
   idx=4*(col-10)+k;assert list(map(F,lp['A_ub'][idx]))==row
   slack=F(lp['b_ub'][idx])-rhs;assert slack>=0;slacks.append(slack)
assert all(s>0 for s in slacks)
print(json.dumps({'status':'PASS','frozen_sources':len(manifest),'isolated_runtime_files':len(prov['runtime_files']),'official_files':1609,'trace_summary':summary,'st_bpaf1a_rebuilds_exact_topology_checked':3,'outward_rhs':'strictly positive relative to exact canonical products; canonical equality and cross-box nesting NOT established','native_AF1_activation':False},indent=2))
