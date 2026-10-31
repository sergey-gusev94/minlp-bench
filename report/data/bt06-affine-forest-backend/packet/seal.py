"""Simple content/final manifests. No self-referential hashes."""
from pathlib import Path
import hashlib,json,sys
P=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def entries(content=False):
    out=[]
    for p in sorted(P.rglob('*')):
        if not p.is_file():continue
        rel=str(p.relative_to(P))
        if rel in ['content-manifest.json','manifest.json','seal.json']:continue
        if content and (rel.startswith('reviews/') or rel in ['completion.md','review-dispositions.md']):continue
        out.append(dict(path=rel,bytes=p.stat().st_size,sha256=digest(p)))
    return out
if sys.argv[1]=='content':
    (P/'content-manifest.json').write_text(json.dumps(dict(schema=1,scope='all frozen packet content except review outputs and final administrative completion files',files=entries(True)),indent=2)+'\n')
elif sys.argv[1]=='verify':
    target=P/(sys.argv[2] if len(sys.argv)>2 else 'content-manifest.json')
    m=json.loads(target.read_text())
    for x in m['files']:
        p=P/x['path'];assert p.stat().st_size==x['bytes'] and digest(p)==x['sha256'],x['path']
    print(json.dumps(dict(manifest=target.name,sha256=digest(target),verified_files=len(m['files'])),indent=2))
elif sys.argv[1]=='final':
    e=entries(False);e.append(dict(path='content-manifest.json',bytes=(P/'content-manifest.json').stat().st_size,sha256=digest(P/'content-manifest.json')))
    (P/'manifest.json').write_text(json.dumps(dict(schema=1,files=e),indent=2)+'\n')
    (P/'seal.json').write_text(json.dumps(dict(family='BT06',manifest_sha256=digest(P/'manifest.json'),content_manifest_sha256=digest(P/'content-manifest.json'),ready_for_code=False,report_integration_pending=True,native_speed_established=False,scope='new BT06 packet only; two independent scoped reviews; no shared integration'),indent=2)+'\n')
else:raise SystemExit('content | verify [manifest] | final')
