#!/usr/bin/env python3
"""Saved authority/ledger review only; no raw classification or statistics replay."""
from pathlib import Path
import csv,hashlib,io,json,subprocess
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
C=Path('/home/sgusev/work/minlp-campaign')
B=C/'baseline-transition-20261028'
O=C/'topic-restructure/next-data-corrected-self'
ANCHOR='8a5bf621f0e402fa2ba5e06bb79027859f1005c6'
P=B/'promotion-self-ab5-v1/actual-self-freeze-receipt.json'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p): return json.loads(p.read_text())
def old(rel): return subprocess.check_output(['git','show',f'{ANCHOR}:{rel}'],cwd=W)
r=load(P)
assert sha(P)=='aefbdd9fcce2c06ed39822a27c10c8a14df4eb18c7e8f1e4a65a0e6584ba4e2f'
assert r['result']=='PASS' and r['event']=='frozen'
assert r['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert r['fixed_self_run_id']==r['comparison_origin_run_id']==40779254550
assert r['actual_base_reused_from'] is None
assert r['comparison_BASE_source']=={'run':'/local/scratch/a/sgusev/minlp-bench-data/runs/40779254550-scip-full','measured':'2026-10-28T20:51:00.895387'}
assert r['profile']['workers']==24 and r['profile']['cpus'] is None and r['profile']['time_limit']==60
assert r['profile']['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456'
inputs={}
for name,h in r['input_hashes'].items():
 p=Path(name);assert p.exists(),str(p);assert sha(p)==h,str(p);inputs[str(p)]=h
# The original rejected/accepted epochs and all prior performance decisions remain unchanged.
m='report/data/campaign-decisions/measured-decisions.json'
assert (W/m).read_bytes()==old(m)
l='report/decisions.csv';before=old(l);after=(W/l).read_bytes();assert after.startswith(before)
br=list(csv.DictReader(io.StringIO(before.decode())));ar=list(csv.DictReader(io.StringIO(after.decode())))
assert len(br)==43 and len(ar)==44 and ar[:-1]==br
row=ar[-1];assert row['kind']=='baseline' and row['outcome']=='frozen' and row['runs']=='40779254550'
assert row['commit']==row['baseline']==r['baseline']
assert 'naive' in row['note'] and 'not UTC' in row['note'] and 'not a remote cachefile read' in row['note']
root=load(B/'scip-corrected-self-40779254550/root-metrics/root-data-audit-receipt-v1.json')
assert root['assigned_ROOT_DATA_checks_complete'] is True
assert root['unresolved_new_correctness_or_provenance_findings']==[]
assert root['both_fresh_arms_failure_canary']['freshBASE_not_excused_by_CAND_equality'] is True
q=load(B/'scip-corrected-self-40779254550/root-metrics/root-paired-limit-quality-v1.json')
obs=r['retained_observations'];assert obs['finished']==[798,798] and obs['wrong_flags']==[4,4] and obs['errors']==[7,7] and obs['kills']==[5,6]
assert obs['paired_limits']==800 and obs['with_reference']==757 and obs['worse_incumbents']==3 and obs['weaker_bounds']==59 and obs['adverse_union']==61
assert len(q['worse_incumbents'])==3 and len(q['weaker_bounds'])==59 and len(q['all_adverse_rows'])==61
out={'status':'PREPARATION PASS; final printed/current-status binding pending','findings':[],'scope':'Read-only saved authority, hashes, old master conservation and actual freeze ledger. No raw classification, metric formulas, source, math, tests, remote cachefile or new noise recomputation.','anchor':ANCHOR,'freeze_receipt_sha256':sha(P),'input_hashes_verified':inputs,'old_master_byte_exact':True,'ledger_old43_byte_and_row_prefix_exact':True,'new_ledger_row_count':44,'new_row':row,'profile':r['profile'],'BASE':r['comparison_BASE_source'],'actual_base_reused_from':None,'full_noise_ratio':r['self_noise']['full_sgm_ratio'],'common_noise_ratio':r['self_noise']['common_finished_sgm_ratio'],'retained_observations':obs,'quality_directions':62,'quality_union':61,'both_arm_independent_history_check':True,'limitations':['Source-bound future self/noise/cache accepted by actual freeze, not a feature judgment or global correctness proof.','Old a767/820 data, historical controls, all existing recommendations and their original noise remain unchanged.','Own BASE literal naive timestamp is not UTC and is not an arm completion timestamp.','Stored measured harness cache-write contract plus verified own BASE descriptors; no remote cachefile read.','Final report bytes not yet available; this receipt grants no final report publication PASS.'],'checker_sha256':sha(Path(__file__))}
(O/'data-review-preparation.json').write_text(json.dumps(out,indent=2)+'\n')
print('PREPARATION PASS:',sha(O/'data-review-preparation.json'))
