"""Fresh read-only scoped engineering metadata/custody reader; archived programs are never executed."""
from pathlib import Path
import json,hashlib,subprocess,tarfile,difflib,re
R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path('/home/sgusev/work/minlp-theory-speed-20261030');W=B/'baseline-resume-20261031/scip-freeze-publish-queue-20261031';D=R/'report/data/discopt-diagonal-ordinary-route-20261031';I=D/'actual-integration';O=I/'actual-review';N=0
h=lambda b:hashlib.sha256(b).hexdigest();J=lambda p:json.loads(p.read_bytes())
def ck(cond,what):
 global N
 if not cond:raise AssertionError(what)
 N+=1
G=lambda *a:subprocess.check_output(['git','-C',str(R),*a])
ck(h((W/'TASK.md').read_bytes())=='380ec39e8195dfd02b10c53c880e8a58fe80bff7bd7002c74a1b6744c6a36f9d','task authority')
manifest_path=I/'actual-review-inputs.json';manifest_sha=h(manifest_path.read_bytes());ck(manifest_sha=='78f843228c4c4af8b68248b793196a64a209e3624b7a39c865152ca7c52d652c','actual input hash')
manifest=J(manifest_path)
for p,d in manifest['files'].items():
 raw=(R/p).read_bytes();ck(h(raw)==d['sha256'] and len(raw)==d['bytes'],p)
ck(G('rev-parse','HEAD').decode().strip()=='c1f51f5990ca236974bbd0cab77f0d06fae95169','merged main parent')
ck(G('branch','--show-current').decode().strip()=='report/discopt-ordinary-route-20261031','separate actual topic')
root=R/'report/data/scip-b4-actual-freeze-20261031/ROOT-discopt-report-decision.json';ck(h(root.read_bytes())=='7972c619e6927d72a8e6c4758ae8616b8d7c5adc7841c845e82dc11724e4456c','ROOT exact3af decision')
rootj=J(root);ck(rootj['source']=='3af5f78725ad300f6a569a054a960e03374d55cd' and rootj['practical_baseline_broader_activation_DATA_performance'] is False and rootj['solver_PR_merge'] is False,'ROOT bounded scope')
proposal=J(I/'proposal-publication-files.json');ck(h((I/'proposal-publication-files.json').read_bytes())=='e3c0f0f02381eeafb4e45567afd3faf478ec2fc329381ee73604a1e1147b78d5','proposal hash');ck(len(proposal['files'])==16,'16 explicit targets')
component='report/chapters/engineering/discopt-diagonal-ordinary-route/component.tex'
allowed={x['target'] for x in proposal['files']}|{'report/engineering.pdf'}
for x in proposal['files']:
 if x['target']!=component:ck(h((R/x['target']).read_bytes())==x['postimage_sha256'],x['target']+' frozen postimage')
 for action in ['check','apply']:
  rc=J(I/f'guarded-{action}-receipt.json');ck(rc['status']=='PASS' and rc['files']==proposal['files'] and rc['publication_manifest_sha256']==h((I/'proposal-publication-files.json').read_bytes()),'guard receipt '+action)
  ck(rc['preserved_current_state']['HEAD']=='c1f51f5990ca236974bbd0cab77f0d06fae95169','serialized base '+action)
