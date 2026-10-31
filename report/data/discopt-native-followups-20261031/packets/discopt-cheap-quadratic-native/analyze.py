"""New stdlib analysis of new raw JSON; no solver or archived program imports."""
import collections,hashlib,json,pathlib,os,subprocess
from fractions import Fraction as Q
O=pathlib.Path(__file__).resolve().parent
B=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030')
T=B/'theory/native-cheap-quadratic-strengthening'
D=pathlib.Path('/home/sgusev/repo/discopt-dev');R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
def dump(n,d):(O/n).write_text(json.dumps(d,indent=2)+'\n')
def ref(p):
 b=pathlib.Path(p).read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def git(*a):return subprocess.check_output(['git','-C',str(R),*a],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'}).decode()
records=[];cohorts=[];pairs={}
for name in ['nvs13','nvs18']:
 saved=json.loads((B/f'quadratic-path-cuts/discopt/release-35233f68/diagnostics/{name}-default.json').read_text())
 sd=saved['calls'][0]['spec_and_options']
 for rep in [0,1]:
  label=f'{name}-{rep}';d=json.loads((O/(label+'.json')).read_text());assert len(d['calls'])==1
  call=d['calls'][0];spec=call['spec_and_options'];res=call['result'];assert len(call['observations'])==1;o=call['observations'][0]
  arrays=[k for k,v in sd.items() if isinstance(v,list)]
  assert all(spec[k]==sd[k] for k in arrays)
  assert all(spec[k]==sd[k] for k in ['n_cols','n_orig','cut_rounds_root','cut_rounds_node'])
  n=spec['n_cols'];assert 'x' not in o
  assert len(o['end_col_status'])-o['n']==res['n_cuts_added']
  rec={'label':label,'ordinary_outcome':{k:v for k,v in d['outcome'].items() if k!='solver_stats'},'native_result':{k:v for k,v in res.items() if k not in ['root_time_s','node_lp_s']},'observer':{'reported_m':o['m'],'reported_n':o['n'],'end_col_status_len':len(o['end_col_status']),'omitted_OA_rows':len(o['end_col_status'])-o['n'],'has_complete_primal':False,'has_full_row_matrix':False,'postOA_obj':o['obj'],'postOA_bound':o['bound'],'pivots_last_node_result':o['n_pivots']},'saved_descriptor_arrays_equal':True,'ordinary_wall_s':d['wall_s'],'native_call_wall_s':call['native_call_wall_s'],'native_node_lp_s':res['node_lp_s']}
  assert res['status']=='node_limit' and res['root_status']=='bounded'
  assert res['root_time_s'] < spec['time_limit_s']
  records.append(rec);pairs.setdefault(name,[]).append(d)
 # Validate the source descriptors of the actual loaded ordinary native call, no row generation.
 s=pairs[name][0]['calls'][0]['spec_and_options'];n=s['n_cols'];norig=s['n_orig'];owners=collections.Counter(s['term_out']+s['blf_w']);sq={};edge=[];refusals=[]
 assert all(0<=w<n and owners[w]==1 and w>=norig for w in owners)
 for kind,i,w,p in zip(s['term_kind'],s['term_i'],s['term_out'],s['term_p']):
  if kind==1 and p==2 and 0<=i<norig:sq[i]=w
  else:refusals.append({'term_output':w,'reason':'outside_bare_square_minimum'})
 for k,w in enumerate(s['blf_w']):
  aa,ae=s['blf_a_ptr'][k:k+2];bb,be=s['blf_b_ptr'][k:k+2]
  if ae-aa==be-bb==1 and s['blf_a_coeffs'][aa]==s['blf_b_coeffs'][bb]==1 and s['blf_a_const'][k]==s['blf_b_const'][k]==0:
   i=s['blf_a_cols'][aa];j=s['blf_b_cols'][bb]
   if i in sq and j in sq and i!=j and 0<=i<norig and 0<=j<norig:edge.append([min(i,j),max(i,j),w]);continue
  refusals.append({'blf_output':w,'reason':'not_owned_unit_original_pair_with_two_squares'})
 ranges={}
 for i,w in sq.items():
  l=Q(s['global_lo'][i]);u=Q(s['global_hi'][i]);assert l<u and max(abs(l),abs(u))<10**20
  ranges[str(w)]={'identity':f'x{i}^2','original_range':[str(l),str(u)],'graph_range':[str(0 if l<=0<=u else min(l*l,u*u)),str(max(l*l,u*u))],'declared_carrier_range':[s['global_lo'][w],s['global_hi'][w]],'square_upward_recession_requirement':'final stored >= coefficient nonnegative; not newly tested without current primal/export'}
 for i,j,w in edge:
  vals=[Q(s['global_lo'][i])*Q(s['global_lo'][j]),Q(s['global_lo'][i])*Q(s['global_hi'][j]),Q(s['global_hi'][i])*Q(s['global_lo'][j]),Q(s['global_hi'][i])*Q(s['global_hi'][j])]
  ranges[str(w)]={'identity':f'x{i}*x{j}','graph_range':[str(min(vals)),str(max(vals))],'declared_carrier_range':[s['global_lo'][w],s['global_hi'][w]],'product_slack':'unsupported; graph only'}
 cohorts.append({'name':name,'n_orig':norig,'n_structural':n,'square_outputs':sq,'edges':edge,'unique_owner_count':len(owners),'source_refusals':refusals,'graph_ranges_separate_from_carrier_bounds':ranges,'prospective_unit_plus_edge_attempts':len(sq)+len(edge),'not_full_official_census':True})
comparisons=[]
for name,ds in pairs.items():
 a,b=ds
 ordinary_keys=['status','objective','bound','node_count','root_bound','gap_certified','algorithm_route']
 ordinary_equal=all(a['outcome'][k]==b['outcome'][k] for k in ordinary_keys)
 ra,rb=[d['calls'][0]['result'] for d in ds]
 k=[k for k in ra if k not in ['root_time_s','node_lp_s']]
 native_equal=all(ra[x]==rb[x] for x in k)
 oa,ob=[d['calls'][0]['observations'][0] for d in ds]
 observer_equal=all(oa[x]==ob[x] for x in oa if x!='lp_s')
 comparisons.append({'name':name,'ordinary_selected_outcome_equal':ordinary_equal,'native_all_nontime_fields_equal':native_equal,'observer_all_nontime_fields_equal':observer_equal,'ordinary_nonbinding_outer_wall':all(d['wall_s']<d['kwargs']['time_limit'] for d in ds),'off_feature_equivalence':'NOT ESTABLISHED; no feature build tested and no proof every internal role-1 funnel was nonbinding','same_loaded_descriptors_not_same_current_primal':'No current x is exposed; do not transplant saved row certificates as live primal observations'})
# Before/after byte custody (ROOT may change nonprotected report/index independently).
before=json.loads((O/'before.json').read_text());checks={};mismatch=[]
for group in ['checkout','installed_python','extension','origins']:
 checks[group]=len(before[group])
 for n,expected in before[group].items():
  p=pathlib.Path(n);actual=ref(p)
  if actual['sha256']!=expected['sha256']:mismatch.append(n)
  if 'symlink' in expected and os.readlink(p)!=expected['symlink']:mismatch.append(n+':link')
status={x[3:]:x[:2] for x in git('status','--porcelain=v1','--untracked-files=all').splitlines()}
for n,expected in before['protected'].items():
 if ref(R/n)['sha256']!=expected['sha256'] or status.get(n)!=expected['status']:mismatch.append(n)
assert not mismatch,mismatch
journal=[json.loads(x) for x in (O/'journal.jsonl').read_text().splitlines()]
counter=collections.Counter(e['event'] for e in journal)
counts={'native_processes':counter['before_process_launch'],'ordinary_solves':counter['before_ordinary_model_solve'],'extra_explicit_native_operations':0,'conservative_extra_charge_including_reader_internal_tree_observer':counter['before_model_reader']+counter['before_ordinary_internal_native_tree_call']+counter['automatic_root_observer_delivery'],'ordinary_automatic_native_tree_calls':counter['before_ordinary_internal_native_tree_call'],'main_tree_automatic_LP_solves':sum(r['native_result']['n_lp_solves'] for r in records),'main_tree_automatic_pivots':sum(r['native_result']['n_node_pivots'] for r in records),'native_setup_failures':counter['failure'],'new_changed_unit_builds':0,'new_cut_proposals':0,'new_cut_accepted':0,'new_cut_stored':0,'new_cut_applied':0,'new_cut_reoptimized':0,'no_new_cut_bound_or_primal_delta':'NOT MEASURED'}
assert counts['native_processes']<=8 and counts['ordinary_solves']<=4 and counts['conservative_extra_charge_including_reader_internal_tree_observer']<=32
assert counter['ordinary_solve_completed']==4
out={'records':records,'comparisons':comparisons,'prospective_source_cohort':cohorts,'actual_counters':counts,'disposition':'DEFER_LIVE_STRENGTH_AND_COST_QUALIFICATION_MISSING_AUTHENTICATED_ROOT_STATE_AND_TRANSACTION','ready_for_code':False}
dump('analysis.json',out)
dump('custody-after.json',{'verified_counts':checks,'protected_originals_exact_individually_UNSTAGED':len(before['protected']),'mismatches':mismatch,'extension_link_unchanged':os.readlink(D/'python/discopt/_rust.abi3.so')==before['extension_link'],'report_HEAD_now':git('rev-parse','HEAD').strip(),'scope':'Content hashes and symlink targets; no mtime/atime claim. ROOT changes outside protected originals allowed.'})
print(json.dumps({'comparisons':comparisons,'actual_counters':counts},indent=2))
