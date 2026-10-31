from pathlib import Path
import json,hashlib,subprocess,shutil,re,collections
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt08-dc01-integration-20261031';A=B/'bt08-dc01-actual-review-20261031';P=B/'report-bt08-dc01-proposal-20261031';F=B/'bt08-dc01-root-preflight-20261031/independent';N=R/'report/data/bt08-dc01-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def check(ok,label):
 checks.append({'check':label,'passed':bool(ok)})
 if not ok:raise AssertionError(label)
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
def git(*args):return subprocess.check_output(['git','-C',str(R),*args])
check(h(B/'bt08-dc01-actual-review-task-20261031/TASK.md')=='6871e5b35b0697bad2bd4e85c0b3c5c653cada8c262c5cc65ac027386cfcf631','task hash')
shutil.copy2(B/'bt08-dc01-actual-review-task-20261031/TASK.md',A/'inputs/TASK.md')
check(h(D/'actual-report.pdf')=='fe2d4433938c786f7dbbfcc565e3275652f78ae01b76be488e6be0bcf8eefff3','frozen PDF');check(h(R/'report/main.pdf')==h(D/'actual-report.pdf'),'actual PDF')
binding=json.loads((D/'actual-input-binding.json').read_text());entry=json.loads((D/'entry.json').read_text());app=json.loads((D/'composed-application.json').read_text());pages=json.loads((D/'affected-pages.json').read_text())
for f in ['actual-input-binding.json','composed-application.json','entry.json','affected-pages.json','ROOT-history-disposition.md'] :shutil.copy2(D/f,A/'inputs'/f)
check(len(binding['source_inputs'])==851,'851 inputs');check(len(entry['old_source_inputs'])==846,'846 prior inputs')
for f,x in binding['source_inputs'].items():check((R/f).stat().st_size==x['bytes'] and h(R/f)==x['sha256'],'current input '+f)
changed=[]
for f,x in entry['old_source_inputs'].items():
 check(f in binding['source_inputs'],'prior retained '+f)
 if x['sha256']!=binding['source_inputs'][f]['sha256']:changed.append(f)
check(len(changed)==7,'seven changed prior');check(len(set(binding['source_inputs'])-set(entry['old_source_inputs']))==5,'five new actual source inputs')
check(len(app['operations'])==454,'454 operations');check(h(D/'composed-application.json')==binding['composed_application_sha256'],'composed app binding')
for op in app['operations']:check((R/op['target']).stat().st_size==op['bytes'] and h(R/op['target'])==op['sha256'],'postimage '+op['target'])
changed_ops=[op['target'] for op in app['operations'] if op.get('before_sha256')]
(A/'changed-source.diff').write_bytes(git('diff','--',*changed_ops))
for p in changed_ops:
 check(hashlib.sha256(git('show','HEAD:'+p)).hexdigest()==next(x['before_sha256'] for x in app['operations'] if x['target']==p),'HEAD preimage '+p)
for f,sha,n in [('bt08','b007115ec8d75c63a6eadb5c35cd2cc0ac5dd28d120a06c6c31e2e255929fdc6',42613),('dc01','9e3e64d41d1099287a1db4d8f88ae299a67c85720f4c83261dd888aef986e459',35346)]:
 body=R/f'report/data/bt08-dc01-proposal-20261031/normalization/{f}/body.tex';check(h(body)==sha and body.stat().st_size==n,f+' exact body');shutil.copy2(body,A/'inputs'/f'{f}-body.tex')
 t=body.read_text();check(not re.search(r'\\(?:eqref|ref|pageref)\{',t),f+' no body refs');check(len(re.findall(r'\\label\{',t))==(13 if f=='bt08' else 14),f+' label count')
for f in ['bt08-dc01-bt08.tex','bt08-dc01-dc01.tex']:
 p=R/'report/chapters'/f;shutil.copy2(p,A/'inputs'/f)
 t=p.read_text();check('DEFERRED' in t and 'ready\_for\_code=false' in t or 'ready_for_code=false' in t,f+' deferral explicit')