old=G('show','HEAD:report/engineering.tex');new=(R/'report/engineering.tex').read_bytes();diff=''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),fromfile='merged-main',tofile='actual-engineering'));(O/'engineering-owner.diff').write_text(diff)
ck([l for l in diff.splitlines() if l.startswith('+') and not l.startswith('+++')]==['+\\input{chapters/engineering/discopt-diagonal-ordinary-route/component}','+'],'engineering single insertion')
oldc=(I/'proposal-component.tex').read_text();newc=(R/component).read_text();cdiff=''.join(difflib.unified_diff(oldc.splitlines(True),newc.splitlines(True),fromfile='proposal-component',tofile='actual-component'));(O/'component-owner.diff').write_text(cdiff);ck(len(oldc.split('\n\n'))==len(newc.split('\n\n')) and sum(a!=b for a,b in zip(oldc.split('\n\n'),newc.split('\n\n')))==2,'two owning paragraphs only')
body=R/'report/chapters/engineering/discopt-diagonal-ordinary-route/body.tex';ck(h(body.read_bytes())=='f245fabd8f6a0fcca020866cfcdbaedefe0c51f062a851d5647540a67a081879','scientific leaf exact')
mp=J(D/'archive-manifest.json');ck(h((D/'evidence.tar.gz').read_bytes())==mp['archive']['sha256'],'archive digest')
source_member_map={};selected={}
with tarfile.open(D/'evidence.tar.gz') as t:
 members=t.getmembers();ck(len(members)==135,'135 archive members');ck(all(x.isfile() and '..' not in Path(x.name).parts and not Path(x.name).is_absolute() for x in members),'archive member safe regular files')
 ck(len(set(x.name for x in members))==135,'distinct members')
 for x in mp['records']:
  member=x['archive_member']
  if member is not None:
   raw=t.extractfile(member).read();ck(h(raw)==x['sha256'] and len(raw)==x['bytes'],'archive '+member);source_member_map[x['original_path']]=member
 originals=json.loads(t.extractfile('packet/manifest.json').read());ck(len(originals['files'])==124,'124 original manifest records');embedded=0;external=0
 for name,d in originals['files'].items():
  member='packet/'+name
  if member in t.getnames():raw=t.extractfile(member).read();ck(h(raw)==d['sha256'] and len(raw)==d['bytes'],'original '+name);embedded+=1
  else:ck(name.endswith('.whl'),'only wheels external');external+=1
 ck((embedded,external)==(119,5),'119 light plus5 wheel records')
 ck(t.extractfile('packet/report-ready.tex').read()==body.read_bytes(),'exact original author leaf')
 for name in ['packet/ready.json','packet/tests.json','packet/runtime.json','packet/worker-result.json','packet/ordinary-calls.json','packet/reviews/one/receipt-final.json','packet/reviews/two/receipt-final.json','packet/source-bindings.json']:
  selected[name]={'sha256':h(t.extractfile(name).read()),'data':json.loads(t.extractfile(name).read())}
 ready=selected['packet/ready.json']['data'];runtime=selected['packet/runtime.json']['data'];tests=selected['packet/tests.json']['data'];calls=selected['packet/ordinary-calls.json']['data'];worker=selected['packet/worker-result.json']['data']
 ck(ready['head']==rootj['source'] and ready['base']=='9e4d22bcdd1c648d7bb2615b84567f502d50edd0','source head/base');ck(all(ready[x] is False for x in ['full_corpus_activation_ready','practical_baseline_ready','DATA_qualified','performance_qualified']),'wider gates false')
 for x in ready['reviews']:
  member=source_member_map[x['path']];raw=t.extractfile(member).read();rc=json.loads(raw);ck(h(raw)==x['sha256'] and rc['head']==ready['head'] and rc['verdict']=='SOURCE PASS','two genuine final SOURCE receipts')
 ck((tests['focused_union']['passed'],tests['final_affected']['passed'],tests['rust']['passed'])==(75,1,28),'retained finite test counts');ck(tests['focused_union']['head']=='0a0b174dc94380ba8301ece956c338e89048e0a4','75 at original qualified checkpoint')
 ck(len(calls)==15 and sum(x['actual_model_calls'] for x in calls)==14 and all(x['solver_limit']<=10 and x['wall_limit']<=20 for x in calls),'ordinary recorded invocations/calls/budgets')
 ck(worker=={'status':'optimal','milp_concurrent_cross':'0','discopt_version':'0.9.1.dev0','load_time':0.002055549994111061,'solver_time':0.5297848450136371,'objective':-6.0,'bound':-6.0,'nodes':1.0},'exact worker scalar tuple')
 ck(h(t.extractfile('packet/runtime.json').read())==ready['runtime_sha256'],'runtime descriptor digest');ck(len(runtime['python_files'])==382 and len(runtime['build_source_inputs'])==107,'runtime recorded382/107 counts');ck(len(json.loads(t.extractfile('packet/installed-inventory.json').read()))==4419,'4419 inventory records')
 binding=selected['packet/source-bindings.json']['data'];ck(binding['head']==ready['head'] and len(binding['files'])==9,'nine exact changed Git source bindings')
 for x in binding['files']:
  member='git-source/'+x['git_path'];raw=t.extractfile(member).read();ck(h(raw)==x['sha256'] and len(raw)==x['bytes'],'Git archive blob '+x['git_path']);actual=subprocess.check_output(['git','-C',binding['workspace'],'show',ready['head']+':'+x['git_path']]);ck(actual==raw,'immutable final Git blob '+x['git_path'])
