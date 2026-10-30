"""Read-only transport/identity verification; no scientific/native execution."""
from pathlib import Path
import argparse,collections,gzip,hashlib,json,subprocess
HERE=Path(__file__).resolve().parent
ACTUAL=Path('/home/sgusev/worktrees/minlp-campaign-report')
BASE=Path('/home/sgusev/work/minlp-theory-speed-20261030')
DATA='report/data/discopt-im02-local-pilot'
sha=lambda b:hashlib.sha256(b).hexdigest()
def verify(root):
    doc=json.loads((root/DATA/'copy-omission-manifest.json').read_text());counts=collections.Counter();cache={}
    def git(repo,commit,path):
        key=(repo,commit,path)
        if key not in cache:cache[key]=subprocess.check_output(['git','show',commit+':'+path],cwd=repo)
        return cache[key]
    for e in doc['files']:
        if e['source_kind'] in ['feature_Git_object','unchanged_Rust_build_Git_object']:
            source=git(e['source_repository'],e['source_commit'],e['source_relative'])
        else:source=Path(e['source']).read_bytes()
        assert len(source)==e['source_bytes'] and sha(source)==e['source_sha256'],e
        counts[e['action']]+=1
        if e['action'] in ['copy','gzip']:
            payload=(root/e['destination']).read_bytes();assert len(payload)==e['payload_bytes'] and sha(payload)==e['payload_sha256']
            assert (gzip.decompress(payload) if e['action']=='gzip' else payload)==source
        elif e['action']=='reference':assert git(e['reference_repository'],e['reference_commit'],e['reference_path'])==source
        else:assert e['action']=='omit' and e['reason']
    assert len(doc['files'])==415 and dict(counts)==doc['actions']
    packet=BASE/'native-pilots/discopt-im02'
    for rel,h in doc['packet_before_sha256'].items():assert sha((packet/rel).read_bytes())==h
    assert (root/'report/chapters/evidence/discopt-im02-integer-floor.tex').read_bytes()==(packet/'implementation.tex').read_bytes()
    for e in json.loads((HERE/'application-manifest.json').read_text())['files']:
        data=(root/e['destination']).read_bytes();assert sha(data)==e['sha256'] and len(data)==e['bytes']
    protected=json.loads((BASE/'preserved-worktree.json').read_text())['files']
    assert len(protected)==476 and all(sha((ACTUAL/p).read_bytes())==h for p,h in protected.items())
    return {'status':'PASS','root':str(root),'inventory_entries':len(doc['files']),'actions':dict(counts),'immutable_Git_objects_read':len(cache),'packet_files_unchanged':len(doc['packet_before_sha256']),'exact_author_leaf':True,'application_files':len(json.loads((HERE/'application-manifest.json').read_text())['files']),'protected_files_unchanged':476,'scientific_native_test_or_capture_runs':0,'root_preflight_namespace':'New ROOT preflight artifacts are separate from the 268 original frozen pilot/report/publication files; ROOT integrates them separately.'}
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--actual-root',type=Path);args=parser.parse_args()
    print(json.dumps(verify(args.actual_root or HERE/'proposed'),indent=2))
