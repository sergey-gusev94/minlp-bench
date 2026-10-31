from pathlib import Path
import ast,datetime,hashlib,json,subprocess,tomllib
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-affine-correction-dispatch-20261031/independent-harness');B=O.parents[1];P=B/'upstream-fixes/discopt-certified-affine-r2';S=Path('/home/sgusev/repo/discopt-dev');R=Path('/home/sgusev/worktrees/minlp-campaign-report')
C='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c';H='255831890a6a446257916e8f9e2df039976a9456';BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(path):return (O/'inputs'/path).read_text()
def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args])
checks=[]
def check(name,value,detail):
 checks.append({'name':name,'pass':bool(value),'detail':detail})
 if not value:raise AssertionError(name)
manifest=(P/'source-review-25/files.json').read_bytes()
check('source25_path_manifest',sha(manifest)=='b31bf5fefcb9b7e78ffdce4e9a13407f9e7b0a5170b049f616e0040740c0332d',sha(manifest))
records=[]
for name in json.loads(manifest):
 frozen=(P/'source-review-25/source'/name).read_bytes();candidate=git(S,'show',C+':'+name)
 records.append({'path':name,'frozen_sha256':sha(frozen),'candidate_sha256':sha(candidate),'equal':frozen==candidate})
check('candidate_exact_102_file_subject',len(records)==102 and all(x['equal'] for x in records),'All 102 immutable candidate blobs equal frozen source25; identity only, no new source vote.')
(O/'candidate-source25-comparison.json').write_text(json.dumps(records,indent=2)+'\n')
for name in ['harness/bench.py','harness/solvers/discopt_worker.py','candidate/python/discopt/modeling/core.py','candidate/python/discopt/_certified_solve.py','candidate/python/discopt/_source_capture.py','candidate/python/discopt/_relax/nl_reconstruction.py']:
 ast.parse(read(name),filename=name)
check('route_AST_parse',True,'Six frozen Python route modules parsed as data only; not imported or executed.')
worker=ast.parse(read('harness/solvers/discopt_worker.py'))
solve_calls=[n for n in ast.walk(worker) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and isinstance(n.func.value,ast.Name) and n.func.value.id=='model' and n.func.attr=='solve']
check('worker_supported_explicit_options',len(solve_calls)==1 and {k.arg:ast.unparse(k.value) for k in solve_calls[0].keywords}=={'time_limit':'time_limit','threads':'1'},[ast.unparse(x) for x in solve_calls])
core=ast.parse(read('candidate/python/discopt/modeling/core.py'))
model=next(n for n in core.body if isinstance(n,ast.ClassDef) and n.name=='Model');solve=next(n for n in model.body if isinstance(n,ast.FunctionDef) and n.name=='solve')
check('ordinary_model_exact_owner', '_exact_source_solve' in [ast.unparse(x) for x in solve.decorator_list], [ast.unparse(x) for x in solve.decorator_list])
cert=ast.parse(read('candidate/python/discopt/_certified_solve.py'))
entry=next(n for n in cert.body if isinstance(n,ast.FunctionDef) and n.name=='solve_entry')
check('legacy_solve_body_not_called',not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='fn' for n in ast.walk(entry)),'The original function supplies signature only; solve_entry never invokes fn.')
full=[x.strip() for x in read('harness/sets/full.txt').splitlines() if x.strip() and not x.strip().startswith('#')]
check('full_set_1609_distinct_names',len(full)==1609 and len(set(full))==1609,{'count':len(full),'distinct':len(set(full)),'sha256':sha((O/'inputs/harness/sets/full.txt').read_bytes()),'no_NL_files_scanned':True})
project=tomllib.loads(read('candidate/pyproject.toml'));toolchain=read('harness/solvers/toolchain.env');constraints=read('harness/solvers/discopt-constraints.txt');cargo=tomllib.loads(read('candidate/Cargo.toml'))
check('declared_Python_dependency_minima_fit_frozen_pins',project['project']['requires-python']=='>=3.12' and all(x in constraints for x in ['highspy==1.15.1','maturin==1.15.0','numpy==2.5.4','pounce-solver==0.13.0','scipy==1.18.1']) and 'PYTHON_VERSION=3.12' in toolchain,{'requires_python':project['project']['requires-python'],'dependencies':project['project']['dependencies'],'pins':constraints.splitlines(),'rust_version':cargo.get('workspace',{}).get('package',{}).get('rust-version'),'does_not_attest_server_build_or_native_ABI':True})
check('maturin_manifest_and_module_present',project['tool']['maturin']['manifest-path']=='crates/discopt-python/Cargo.toml' and project['tool']['maturin']['module-name']=='discopt._rust' and (O/'inputs/candidate/crates/discopt-python/Cargo.toml').exists(),project['tool']['maturin'])
for label in ['a','b']:
 d=O/f'inputs/authority/reviews/source25-{label}';r=json.loads((d/'receipt.json').read_text());check('existing_SOURCE_'+label+'_binding',r['verdict']=='PASS' and r['review_sha256']==sha((d/'review.md').read_bytes()),{'verdict':r['verdict'],'review_sha256':r['review_sha256'],'new_vote':False})
# Verify protected files only. Legitimate ROOT edits/staging of other files are outside this check.
preservation=json.loads((O/'inputs/preserved-worktree.json').read_text()); protected=preservation['files'];pr=[]
for name,expected in protected.items():
 q=R/name;actual=sha(q.read_bytes()) if q.exists() else None;pr.append({'path':name,'expected_sha256':expected,'actual_sha256':actual,'matches':actual==expected})
staged=set(git(R,'diff','--cached','--name-only','-z').decode().split('\0'));staged.discard('')
protected_staged=sorted(set(protected)&staged)
check('protected_476_exact_UNSTAGED',len(pr)==476 and all(x['matches'] for x in pr) and not protected_staged,{'count':len(pr),'mismatches':[x['path'] for x in pr if not x['matches']],'protected_staged':protected_staged,'other_ROOT_edits_ignored':True})
(O/'protected-file-check-initial.json').write_text(json.dumps({'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':pr,'protected_staged':protected_staged},indent=2)+'\n')
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'type':'static_text_AST_hash_metadata_only','harness':H,'candidate':C,'baseline':BASE,'checks':checks,'all_pass':all(x['pass'] for x in checks),'counts':{'native_processes':0,'builds':0,'tests':0,'solves':0,'archived_program_executions':0,'remote_queries':0,'children':0,'new_SOURCE_or_DATA_votes':0}}
(O/'static-checks.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'all_pass':result['all_pass'],'check_count':len(checks),'candidate_files':len(records),'full_set_names':len(full),'protected_files':len(pr),'protected_staged':protected_staged}))
