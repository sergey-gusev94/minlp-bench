#!/usr/bin/env python3
"""Read-only saved documentation/packet binding; not an operational test."""
from pathlib import Path
import hashlib,json,subprocess,datetime
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=Path('/home/sgusev/work/minlp-campaign/baseline-controls/report-review')
P=R/'report/data/supplementary-baseline-controls'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def old(p): return subprocess.check_output(['git','show','HEAD:'+p],cwd=R)
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
expected={
 'root-authorization.json':'db21d5cee2cf31a7f0e2a0b88b3033e6eb7c85682a629a28c73087b05fdf90a9',
 'plan.json':'4b3be8653e8180e2b3f2d0f573cca311097ca355f0c448c66c231ee4ef6e5498',
 'authorized-helper.py':'64b5559b2f7a97296bf978645c4d26675325dcc8d9b2bc6395e1c4406c002328',
 'root-helper-review.json':'edd50f3a24b2ba32f5db6636821335e967ebf7450a8db651235460d862620c0c',
 'review-supplementary-baseline-controls-64b5559b.json':'ad6c0e0a8c566582bb8e2f09df01f456a3dbde363d9b63647b90eab1942f2276'}
index=json.loads((P/'evidence-index.json').read_text())
for f,h in index['sha256'].items(): assert sha(P/f)==h,(f,sha(P/f),h)
for f,h in expected.items(): assert sha(P/f)==h,(f,sha(P/f),h)
auth=json.loads((P/'root-authorization.json').read_text())
context=json.loads((P/'report-context.json').read_text())
assert auth['approved'] is True
assert context['root_authorization_sha256']==expected['root-authorization.json']
assert context['plan_sha256']==expected['plan.json']
assert context['control_workflows_requested']==4 and context['controls_per_solver']==2
assert context['fresh24_observations_per_solver']==3
assert context['cached_BASE_copies_are_new_observations'] is False
assert context['old_scip_diagnostic_separate']==40555497107
conserve=['report/decisions.csv','report/data/campaign-decisions/measured-decisions.json',
 'report/data/campaign-execution/topic-map.json','report/data/campaign-execution/current-source-chapters.json',
 'report/heuristics.tex','report/heuristics.pdf']
for p in conserve: assert (R/p).read_bytes()==old(p),p
assert sha(R/conserve[0])==context['ledger_sha256_unchanged']
assert sha(R/conserve[1])==context['decision_matrix_sha256_unchanged']
source=json.loads((R/conserve[3]).read_text())
main=[x for x in source['features'] if x['document']=='main']
bodies=sorted({x[k] for x in main for k in ('theory','implementation')})
assert len(bodies)==65
for p in bodies: assert (R/p).read_bytes()==old(p),p
text=' '.join((R/'report/chapters/baselines.tex').read_text().split())
for s in ['three fresh 24-worker observations per solver','three dedicated baseline',
 'original 48-worker self-comparison','repeated cached BASE rows are one observation',
 '40555497107','first BASE was measured in a job with a feature CAND',
 'Three points do not define a timing distribution','The first window\'s submission hold is active']:
 assert s in text,s
paths=['PROTOCOL.md','report/README.md','report/chapters/baselines.tex']
packet_paths=sorted(str(p.relative_to(R)) for p in P.rglob('*') if p.is_file())
receipt={
 'reviewer':'/root/local_environment/decision16_check',
 'reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'verdict':'PASS; no documentation or saved-packet finding',
 'worktree_head':head,
 'scope':'Narrow documentation, observation-counting and saved authorization-packet review. No operational code review, probes, solver tests, raw classification, metric replay, source/proof review or remote action.',
 'reviewed_files_sha256':{p:sha(R/p) for p in paths+packet_paths},
 'authorization':expected,
 'checks':[
 'Four controls only: two per solver, window1 after p34 aggregate pair before p35 cardinality; window2 after p40 constrained pair before p45 finite-log.',
 'Both frozen-baseline arms, full set, 60 seconds, 24 workers,automatic cpus null, 16000 MB, empty options, no fresh_base. Exact origin run IDs are SCIP 40616061160 and Discopt 40616068911.',
 'Three fresh 24-worker observations per solver are first normal feature BASE plus the two fresh control CANDs; repeated cached BASE rows count once.',
 'Three dedicated requested-series workflows are original 48-worker self plus two new24 controls; old SCIP 40555497107 is additional and separate.',
 'Workload mix differs: first BASE coexists with feature CAND, controls execute baseline CAND only. No same-contention or distribution claim.',
 'No unique CPU, scheduling, hardware or feature cause; no noise refresh, cache/tag/freeze event, feature recommendation, automatic past rescore or claimed result.',
 'Saved current context explicitly says first hold active and no control dispatch/result yet. Immutable earlier proposal/review pending statuses are followed by the exact later approved root authorization; this review does not poll live queue state.',
 'No ledger/master/topic-map/source-map or schema changes. All65 main method body bytes and heuristic archive bytes match HEAD.'
 ],
 'unchanged_sha256':{p:sha(R/p) for p in conserve},
 'main_method_bodies_unchanged':{'count':len(bodies),'paths':bodies},
 'operational_review_scope':'The retained root and peer receipts already review the helper and 26 recorded probes. This reviewer neither reran them nor extends their approval.',
 'findings':[]}
receipt['independent_packet_check']={'path':str(O/'packet-check.json'),'sha256':sha(O/'packet-check.json'),'scope':'Independent saved packet hashes/contracts and exact origin metadata; no operational rerun.'}
(O/'docs-plan-review.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'receipt':str(O/'docs-plan-review.json'),'sha256':sha(O/'docs-plan-review.json'),'verdict':receipt['verdict']},indent=2))
