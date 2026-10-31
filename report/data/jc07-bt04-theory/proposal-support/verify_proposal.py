"""Verify publication transport only; never execute scientific or native code."""
from pathlib import Path
import argparse, collections, gzip, hashlib, json, subprocess

HERE=Path(__file__).resolve().parent
DEFAULT=HERE/'proposed'
ACTUAL=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(data):return hashlib.sha256(data).hexdigest()
def verify(root):
    doc=json.loads((root/'report/data/jc07-bt04-theory/copy-omission-manifest.json').read_text())
    files=doc['files'];counts=collections.Counter();cache={}
    for e in files:
        original=Path(e['source']).read_bytes()
        assert len(original)==e['source_bytes'] and sha(original)==e['source_sha256'],e['source']
        action=e['action'];counts[action]+=1
        if action in ['copy','gzip']:
            payload=(root/e['destination']).read_bytes()
            assert len(payload)==e['payload_bytes'] and sha(payload)==e['payload_sha256'],e['destination']
            decoded=gzip.decompress(payload) if action=='gzip' else payload
            assert decoded==original,e['destination']
        elif action=='reference':
            key=(e['reference_repository'],e['reference_commit'],e['reference_path'])
            if key not in cache:
                cache[key]=subprocess.check_output(['git','show',e['reference_commit']+':'+e['reference_path']],cwd=e['reference_repository'])
            assert cache[key]==original,e['reference_path']
        else:
            assert action=='omit' and e['source_relative'] in ['standalone.pdf','standalone.aux','standalone.out','report-driver.pdf','report-driver.aux','report-driver.out']
    assert dict(counts)==doc['actions'] and len(files)==420
    for topic,slug,source in [('jc07','budget-star-support','report-component.tex'),('bt04','pform-batch-screens','bt04.tex')]:
        leaf=root/f'report/chapters/evidence/{slug}.tex'
        source=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory')/slug/source
        assert leaf.read_bytes()==source.read_bytes(),leaf
    manifest=HERE/'application-manifest.json'
    if manifest.exists():
        entries=json.loads(manifest.read_text())['files']
        for e in entries:
            p=root/e['destination'];assert sha(p.read_bytes())==e['sha256'] and p.stat().st_size==e['bytes'],e['destination']
    protected=json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files']
    assert len(protected)==476 and all(sha((ACTUAL/p).read_bytes())==h for p,h in protected.items())
    return {'status':'PASS','root':str(root),'original_file_entries':len(files),'actions':dict(counts),'reference_objects_read':len(cache),'application_files':len(entries) if manifest.exists() else None,'byte_identical_author_leaves':2,'protected_files_unchanged':476,'scientific_or_native_programs_executed':0}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--actual-root',type=Path);args=parser.parse_args()
    print(json.dumps(verify(args.actual_root or DEFAULT),indent=2))
