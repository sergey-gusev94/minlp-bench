"""Read-only verification of the sealed packet, source bindings and preserved refs."""
from pathlib import Path
import hashlib
import json
import subprocess

OUT = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/repo/discopt-dev')
def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def git(*args):
    return subprocess.check_output(['git', *args], cwd=REPO, text=True)
# Reference output uses refname/object while ls-remote uses object/refname.
def local_refs(text):
    return dict(line.split() for line in text.splitlines())
def remote_refs(text):
    return dict(reversed(line.split()) for line in text.splitlines())

def verify_source():
    source = json.loads((OUT/'source.json').read_text())
    for group in ['changed_files','package_python']:
        for rel, expected in source[group].items():
            b = subprocess.check_output(['git','show',source['head']+':'+rel],cwd=REPO)
            assert hashlib.sha256(b).hexdigest()==expected, rel
    assert git('rev-parse',source['head']+'^{tree}').strip()==source['tree']
    return source

def verify_manifest(name):
    manifest = json.loads((OUT/name).read_text())
    for rel, record in manifest['files'].items():
        p = OUT/rel
        assert p.stat().st_size==record['bytes'], rel
        assert sha(p)==record['sha256'], rel
    return len(manifest['files'])

if __name__=='__main__':
    source=verify_source()
    ready=json.loads((OUT/'ready.json').read_text())
    assert sha(OUT/'payload-manifest.json')==ready['payload_manifest']['sha256']
    count=verify_manifest('payload-manifest.json')
    for review in ready['reviews']:
        assert sha(OUT/review['receipt']['path'])==review['receipt']['sha256']
        assert sha(OUT/review['review']['path'])==review['review']['sha256']
        r=json.loads((OUT/review['receipt']['path']).read_text())
        binding=r.get('identity',r.get('source'))
        assert r['status']=='PASS' and not r['findings']
        for key in ['head','base','tree']:
            assert binding[key]==source[key]
        assert binding['source_json_sha256']==sha(OUT/'source.json')
        hashes={p:(v['sha256'] if isinstance(v,dict) else v)
                for p,v in binding['changed_files'].items()}
        assert hashes==source['changed_files']
    before=json.loads((OUT/'before.json').read_text())
    now=local_refs(git('for-each-ref','--format=%(refname) %(objectname)'))
    assert all(now.get(k)==v for k,v in local_refs(before['refs']).items())
    remote=remote_refs(git('ls-remote','origin'))
    assert all(remote.get(k)==v for k,v in remote_refs(before['remote_refs']).items())
    assert remote['refs/heads/'+ready['PR']['branch']]==source['head']
    assert git('rev-parse',ready['PR']['branch']).strip()==source['head']
    assert git('rev-parse','HEAD').strip()==before['head']
    assert git('branch','--show-current').strip()==before['branch']
    assert not git('status','--porcelain')
    link=REPO/'python/discopt/_rust.abi3.so'
    assert str(link.readlink())==before['extension']['link']
    assert sha(link)==before['extension']['target_sha256']
    assert ready['source']['head']==source['head']
    print(json.dumps({'status':'PASS','payload_files':count,'source':source['head'],
                      'checkout_restored':True,'old_local_refs_unchanged':True,
                      'old_remote_refs_unchanged':True,'extension_unchanged':True}))
