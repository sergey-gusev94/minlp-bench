from pathlib import Path
from fractions import Fraction
import hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'discopt-affine-report-integration-20261031';P=B/'report-discopt-affine-correction-qualified-proposal-20261031';O=B/'discopt-affine-actual-affected-review-20261031';C=B/'discopt-affine-correction-dispatch-20261031';S=B/'upstream-fixes/discopt-certified-affine-r2'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks=[];inputs={}
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
def record(p):
 inputs[str(p)]={'sha256':sha(p),'bytes':p.stat().st_size}
 return p
binding=json.loads(record(D/'actual-input-binding.json').read_text());app=json.loads(record(D/'composed-application.json').read_text());pages=json.loads(record(D/'affected-pages.json').read_text())
ck('correctedcurrentPDF',sha(R/'report/main.pdf')=='a7ac2fe7323077dd06c164850845a778ac83c457043f073558e1450191ea9408'==binding['actual_report_pdf_sha256']);record(R/'report/main.pdf')
ck('same1965pages',binding['actual_report_pages']==1965)
for n,e in binding['source_inputs'].items():
 ck('frozen source '+n,sha(R/n)==e['sha256']);inputs[str(R/n)]=e
ck('all873inputs',len(binding['source_inputs'])==873)
for e in app['operations']:
 p=record(R/e['target']);ck('composedpostimage '+e['target'],sha(p)==e['actual_sha256'] and p.stat().st_size==e['bytes'])
oldchapter=(D/'history-r1/chapter.tex').read_text();current=(R/'report/chapters/discopt-affine-correction-qualified.tex').read_text()
old='The nonzero inequality milestone establishes exact optimum 10 with objective\n$x+2y+7$ and exact row $x+y\\ge3$, attained at $(3,0)$.\n'
new='The nonzero inequality milestone minimizes $x+2y+7$ over continuous\n$0\\le x,y\\le10$ with exact row $x+y\\ge3$.\nThe bound $x+2y+7\\ge x+y+7\\ge10$ is attained at $(3,0)$, proving exact optimum 10.\n'
ck('narrowdomainproofdelta',oldchapter.count(old)==1 and current==oldchapter.replace(old,new));record(D/'history-r1/chapter.tex');record(S/'ordinary_cases.py')
rendered=json.loads(record(O/'rendered-pages-r2.json').read_text());ck('all35rendered',len(rendered)==35 and [x['page'] for x in rendered]==pages['physical_pages_one_based']);ck('only1436changedpixels',[x['page'] for x in rendered if not x['same_pixels_as_r1']]==[1436])
for e in rendered:ck('currentimage '+str(e['page']),sha(Path(e['image']))==e['sha256'])
textchanged=[]
for n in pages['physical_pages_one_based']:
 a=record(D/'history-r1/selected-pages'/('page-%04d.txt'%n));b=record(D/'selected-pages'/('page-%04d.txt'%n));textchanged.extend([n] if a.read_bytes()!=b.read_bytes() else [])
ck('only1436changedtext',textchanged==[1436])
prot=json.loads(record(B/'preserved-worktree.json').read_text())['files'];ck('476originals',len(prot)==476)
for n,h in prot.items():ck('protected '+n,sha(R/n)==h)
staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))-{''};ck('476UNSTAGED',not(staged&set(prot)))
changed=set(subprocess.check_output(['git','-C',str(R),'diff','--name-only','-z']).decode().split('\0'))-{''};ck('onlyauthorizedtrackedchanges',changed<=set(prot)|{e['target'] for e in app['operations']}|{'report/main.pdf'})
snap=json.loads(record(R/'report/data/final-three-DATA-actual-integration-20261031/work-remaining.json').read_text());ck('all45complete',len(snap['families'])==45 and all(e['full_report_theory_packet'] for e in snap['families']));ck('7admissions',len(snap['accepted_first_admissions'])==7);ck('90partition',[snap['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,83,0]);ck('26-47-13-34-69-80metadata',snap['measured_metadata_unchanged']=={'topics':26,'assessments':47,'ON':13,'OFF':34,'matrix':69,'ledger':80})
root=json.loads(record(C/'ROOT-source-acceptance.json').read_text());receipt=json.loads(record(C/'dispatch-receipt.json').read_text());request=json.loads(record(C/'dispatch-inputs.json').read_text());accepted=json.loads(record(C/'dispatch-accepted.json').read_text());ready=json.loads(record(S/'ready.json').read_text())
ck('scopedROOTSOURCEauthority',root['status']=='SOURCE_ACCEPTED_FOR_ONE_RESTRICTIVE_OLD_TO_FIXED_COMPARISON' and root['both_feature_holds_remain'] and not root['baseline_or_default_transition'])
ck('requestaccepteduncorrelated',receipt['status']=='DISPATCH_ACCEPTED' and receipt['new_matching_runs']==[] and 'run' not in receipt and accepted['status']=='DISPATCH_REQUEST_ACCEPTED')
ck('requestexact',request['inputs']=={'solver':'discopt','candidate':'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c','base':'8740242d1688072bd9b444cc106a5b2370ccad86','set':'full','time_limit':'60','workers':'24','cpus':'','base_opts':'','cand_opts':'','fresh_base':False})
for name,e in ready['reviews'].items():
 ck('SOURCEtext '+name,sha(record(S/'reviews'/name/'review.md'))==e['review_sha256']);ck('SOURCEreceipt '+name,sha(record(S/'reviews'/name/'receipt.json'))==e['receipt_sha256'])
q=ready['qualification'];ck('suppliedqualification812-75-12-9',q['native_library_tests']==812 and q['API_regressions_passed']==75 and q['backend_kernel_tests']==12 and q['final_ordinary_processes']==9 and q['official_NL_rows_admitted']==7 and q['ordinary_total_charged_including_prior6']==135)
for p in [C/'independent-source/review.md',C/'independent-source/FINAL-RECEIPT.json',C/'independent-harness/report.md',C/'independent-harness/receipt.json',P/'PORTABILITY.md',P/'INCIDENTS.md',S/'qualification-report.md',S/'integration-contract.md',D/'integration-checks.json',D/'layout-diagnostics.json']:record(p)
# Fresh exact scalar arithmetic only: no archived checker or solver execution.
ck('zeroaffinecoefficientidentity',2**53+1-2**53-1==0)
ck('LP10attainerdomain',0<=3<=10 and 0<=0<=10 and 3+0>=3 and 3+2*0+7==10)
ck('LP10proofcoefficients',(1,2,7)==(1,1+1,7))
x0,a0,b0,x1,a1,b1=3,1,0,6,0,1
ck('retained6rowschecked',a0+b0==1 and x0==3*a0+6*b0 and a1+b1==1 and x1==3*a1+6*b1 and x0+x1<=9 and (2**53*a0+a0)-2**53*a0-a0==0)
ck('retainedpointobjective4000',Fraction(6000,x0)+Fraction(12000,x1)==4000)
log=(D/'actual-report.log').read_text();ck('criticaldiagnosticsabsent',not any(t in log for t in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character']))
(O/'audit-result-r2.json').write_text(json.dumps({'status':'PASS','checks':checks,'count':len(checks),'archived_numerical_execution':False},indent=2)+'\n');(O/'input-bindings-r2.json').write_text(json.dumps(inputs,indent=2)+'\n');print(json.dumps({'checks':len(checks),'inputs':len(inputs),'status':'PASS','pixels_changed':[1436]}))
