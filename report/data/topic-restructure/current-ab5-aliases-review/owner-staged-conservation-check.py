from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess,io,csv,re
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';Q=R/'data/topic-restructure/current-ab5-aliases-review';E='report/data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/decision-evidence'
def git(*args):return subprocess.check_output(['git',*args],cwd=W)
def blob(p):return git('show',':'+p)
def h(b):return hashlib.sha256(b).hexdigest()
parent=git('rev-parse','HEAD').decode().strip();assert parent=='5cac56289d03ba563317a7fb859d3fe9debd89c6'
oldm=json.loads(git('show','HEAD:report/data/campaign-decisions/measured-decisions.json'));m=json.loads(blob('report/data/campaign-decisions/measured-decisions.json'));assert len(m)==42 and m[:41]==oldm;r=m[-1]
assert r['feature']=='scip-binary-aliases' and r['source_epoch']=='scip-corrected-ab5d7f0d' and r['accepted_recommendation']==r['numerical_default']=='off' and not r['judgment_override']
assert r['runs']==['40809990538','40779254550'] and r['affected']['instances']==57
assert h(blob(r['root_receipt']))=='d9746931bb2c44e140cd06104c264cc6260ca7e302c4cbb744566bbdadcd8ce2';assert h(blob(r['accepted_packet']))=='9b41ece7f578efe76e11a6fb5ced1f2352f9060df327f8fe80308e561bfc5833';root=json.loads(blob(r['root_receipt']))
assert root['full']==r['full'] and root['prospective_cohort']['metrics']==r['affected'] and root['current_AB5_self_noise']['original57']==r['self_comparison_affected'] and root['current_AB5_self_noise']['full']==r['self_comparison_full'];assert root['paired_limit_quality']==r['paired_limit_quality'] and root['adverse_retention']==r['adverse_retention']
selected={f['id'] for t in json.loads(blob('report/data/campaign-execution/topic-map.json'))['topics'] if t['document']=='main' for f in t['features']};latest={x['feature']:x for x in m if x['feature'] in selected};assert len(latest)==37 and sum(x['accepted_recommendation']=='on' for x in latest.values())==15;assert sum(x['solver']=='scip' and x['baseline']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b' for x in latest.values())==11
oldcsv=git('show','HEAD:report/decisions.csv');newcsv=blob('report/decisions.csv');assert newcsv.startswith(oldcsv) and newcsv[len(oldcsv):].count(b'\n')==1;rows=list(csv.DictReader(io.StringIO(newcsv.decode())));assert len(rows)==50 and rows[-1]['name']=='binary-aliases' and rows[-1]['outcome']=='off';assert sum(x['kind']=='baseline' for x in rows)==6
src=json.loads(blob('report/data/campaign-execution/current-source-chapters.json'));methods=sorted({x[k] for x in src['features'] if x.get('document')=='main' for k in ['implementation','theory']});assert len(methods)==65
for p in methods:
 if p!='report/features/scip-binary-aliases.tex':assert blob(p)==git('show','HEAD:'+p),p
 else:
  s=blob(p).decode();delta=json.loads(blob('report/data/topic-restructure/current-ab5-aliases-review/implementation-metadata-delta.json'))
  for x in reversed(delta['replacements']):assert s.count(x['after'])==1;s=s.replace(x['after'],x['before'])
  assert s.encode()==git('show','HEAD:'+p)
for p in git('ls-tree','-r','--name-only','HEAD','report/baselines/repairs').decode().splitlines():assert blob(p)==git('show','HEAD:'+p),p
for p in ['PROTOCOL.md','report/heuristics.pdf','report/chapters/baseline-correctness.tex','report/chapters/scip-baseline-frozen-self.tex','report/chapters/discopt-control1.tex','report/chapters/discopt-control2.tex']:
 if p=='PROTOCOL.md':
  d=json.loads(blob('report/data/topic-restructure/current-ab5-aliases-review/protocol-delta.json'));v=blob(p).decode()
  for item in reversed(d['replacements']):assert v.count(item['after'])==1;v=v.replace(item['after'],item['before'])
  assert v.encode()==git('show','HEAD:'+p)
 elif p in git('ls-tree','-r','--name-only','HEAD',p).decode().splitlines():assert blob(p)==git('show','HEAD:'+p),p
bindings=0
for x in src['features']:
 for k in ['chapter','implementation','theory','results','discussion','provenance']:
  if x.get(k) and x.get(k+'_sha256'):assert h(blob(x[k]))==x[k+'_sha256'],(x['feature'],k);bindings+=1
for p,exp in json.loads(blob(E+'/checklist.json'))['output_hash_manifest'].items():
 name=Path(p).name;b=blob(E+'/'+name)
 if name in ['results.tex','quality.tex']:
  v=b.decode();d=json.loads(blob('report/data/topic-restructure/current-ab5-aliases-review/owner-layout-delta.json'))
  for f in [x for x in d['files'] if x['path'].endswith('/'+name)]:
   for item in reversed(f['replacements']):assert v.count(item['after'])==1;v=v.replace(item['after'],item['before'])
  assert h(v.encode())==exp and blob(E+'/authority/frozen-external-'+name)==v.encode()
 else:assert h(b)==exp,p
for original,x in json.loads(blob(E+'/retained-input-map.json')).items():assert h(blob(x['retained']))==x['sha256'],original
codebase='report/data/topic-restructure/current-ab5-boolean-review/selector-code-review';manifest=json.loads(blob(codebase+'/manifest.json'))
for rel,exp in manifest['sha256'].items():
 if rel.startswith('report/'):assert h(blob(rel))==exp,rel
assert h(blob(codebase+'/review.json'))=='540f23f1f77cf2dacd0ae71a0739cd29436988546b1c6d302e05221a87b1b254'
for n in ['checkpoint-validation.json','workflow-status.json']:
 d=json.loads(blob('report/data/campaign-execution/'+n));assert d['accepted_on']==15 and d['accepted_off']==22 and d['historical_master_performance_records']==42 and d['total_ledger_rows']==50;assert d['corrected_baseline_frozen'] and d['frozen_self_comparison_run']==40779254550;assert d['historical_scip_recommendations_pending_validation']==11 and d['current_AB5_recommendations']==4 and d['remaining_benchmark_job_plan']['total']==18
cp=json.loads(blob('report/data/campaign-execution/checkpoint-validation.json'));assert cp['pdf_pages']==542 and cp['pdf_sha256']==h(blob('report/main.pdf'));assert cp['protocol_sha256']==h(blob('PROTOCOL.md'));assert r['threshold_only_outcome_without_loss_condition']=='on' and not r['loss_explanation_condition_satisfied']
changed=git('diff','--cached','--name-only').decode().splitlines();assert not any('/declaration/' in p for p in changed)
for p in changed:
 if p.startswith('report/data/scip-corrected-'):assert p.startswith('report/data/scip-corrected-ab5d7f0d/scip-binary-aliases/40809990538/') or p.startswith(E+'/'),p
wc=subprocess.run(['git','diff','--cached','--check'],cwd=W,stdout=subprocess.PIPE,text=True).stdout;allowed=[];unexpected=[]
for line in wc.splitlines():
 mat=re.match(r'([^:]+):(\d+): (.+)',line)
 if not mat:continue
 p,n,reason=mat.groups();b=blob(p);ok='/authority/' in p or (p.endswith('instances.csv') and b'\r\n' in b) or (p.endswith('report.md') and '/40809990538/' in p)
 (allowed if ok else unexpected).append([p,int(n),reason])
assert not unexpected,unexpected
out={'result':'PASS','checked_utc':datetime.now(timezone.utc).isoformat(),'parent':parent,'scope':'Exact staged source-specific aliases event, saved data, metadata, selector identity, source bindings, PDF and historical prefixes. No raw/source/kernel/proof or solver test replay.','master_records':42,'prior41_records_exact':True,'ledger_rows':50,'prior49_rows_bytes_exact':True,'main_latest_recommendations':37,'on':15,'off':22,'historical_scip_pending':11,'current_AB5':{'on':3,'off':1},'methods':{'substantive_unchanged':65,'literal_exact':64,'one_reversible_header_qualification_metadata_delta':True},'baseline_and_archive_unchanged':True,'source_bindings':bindings,'old_roots_preserved':True,'selector_frozen_code_tests_exact':True,'pdf_pages':542,'pdf_sha256':cp['pdf_sha256'],'coordinator_paths_excluded':True,'staged_paths':len(changed),'immutable_whitespace_notices':{'count':len(allowed),'files':sorted({x[0] for x in allowed})}}
(Q/'owner-staged-conservation-review.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k] for k in ['result','master_records','ledger_rows','main_latest_recommendations','source_bindings','pdf_pages','staged_paths']}))
