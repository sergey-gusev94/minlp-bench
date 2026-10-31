"""Read-only publication transport verification. No scientific/native program runs."""
from pathlib import Path
import argparse,collections,gzip,hashlib,json,subprocess
HERE=Path(__file__).resolve().parent
def sha(data):return hashlib.sha256(data).hexdigest()
def verify(root):
    inv=json.loads((root/'report/data/scip-ot02-native-deferral/copy-omission-manifest.json').read_text())
    counts=collections.Counter();cache={}
    for e in inv['files']:
        original=Path(e['source']).read_bytes()
        assert len(original)==e['source_bytes'] and sha(original)==e['source_sha256'],e['source']
        action=e['action'];counts[action]+=1
        if action in ['copy','gzip']:
            payload=(root/e['destination']).read_bytes()
            assert sha(payload)==e['payload_sha256'] and len(payload)==e['payload_bytes']
            assert (gzip.decompress(payload) if action=='gzip' else payload)==original
        elif action=='reference':
            key=(e['reference_repository'],e['reference_commit'],e['reference_path'])
            if key not in cache:cache[key]=subprocess.check_output(['git','show',key[1]+':'+key[2]],cwd=key[0])
            payload=cache[key];assert sha(payload)==e['reference_payload_sha256'] and len(payload)==e['reference_payload_bytes']
            assert (gzip.decompress(payload) if e['reference_encoding']=='gzip' else payload)==original
        else:assert action=='omit' and e['reason']
    assert dict(counts)==inv['actions'] and len(inv['files'])==780
    app=json.loads((HERE/'application-manifest.json').read_text())
    for e in app['files']:
        payload=(root/e['destination']).read_bytes()
        assert len(payload)==e['bytes'] and sha(payload)==e['sha256'],e['destination']
    author=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-ot02/implementation.tex').read_bytes()
    assert (root/'report/chapters/evidence/scip-ot02-native-deferral.tex').read_bytes()==author
    protected=json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files']
    actual=Path('/home/sgusev/worktrees/minlp-campaign-report')
    assert len(protected)==476 and all(sha((actual/p).read_bytes())==h for p,h in protected.items())
    return {'status':'PASS','root':str(root),'application_files':len(app['files']),'original_identity_entries':780,'actions':dict(counts),'unique_immutable_reference_objects':len(cache),'author_leaf_byte_identical':True,'protected_files_unchanged':476,'scientific_native_or_checker_reruns':0,'shared_or_original_writes':0}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--actual-root',type=Path);args=ap.parse_args()
    print(json.dumps(verify(args.actual_root or HERE/'proposed'),indent=2))
