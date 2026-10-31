"""Freeze R2 current inputs while retaining R1's exact manifest and failure history."""
from pathlib import Path
import json,hashlib,shutil,subprocess,datetime,sys,copy
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'final-actual-reviews-3db-r2';O=R/'report/data/measurement-followup-3db-integration';Q=O/'r2'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.write_text(json.dumps(j,indent=2)+'\n')
paths=set(json.loads((B/'report-followup-3dbdf18/publication-paths.json').read_text()));oldpath=O/'publication-inputs.json';assert sha(oldpath)=='6bbdb1d6d271681a6d0dac296470a3dd69a757bfa258d564c694e9ab3ad8ecee';old=json.loads(oldpath.read_text());assert sha(R/'report/main.pdf')==old['PDF']['sha256'];validated=json.loads((D/'planning-validation.json').read_text());assert validated['status']=='PASS'
for name in ['checker.json','checker.log','planning-validation.json','validate-current-planning.py','staged-check.log']:
 src=D/name;dst=Q/name;assert src.exists() and not dst.exists();shutil.copyfile(src,dst);paths.add(str(dst.relative_to(R)))
script=Q/'freeze-r2.py';assert not script.exists();shutil.copyfile(Path(__file__),script);paths.add(str(script.relative_to(R)));paths.add(str((Q/'staged-check.json').relative_to(R)));stage_result=json.loads((Q/'staged-check.json').read_text());assert stage_result['status']=='PASS' and len(stage_result['staged_report_reads'])==1206
checker=json.loads((Q/'checker.json').read_text());assert checker['current']==old['current']
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert all(sha(R/p)==v for p,v in protected.items());assert not paths&set(protected)
# The report graph and full compiler inputs are unchanged, so the original built PDF remains exact.
for name in ['actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
 assert all(sha(R/p)==v for p,v in old[name].items()),name
nul=D/'stage-paths.nul';nul.write_bytes(b''.join(p.encode()+b'\0' for p in sorted(paths)));subprocess.run(['git','-C',str(R),'add','-f','--pathspec-from-file='+str(nul),'--pathspec-file-nul'],check=True)
# Check every owned staged byte directly, not only index names.
index={}
for line in subprocess.check_output(['git','-C',str(R),'ls-files','--stage','-z']).split(b'\0'):
 if not line:continue
 fields,name=line.split(b'\t',1);mode,oid,stage=fields.decode().split();name=name.decode()
 if name in paths:index[name]=oid
assert len(index)==len(paths)
p=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for name,oid in index.items():
 p.stdin.write((oid+'\n').encode());p.stdin.flush();head=p.stdout.readline().decode().split();size=int(head[2]);data=p.stdout.read(size);assert p.stdout.read(1)==b'\n';assert hashlib.sha256(data).hexdigest()==sha(R/name),name
p.stdin.close();assert p.wait()==0
m=copy.deepcopy(old);m.update(recorded_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),scope='R2 exact current publication freeze after ROOT correction of required A1. All new mathematics/source/code/DATA/PDF are unchanged. R1 A FAIL and B PASS and their complete outputs are preserved as prior history; TWO NEW independent WHOLE-actual reviews and ROOT final publication gate required.',publication_files={p:sha(R/p) for p in sorted(paths)})
m['planning']['sha256']=sha(O/'work-remaining.json');m['staged_active_checker'].update(path=str((Q/'staged-check.json').relative_to(R)),sha256=sha(Q/'staged-check.json'));m['R2']={'finding':'A1','correction':{'path':str((O/'review-history-r1/ROOT-A1-correction.json').relative_to(R)),'sha256':sha(O/'review-history-r1/ROOT-A1-correction.json')},'current_validation':{'path':str((Q/'planning-validation.json').relative_to(R)),'sha256':sha(Q/'planning-validation.json')},'R1_manifest':{'path':str(oldpath.relative_to(R)),'sha256':sha(oldpath),'role':'Preserved original frozen capture; current planning preimage is mapped explicitly.'},'R1_changed_input_preimage':{'original_path':str((O/'work-remaining.json').relative_to(R)),'preserved_path':str((O/'review-history-r1/work-remaining.pre-A1.json').relative_to(R)),'sha256':sha(O/'review-history-r1/work-remaining.pre-A1.json')},'R1_review_outcomes':{'a':'FAIL_A1','b':'PASS_OLD_BYTES_ONLY'},'all_original_review_outputs_retained':104,'all_other_prior2970_inputs_unchanged':True,'actual_PDF_rebuild_needed':False,'reason_no_rebuild':'Only planningJSON data changed; every766actualTeX and791compilerreport source remains exact, as does alreadybuiltPDF.','new_scientific_native_tool_or_measurement_work':False,'new_whole_actual_reviews_required':2}
m['excluded_to_avoid_circularity']=['This r2/publication-inputs.json','Future R2 fresh whole-actual review outputs','Future ROOT root-integration.json','Later administrative review launch/closeout records only']
target=Q/'publication-inputs.json';assert not target.exists();dump(target,m);paths.add(str(target.relative_to(R)));dump(B/'report-followup-3dbdf18/publication-paths.json',sorted(paths));subprocess.run(['git','-C',str(R),'add','-f',str(target.relative_to(R))],check=True)
record={'status':'R2_READY_FOR_TWO_FRESH_WHOLE_ACTUAL_REVIEWS','path':str(target),'sha256':sha(target),'owned_inputs':len(m['publication_files']),'PDF_sha256':sha(R/'report/main.pdf'),'PDF_pages':1313,'graph_sources':len(m['actual_main_graph']),'compiler_sources':len(m['actual_compiler_report_sources']),'canonical':30,'protected':476,'all_staged_bytes_equal_working':True,'new_current_inventory_sha256':sha(O/'work-remaining.json'),'R1_manifest_unchanged':sha(oldpath)};dump(D/'frozen-identity.json',record);print(json.dumps(record,indent=2))