rootleaf=R/'report/chapters/evidence/root-bt08-dc01-adoption-20261031.tex';shutil.copy2(rootleaf,A/'inputs/root-adoption.tex')
work=json.loads((N/'work-remaining.json').read_text());old=json.loads((R/'report/data/im09-ot03-actual-integration-20261031/work-remaining.json').read_text());shutil.copy2(N/'work-remaining.json',A/'inputs/work-remaining.json')
check(work['counts']['inventory_families']==45 and work['counts']['completed_report_theory_packets']==38 and work['counts']['remaining_family_theory_source_packets']==7,'current 38/7');check(work['counts']['conditional_first_port_slots']==90,'90 slots')
check([x['family'] for x in work['families']]==[x['family'] for x in old['families']],'family order unchanged')
for x,y in zip(work['families'],old['families']):
 if x['family'] not in ['BT08','DC01']:check(x==y,'other family exact '+x['family'])
check(work['accepted_first_admissions']==old['accepted_first_admissions'],'seven admissions unchanged');check(len(work['accepted_first_admissions'])==7,'seven admissions')
check(work['counts']['accepted_measured_ports']==7 and work['counts']['authorized_unmeasured_investigations']==0 and work['counts']['other_unmeasured_ports_in_reviewed_families']==69 and work['counts']['port_slots_in_remaining_families']==14,'slot partition')
check(work['counts']['per_solver']['discopt']=={'accepted_measured_OFF':4,'separate_authorized_investigation_without_accepted_measurement':0,'reviewed_family_without_accepted_measurement':34,'family_theory_source_packet_not_completed_here':7},'Discopt partition')
check(work['counts']['per_solver']['scip']=={'accepted_measured_OFF':3,'separate_authorized_investigation_without_accepted_measurement':0,'reviewed_family_without_accepted_measurement':35,'family_theory_source_packet_not_completed_here':7},'SCIP partition')
check(work['measured_metadata_unchanged']==old['measured_metadata_unchanged'],'measured metadata unchanged');check(work['both_feature_comparison_holds_retained'] is True,'holds remain')
check(git('rev-parse','HEAD').decode().strip()=='b458640466936c2764738b2d2366c9ae372c155a','published parent')
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(x.decode() for x in git('diff','--cached','--name-only','-z').split(b'\0') if x)
for f,x in prot.items():check(h(R/f)==x and f not in staged,'protected exactUNSTAGED '+f)
check(len(prot)==476,'476 protected')
log=(D/'actual-report.log').read_text();check(not re.search(r'Overfull \\[hv]box|Undefined control sequence|LaTeX Error|There were undefined references|multiply defined|Missing character:',log),'critical TeX diagnostics clear')
check(pages['count']==68 and len(pages['physical_pages_one_based'])==68,'68 affected pages')
for p in pages['physical_pages_one_based']:
 src=D/'actual-readback'/f'page-{p:04d}.txt';shutil.copy2(src,A/'text'/src.name)
check(set(range(1277,1296))<=set(pages['physical_pages_one_based']),'all 19 new pages selected')
info=subprocess.check_output(['pdfinfo',str(D/'actual-report.pdf')]).decode();check('Pages:           1794' in info,'1794 physical pages');(A/'pdfinfo.txt').write_text(info)
for x in [P/'ready.json',P/'SEAL.json',P/'MANIFEST.json',F/'receipt.json',F/'SEAL.json']:
 if x.exists():shutil.copy2(x,A/'inputs'/('proposal-' if x.parent==P else 'preflight-')/x.name) if False else None
summary={'status':'PASS','total':len(checks),'checks':checks,'frozen_PDF_sha256':h(D/'actual-report.pdf'),'binding_sha256':h(D/'actual-input-binding.json'),'composed_application_sha256':h(D/'composed-application.json'),'selected_pages':pages['physical_pages_one_based'],'changed_prior_sources':changed,'changed_ops':changed_ops}
dump(A/'metadata-checks.json',summary);print(json.dumps({k:v for k,v in summary.items() if k not in ['checks','selected_pages','changed_ops']}))
