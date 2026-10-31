"""Independent new-claim checks only. No author/scientific/native program imports."""
from pathlib import Path
from fractions import Fraction
from collections import Counter
import hashlib,json,os,subprocess,datetime
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/diagnostics/discopt-cheap-quadratic-native')
A=O/'reviews/a';R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path('/home/sgusev/repo/discopt-dev')
EXPECTED='e343d9111c7bc6712e680875dbecda99fd166d85d2d043f0c227271c68f3e540'
def sh(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def get(n):return json.loads((O/n).read_text())
assert sh(O/'review-target.json')==EXPECTED
target=get('review-target.json')
for n,r in target['files'].items():
 p=O/n;assert sh(p)==r['sha256'] and p.stat().st_size==r['bytes'],n
before=get('before.json')
for group in ['checkout','installed_python','extension','origins']:
 for n,r in before[group].items():
  assert sh(n)==r['sha256'],n
  if 'symlink' in r:assert os.readlink(n)==r['symlink'],n
# Verify every installed Python source against frozen Git independently of author's checker.
for n,r in before['installed_python'].items():
 marker='/site-packages/discopt/';rel='python/discopt/'+n.split(marker)[1]
 b=subprocess.check_output(['git','-C',str(D),'show','8740242d1688072bd9b444cc106a5b2370ccad86:'+rel],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
 assert hashlib.sha256(b).hexdigest()==r['sha256'],rel
status=subprocess.check_output(['git','-C',str(R),'status','--porcelain=v1','--untracked-files=all','-z'],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
sm={os.fsdecode(x[3:]):x[:2].decode() for x in status.split(b'\0') if x}
assert len(before['protected'])==476
for n,r in before['protected'].items():assert sh(R/n)==r['sha256'] and sm[n]==r['status'] and sm[n] in [' M','??'],n
# Antecedent review reuse authenticated, without whole-packet mathematics rerun.
old=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/native-cheap-quadratic-strengthening')
assert sh(old/'review-target.json')=='2f1a222865e4a2e01a7e5ffcd5263ec1bd06d4c5864113129f20b4c06e173649'
completion=json.loads((old/'completion.json').read_text())
assert completion['exact_row_certificates']==322 and completion['distinct_saved_states']==2 and completion['nonexports']==58
for r in completion['reviews']:
 assert r['verdict']=='PASS' and r['target_sha256']==sh(old/'review-target.json')
 assert sh(old/r['receipt'])==r['receipt_sha256'] and sh(old/r['report'])==r['report_sha256']
# Independent physical ownership/range checks of NEW loaded descriptors.
items=[];totlp=0;totpiv=0
analysis=get('analysis.json');cby={c['name']:c for c in analysis['prospective_source_cohort']}
for name in ['nvs13','nvs18']:
 raw=[get(f'{name}-{rep}.json') for rep in [0,1]]
 for rep,d in enumerate(raw):
  label=f'{name}-{rep}';assert get(label+'-process.json')['returncode']==0
  assert d['kwargs']=={'threads':1,'deterministic':True,'max_nodes':1,'time_limit':600.0}
  assert d['wall_s']<600 and d['env']['DISCOPT_MILP_CONCURRENT_CROSS']=='0'
  assert all(d['env'][k]=='1' for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','RAYON_NUM_THREADS'])
  assert len(d['calls'])==1;call=d['calls'][0];s=call['spec_and_options'];r=call['result'];obs=call['observations'];assert len(obs)==1;o=obs[0]
  assert s['cut_rounds_root']==30 and s['cut_rounds_node']==3
  assert r['status']=='node_limit' and r['root_status']=='bounded' and r['node_count']==1
  assert 'x' not in o and 'end_basic_vars' not in o and 'dual' not in o
  assert o['n']==s['n_cols']+o['m'] and len(o['end_col_status'])-o['n']==r['n_cuts_added']
  assert o['status']=='optimal' and o['bound']==r['bound'] and r['root_bound']==r['bound']
  oldraw=json.loads((Path('/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/release-35233f68/diagnostics')/(name+'-default.json')).read_text())
  oldspec=oldraw['calls'][0]['spec_and_options']
  for k,v in oldspec.items():
   if isinstance(v,list):assert v==s[k],(name,k)
  n=s['n_cols'];norig=s['n_orig'];outs=s['term_out']+s['blf_w'];assert len(set(outs))==len(outs) and all(norig<=x<n for x in outs)
  squares={}
  for k,w in enumerate(s['term_out']):
   assert s['term_kind'][k]==1 and s['term_p'][k]==2 and 0<=s['term_i'][k]<norig
   squares[s['term_i'][k]]=w
  edges=[]
  for k,w in enumerate(s['blf_w']):
   a,b=s['blf_a_ptr'][k:k+2];c,e=s['blf_b_ptr'][k:k+2]
   assert b==a+1 and e==c+1 and s['blf_a_coeffs'][a]==s['blf_b_coeffs'][c]==1
   assert s['blf_a_const'][k]==s['blf_b_const'][k]==0
   i=s['blf_a_cols'][a];j=s['blf_b_cols'][c];assert i in squares and j in squares and i!=j
   edges.append([min(i,j),max(i,j),w])
  cc=cby[name];assert cc['square_outputs']=={str(i):w for i,w in squares.items()} and cc['edges']==edges
  for i,w in squares.items():
   lo,hi=Fraction(s['global_lo'][i]),Fraction(s['global_hi'][i]);assert lo<hi and max(abs(lo),abs(hi))<10**20
   ex=[str(0 if lo<=0<=hi else min(lo*lo,hi*hi)),str(max(lo*lo,hi*hi))]
   assert cc['graph_ranges_separate_from_carrier_bounds'][str(w)]['graph_range']==ex
  for i,j,w in edges:
   q=[Fraction(s[f'global_{x}'][i])*Fraction(s[f'global_{y}'][j]) for x in ['lo','hi'] for y in ['lo','hi']]
   assert cc['graph_ranges_separate_from_carrier_bounds'][str(w)]['graph_range']==[str(min(q)),str(max(q))]
  assert d['extension']['sha256']=='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224' and sh(d['extension']['path'])==d['extension']['sha256']
  assert all('/discopt-baseline/venv/' in p for p in d['imported_discopt_modules'].values())
  for p,rr in d['runtime_dependencies'].items():assert sh(p)==rr['sha256'],p
  totlp+=r['n_lp_solves'];totpiv+=r['n_node_pivots']
  items.append({'label':label,'root_bound':r['bound'],'omitted_cut_rows':len(o['end_col_status'])-o['n'],'LP_solves':r['n_lp_solves'],'pivots':r['n_node_pivots'],'outer_wall_slack':600-d['wall_s']})
 ra,rb=[x['calls'][0]['result'] for x in raw]
 assert {k:v for k,v in ra.items() if k not in ['root_time_s','node_lp_s']}=={k:v for k,v in rb.items() if k not in ['root_time_s','node_lp_s']}
 oa,ob=[x['calls'][0]['observations'][0] for x in raw]
 assert {k:v for k,v in oa.items() if k!='lp_s'}=={k:v for k,v in ob.items() if k!='lp_s'}
 assert {k:v for k,v in raw[0]['outcome'].items() if k!='solver_stats'}=={k:v for k,v in raw[1]['outcome'].items() if k!='solver_stats'}
j=[json.loads(x) for x in (O/'journal.jsonl').read_text().splitlines()];counts=Counter(x['event'] for x in j)
assert counts['before_process_launch']==counts['ordinary_solve_completed']==counts['before_ordinary_model_solve']==4
assert counts['before_ordinary_internal_native_tree_call']==counts['automatic_root_observer_delivery']==counts['before_model_reader']==4
assert counts['failure']==0 and totlp==168 and totpiv==1072
labels=[x['label'] for x in j if x['event']=='before_process_launch'];assert labels==['nvs13-0','nvs18-0','nvs13-1','nvs18-1']
for label in labels:
 events=[x for x in j if x['label']==label]
 assert [x['event'] for x in events]==['before_process_launch','before_native_module_import','before_model_reader','before_ordinary_model_solve','before_ordinary_internal_native_tree_call','automatic_root_observer_delivery','ordinary_solve_completed']
 assert all(events[k]['utc']<=events[k+1]['utc'] for k in range(len(events)-1))
 assert events[0]['program_sha256']==sh(O/'observe.py')
for n in ['proposed','accepted','stored','applied','reoptimized']:assert get('decision.json')['new_cut_stages'][n]==0
assert get('decision.json')['ready_for_code'] is False
# Source control-flow anchors: the missing cut block is demonstrated, not inferred from a row count alone.
bind=(O/'source/crates/discopt-python/src/spatial_bindings.rs').read_text();kern=(O/'source/crates/discopt-core/src/bnb/spatial_kernel.rs').read_text();tree=(O/'source/crates/discopt-core/src/bnb/spatial_tree.rs').read_text()
assert 'let lp = assemble_node_lp(spec_ref, o.lo, o.hi);' in bind
assert 'assemble_node_lp_with_cuts(spec, lo, hi, &[])' in kern
assert 'PyArray1::from_slice(py, &r.basis.col_status)' in bind
assert 'd.set_item("x",' not in bind and 'd.set_item("end_basic_vars",' not in bind
assert tree.index('let (cuts, rounds_done, added) = separation_loop(')<tree.index('if let Some(obs) = observer.as_mut()')
assert 'fn separation_loop(' in tree and 'pub fn separation_loop(' not in tree
assert 'warm.col_status.extend(std::iter::repeat_n(BASIC, k));' in tree
assert 'best_bound = best_bound.max(next.bound);' in tree and 'cuts.truncate(base_len);' in tree
assert sh(O/'review-target.json')==EXPECTED
out={'status':'PASS','target':EXPECTED,'target_files':len(target['files']),'installed_python_baseline_checks':len(before['installed_python']),'protected_exact_unstaged':476,'new_records':items,'native_processes':4,'ordinary_solves':4,'conservative_operation_charge':12,'main_tree_LP_solves':totlp,'main_tree_pivots':totpiv,'native_calls_by_reviewer':0,'scope':'New diagnostic metadata/source/consumer facts only; no unchanged-proof or whole-packet scientific rerun'}
(A/'independent-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