bin=J(D/'binary-inventory.json');heavy=[bin['native_test_executable'],bin['final_runtime_native'],*bin['wheel_files']]
ck(len(heavy)==7,'seven heavy bindings')
for x in heavy:
 raw=Path(x['path']).read_bytes();ck(h(raw)==x['sha256'] and len(raw)==x['bytes'],'external heavy '+x['path'])
ck(h((D/'installed-inventory.json').read_bytes())==h(tarfile.open(D/'evidence.tar.gz').extractfile('packet/installed-inventory.json').read()),'full installed inventory exact copy')
protect=J(B/'preserved-worktree.json')['files'];staged=set(G('diff','--cached','--name-only').decode().splitlines());ck(not set(protect)&staged,'protected unstaged');ck(not staged,'all index unstaged at review')
for p,sha in protect.items():ck(h((R/p).read_bytes())==sha,'protected '+p)
for p in G('diff','--name-only','HEAD').decode().splitlines():ck(p in allowed or p in protect,'only permitted tracked delta '+p)
context=J(W.parent/'discopt-followup-parallel-20261031/report/engineering-context-bindings.json')['files'];unchanged_history=0
for p,d in context.items():
 if p!='report/engineering.tex':ck(h((R/p).read_bytes())==d['sha256'],'old engineering history '+p);unchanged_history+=1
pres=J(I/'preservation-check.json')
for p,sha in pres['preserved_current_main_self_registry_pin'].items():ck(h((R/p).read_bytes())==sha and h(G('show','HEAD:'+p))==sha,'merged main preserved '+p)
first=J(R/'report/data/scip-b4-actual-freeze-20261031/final-publication-files.json')
for p,d in first['files'].items():ck(h((R/p).read_bytes())==d['sha256'],'merged freeze payload '+p)
ck(h((R/first['also_publish_this_manifest']).read_bytes())==h(G('show','HEAD:'+first['also_publish_this_manifest'])),'freeze publication manifest preserved')
ck(h((R/'report/engineering.pdf').read_bytes())=='cbd86ffcd78cda43700ecd188a593b6cc3e52fcd4dfd4729051bdc885fe926c8','actual engineering PDF')
info=subprocess.check_output(['pdfinfo',str(R/'report/engineering.pdf')]).decode();ck(any(line.split()==['Pages:','143'] for line in info.splitlines()),'143 actual PDF pages')
val=J(I/'engineering-build-validation.json');ck(val['status']=='PASS' and val['passes']==3 and not val['warnings'] and val['PDF_sha256']==h((R/'report/engineering.pdf').read_bytes()),'three-pass clean actual build record')
# Independent affected-page extraction; no whole-report audit or metric replay.
page_ids=[2,3,4,5,75,76,77,78,79];parts=[]
for page in page_ids:parts.append(f'PDF PAGE {page}\n'+subprocess.check_output(['pdftotext','-f',str(page),'-l',str(page),'-layout',str(R/'report/engineering.pdf'),'-']).decode())
(O/'affected-final-text.txt').write_text('\n'.join(parts))
for p,d in manifest['files'].items():ck(h((R/p).read_bytes())==d['sha256'],'unchanged input after review '+p)
(O/'selected-packet-facts.json').write_text(json.dumps(selected,indent=2)+'\n')
result={'status':'PASS','checks':N,'input_manifest_sha256':manifest_sha,'PDF_sha256':h((R/'report/engineering.pdf').read_bytes()),'PDF_pages':143,'archive_members':135,'original_manifest_records':124,'embedded_original_payloads':119,'external_original_wheel_records':5,'external_heavy_exact':7,'old_engineering_history_exact':unchanged_history,'previous_freeze_payloads_exact':len(first['files']),'protected_exact_unstaged':len(protect),'new_SOURCE_DATA_votes':0,'new_solver_native_Model_test_build_calls':0,'readback_pages':page_ids,'saved_programs_executed':False,'findings':[]}
(O/'checks.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
