"""New stdlib inventory/seal verifier. Run only for this disjoint packet."""
from pathlib import Path
import hashlib,json,sys
P=Path(__file__).resolve().parents[1]

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(path,data):path.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
def reviewed(p):
    s=p.relative_to(P).as_posix()
    return s.startswith('reviews/final-A/') or s.startswith('reviews/final-B/')
def content():
    return [p for p in sorted(P.rglob('*')) if p.is_file() and not reviewed(p) and p.name not in ('MANIFEST.json','SEAL.json')]
def inventory(paths):return [{'path':p.relative_to(P).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in paths]
def check_items(items):
    for r in items:
        p=P/r['path']
        if not p.is_file() or p.stat().st_size!=r['bytes'] or sha(p)!=r['sha256']:raise ValueError('mismatch '+str(p))
def check_source():
    for x in json.loads((P/'inputs/source-index.json').read_text()):
        if 'path' not in x:continue
        p=P/x['path'];b=p.read_bytes()
        if sha(p)!=x['sha256'] or hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()!=x['git_blob']:raise ValueError('source hash/blob')
    for filename in ['capture-index.json','originals-index.json','report-index.json']:
        for x in json.loads((P/'inputs'/filename).read_text()):
            if 'path' in x and sha(P/x['path'])!=x['sha256']:raise ValueError('input hash '+x['path'])
def verify_content():
    m=json.loads((P/'MANIFEST.json').read_text());check_items(m['files']);check_source()
    if set(x['path'] for x in m['files'])!={p.relative_to(P).as_posix() for p in content()}:raise ValueError('content file set drift')
    return m

def main():
    mode=sys.argv[1]
    if mode=='manifest':
        check_source();dump(P/'MANIFEST.json',{'family':'IM09','schema':'im09-content-v1','review_scope':'new IM09 theory/checker and affected immutable-source contracts only','exclusions':['MANIFEST.json','SEAL.json','reviews/final-A/**','reviews/final-B/**'],'files':inventory(content())})
    elif mode=='content':verify_content()
    elif mode=='seal':
        verify_content();h=sha(P/'MANIFEST.json')
        for label in ['A','B']:
            review=P/'reviews'/('final-'+label)/'review.md'
            if not review.is_file():raise ValueError('missing independent final review')
            s=review.read_text()
            if h not in s or 'PASS' not in s:raise ValueError('review does not bind passing final bytes')
        dump(P/'SEAL.json',{'family':'IM09','schema':'im09-final-seal-v1','manifest_sha256':h,'ready_for_code':False,'report_integration_pending':True,'native_speed_established':False,'files':inventory([P/'MANIFEST.json']+[p for p in sorted(P.rglob('*')) if p.is_file() and reviewed(p)])})
    elif mode=='verify':
        verify_content();s=json.loads((P/'SEAL.json').read_text());check_items(s['files'])
        if s['manifest_sha256']!=sha(P/'MANIFEST.json'):raise ValueError('manifest seal mismatch')
        allowed={x['path'] for x in s['files']}|{x['path'] for x in json.loads((P/'MANIFEST.json').read_text())['files']}|{'SEAL.json'}
        actual={p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file()}
        if actual!=allowed:raise ValueError('unsealed files')
    else:raise ValueError(mode)
    print('PASS '+mode)
if __name__=='__main__':main()
