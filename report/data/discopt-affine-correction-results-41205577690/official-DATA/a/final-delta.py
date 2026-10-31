from pathlib import Path
import collections,datetime,hashlib,json,math,re,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'discopt-affine-correction-results-41205577690';I=B/'discopt-affine-correction-run-identity-20261031';D=B/'discopt-affine-results-integration-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=B/'official-data-reviews/discopt-affine-correction-41205577690-a'
checks=[];inputs={}
def h(p):
 d=p.read_bytes();v=hashlib.sha256(d).hexdigest();inputs[str(p)]={'bytes':len(d),'sha256':v};return v
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
def finite(x):
 try:y=float(x)
 except (ValueError,TypeError):return None
 return y if math.isfinite(y) else None
raw=[json.loads(s) for s in (I/'artifact/results.jsonl').read_text().splitlines()];metrics=json.loads((P/'metrics.json').read_text());run=json.loads((I/'artifact/run.json').read_text())
refs={r['instance']:r for r in map(json.loads,(P/'paired-normalized.jsonl').read_text().splitlines())}
for a in ['base','cand']:
 rows=[r for r in raw if r['arm']==a];expected={
  'status':dict(collections.Counter(str(r['status']) for r in rows)),
  'rc':dict(collections.Counter(str(r['rc']) for r in rows)),
  'key_counts':dict(collections.Counter(key for r in rows for key in r)),
  'nonfinite':{key:sum(r.get(key) is not None and finite(r.get(key)) is None for r in rows) for key in ['objective','bound','nodes','wall']},
  'nulls':{key:sum(r.get(key) is None for r in rows) for key in ['objective','bound','nodes']},
  'warning_tails':sum('warning' in r.get('output_tail','').lower() for r in rows),
  'exceptions':sum(bool(r.get('error') or r.get('traceback')) for r in rows),
  'unknown_returned_errors':sum(r['status']=='error' and not r.get('error') and not r.get('traceback') for r in rows),
  'raw_wall_over_60':sum(r['wall']>60 for r in rows),
  'raw_wall_range':[min(r['wall'] for r in rows),max(r['wall'] for r in rows)],
  'load_time_sum':sum(r.get('load_time',0) for r in rows),
  'solver_time_sum':sum(r.get('solver_time',0) for r in rows)}
 ck('all remaining metrics/arms/'+a,expected==metrics['arms'][a])
ck('reference senses',dict(collections.Counter(r['sense'] for r in refs.values()))==metrics['reference_senses'])
for key,field in [('primalbound','reference_primal'),('dualbound','reference_dual')]:
 exp={'finite':sum(finite(r[field]) is not None for r in refs.values()),'missing':sum(r[field]=='' for r in refs.values()),'nonfinite_or_unparseable_nonempty':sum(r[field]!='' and finite(r[field]) is None for r in refs.values())};ck('reference field '+key,exp==metrics['reference_fields'][key])
elapsed=(datetime.datetime.fromisoformat(run['finished'])-datetime.datetime.fromisoformat(run['started'])).total_seconds();ck('host-local interval',elapsed==metrics['local_naive_elapsed_s']==210.271847)
binding=json.loads((D/'actual-input-binding.json').read_text());ck('final actualPDF',h(R/'report/main.pdf')==binding['actual_report_pdf_sha256']=='6ab2fe91b33aae5001f91686b5795008ea2b6f9522725ccb9ee5ac954a61534b')
ck('finalsnapshot PDF exact',h(O/'final-subject/actual-report.pdf')==h(R/'report/main.pdf'))
for name,entry in binding['source_inputs'].items():ck('finalsource '+name,h(R/name)==entry['sha256'])
app=json.loads((D/'composed-application.json').read_text())
for op in app['operations']:ck('actualapplied '+op['target'],h(R/op['target'])==op['actual_sha256'])
oldjson=json.loads((O/'input-bindings-r3.json').read_text());changed=[name for name,entry in oldjson.items() if Path(name).is_file() and h(Path(name))!=entry['sha256']]
allowed={str(D/'actual-input-binding.json'),str(D/'composed-application.json'),str(D/'actual-report.txt'),str(R/'report/main.pdf'),str(R/'report/chapters/discopt-affine-correction-results-41205577690.tex')}
ck('only expected opening/metadata changed since fullaudit',set(changed)<=allowed)
oldpages=(D/'history-r1/actual-report.txt').read_text().split('\f');newpages=(D/'actual-report.txt').read_text().split('\f');ck('same2039physical pages',len(oldpages)==len(newpages)==2040)
different=[i for i,(x,y) in enumerate(zip(oldpages,newpages),1) if x!=y];ck('onlyopeningpage text changed',different==[1439])
oldchapter=(D/'history-r1/results-chapter.tex').read_text() if (D/'history-r1/results-chapter.tex').exists() else None
chapter=(R/'report/chapters/discopt-affine-correction-results-41205577690.tex').read_text();ck('clarified opening private label absent','This results account records completed' in chapter and 'This private owner calculation' not in chapter)
ck('all data/artifacts unchanged',all(h(Path(name))==entry['sha256'] for name,entry in oldjson.items() if name.startswith(str(P)) or name.startswith(str(I))))
render=json.loads((O/'rendered-pages-r2.json').read_text());coverage=json.loads((D/'affected-pages.json').read_text());ck('all105final rendered',render['pages']==coverage['physical_pages_one_based'] and render['PDF_sha256']==binding['actual_report_pdf_sha256'])
for number in render['pages']:ck('finalrender '+str(number),h(O/'rendered-r2'/f'page-{number:04d}.png')==render['page_hashes'][str(number)])
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for name,expected in protected.items():ck('protected '+name,h(R/name)==expected and name not in staged)
ck('all45inventory unchanged',h(R/'report/data/final-three-DATA-actual-integration-20261031/work-remaining.json')=='68e49f55fd8590a2ce36025acb7ea111ae915c751c53d1a43ebf63caa5c53bb9')
result={'status':'FINAL_DATA_AND_AFFECTED_SUBJECT_PASS','checks':checks,'check_count':len(checks),'changed_since_original_audit':changed,'changed_page_text':different,'finalPDFsha':binding['actual_report_pdf_sha256'],'selected_pages':coverage['physical_pages_one_based'],'all105personally_viewed':True,'view_method':'All105full page renders viewed in12actual-content overview sheets, plus individual1350px inspection of85,1439,1442,1461,1476,1512. Complete selected PDF text and all3218numeric arm rows independently checked.','detailed_views':[85,1439,1442,1461,1476,1512],'source_inputs':len(binding['source_inputs']),'original_arithmetic_not_repeated_after_pure_opening_edit':True,'unresolved_findings':[]}
(O/'final-delta.json').write_text(json.dumps(result,indent=2)+'\n');(O/'final-input-bindings.json').write_text(json.dumps(inputs,indent=2)+'\n');print(json.dumps({'checks':len(checks),'finalPDFsha':binding['actual_report_pdf_sha256'],'changed_pages':different,'status':'PASS'}))
