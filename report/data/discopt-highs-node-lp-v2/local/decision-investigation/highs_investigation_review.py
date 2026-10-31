"""Read-only independent audit of saved HiGHS diagnostic records; no solver calls."""
import hashlib
import json
from pathlib import Path

ROOT=Path('/home/sgusev/work/minlp-campaign')
PACKET=ROOT/'discopt-highs'
LOCAL=PACKET/'decision-local'
SOURCE=Path('/home/sgusev/worktrees/minlp-discopt-highs')
def read(p): return json.loads(p.read_text())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def no_clock(d):
    if isinstance(d,dict):
        return {k:no_clock(v) for k,v in d.items() if k not in {'lp_s','node_lp_s','root_time_s','root_time','tree/node_lp_s','time_limit_s'}}
    if isinstance(d,list): return [no_clock(x) for x in d]
    return d

data={e:read(LOCAL/f'nous1.{e}.1000.json') for e in ('simplex','highs')}
repeat={e:read(LOCAL/f'nous1.{e}.1000-repeat.json') for e in ('simplex','highs')}
calls={e:data[e]['native_calls'][0] for e in data}
assert all(len(data[e]['native_calls'])==len(repeat[e]['native_calls'])==1 for e in data)
repeat_checks={}
for e in data:
    a,b=calls[e],repeat[e]['native_calls'][0]
    repeat_checks[e]={
      'input_array_hashes_identical':a['array_hashes']==b['array_hashes'],
      'all_observations_exact_excluding_lp_seconds':no_clock(a['observations'])==no_clock(b['observations']),
      'native_result_exact_excluding_clock_fields':no_clock(a['result'])==no_clock(b['result']),
      'node_count':a['result']['node_count'],
      'observed_records':len(a['observations']),
      'extension_seconds':[a['result']['incumbent_extension_s'],a['result']['bound_extension_s']],
    }
    assert all(repeat_checks[e][k] for k in ('input_array_hashes_identical','all_observations_exact_excluding_lp_seconds','native_result_exact_excluding_clock_fields'))
    assert a['result']['node_count']==1000

s,h=calls['simplex'],calls['highs']
assert s['array_hashes']==h['array_hashes']
observed={e:{o['id']:o for o in c['observations']} for e,c in calls.items()}
shared=sorted(set(observed['simplex'])&set(observed['highs']))
LP_KEYS=('col_ptr','row_idx','vals','b','l','u','c')
first_lp=next(n for n in shared if any(observed['simplex'][n]['arrays'][k]!=observed['highs'][n]['arrays'][k] for k in LP_KEYS))
first_basis=next(n for n in shared if observed['simplex'][n]['arrays'].get('end_col_status')!=observed['highs'][n]['arrays'].get('end_col_status'))
assert first_lp==6 and first_basis==1
assert observed['simplex'][first_lp]['parent']==observed['highs'][first_lp]['parent']==5
r=s['result']; q=h['result']
assert (r['n_lp_solves'],q['n_lp_solves'],q['n_highs_lp_solves'],q['n_highs_fallbacks'])==(1003,1165,986,179)
assert q['n_lp_solves']==q['n_highs_lp_solves']+q['n_highs_fallbacks']
# Same main-node budget does not fix the number of logical engine requests.
# H=Q-pre_run and F=pre_run+post_run; Q is not recorded. The observed
# extra162 total actual solves cannot establish the pre/post refusal split.
extra_actual_solves=q['n_lp_solves']-r['n_lp_solves']
assert extra_actual_solves==162
assert all(c['result'][k]==0 for c in calls.values() for k in ('n_uncertified','n_undecided','n_cut_forms','n_cut_rounds','n_cuts_added','n_prop_retries'))
raw=[]
for line in (ROOT/'downloads/40526250898/bench-40526250898/results.jsonl').open():
    d=json.loads(line)
    if d['name']=='nous1': raw.append(d)
assert len(raw)==2
raw={d['arm']:d for d in raw}
telemetry_keys=['algorithm_route','solver_stats','native_lp','n_highs_lp_solves','n_highs_fallbacks','basis','node_observer']
assert not any(k in d for d in raw.values() for k in telemetry_keys)
activation={}
for name in ('ex1244','tln6'):
    d=read(LOCAL/f'{name}.highs.json')
    activation[name]={
      'native_calls':len(d['native_calls']),
      'actual_highs_calls':sum(c['result']['n_highs_lp_solves'] for c in d['native_calls']),
      'fallbacks':sum(c['result']['n_highs_fallbacks'] for c in d['native_calls']),
      'public_status':d['result']['status'],
      'public_objective':d['result']['objective'],
      'public_bound':d['result']['bound'],
      'public_nodes':d['result']['node_count'],
      'gap_certified':d['result']['gap_certified'],
      'last_tree_cut_forms':d['native_calls'][-1]['result']['n_cut_forms'],
    }
assert activation['ex1244']['actual_highs_calls']==3607 and activation['ex1244']['fallbacks']==3
assert activation['tln6']['actual_highs_calls']==17332 and activation['tln6']['fallbacks']==841
assert activation['tln6']['public_nodes']==57517
assert all(x['public_status']=='optimal' and x['gap_certified'] for x in activation.values())
files=[PACKET/'decision-investigation.md',PACKET/'decision_trace.py',PACKET/'decision-diagnostic-commands.txt',PACKET/'manifest.json',LOCAL/'nous1-trace-comparison.json',LOCAL/'nous1-repeat-summary.json',LOCAL/'gained-activation-summary.json']
files += [LOCAL/f'nous1.{e}.1000{sfx}.json' for e in data for sfx in ('','-repeat')]
files += [LOCAL/f'{n}.highs.json' for n in activation]
files += [ROOT/'downloads/40526250898/bench-40526250898/results.jsonl']
files += [SOURCE/'crates/discopt-python/src/spatial_bindings.rs',SOURCE/'crates/discopt-core/src/bnb/spatial_tree.rs',SOURCE/'crates/discopt-core/src/bnb/spatial_kernel.rs',SOURCE/'crates/discopt-core/src/bnb/highs_node_lp.rs']
result={
 'scope':'Read-only saved-artifact recomputation; no solver calls or shared-file edits.',
 'repeat_checks':repeat_checks,
 'identical_native_input_hashes':s['array_hashes']==h['array_hashes'],
 'first_exported_basis_status_difference_node':first_basis,
 'first_lp_or_box_array_difference_node':first_lp,
 'first_difference_parents':[observed[e][first_lp]['parent'] for e in ('simplex','highs')],
 'root_lp_objectives':[observed[e][1]['obj'] for e in ('simplex','highs')],
 'native_results':{e:c['result'] for e,c in calls.items()},
 'extra_actual_lp_solves':extra_actual_solves,
 'pre_post_refusal_split':'Not identifiable from aggregate counters; logical request counts can differ across trajectories.',
 'raw_server_nous1':raw,
 'raw_server_no_lp_telemetry_fields':telemetry_keys,
 'gained_activation':activation,
 'sha256':{str(p):sha(p) for p in files},
}
path=ROOT/'report-highs-investigation-review.json'
path.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ('repeat_checks','identical_native_input_hashes','first_exported_basis_status_difference_node','first_lp_or_box_array_difference_node','extra_actual_lp_solves','pre_post_refusal_split','gained_activation')},indent=2))
