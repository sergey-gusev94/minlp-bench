from pathlib import Path
import hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'discopt-affine-report-integration-20261031';P=B/'report-discopt-affine-correction-qualified-proposal-20261031';O=B/'discopt-affine-actual-affected-review-20261031'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def ck(name,passed):
 checks.append({'check':name,'pass':bool(passed)})
 assert passed,name
inputs={}
def load(p):
 inputs[str(p)]={'sha256':sha(p),'bytes':p.stat().st_size}
 return json.loads(p.read_text())
binding=load(D/'actual-input-binding.json');affected=load(D/'affected-pages.json');app=load(D/'composed-application.json');privateapp=load(P/'APPLICATION.json')
ck('exact actual PDF',sha(R/'report/main.pdf')=='ffd2836d65ef11af52b533e482e61ca7c64f7973ef4ffa35be765b15b80aadc9'==binding['actual_report_pdf_sha256'])
inputs[str(R/'report/main.pdf')]={'sha256':sha(R/'report/main.pdf'),'bytes':(R/'report/main.pdf').stat().st_size}
ck('1965 pages',binding['actual_report_pages']==1965)
ck('35 affected and5 new',len(affected['physical_pages_one_based'])==35 and len(affected['new_chapter_pages'])==5)
for name,e in binding['source_inputs'].items():
 ck('source '+name,sha(R/name)==e['sha256']);inputs[str(R/name)]=e
ck('873 sources with2 changed and1new',len(binding['source_inputs'])==873 and len(binding['changed_old_inputs'])==2 and binding['new_inputs']==['report/chapters/discopt-affine-correction-qualified.tex'])
for op in app['operations']:
 ck('postimage '+op['target'],sha(R/op['target'])==op['actual_sha256'] and (R/op['target']).stat().st_size==op['bytes'])
for op in privateapp['operations']:
 if op['operation']=='exact_insert':
  old=subprocess.check_output(['git','-C',str(R),'show',app['parent_HEAD']+':'+op['target']]);anchor=op['anchor_utf8'].encode();add=op['addition_utf8'].encode()
  ck('preimage '+op['target'],hashlib.sha256(old).hexdigest()==op['preimage_sha256'])
  ck('exact single insertion '+op['target'],old.count(anchor)==1 and (R/op['target']).read_bytes()==old.replace(anchor,add+anchor if op['insert_before'] else anchor+add))
private=(P/'proposed/report/chapters/discopt-affine-correction-qualified.tex').read_text();actual=(R/'report/chapters/discopt-affine-correction-qualified.tex').read_text()
old='ROOT retains actual\nintegration, one affected-parts review reusing unchanged reviews, and\npublication. Private component build/readback is not an actual integrated-report\nreview; that readiness flag remains false.\n';new='Publication uses the existing source reviews and one review of the changed\nand affected report content. The accompanying ROOT integration record\ndistinguishes private component preparation from actual report review.\n'
ck('only neutral readiness adaptation',private.count(old)==1 and actual==private.replace(old,new))
protected=load(B/'preserved-worktree.json')['files'];ck('476protected',len(protected)==476)
for name,h in protected.items():ck('protected '+name,sha(R/name)==h)
staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))-{''};ck('all protected UNSTAGED',not(staged&set(protected)))
changes=set(subprocess.check_output(['git','-C',str(R),'diff','--name-only','-z']).decode().split('\0'))-{''};ck('only authorized oldfiles changed',changes<=set(protected)|{x['target'] for x in app['operations']}|{'report/main.pdf'})
snap=load(R/'report/data/final-three-DATA-actual-integration-20261031/work-remaining.json');ck('45reviewed',len(snap['families'])==45 and all(x['full_report_theory_packet'] for x in snap['families']))
ck('90slots7OFF83other', [snap['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,83,0])
ck('seven existing admissions',len(snap['accepted_first_admissions'])==7)
for name in ['ROOT-source-acceptance.json','dispatch-inputs.json','dispatch-receipt.json','dispatch-accepted.json']:
 load(B/'discopt-affine-correction-dispatch-20261031'/name)
for p in [B/'discopt-affine-correction-dispatch-20261031/independent-source/review.md',B/'discopt-affine-correction-dispatch-20261031/independent-source/FINAL-RECEIPT.json',B/'discopt-affine-correction-dispatch-20261031/independent-harness/report.md',B/'discopt-affine-correction-dispatch-20261031/independent-harness/receipt.json',P/'PORTABILITY.md',P/'INCIDENTS.md']:
 inputs[str(p)]={'sha256':sha(p),'bytes':p.stat().st_size}
log=(D/'actual-report.log').read_text();ck('no criticaldiagnostics',not any(t in log for t in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character']))
(O/'audit-result.json').write_text(json.dumps({'status':'PASS','checks':checks,'count':len(checks)},indent=2)+'\n');(O/'input-bindings.json').write_text(json.dumps(inputs,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'inputs':len(inputs),'status':'PASS'}))
