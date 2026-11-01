import pathlib,json,sys
O=pathlib.Path.cwd();p=O/'seal-source.py';assert not p.exists()
source=r'''import pathlib,hashlib,json,os,stat,subprocess,datetime,sys,traceback
O=pathlib.Path(__file__).absolute().parent
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
H=pathlib.Path('/home/sgusev/repo/minlp-bench')
P=O.parent;F=P.parents[2];Q=F/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report'
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(p,x):
    assert p.is_relative_to(O) and not p.exists() and not p.is_symlink()
    p.write_text(json.dumps(x,indent=2)+'\n')
def identity(x):
    p=pathlib.Path(x['path']);assert p.is_absolute() and p.is_file() and not p.is_symlink()
    b=p.read_bytes();assert sha(b)==x['sha256'],str(p)
    if 'bytes' in x:assert len(b)==x['bytes'],str(p)
def main():
    assert not (O/'MANIFEST.json').exists() and not (O/'SEAL.json').exists()
    for p in [O,*O.parents]:assert not p.is_symlink()
    pre=json.loads((O/'preseal-check.json').read_text());receipt=json.loads((O/'receipt.json').read_text())
    assert receipt['verdict']=='PASS' and receipt['full_assigned_actual_scope_completed']
    assert sha((O/'review.md').read_bytes())==pre['review_sha256'] and sha((O/'receipt.json').read_bytes())==pre['receipt_sha256']
    env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0';env['PYTHONDONTWRITEBYTECODE']='1';env['TMPDIR']=str(O)
    git=[]
    for label,root in [('R',R),('H',H)]:
        for name,args in [('head',['rev-parse','HEAD']),('status',['status','--porcelain','--untracked-files=all']),('index',['diff','--cached','--name-only'])]:
            command=['git','-C',str(root),*args];r=subprocess.run(command,env=env,capture_output=True)
            (O/f'seal-final-{label}-{name}.stdout').write_bytes(r.stdout);(O/f'seal-final-{label}-{name}.stderr').write_bytes(r.stderr)
            assert r.returncode==0 and r.stdout==(O/'streams'/f'initial-{label}-{name}.stdout').read_bytes(),(label,name)
            if name=='index' or (label=='H' and name=='status'):assert not r.stdout
            if label=='H' and name=='head':assert r.stdout.strip()==b'255831890a6a446257916e8f9e2df039976a9456'
            git.append({'repository':label,'operation':name,'argv':command,'true_returncode':r.returncode,'stdout_sha256':sha(r.stdout),'unchanged':True})
    protected=json.loads((Q/'sidecars/ROOT/preserved-worktree.json').read_text())['files'];assert len(protected)==476
    for n,h in protected.items():assert sha((R/n).read_bytes())==h,n
    sub=json.loads((P/'bt11audit-actual-review-subject-01.json').read_text());assert len(sub['files'])==557
    for n,x in sub['files'].items():
        p=R/n
        for a in [p,*p.parents]:assert not a.is_symlink()
        identity(dict(x,path=str(p)))
    inputs=json.loads((O/'exact-input-map.json').read_text())['inputs']
    for x in inputs:identity(x)
    reuse=json.loads((O/'exact-prior-review-reuse-map.json').read_text());assert len(reuse)==18 and sum(x['members_verified'] for x in reuse)==5413
    def recurse(x):
        if isinstance(x,dict):
            if 'path' in x and 'sha256' in x:identity(x)
            else:
                for v in x.values():recurse(v)
        elif isinstance(x,list):
            for v in x:recurse(v)
    recurse(reuse)
    attempts=[]
    for a in sorted(O.glob('attempt-*')):
        r=a/'return.json';assert r.is_file()
        attempts.append({'attempt':a.name,'true_result':json.loads(r.read_text()),'source':str((a/'reader.py').relative_to(O)),'stdout':str((a/'stdout.txt').relative_to(O)),'stderr':str((a/'stderr.txt').relative_to(O))})
    dump(O/'final-attempt-ledger.json',{'completed_fresh_reader_attempts':attempts,'all_original_failures_retained':True,'bootstrap_original_stream_limit':'bootstrap-limits.md','final_sealer':'Fresh seal-source.py; no saved publisher/workflow execution. Its external true exit is in the tool transcript. The local checkpoint precedes closure and does not claim a process return before it exists.'})
    dump(O/'seal-final-guards.json',{'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'git_environment':'all inherited GIT_* removed; GIT_OPTIONAL_LOCKS=0','git':git,'protected_originals':476,'subject_files':557,'input_paths':len(inputs),'prior_packets':18,'prior_manifest_members':5413,'all_exact':True,'R_writes':0,'children':0,'repair':False,'outside_DO_NOT_CREATE':'untouched and unopened','strict_parent_retention_or_global_clean_claim':False})
    stdout=b'SEALED PASS: review-bt11audit-01; complete actual affected gate; historical objections unwaived.\n'
    (O/'seal-process.stdout').write_bytes(stdout);(O/'seal-process.stderr').write_bytes(b'')
    dump(O/'seal-process-checkpoint.json',{'preseal_checks_completed':True,'stdout_retained_exactly_as_emitted_after_seal':'seal-process.stdout','stderr_retained':'seal-process.stderr','true_external_process_return':'tool transcript; no invented local post-exit return','retained_programs_after_closure':'DATA ONLY','no_postseal_filesystem_write':True})
    files=[];directories=['.']
    for base,dirs,names in os.walk(O,followlinks=False):
        base=pathlib.Path(base)
        for name in sorted(dirs):
            p=base/name;assert stat.S_ISDIR(p.lstat().st_mode) and not p.is_symlink();directories.append(str(p.relative_to(O)))
        for name in sorted(names):
            p=base/name;mode=p.lstat().st_mode;assert stat.S_ISREG(mode) and not p.is_symlink()
            assert p.name not in ['MANIFEST.json','SEAL.json'] or p.parent!=O
            b=p.read_bytes();files.append({'path':str(p.relative_to(O)),'bytes':len(b),'sha256':sha(b),'mode':oct(stat.S_IMODE(mode))})
    files.sort(key=lambda x:x['path']);directories.sort()
    manifest={'format':'exhaustive payload SHA256 inventory v1','root':str(O),'files':files,'directories':directories,'files_count':len(files),'payload_bytes_charged':sum(x['bytes'] for x in files),'closure_exclusions':['MANIFEST.json','SEAL.json'],'cycle_free_rule':'MANIFEST covers every other regular file and every directory. Detached SEAL binds MANIFEST/review/receipt; neither closure file hashes itself or points back through a payload hash.','program_policy':'All retained programs are DATA ONLY after sealing.','scope':'One complete affected ACTUAL bt11audit native-conversion/main-context report review; no new scientific or strict-retention vote.'}
    dump(O/'MANIFEST.json',manifest)
    for x in files:
        p=O/x['path'];assert p.stat().st_size==x['bytes'] and sha(p.read_bytes())==x['sha256']
    seal={'format':'cycle-free detached SHA256 seal v1','sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'verdict':'PASS','scope':receipt['scope'],'manifest':{'path':'MANIFEST.json','bytes':(O/'MANIFEST.json').stat().st_size,'sha256':sha((O/'MANIFEST.json').read_bytes())},'review':{'path':'review.md','bytes':(O/'review.md').stat().st_size,'sha256':sha((O/'review.md').read_bytes())},'receipt':{'path':'receipt.json','bytes':(O/'receipt.json').stat().st_size,'sha256':sha((O/'receipt.json').read_bytes())},'payload_files':len(files),'payload_directories':len(directories),'payload_bytes_charged':sum(x['bytes'] for x in files),'actual_main_pdf_sha256':receipt['artifact']['sha256'],'actual_main_pages':2310,'actual_audit_pages':29,'individual_actual_visual_pages':192,'historical_objections':'Unwaived; review.md contains exact scope and limits. Whole label check remains inherited FAIL. No strict permission/full-retention/global-clean/zero-parent-deletion/net-saving claim.','cycle_free':True,'excluded_from_payload_manifest':['MANIFEST.json','SEAL.json'],'programs':'DATA ONLY','stop':'No filesystem writes, publication, watch or message after this seal.'}
    dump(O/'SEAL.json',seal)
    os.write(1,stdout)
try:
    main()
except BaseException:
    error=traceback.format_exc().encode()
    if not (O/'SEAL.json').exists():
        (O/'seal-process-error.stderr').write_bytes(error)
    os.write(2,error)
    raise SystemExit(1)
'''
p.write_text(source)
(O/'seal-invocation.json').write_text(json.dumps({'argv':[sys.executable,'-B',str(p)],'cwd':str(O),'scope':'Fresh own sealer once; all parent/author/ROOT/scientific programs DATA ONLY','final_action':'create exhaustive detached MANIFEST and cycle-free SEAL, then stop; no post-seal writes','capture':'original stdout/stderr checkpoint retained within output; actual process result in external tool transcript'},indent=2)+'\n')
print('Fresh sealer prepared. It will repeat terminal guards and all3701 input/5413 reused-member checks, inventory every payload file, write the detached seal last, and stop.')
