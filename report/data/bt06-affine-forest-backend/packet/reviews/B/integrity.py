from pathlib import Path
import hashlib,json
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/affine-forest-backend');R=Path(__file__).parent
h=lambda b:hashlib.sha256(b).hexdigest()
m=P/'content-manifest.json';assert h(m.read_bytes())=='28a71196a4cfc4df4f30c0b0b119d481727a7807ff7eab83b1132621292f558f'
manifest=json.loads(m.read_text());verified=[]
for x in manifest['files']:
 p=P/x['path'];b=p.read_bytes();assert len(b)==x['bytes'] and h(b)==x['sha256'],x['path'];verified.append(x)
ix=json.loads((P/'inputs/index.json').read_text());sources=[]
for x in ix:
 p=P/x['path'];b=p.read_bytes();assert h(b)==x['sha256'] and len(b)==x['bytes']
 if 'git_blob' in x:
  actual=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert actual==x['git_blob']
  solver=x['path'].split('/')[1];sourcepath='/'.join(x['path'].split('/')[2:])
  tree=(P/'inputs'/solver/'tree.txt').read_text().splitlines()
  assert any(line.split('\t')==['100644 blob '+actual,sourcepath] for line in tree),(actual,sourcepath)
  sources.append(dict(path=x['path'],git_blob=actual,sha256=h(b)))
# Reconstruct each captured commit's object ID, authenticating the released root.
commits=[]
for solver,want in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86'),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]:
 b=(P/'inputs'/solver/'commit.txt').read_bytes();actual=hashlib.sha1(b'commit '+str(len(b)).encode()+b'\0'+b).hexdigest();assert actual==want;commits.append(dict(solver=solver,commit=actual))
out=dict(manifest_sha256=h(m.read_bytes()),verified_files=len(verified),input_files=len(ix),verified_source_blobs=sources,verified_commit_objects=commits)
(R/'integrity-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
