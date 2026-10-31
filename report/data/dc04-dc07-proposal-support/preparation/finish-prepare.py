"""New stdlib-only custody/static packaging. Never runs captured programs."""
from pathlib import Path
import hashlib, json, os, stat, subprocess

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=B/'report-dc04-dc07-proposal-20261031'
P=O/'proposed'
S='report/data/dc04-dc07-proposal-support'
def sha(b): return hashlib.sha256(b).hexdigest()
def load(p): return json.loads(p.read_bytes())
def put(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    assert not p.exists(),str(p)
    p.write_bytes(b)
def js(p,j): put(p,(json.dumps(j,indent=2,ensure_ascii=False)+'\n').encode())
def record(p):
    b=p.read_bytes();return {'bytes':len(b),'sha256':sha(b)}
root=load(B/'six-theory-report-intake-20261031/ROOT-intake.json')
packets={f:Path(root['families'][f]['packet']) for f in ['DC04','DC07']}
normal=load(O/'normalization.json')['components']
# Family-only guidance has exact per-entry preimages; it never overwrites registry.
candidates=load(R/'report/data/theory-roadmap/candidates.json')
families=candidates['candidates'];proposals=[]
for f in packets:
    old=next(x for x in families if x['id']==f);new=json.loads(json.dumps(old))
    new['assessment']=('Finite original-feasible clipped-affine grid, paid low cyclic-block-rank metric/width transfer and endpoint reduction are reviewed. Generic graded/FPT controller is an unchanged unproved antecedent interface. Complete selected GAMS base texts fail the domain grammar; lexical maps are not executed semantics. Both exact-grid consumers and native total payoff remain unestablished.' if f=='DC04' else 'Reviewed finite-atom signed response bounds, exact rank-fragment cover and original reserve correction require uniform original response identity, simultaneous selector and all-original completion at one common state. Direct source-template newsvendor baseline dominates the small Discopt example; SCIP realized scenarios/additive proof remain absent. Historical checker-v1 reconstruction and vacuous-test limits remain explicit. No paying native comparison is qualified.')
    new['report_integration']='proposed; ROOT actual adoption pending'
    new['report_source_leaf']=next(x['body'] for x in normal if x['family']==f)
    new['report_source_sha256']=root['families'][f]['body_sha256']
    new['both_native_ports']='DEFERRED';new['ready_for_code']=False
    proposals.append({'id':f,'preimage_entry':old,'replacement_entry':new,'preimage_canonical_sha256':sha(json.dumps(old,sort_keys=True,separators=(',',':')).encode()),'postimage_canonical_sha256':sha(json.dumps(new,sort_keys=True,separators=(',',':')).encode()),'source_leaf_binding':next(x for x in normal if x['family']==f)})
js(O/'family-entry-replacements.json',{'status':'UNAPPLIED_GUIDANCE_ONLY','target':'report/data/theory-roadmap/candidates.json','captured_whole_file':record(R/'report/data/theory-roadmap/candidates.json'),'operations':proposals,'all_other_entries_must_remain_exact':True,'counts_not_applied':{'pair_alone':{'integrated':38,'remaining':7,'slots':[7,0,69,14],'discopt':[4,0,34,7],'scip':[3,0,35,7]},'all_three_pairs_later':{'integrated':42,'remaining':3,'slots':[7,0,77,6],'discopt':[4,0,38,3],'scip':[3,0,39,3]}},'ROOT_composes_actual_state':True})
print('Prepared unapplied per-entry replacements against actual candidates[] schema.')
