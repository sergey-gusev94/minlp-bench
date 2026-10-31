"""Additional new static cross-binding and exception audit."""
from pathlib import Path
import json,re,hashlib,collections,csv
O=Path(__file__).resolve().parent;I=O/'inputs';checks=[]
def rd(p):return json.loads(p.read_text())
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ck(k,v):checks.append({'check':k,'pass':bool(v)})
def put(n,v):(O/'tables'/n).write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
D=I/'scip-allocation-correction-dispatch-20261031';S=I/'source-authority';J=I/'J';B=J/'extracted/bench-41167673425';run=rd(B/'run.json');accept=rd(D/'ROOT-source-acceptance.json');ready=rd(S/'ready.json')
ck('ROOT acceptance hash receipt',h(D/'ROOT-source-acceptance.json')==rd(D/'dispatch-receipt.json')['source_acceptance_sha256'])
ck('dispatch inputs hash',h(D/'dispatch-inputs.json')==accept['dispatch_input_sha256'])
ck('live readiness hash',h(D/'live-readiness.json')==accept['live_readiness_sha256'])
ck('accept source epoch',accept['candidate']==run['arms']['cand']['sha']==ready['candidate'] and accept['base']==run['arms']['base']['sha']==ready['base'])
ck('ROOT request exact',accept['dispatch']['inputs']==rd(D/'dispatch-receipt.json')['inputs']['inputs'])
for a in accept['two_unconditional_SOURCE_reviews']:
 ck('SOURCE review '+a['label'],h(S/a['review'])==a['review_sha256'] and h(S/a['receipt'])==a['receipt_sha256'] and a in ready['reviews'])
for f,v in rd(D/'live-readiness.json')['source_bindings'].items():ck('harness source readiness '+f,h(I/'harness'/f)==v['sha256'])
comp=rd(J/'completion-intake-lookup-20261031.json');jobs=rd(J/'jobs.json');art=rd(J/'artifacts.json')['artifacts'][0]
ck('completion identity',comp['id']==41167673425 and comp['head_sha']==run['bench_commit'] and comp['status']=='completed' and comp['conclusion']=='success' and comp['event']=='workflow_dispatch' and comp['run_attempt']==1)
ck('one successful job',jobs['total_count']==len(jobs['jobs'])==1 and all(j['run_id']==comp['id'] and j['head_sha']==run['bench_commit'] and j['status']=='completed' and j['conclusion']=='success' and all(s['conclusion']=='success' for s in j['steps']) for j in jobs['jobs']))
ck('artifact API digest',art['digest']=='sha256:'+h(J/'raw/13030118495-bench-41167673425.zip') and art['size_in_bytes']==(J/'raw/13030118495-bench-41167673425.zip').stat().st_size and art['workflow_run']['id']==41167673425 and art['workflow_run']['head_sha']==run['bench_commit'])
u=(O/'zip-members/workflow-logs/bench/4_Run actions_upload-artifact@v4.txt').read_text(encoding='utf-8-sig')
ck('upload log artifact id',str(art['id']) in u);ck('upload log digest',h(J/'raw/13030118495-bench-41167673425.zip') in u)
log=(O/'zip-members/workflow-logs/bench/3_Run benchmark.txt').read_text(encoding='utf-8-sig')
for k,v in [('SOLVER','scip'),('BASE',accept['base']),('CAND',accept['candidate']),('SET','full'),('TIME_LIMIT','60'),('WORKERS','24'),('FRESH_BASE','false')]:ck('workflow env '+k,'Z   '+k+': '+v in log)
for k in ['CPUS','BASE_OPTS','CAND_OPTS']:ck('blank env '+k,bool(re.search(r'Z   '+k+r':[ \t]*\n',log)))
ck('no fresh BASE progress',all(x['arm']=='cand' for x in rd(O/'tables/workflow-progress.json')))
ck('candidate recipe path',run['arms']['cand']['build'].endswith(accept['candidate']+'-ec76801e5129') and run['arms']['cand']['build']+'/build.log' in log)
ck('full model identity',all(x['local_extraction_matches'] for x in rd(O/'authentication/full-model-index.json')))
P=[json.loads(l) for l in (O/'tables/pairs.jsonl').read_text().splitlines()];old={(r['name'],r['arm']):r for l in (I/'AB5-self/results.jsonl').read_text().splitlines() if (r:=json.loads(l))}
for p in P:
 if p['base']['class'] in ['wrong','error']:
  for a in ['base','cand']:ck(p['instance']+' '+a+' inherited nonclock tuple',all(p[a].get(k)==old[p['instance'],'base'].get(k) for k in ['status','objective','bound','nodes','rc','killed']))
# Never treat absent tails as absent warnings.
frames=[]
for p in P:
 for a in ['base','cand']:
  r=p[a];oldr=old[p['instance'],'base']
  diagnostic=lambda t:[l for l in t.splitlines() if re.search(r'warning|error|violation|infeasible|unresolved|unsupported|invalid',l,re.I)]
  x=diagnostic(r.get('output_tail',''));y=diagnostic(oldr.get('output_tail',''))
  if 'output_tail' in r or 'output_tail' in oldr:frames.append({'instance':p['instance'],'arm':a,'new_tail_available':'output_tail' in r,'old_BASE_tail_available':'output_tail' in oldr,'new_lines':x,'old_BASE_lines':y,'equal_retained_diagnostics':x==y,'missing_tail_is_not_warning_absence':True})
put('warning-history-comparison.json',frames)
# Tolerance and threshold margins, for every case/arm and both success and rejection.
threshold=[]
for p in P:
 threshold.append({'instance':p['instance'],'finished_both':p['finished_both'],'finished_wall_margin_to_55':{a:55-p[a]['wall'] if p[a]['class'] in ['solved','unverified'] else None for a in ['base','cand']},'report_speedup_margin_to_0_9':p['shifted_time_ratio']-.9,'report_slowdown_margin_to_1_1':p['shifted_time_ratio']-1.1,'unshifted_slowdown_margin_to_2':p['unshifted_time_ratio']-2,'extra_wall_margin_to_5':p['wall_delta']-5,'unconditional_raw_overruns':{a:p[a]['wall']-60 for a in ['base','cand']},'node_delta':p['node_delta']})
put('all-threshold-margins.json',threshold)
put('binding-checks.json',checks)
put('binding-result.json',{'checks':len(checks),'failures':[c for c in checks if not c['pass']],'official_DATA_accepted':False,'actual_report_integration_reviewed':False,'baseline_transition_approved':False,'both_feature_holds':True,'no_new_native_runs':True})
print(json.dumps({'checks':len(checks),'failed':sum(not c['pass'] for c in checks)}))
