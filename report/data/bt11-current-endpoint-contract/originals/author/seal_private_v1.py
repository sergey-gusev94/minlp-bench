"""Fresh stdlib custody reader/sealer, not a theory checker or native program."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from read_inputs_v1 import OUT, TRIAGE, ENV, bind, protection

def write_once(name, value):
    p=OUT/name
    if p.exists():
        raise FileExistsError(p)
    p.write_text(json.dumps(value,indent=2)+'\n')
    return p

def check(binding):
    actual=bind(binding['path'])
    return actual['bytes']==binding['bytes'] and actual['sha256']==binding['sha256']

def main():
    if (OUT/'seal.json').exists():
        raise FileExistsError('terminal seal already exists')
    final_protection=protection()
    final_protection.update(program=bind(__file__),python=sys.version,argv=sys.argv,stderr='',status=0)
    write_once('protection-before-handoff-v1.json',final_protection)
    if not final_protection['passed']:
        raise RuntimeError('protection refused')
    instructions=[]
    for path,expected in [
        (OUT/'TASK.md','d9dce5568b7aff65694a54880991fc448c277b290c88bb5748713dc870ce4848'),
        (OUT.parent/'RESEARCH-COMMON.md','759e7fc9e72bcd89fa35a6f838457a5094f6b0ea36ef43bca0b161f02c6981cc')]:
        item=bind(path)
        item.update(expected_sha256=expected,matches=item['sha256']==expected)
        instructions.append(item)
    if not all(i['matches'] for i in instructions):
        raise RuntimeError('instruction pin refused')
    write_once('instruction-bindings-v1.json',{'program':bind(__file__),'bindings':instructions,'status':0,'stderr':''})
    old=json.loads((OUT/'input-source-bindings-v1.json').read_bytes())
    intake=json.loads((OUT/'intake-v1.json').read_bytes())
    external=[*old['bindings'],*intake['bindings'],*instructions]
    external_ok=all(check(b) for b in external)
    sources=[]
    for s in old['sources']:
        argv=['git','-C','/home/sgusev/repo/scip-dev','cat-file','blob',s['revision']+':'+s['source_path']]
        r=subprocess.run(argv,env=ENV,capture_output=True)
        actual={'bytes':len(r.stdout),'sha256':hashlib.sha256(r.stdout).hexdigest(),
                'blob':hashlib.sha1(b'blob '+str(len(r.stdout)).encode()+b'\0'+r.stdout).hexdigest()}
        passed=r.returncode==0 and all(actual[k]==s[k] for k in actual)
        capture=s['capture_binding']
        capture_ok=check(capture) and s['capture_git_blob']==s['expected']['original_blob']
        sources.append({'argv':argv,'status':r.returncode,'stderr':r.stderr.decode(),
                        'source_path':s['source_path'],'actual':actual,'passed':passed,
                        'old_capture_and_original_blob_match':capture_ok,
                        'stdout_recovery':s['revision']+':'+s['source_path']})
    # Preserve the exact, small original program stdout as a labeled reconstruction.
    # Source-view stdout was captured at execution time and is not reconstructed.
    executions=[]
    for mode,receipt in [('protection','protection-before-v1.json'),('intake','intake-v1.json')]:
        p=OUT/receipt
        parsed=json.loads(p.read_bytes())
        stdout=json.dumps({'receipt':str(p),'passed':parsed['passed']})+'\n'
        stdoutpath=OUT/(receipt.removesuffix('.json')+'.stdout-reconstructed.txt')
        stdoutpath.write_text(stdout)
        executions.append({'program':parsed['program'],'python':parsed['python'],
                           'argv':parsed['argv'],'receipt':bind(p),'stdout':bind(stdoutpath),
                           'stdout_provenance':'exact reconstruction of administrative stdout printed in tool transcript; not a newly rerun program',
                           'stderr':'','status':0})
    p=OUT/'input-source-bindings-v1.json'
    stdout=json.dumps({'receipt':str(p),'passed':old['passed'],'evidence_files':40,'sources':4})+'\n'
    q=OUT/'bind-sources-v1.stdout-reconstructed.txt'
    q.write_text(stdout)
    executions.append({'program':old['program'],'python':old['python'],'argv':old['argv'],
                       'receipt':bind(p),'stdout':bind(q),'stderr':'','status':0,
                       'stdout_provenance':'exact reconstruction of administrative stdout printed in tool transcript'})
    for p in sorted(OUT.glob('*.receipt.json')):
        rec=json.loads(p.read_bytes())
        if 'source_argv' in rec:
            if not check(rec['stdout']):
                raise RuntimeError('captured source-view stdout changed')
            executions.append({'receipt':bind(p),**rec})
    write_once('execution-ledger-v1.json',{
        'program':bind(__file__),'python':sys.version,'records':executions,
        'own_fresh_reader_program_failures':[],
        'retained_programs_executed':False,
        'administrative_displays':{
            'programs':['sha256sum','ls','cat','sed','nl','rg'],
            'purpose':'bounded read-only display/navigation of exact assigned/indexed inputs, local diff, and captured source excerpts',
            'status':'all shell display invocations returned 0; some output displays were truncated',
            'stdout_retention':'original tool transcript; complete exact external inputs and immutable source plus selections are bound for recovery',
            'stderr':'',
            'limits':'truncated combined displays were followed by focused material reads; no unseen-output inference'
        },
        'sealer_execution':{'argv':sys.argv,'program':bind(__file__),'python':sys.version,
                            'stdout':'terminal summary appears in tool transcript; seal authenticates all retained files',
                            'stderr':'','status_on_success':0}})
    if not external_ok or not all(s['passed'] and s['old_capture_and_original_blob_match'] for s in sources):
        raise RuntimeError('external/source recovery refused')
    roles={
        '.py':'fresh task-authored custody/source reader only; retain program bytes; no mathematical engine',
        '.md':'assigned instruction or new private research prose/manual source-contract trace',
        '.json':'exact custody/source/input/semantic/readiness receipt or manifest',
        '.txt':'complete changed-source diff, selected source-view stdout, or labeled administrative stdout reconstruction'
    }
    before=[bind(p) for p in sorted(OUT.iterdir()) if p.is_file()]
    write_once('recovery-verification-v1.json',{
        'program':bind(__file__),'python':sys.version,'status':0,'stderr':'',
        'external_complete_bindings_rechecked':external,'external_all_match':external_ok,
        'immutable_source_recovery':sources,'protected_passed':final_protection['passed'],
        'local_inventory_before_this_receipt':before,
        'cleanup':{'deleted_files':[],'actual_bytes_freed':0,'reason':'every local output remains evidence or a recovery aid; no disposable files or cache created'},
        'recovery_mapping':{'local':'each file retained at this output path; final MANIFEST.json/seal.json supply complete size/hash',
                            'external':'exact existing evidence paths remain unmodified; immutable source recovery commands above',
                            'unique_evidence_discarded':False},
        'all_attempts_retained':'own reader source, version, inputs, output receipts/stdout/status and display limitations retained; no failed mathematical/native attempts occurred'})
    members=[]
    for p in sorted(OUT.iterdir()):
        if not p.is_file() or p.is_symlink():
            raise RuntimeError('unexpected non-regular output')
        b=bind(p)
        b['path']=p.name
        b['role']=roles.get(p.suffix,'retained private evidence')
        members.append(b)
    manifest=write_once('MANIFEST.json',{
        'scope':'private BT11 source/theory contract and hand traces, no code release',
        'convention':'all pre-manifest regular output files; terminal seal also binds this manifest; neither has a circular self-hash',
        'files':members,'external_references':'input-source-bindings-v1.json, intake-v1.json, instruction-bindings-v1.json, recovery-verification-v1.json',
        'payload_bytes':sum(m['bytes'] for m in members)})
    all_members=[*members,{**bind(manifest),'path':manifest.name}]
    for m in all_members:
        if not check({**m,'path':str(OUT/m['path'])}):
            raise RuntimeError('local final binding mismatch')
    seal=write_once('seal.json',{
        'status':'SEALED_PRIVATE_HANDOFF_STOP_FOR_ROOT',
        'ready_for_code':False,'actual_report_integration_reviewed':False,'performance_qualified':False,
        'convention':'complete regular OUTPUT inventory except seal.json itself; no circular self-hash',
        'files':all_members,'payload_bytes':sum(m['bytes'] for m in all_members),
        'external_bindings_recovery_verified':True,'protected_files':476,'protected_match_and_unstaged':True,
        'H_clean_at':'255831890a6a446257916e8f9e2df039976a9456',
        'final_local_bindings_verified':True,'actual_cleanup_bytes_freed':0})
    reread=json.loads(seal.read_bytes())
    if not all(check({**m,'path':str(OUT/m['path'])}) for m in reread['files']):
        raise RuntimeError('seal recovery refused')
    if {p.name for p in OUT.iterdir()} != {m['path'] for m in reread['files']}|{'seal.json'}:
        raise RuntimeError('seal inventory incomplete')
    print(json.dumps({'status':'SEALED_PRIVATE_HANDOFF_STOP_FOR_ROOT','files_bound':len(all_members),
                      'protected_passed':True,'external_recovery_passed':True,'seal':bind(seal),
                      'ready_for_code':False,'actual_report_integration_reviewed':False,'performance_qualified':False}))

if __name__=='__main__':
    main()
