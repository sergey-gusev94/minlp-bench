"""ROOT preserves both full reviews and admits the frozen report for publication."""
from pathlib import Path
import datetime,gzip,hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'report-jc01-integration-636ec01'
N=R/'report/data/jc01-certificate-integration-636ec01'
Q=B/'final-actual-reviews-jc01-jc04-636'
def j(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
assert not (N/'root-integration.json').exists()
subject=N/'publication-inputs.json'
assert sha(subject)=='0f2157126d1ee0c20f1f5b15986962699406b962788965eb6b68dd4e3477ba06'
frozen=j(subject)
assert sha(R/'report/main.pdf')==frozen['PDF']['sha256']=='0d5f9c065e6628657e9e5c95bef7050c19855229ab7bc39125eed39bd7dfa7f1'
for group in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
    for p,h in frozen[group].items():assert sha(R/p)==h,(group,p)
owned=set(j(D/'publication-paths.json'));records=[];review_refs=[]
for role,count in [('a',114),('b',70)]:
    src=Q/role;receipt=j(src/'receipt.json');manifest=j(src/'output-manifest.json')
    assert receipt['verdict']=='PASS' and receipt['full_scope'] and receipt['unconditional']
    assert not receipt['conditions'] and not receipt['findings']
    assert receipt['publication_inputs']['sha256']==sha(subject) and receipt['PDF']['sha256']==frozen['PDF']['sha256']
    assert sha(src/'output-manifest.json')==receipt['output_manifest']['sha256']
    review_ref=receipt['review_md'] if role=='a' else receipt['review']
    assert sha(src/'review.md')==review_ref['sha256']
    assert len(manifest['files'])==count
    excluded=set(manifest.get('excluded_to_avoid_circularity',manifest.get('excluded_to_avoid_self_reference',[])))|set(manifest.get('administrative_output_excluded',[]))
    actual={p.relative_to(src).as_posix() for p in src.rglob('*') if p.is_file()}
    assert actual==set(manifest['files'])|excluded,(role,actual-(set(manifest['files'])|excluded))
    for p,ref in manifest['files'].items():assert sha(src/p)==ref['sha256'] and (src/p).stat().st_size==ref['bytes']
    for name in sorted(actual):
        path=src/name;raw=path.read_bytes();compress=len(raw)>150000 and path.suffix not in ['.png','.jpg','.gz','.pdf']
        rel='report/data/jc01-certificate-integration-636ec01/actual-reviews/'+role+'/'+name+('.gz' if compress else '')
        dest=R/rel;assert not dest.exists();dest.parent.mkdir(parents=True,exist_ok=True)
        stored=gzip.compress(raw,mtime=0) if compress else raw;dest.write_bytes(stored);owned.add(rel)
        assert (gzip.decompress(stored) if compress else stored)==raw
        records.append({'role':role,'original_path':name,'original_bytes':len(raw),'original_sha256':hashlib.sha256(raw).hexdigest(),'action':'gzip' if compress else 'copy','published_path':rel,'stored_bytes':len(stored),'stored_sha256':sha(dest),'original_manifest_exclusion':name in excluded})
    review_refs.append({'role':role,'reviewer_id':receipt['reviewer_id'],'original_T3_client_request':'root-636-jc01-jc04-actual-'+role+'-r1',
        'original_T3_thread':'thread:delegated-task:command%3Amcp%3A85109adb-23a6-45b4-bd27-d67c9c627df3%3Adelegate-task%3Aroot-636-jc01-jc04-actual-'+role+'-r1',
        'model':'Inherited gpt-6.1-sol without override; original receipt and launch preserve the identity basis, no signed runtime attestation.',
        'receipt':{'path':'report/data/jc01-certificate-integration-636ec01/actual-reviews/'+role+'/receipt.json','sha256':sha(src/'receipt.json')},
        'review':{'path':'report/data/jc01-certificate-integration-636ec01/actual-reviews/'+role+'/review.md','sha256':sha(src/'review.md')},
        'verdict':'PASS','full_scope':True,'conditions':[]})
assert len({r['reviewer_id'] for r in review_refs})==2
transport=N/'actual-reviews/transport.json'
dump(transport,{'schema':1,'scope':'Complete original final whole-actual output packets and controls. Every file is preserved exactly or as lossless gzip; original excluded controls/admin logs are retained with distinct roles.','original_files':len(records),'roles':{'a':117,'b':72},'files':records,'self_reference_rule':'This transport and ROOT gate are separate new controls, not original reviewer outputs.'})
owned.add(transport.relative_to(R).as_posix())
for name in ['ROOT-release.json','task.txt','background-delegations.json']:
    dest=N/'actual-review-launch'/name;dest.parent.mkdir(parents=True,exist_ok=True);assert not dest.exists();shutil.copyfile(Q/name,dest);owned.add(dest.relative_to(R).as_posix())
for name in ['freeze.log','final-current-validation.log']:
    dest=N/'ROOT-checks'/name;shutil.copyfile(D/name,dest);owned.add(dest.relative_to(R).as_posix())
script=N/'closeout.py';shutil.copyfile(Path(__file__),script);owned.add(script.relative_to(R).as_posix())
protected=j(B/'preserved-worktree.json')['files'];assert not owned&set(protected)
assert all(sha(R/p)==h for p,h in protected.items())
gate={'schema':1,'ROOT':'/root','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS',
    'scope':'Final acceptance of the exact frozen JC01 theory/source-certificate and JC04 OFF first-admission report. This is a source- and evidence-cutoff-specific publication gate; later queued work is separate, not silently added to this reviewed subject.',
    'publication_inputs':{'path':subject.relative_to(R).as_posix(),'sha256':sha(subject)},
    'actual_PDF':frozen['PDF'],'two_fresh_independent_whole_actual_reviews':review_refs,
    'complete_original_review_transport':{'path':transport.relative_to(R).as_posix(),'sha256':sha(transport),'original_files':len(records)},
    'ROOT_judgment':'Accept both unconditional full-scope votes with no required findings. Accept the integrated JC01 theory and supported direct-certificate improvement, exact source boundaries, independent solver deferrals and work estimate. Accept the append-only JC04 first-port OFF event after original official DATA acceptance, explicit ROOT OFF/no override, exact normalization and both new whole-actual passes.',
    'JC01':{'theory_ready':True,'source_optimality_not_native_qualification':True,'ready_for_code':False,'source_cost_and_native_consumer_unqualified_both':True,'next_step':'Only after actual Git publication verification, a separate ROOT release may authorize a bounded Discopt direct-certificate implementation. SCIP remains independently deferred for payoff.'},
    'JC04':{'actual_first_admission_accepted':True,'judgment':'OFF','override':False,'losses_explained':False,
        'acceptance':{'path':'report/data/measured-topic-extension/jc04-r1/acceptance.json','sha256':sha(R/'report/data/measured-topic-extension/jc04-r1/acceptance.json')},
        'original_DATA_judgment':{'path':'report/data/jc04-official-DATA-41048856763/ROOT/ROOT-judgment.json','sha256':'c6002425b2dedf3da25dfa026ae13f11c046141b1d985cda1e3e6db5c443e959'},
        'correctness_scope':'Finite recorded DATA/reference checks only. All inherited wrong/error/LP limits, four unknown completion losses and adverse evidence retained. No global correctness, activation/runtime or causal speed clearance.'},
    'current':frozen['current'],'planning':frozen['planning'],
    'preserved_history':'All old 66 matrix objects, 77-row ledger byte prefix, first receipts, source chains/current c16 book and 90d IM02, prior 25-family plan/gate, scientific bodies, archive bytes and failed reviews remain exact. Only authorized compiled descriptor pins changed; no production algorithm change.',
    'focused_tool_tests':frozen['focused_tool_tests'],'staged_active_checker':frozen['staged_active_checker'],
    'protected_unchanged_unstaged':476,'merge':False,'runtime_default_baseline_tag_changes':False,
    'new_solver_implementation_or_experiment_released_by_this_gate':False,
    'later_out_of_subject_followups':{'OT02':'Separately source-qualified PR33 d0faf8be under already-published3db theorem; ROOT queued41097288193. Its source/dispatch/next report proposal are outside this freeze, remain unmeasured and cannot amend this gate by implication.','JC04':'Offline centered-strength follow-up in progress; fixed-source OFF unchanged.','OT04':'Distinct theory/source investigation in progress; not counted completed here.'},
    'publication_state_at_gate_write':'Accepted for commit/push; exact published Git and remote/protected verification still required.',
    'circularity_rule':'Gate/review/launch controls are the explicitly allowed post-subject closeout. No frozen scientific, normalization, registry, PDF or subject input changed.'}
path=N/'root-integration.json';dump(path,gate);owned.add(path.relative_to(R).as_posix())
dump(D/'publication-paths.json',sorted(owned))
nul=D/'stage-final-paths.nul';nul.write_bytes(b''.join(p.encode()+b'\0' for p in sorted(owned)))
subprocess.run(['git','-C',str(R),'add','-f','--pathspec-from-file='+str(nul),'--pathspec-file-nul'],check=True)
staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().strip('\0').split('\0'))
assert staged<=owned and not staged&set(protected)
for group in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
    for p,h in frozen[group].items():assert sha(R/p)==h,(group,p)
print(json.dumps({'status':'ROOT_FINAL_GATE_PASS_STAGED_FOR_PUBLICATION','root_gate_sha256':sha(path),'complete_review_files':len(records),'owned_paths':len(owned),'frozen_inputs_unchanged':len(frozen['publication_files']),'protected_unstaged':476},indent=2))
