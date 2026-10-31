"""Reviewer B: new stdlib-only hash/source/raw-data checks; executes no author code."""
import collections,hashlib,json,math,os,pathlib,subprocess
from fractions import Fraction
O=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/diagnostics/discopt-cheap-quadratic-native')
V=O/'reviews/b'
expected='e343d9111c7bc6712e680875dbecda99fd166d85d2d043f0c227271c68f3e540'
def digest(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def obj(p): return json.loads(pathlib.Path(p).read_text())
assert digest(O/'review-target.json')==expected
m=obj(O/'review-target.json');assert len(m['files'])==88
for n,r in m['files'].items():
 p=O/n;assert digest(p)==r['sha256'],n;assert p.stat().st_size==r['bytes'],n
before=obj(O/'before.json');auth=obj(O/'authentication.json');analysis=obj(O/'analysis.json')
base='8740242d1688072bd9b444cc106a5b2370ccad86';repo=pathlib.Path('/home/sgusev/repo/discopt-dev')
# Only frozen Discopt Git; no mutable SCIP inspection.
checked_python=0
for n,r in before['installed_python'].items():
 p=pathlib.Path(n);rel='python/discopt/'+str(p).split('/site-packages/discopt/',1)[1]
 raw=subprocess.check_output(['git','-C',str(repo),'show',base+':'+rel],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
 assert hashlib.sha256(raw).hexdigest()==r['sha256']==digest(p),rel
 checked_python+=1
assert checked_python==377
for n in auth['source']:
 snap=O/'source'/n
 raw=subprocess.check_output(['git','-C',str(repo),'show',base+':'+n],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
 assert raw==snap.read_bytes(),n
for p,r in before['extension'].items():assert digest(p)==r['sha256']=='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224'
# Scope/custody of unchanged reviews; no proof or old DATA recomputation.
T=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/native-cheap-quadratic-strengthening')
completion=obj(T/'completion.json');assert completion['review_target_sha256']=='2f1a222865e4a2e01a7e5ffcd5263ec1bd06d4c5864113129f20b4c06e173649'
assert digest(T/'review-target.json')==completion['review_target_sha256']
for rev in completion['reviews']:
 assert digest(T/rev['receipt'])==rev['receipt_sha256']
 assert digest(T/rev['report'])==rev['report_sha256']
 assert rev['verdict']=='PASS'
# Independent raw metadata and all finite descriptor/range facts.
rows=[];expected_cases={'nvs13':(5,20,65,85,154,69,41,164),'nvs18':(6,27,90,117,208,91,43,372)}
for name,(norig,ncols,mm,nn,bb,oa,nlp,pivots) in expected_cases.items():
 fresh=[obj(O/f'{name}-{r}.json') for r in [0,1]]
 saved=obj(T/'inputs'/f'home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/release-35233f68/diagnostics/{name}-default.json') if False else obj(pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/release-35233f68/diagnostics')/(name+'-default.json'))
 prior=saved['calls'][0]['spec_and_options']
 for rep,d in enumerate(fresh):
  assert d['kwargs']=={'threads':1,'deterministic':True,'max_nodes':1,'time_limit':600.0}
  assert d['wall_s']<600
  assert d['extension']['sha256']=='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224'
  assert all('/discopt-baseline/venv/' in p for p in d['imported_discopt_modules'].values())
  assert d['env']['DISCOPT_MILP_CONCURRENT_CROSS']=='0'
  for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','RAYON_NUM_THREADS']:assert d['env'][k]=='1'
  assert len(d['calls'])==1
  c=d['calls'][0];s=c['spec_and_options'];nr=c['result'];assert len(c['observations'])==1;o=c['observations'][0]
  assert (s['n_orig'],s['n_cols'])==(norig,ncols)
  for k,v in prior.items():
   if isinstance(v,list):assert s[k]==v,(name,k)
  assert s['cut_rounds_root']==30 and s['cut_rounds_node']==3
  assert (o['m'],o['n'],len(o['end_col_status']))==(mm,nn,bb)
  assert 'x' not in o and 'end_basic_vars' not in o and 'dual' not in o
  assert nr['n_cuts_added']==bb-nn==oa
  assert nr['n_lp_solves']==nlp and nr['n_node_pivots']==pivots
  assert nr['status']=='node_limit' and nr['root_status']=='bounded' and nr['node_count']==1
  assert o['status']=='optimal'
  assert len(o['b'])==mm and len(o['l'])==len(o['u'])==len(o['c'])==nn and len(o['col_ptr'])==nn+1
  assert o['col_ptr'][-1]==len(o['vals'])==len(o['row_idx'])
  assert all(0<=r<mm for r in o['row_idx'])
  pp=obj(O/f'{name}-{rep}-process.json');assert pp['returncode']==0 and not pp.get('timeout')
  assert (O/f'{name}-{rep}.stdout').read_bytes()==(O/f'{name}-{rep}.stderr').read_bytes()==b''
  assert obj(O/f'{name}-{rep}-partial.json')['calls']==d['calls']
 # Compare every recorded field except genuine costs / budget clocks.
 ca,cb=[x['calls'][0] for x in fresh]
 for k in ca['result']:
  if k not in ['root_time_s','node_lp_s']:assert ca['result'][k]==cb['result'][k],(name,k)
 for k in ca['observations'][0]:
  if k!='lp_s':assert ca['observations'][0][k]==cb['observations'][0][k],(name,k)
 for k in ['status','objective','bound','node_count','algorithm_route','root_bound','gap_certified']:assert fresh[0]['outcome'][k]==fresh[1]['outcome'][k]
 s=ca['spec_and_options'];outs=s['term_out']+s['blf_w'];assert len(set(outs))==len(outs) and all(norig<=w<ncols for w in outs)
 sq={}
 for j,w in enumerate(s['term_out']):
  assert s['term_kind'][j]==1 and s['term_p'][j]==2 and 0<=s['term_i'][j]<norig
  i=s['term_i'][j];assert i not in sq;sq[i]=w
 assert len(sq)==norig
 ed=[];rng={}
 for k,w in enumerate(s['blf_w']):
  pa,pb=s['blf_a_ptr'],s['blf_b_ptr'];assert pa[k+1]-pa[k]==1 and pb[k+1]-pb[k]==1
  assert s['blf_a_coeffs'][pa[k]]==s['blf_b_coeffs'][pb[k]]==1
  assert s['blf_a_const'][k]==s['blf_b_const'][k]==0
  i,j=s['blf_a_cols'][pa[k]],s['blf_b_cols'][pb[k]];assert i!=j and i in sq and j in sq
  ed.append([min(i,j),max(i,j),w])
  endpoints=[Fraction(s['global_lo'][i]),Fraction(s['global_hi'][i])];ends2=[Fraction(s['global_lo'][j]),Fraction(s['global_hi'][j])]
  products=[x*y for x in endpoints for y in ends2];rng[str(w)]=[str(min(products)),str(max(products))]
 for i,w in sq.items():
  low,up=Fraction(s['global_lo'][i]),Fraction(s['global_hi'][i]);assert low<up and max(abs(low),abs(up))<10**20
  rng[str(w)]=[str(0 if low<=0<=up else min(low*low,up*up)),str(max(low*low,up*up))]
 ac=next(x for x in analysis['prospective_source_cohort'] if x['name']==name)
 assert {str(k):v for k,v in sq.items()}==ac['square_outputs'] and ed==ac['edges']
 for w,r in rng.items():assert ac['graph_ranges_separate_from_carrier_bounds'][w]['graph_range']==r
 assert ac['prospective_unit_plus_edge_attempts']==norig+len(ed)
 rows.append({'name':name,'squares':len(sq),'edges':len(ed),'omitted_rows':oa,'main_tree_lp_solves':nlp,'main_tree_pivots':pivots,'repeat_non_time_fields':'exact'})
# Raw journal order proves reservation before each launch/call.
journal=[json.loads(x) for x in (O/'journal.jsonl').read_text().splitlines()]
counts=collections.Counter(x['event'] for x in journal)
assert counts=={'before_process_launch':4,'before_native_module_import':4,'before_model_reader':4,'before_ordinary_model_solve':4,'before_ordinary_internal_native_tree_call':4,'automatic_root_observer_delivery':4,'ordinary_solve_completed':4}
assert [x['label'] for x in journal if x['event']=='before_process_launch']==['nvs13-0','nvs18-0','nvs13-1','nvs18-1']
for label in ['nvs13-0','nvs18-0','nvs13-1','nvs18-1']:
 ev=[x['event'] for x in journal if x['label']==label]
 assert ev==['before_process_launch','before_native_module_import','before_model_reader','before_ordinary_model_solve','before_ordinary_internal_native_tree_call','automatic_root_observer_delivery','ordinary_solve_completed']
 assert all(x['program_sha256']==digest(O/'observe.py') for x in journal if x['event']=='before_process_launch')
assert sum(x['main_tree_lp_solves']*2 for x in rows)==168
assert sum(x['main_tree_pivots']*2 for x in rows)==1072
# Verify observed custody directly, without invoking the author's custody program.
num=0
for group in ['checkout','installed_python','extension','origins']:
 for n,r in before[group].items():
  assert digest(n)==r['sha256'],n
  if 'symlink' in r:assert os.readlink(n)==r['symlink']
  num+=1
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
raw=subprocess.check_output(['git','-C',str(R),'status','--porcelain=v1','--untracked-files=all','-z'],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
status={os.fsdecode(x[3:]):x[:2].decode() for x in raw.split(b'\0') if x}
assert len(before['protected'])==476
for n,r in before['protected'].items():assert digest(R/n)==r['sha256'] and status.get(n)==r['status']
# Revalidate target after all read-only work.
assert digest(O/'review-target.json')==expected
out={'status':'PASS','target_sha256':expected,'target_files':88,'independently_verified_installed_python_files':checked_python,'direct_custody_hash_checks':num,'protected_exact_unstaged':476,'raw_cases':rows,'processes':4,'ordinary_solves':4,'conservative_extra_slots':12,'additional_explicit_native_operations':0,'main_tree_only_lp_solves':168,'main_tree_only_pivots':1072,'native_imports_or_calls_by_reviewer':0,'subagents':0,'proofs':'Unchanged reviewed antecedent retained within scope; no new proof or old DATA re-review'}
(V/'independent-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
