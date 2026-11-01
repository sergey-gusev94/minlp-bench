"""Terminal private packaging only; no numerical case creation or historical execution."""
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import traceback

p=Path(__file__).resolve().parent
def digest(b):
    return hashlib.sha256(b).hexdigest()
def read(name):
    return json.loads((p/name).read_bytes())
def write_new(name,data):
    with (p/name).open('x') as f:
        f.write(data)
def jwrite(name,data):
    write_new(name,json.dumps(data,indent=2)+'\n')
def check_file(f):
    path=Path(f['path'])
    b=path.read_bytes()
    assert len(b)==f['bytes'] and digest(b)==f['sha256'], str(path)
    return b

def main():
    assert not (p/'MANIFEST.json').exists() and not (p/'seal.json').exists()
    assert all(not x.is_symlink() for x in p.rglob('*'))
    auth=read('authenticate-v1.stdout.json')
    before=read('guard-before-v1.stdout.json')
    guard=read('guard-before-handoff-v1.stdout.json')
    replay=read('replay-serialized-v1.stdout.json')
    result=read('results-v1.json')
    limits=read('limits-and-costs.json')
    assert all(d['passed'] for d in [auth,before,guard,replay,result])
    assert guard['phase']=='before-handoff'
    assert guard['protected_count']==before['protected_count']==476
    assert guard['H']==before['H']==dict(path='/home/sgusev/repo/minlp-bench',head='255831890a6a446257916e8f9e2df039976a9456',porcelain='')
    assert result['tensor']==replay['tensor']=='-4825/2'
    assert result['distinct_fixed_Q_cases']==replay['distinct_cases']==16
    for flag in ['ready_for_code','actual_report_integration_reviewed','performance_qualified','native_numeric_transfer_qualified']:
        assert result[flag] is False and limits[flag] is False
    assert json.loads((p/'tensor-certificates-v1.stdout.json').read_bytes())==result
    for f in replay['readback_files']:
        check_file(dict(f,path=str(p/f['path'])))
    stems=['guard-before-v1','authenticate-v1','tensor-certificates-v1','replay-serialized-v1','reader-discovery-v1','guard-before-handoff-v1']
    for stem in stems:
        assert (p/(stem+'.status.txt')).read_text()=='0\n'
        assert (p/(stem+'.stderr.txt')).read_bytes()==b''
    refs={}
    for f in auth['bindings']:
        check_file(f)
        path=Path(f['path'])
        if path.is_relative_to(p):
            continue
        if str(path) in refs:
            prior=refs[str(path)]
            assert prior['bytes']==f['bytes'] and prior['sha256']==f['sha256']
            if f['role'] not in prior['roles']:
                prior['roles'].append(f['role'])
        else:
            refs[str(path)]=dict(path=str(path),bytes=f['bytes'],sha256=f['sha256'],roles=[f['role']])
    protected_manifest=Path(guard['manifest_path'])
    pb=protected_manifest.read_bytes()
    assert digest(pb)==guard['manifest_sha256']==before['manifest_sha256']
    refs[str(protected_manifest)]=dict(path=str(protected_manifest),bytes=len(pb),sha256=digest(pb),roles=['complete protected-file hash inventory; leaf files checked in guard receipts'])
    for f in guard['protected']:
        assert f['match'] and not f['staged']
        check_file(f)
    env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
    env['GIT_OPTIONAL_LOCKS']='0'
    def git(root,*args):
        run=subprocess.run(['git','--no-optional-locks','-C',root,*args],env=env,capture_output=True)
        assert run.returncode==0,run.stderr.decode()
        return run.stdout
    assert git('/home/sgusev/repo/minlp-bench','rev-parse','HEAD').decode().strip()==guard['H']['head']
    assert git('/home/sgusev/repo/minlp-bench','status','--porcelain=v1','-z')==b''
    pr=json.loads(pb)
    staged=set(git(pr['root'],'diff','--cached','--name-only','-z').decode().split('\0'))
    assert not (set(pr['files']) & staged)
    # Reauthenticate exact immutable source objects; no worktree or refs changed.
    commit=git('/home/sgusev/repo/scip-dev','cat-file','commit',auth['exact_revision'])
    assert digest(commit)==auth['commit_sha256']
    for s in auth['immutable_source_bindings']:
        b=git('/home/sgusev/repo/scip-dev','show',s['revision']+':'+s['source_path'])
        assert len(b)==s['bytes'] and digest(b)==s['sha256']
        assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==s['blob']
    stdout='PASS: private bindings, external references, recovery and protection verified; sealed; ready_for_code=false.\n'
    write_new('seal-run-v1.stdout.txt',stdout)
    write_new('seal-run-v1.stderr.txt','')
    write_new('seal-run-v1.status.txt','0\n')
    files=[]
    for path in sorted(p.rglob('*')):
        if not path.is_file():
            continue
        assert path.name not in ['MANIFEST.json','seal.json']
        b=path.read_bytes()
        role=('assigned instruction' if path.name=='TASK.md' else
              'fresh bounded research/protection/packaging program' if path.suffix=='.py' else
              'development, handoff, binding or recovery contract' if path.suffix=='.md' else
              'exact semantic input map' if path.name=='cap-token-map-v1.json' else
              'sixteen complete exact certificates and identities' if path.name=='certificates-v1.json' else
              'readiness, cost and limitation contract' if path.name=='limits-and-costs.json' else
              'retained result or execution receipt')
        files.append(dict(path=str(path.relative_to(p)),bytes=len(b),sha256=digest(b),role=role))
    manifest=dict(scope='private assigned DC07 source/theory research only',
                  convention='every regular OUTPUT file except MANIFEST.json and seal.json; seal binds manifest; no circular self-hash',
                  files=files,payload_files=len(files),payload_bytes=sum(f['bytes'] for f in files),
                  external_exact_references=sorted(refs.values(),key=lambda f:f['path']),
                  immutable_sources=auth['immutable_source_bindings'],
                  recovery='execution-and-recovery.md plus retained programs and exact external paths; no deletion; actual_bytes_freed=0')
    jwrite('MANIFEST.json',manifest)
    for f in files:
        check_file(dict(f,path=str(p/f['path'])))
    for f in refs.values():
        check_file(f)
    seal=dict(status='SEALED_PRIVATE_HANDOFF_STOP',created_utc=datetime.now(timezone.utc).isoformat(),
              task_sha256='9a3ff0d9fda224b47aadcbcb246cb66c3ed10ce5d5a24f90546133f4e10b4c92',
              common_sha256='759e7fc9e72bcd89fa35a6f838457a5094f6b0ea36ef43bca0b161f02c6981cc',
              suggested_brief_sha256='45565e86ae042712135d5d55f00e937453cd96e6a106e2f98eaa6de5ab3be89d',
              manifest=dict(path='MANIFEST.json',bytes=(p/'MANIFEST.json').stat().st_size,sha256=digest((p/'MANIFEST.json').read_bytes())),
              payload_files=len(files),payload_bytes=manifest['payload_bytes'],external_reference_files=len(refs),
              exact_source_revision=auth['exact_revision'],source_template_tensor='-4825/2',probability_scaled_tensor='-4825/8',
              distinct_fixed_Q_cases=16,complete_primal_equal_dual=True,serialized_replay_passed=True,
              protected_files_verified_before_and_at_handoff=476,protected_staged_files=0,H_clean_at=guard['H']['head'],
              local_and_external_bindings_verified=True,recovery_mapping_verified=True,actual_bytes_freed=0,
              ready_for_code=False,actual_report_integration_reviewed=False,performance_qualified=False,
              native_numeric_transfer_qualified=False,new_independent_review=False,new_SOURCE_math_DATA_vote=False,
              stop='ROOT owns independent scoped review, adoption and later observer/code/experiment release')
    jwrite('seal.json',seal)
    # Terminal readback. No writes follow this point on success.
    got=read('seal.json')
    check_file(dict(got['manifest'],path=str(p/'MANIFEST.json')))
    assert {str(x.relative_to(p)) for x in p.rglob('*') if x.is_file()}=={f['path'] for f in files}|{'MANIFEST.json','seal.json'}
    for f in read('MANIFEST.json')['files']:
        check_file(dict(f,path=str(p/f['path'])))
    assert (p/'seal-run-v1.stdout.txt').read_text()==stdout
    sys.stdout.write(stdout)

try:
    main()
except BaseException:
    error=traceback.format_exc()
    write_new('seal-failure-v1.stdout.txt','')
    write_new('seal-failure-v1.stderr.txt',error)
    write_new('seal-failure-v1.status.txt','1\n')
    sys.stderr.write(error)
    sys.exit(1)
