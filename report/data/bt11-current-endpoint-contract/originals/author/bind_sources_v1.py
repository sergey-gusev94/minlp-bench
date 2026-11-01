"""Bound source/input authentication only; no mathematical or native execution."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from read_inputs_v1 import OUT, TRIAGE, ENV, bind

def main():
    names = {'E01','E02','E03','E04','E13','E19','E20','E21','E22','E23','E24','E25'}
    index = json.loads((TRIAGE / 'evidence-index.json').read_bytes())
    bindings = []
    for e in index['entries']:
        if e['id'] not in names:
            continue
        for expected in e['files']:
            actual = bind(expected['path'])
            actual.update(evidence_id=e['id'], material_role=e['scope'], expected=expected,
                          matches=actual['bytes'] == expected['bytes'] and actual['sha256'] == expected['sha256'])
            bindings.append(actual)
    source_index = json.loads((TRIAGE / 'source-bindings.json').read_bytes())
    repo, rev = source_index['repository_read_only'], source_index['revision']
    def get(*args):
        cmd = ['git', '-C', repo, *args]
        r = subprocess.run(cmd, env=ENV, capture_output=True)
        if r.returncode:
            raise RuntimeError((cmd,r.returncode,r.stderr.decode()))
        return r.stdout
    commit = get('cat-file', 'commit', rev)
    sources=[]
    for e in source_index['files']:
        if e.get('family') != 'BT08' or e['source_path'] not in {'src/scip/prop_obbt.c','src/scip/scip_lp.c','src/scip/lp.c','src/scip/var.c'}:
            continue
        object_id = get('rev-parse', rev + ':' + e['source_path']).decode().strip()
        b = get('cat-file','blob',object_id)
        sha = hashlib.sha256(b).hexdigest()
        old = Path(e['capture']).read_bytes()
        sources.append({'source_path':e['source_path'], 'revision':rev, 'blob':object_id,
                        'bytes':len(b), 'sha256':sha,'expected':e,
                        'capture_binding':bind(e['capture']),
                        'capture_git_blob':hashlib.sha1(b'blob '+str(len(old)).encode()+b'\0'+old).hexdigest(),
                        'matches':object_id == e['b4_blob'] and len(b)==e['b4_bytes'] and sha==e['b4_sha256'],
                        'material_role':'exact b4 consumer' if e['source_path'].endswith('prop_obbt.c') else 'direct LP/variable state and acquisition ownership contract'})
    diff = get('diff', 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',rev,'--','src/scip/lp.c','src/scip/var.c')
    diff_path=OUT/'b4-lp-var-diff-v1.txt'
    if diff_path.exists():
        raise FileExistsError(diff_path)
    diff_path.write_bytes(diff)
    result={'program':bind(__file__),'python':sys.version,'argv':sys.argv,
            'bindings':bindings,'sources':sources,'source_index':bind(TRIAGE/'source-bindings.json'),
            'commit_sha256':hashlib.sha256(commit).hexdigest(),
            'commit_matches':hashlib.sha256(commit).hexdigest()==source_index['commit_object_sha256'],
            'diff':bind(diff_path),'diff_expected':source_index['changed_context'],
            'diff_matches':len(diff)==source_index['changed_context']['exact_diff_bytes'] and hashlib.sha256(diff).hexdigest()==source_index['changed_context']['exact_diff_sha256'],
            'git_environment':'all inherited GIT_* stripped; GIT_OPTIONAL_LOCKS=0',
            'source_stdout_recovery':'complete git blob stdout recoverable from immutable revision:path and complete SHA256; diff stdout retained in b4-lp-var-diff-v1.txt',
            'stderr':'','returncode':0}
    result['passed']=all(b['matches'] for b in bindings) and len(sources)==4 and all(s['matches'] for s in sources) and result['commit_matches'] and result['diff_matches']
    p=OUT/'input-source-bindings-v1.json'
    if p.exists():
        raise FileExistsError(p)
    p.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'receipt':str(p),'passed':result['passed'],'evidence_files':len(bindings),'sources':len(sources)}))
    return 0 if result['passed'] else 1

if __name__=='__main__':
    sys.exit(main())
