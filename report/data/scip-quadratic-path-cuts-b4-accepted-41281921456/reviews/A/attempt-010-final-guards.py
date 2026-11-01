from pathlib import Path
import json,hashlib,os,subprocess,datetime
O=Path(__file__).parent;S=O.parent/'DATA-intake-quadratic-path-cuts';F=O.parent.parent;D=O/'attempt-010-final-guards';D.mkdir(exist_ok=False)
def h(b):return hashlib.sha256(b).hexdigest()
def save(n,j):
 with (D/n).open('x') as f:json.dump(j,f,indent=2);f.write('\n')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
def git(root,*a):
 p=subprocess.run(['git','--no-optional-locks','-C',str(root),*a],env=env,capture_output=True)
 return {'args':list(a),'rc':p.returncode,'stdout':p.stdout.decode(),'stderr':p.stderr.decode()}
guard={};pres=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json');j=json.loads(pres.read_bytes());root=Path(j['root']);protected=[]
for n,v in j['files'].items():
 b=(root/n).read_bytes();protected.append({'path':n,'expected':v,'actual':h(b),'bytes':len(b)})
staged=git(root,'diff','--cached','--name-only','-z');guard['protected_count']=len(protected);guard['protected_mismatches']=[x for x in protected if x['expected']!=x['actual']];guard['protected_staged']=sorted(set(staged['stdout'].split('\0'))&set(j['files']));save('protected-files.json',protected)
state={'head':git('/home/sgusev/repo/minlp-bench','rev-parse','HEAD'),'status':git('/home/sgusev/repo/minlp-bench','status','--porcelain=v1','--untracked-files=all'),'tracked_diff':git('/home/sgusev/repo/minlp-bench','diff','--binary','HEAD'),'index':git('/home/sgusev/repo/minlp-bench','ls-files','--stage')};guard['H_state_unchanged']=state==json.loads((O/'attempt-001-custody/H-state.json').read_bytes());save('H-state.json',state)
man=json.loads((S/'MANIFEST.json').read_bytes());guard['subject_manifest_sha256']=h((S/'MANIFEST.json').read_bytes());guard['subject_mismatches']=[n for n,v in man.items() if h((S/n).read_bytes())!=v['sha256'] or (S/n).stat().st_size!=v['bytes']];guard['subject_seal_sha256']=h((S/'SEAL.json').read_bytes());guard['subject_seal_valid']=(S/'SEAL.sha256').read_text().split()[0]==guard['subject_seal_sha256']
runtime=json.loads((O/'attempt-007-runtime-and-types/receipt.json').read_bytes())['runtime_checks'];guard['runtime_paths']=len(runtime);guard['runtime_mismatches']=[x['path'] for x in runtime if h(Path(x['path']).read_bytes())!=x['actual']]
dep=json.loads((O/'attempt-005-provenance/dependency-rehash.json').read_bytes());guard['dependency_rechecks']=len(dep['results']);guard['dependency_mismatches']=[]
for x in dep['results']:
 try:actual=h(Path(x['path']).read_bytes())
 except OSError:actual=None
 if actual!=x['actual_sha256']:guard['dependency_mismatches'].append({'path':x['path'],'prior':x['actual_sha256'],'actual':actual})
guard['GIT_environment']='all GIT_* overrides removed for every H/index/status command';guard['moving_R_global_unchanged_claim']=False;guard['no_shared_writes']=True;guard['UTC']=datetime.datetime.now(datetime.timezone.utc).isoformat()
guard['all_final_guards_pass']=len(protected)==476 and not any(guard[k] for k in ('protected_mismatches','protected_staged','subject_mismatches','runtime_mismatches','dependency_mismatches')) and guard['H_state_unchanged'] and guard['subject_seal_valid']
save('FINAL-GUARDS.json',guard)
# Preserve the first unsealed review draft, then create the corrected final path.
draft=O/'review.md';old=draft.read_text();draft.rename(D/'review-draft-preserved.md');new=old.replace('49.247020407013595 to51.287970260949805 seconds, delta2.04094985393621','49.24702038592659 to51.28796996595338 seconds, delta2.0409495800267905').replace('443 ordinary inventory entries,18 pinned/source Git blob comparisons','443 ordinary inventory entries,19 pinned/source Git blob comparisons')
with (O/'review.md').open('x') as f:f.write(new)
save('draft-corrections.json',{'original_sha256':h(old.encode()),'final_sha256':h(new.encode()),'retained_preimage':'review-draft-preserved.md','corrections':['Correct exact top-cost endpoints/delta from the fresh raw table before sealing.','Correct pinned/source Git-blob count to19.'],'no_subject_change':True})
save('visual-correction.json',{'supersedes_only':'attempt-009-visual/visual-inspection.json links prose count','actual_unique_destinations':7,'actual_annotation_entries':9,'all_exist':True,'prior_erroneous_count':8,'personal_page_observations_unchanged':True,'original_receipt_preserved':True})
save('attempt-ledger.json',{'kind':'Finalization record, not a reconstructed contemporaneous tool receipt','executions':['attempt-001-custody.py','fresh pdfinfo/pdftotext/pdftoppm attempt002','attempt-003-independent.py','fresh cohort correction attempt004 (inline Python in tool transcript)','attempt-005-provenance.py','attempt-006-supplement.py','fresh runtime/types reader attempt007 (inline Python)','fresh line-based cache reader attempt008 (inline Python)','fresh pdfinfo-url/visual receipt attempt009 (inline Python)','attempt-010-final-guards.py'],'failures_retained':[{'path':'attempt-003-independent/reconciliation.json','failure':'one false cohort administrative check: absent lead boolean; actual census selection resolves in attempt004; all other comparisons unchanged'},{'path':'attempt-009-visual/visual-inspection.json','failure':'eight href destinations prose count; corrected to seven unique/nine annotations in attempt010'},{'path':'attempt-010-final-guards/review-draft-preserved.md','failure':'unsealed draft exact top-cost numerals and Git-blob count corrected using measured outputs before final seal'}],'tool_stdout_and_early_reads':'Original tool transcript retains commands/stdout/stderr. No lost diagnostic output or fabricated contemporaneous clock.','cleanup':{'performed':False,'freed_bytes':0},'prohibited_executions':0,'children':0,'network':0})
print(json.dumps(guard,indent=2))
