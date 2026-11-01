import pathlib,json,hashlib,datetime,statistics,re
O=pathlib.Path(__file__).parent;P=O.parent.parent/'DATA-intake-quadratic-path-cuts';N=O.parent/'attempt-002-numerics';load=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest()
def write(n,a):
 with (O/n).open('x') as f:json.dump(a,f,indent=2);f.write('\n')
pairs=[json.loads(s) for s in (N/'independent-pairs.jsonl').read_text().splitlines()];ps={p['name']:p for p in pairs}
metric={}
for label,xs in [('full',pairs),('cohort',[v for v in pairs if v['cohort']]),('complement',[v for v in pairs if not v['cohort']])]:
 v={}
 for metricname in ['wall','solver_time','cpu']:
  v[metricname]={}
  for a in ['BASE','CAND']:
   ts=[r[a][metricname] for r in xs if r[a].get(metricname) is not None];v[metricname][a]={'available':len(ts),'missing':len(xs)-len(ts),'sum':sum(ts) if ts else None,'arithmetic_mean':sum(ts)/len(ts) if ts else None}
  ds=[{'name':r['name'],'BASE':r['BASE'][metricname],'CAND':r['CAND'][metricname],'delta':r['CAND'][metricname]-r['BASE'][metricname]} for r in xs if r['BASE'].get(metricname) is not None and r['CAND'].get(metricname) is not None]
  v[metricname]['paired_available']=len(ds);v[metricname]['positive_changes']=len([r for r in ds if r['delta']>0]);v[metricname]['costs_over5s']=[r for r in ds if r['delta']>5]
  if metricname=='cpu':v[metricname]['meaning']='CPU placement ID, not CPU seconds. All null; CPU time is not exported.'
 metric[label]=v
write('uncapped-time-accounting.json',metric)
# Recovery inventory must agree with every retained archive member, without extraction.
r=load(O.parent/'attempt-001-custody/recovery-check.json');inv=r['original_inventory'];members=r['members'];assert len(set(m['name'] for m in members))==len(members);assert set(inv)=={m['name'] for m in members}
assert all(inv[m['name']]=={'bytes':m['bytes'],'sha256':m['sha256']} and m['live_exact'] for m in members)
# Capture exact controlling ROOT dispositions added after the intake's dated checkpoint.
root=P.parent.parent;extra=['COMPLETE-THREE-NEW-RUN-DATA-REVIEW.md','ROOT-final-six-test-and-retention-disposition.json','ROOT-seventh-normalization-and-application-adoption.json'];bindings={str(root/n):{'sha256':sha((root/n).read_bytes()),'bytes':(root/n).stat().st_size} for n in extra}
write('current-ROOT-bindings.json',bindings)
# API source/request/readback contracts and originals are current review inputs, not a network check.
run=load(P/'attempt-006-safe-extraction/benchmark/run.json');req=load(P/'attempt-015-finalization/publication/dispatch-request.json');api=load(P/'attempt-003-jobs/body')['jobs'][0];cat=load(P/'attempt-002-artifact-catalog/body')['artifacts'][0];readback=load(P/'attempt-008-custody/authority/quadratic-path-cuts.json')
assert req['inputs']['candidate']==run['arms']['cand']['sha'];assert api['head_sha']==cat['workflow_run']['head_sha']==run['bench_commit'];assert api['run_id']==cat['workflow_run']['id']==41281921456;assert api['status']=='completed' and api['conclusion']=='success'
assert req['ref']==api['head_branch']=='bench/measurement-25583189';assert req['inputs']['cand_opts']=='separating/pathcuts/enabled=TRUE' and req['inputs']['base_opts']=='' and req['inputs']['fresh_base']=='false';assert readback['id']==41281921456 and readback['head_sha']==run['bench_commit'] and readback['conclusion']=='success'
# All four original responses equal recorded headers/body and retain successful receipts.
acq=[]
for dirname in ['attempt-002-artifact-catalog','attempt-003-jobs','attempt-004-workflow-logs','attempt-005-benchmark-zip']:
 d=P/dirname;assert (d/'response.raw').read_bytes()==(d/'headers.txt').read_bytes()+(d/'body').read_bytes();acq.append({'attempt':dirname,'receipt':load(d/'receipt.json'),'body_sha256':sha((d/'body').read_bytes())})
write('acquisition-and-identity-checks.json',acq)
# Every current PDF page personally viewed in this review (images emitted by view_image).
observations=[
 'Preliminary status, exact candidate/base/harness and options/profile are readable. IDs wrap without clipping; no outcome or activation acceptance is implied.',
 'All frozen-theory scope bullets are visible; two scale vectors, 16 reflections, nonnegative square recession and product-equality conditions are readable. Generic/global pricing remains distinct.',
 'Complete source/refusal/row-consumer/ownership/stop/copy/resource prose fits. Exponents for 1e8, 1e-8 and 1e-5 are legible. No chart or axes occur.',
 '873 objects, 438 source files, one compiler job, 17+4 tests and four CLI attempts are legible. Error/partial-constructor limits and retained failures remain explicit.',
 'Artifact ID/size, five benchmark members, two log members, tolerance equation, cache ID and distinct clock contexts are legible. Missing physical-runtime/point evidence is disclosed.',
 'All outcome, raw charged, CSV charged and common-finished table rows match independent values at displayed precision. Units, B/C orientation, population and denominator labels fit.',
 'All five largest-wall-cost rows match, including cvxnonsep_pcon40 +2.040950 s. Wrong/error/kill names and null/zero/optional-tail counts remain readable and unclipped.',
 'All nine quality contexts and twelve mean-gap rows match; denominators and supplemental dual/ref-dual label are explicit. Availability exchange is readable.',
 'Three adverse incumbents and separate parabol availability gain have the correct endpoints. The 93-name union and no-cause/no-activation limitations fit; false ON predicate is accurately stated.',
 'All recovery, table-link, retention and remaining-gate prose is visible. Seven external relative links in report source resolve to exact retained files; historical publisher wording is a dated intake checkpoint.'
]
write('personal-visual-inspection.json',{'reviewer':'DATA-quadratic-path-cuts-b','model':'gpt-6.1-sol','UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'PDF_sha256':sha((P/'attempt-013-report-build/chapter.pdf').read_bytes()),'pdfinfo_pages':10,'all_pages_personally_viewed':True,'pages':[{'page':i,'observation':s,'fresh_render':str(O.parent/f'attempt-004-pdf/page-{i:02}.png'),'render_sha256':sha((O.parent/f'attempt-004-pdf/page-{i:02}.png').read_bytes())} for i,s in enumerate(observations,1)],'clipping_overflow_unreadable_content':[],'separate_current_advice_PDF':False,'charts_figures_axes_legends':'None in this current ten-page chapter; tables and displayed equations were inspected.'})
write('receipt.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'recovery_members':len(members),'recovery_inventory_exact':True,'completed_original_identity_request_API_workflow_consistent':True,'all_four_raw_responses_preserved_exact':True,'CPU_seconds_not_exported':True,'personal_current_pages_inspected':10})
print('PASS final scope checks; recovery members',len(members))
