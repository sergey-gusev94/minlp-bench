from pathlib import Path
import hashlib,json,subprocess
HERE=Path(__file__).resolve().parent
D=HERE.parents[1]
T=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge')
out={}
for name,root,manifest,expected in [('pilot',D,'manifest.json','38cdc0cc6e37cb0ae89a6875960ccff2ea1a2067405c908a0afa3d64643dfde5'),('theory',T,'content-manifest.json','53d129ed4a2e28d328864b51a52faa5875c41a39c48c77ceeb20f8476d59b248')]:
 p=root/manifest;actual=hashlib.sha256(p.read_bytes()).hexdigest();need=expected==actual
 rows=json.loads(p.read_text())['files'];bad=[]
 for row in rows:
  b=(root/row['path']).read_bytes()
  if len(b)!=row['bytes'] or hashlib.sha256(b).hexdigest()!=row['sha256']:bad.append(row['path'])
 out[name]={'manifest_sha256':actual,'expected_match':need,'files':len(rows),'bad':bad}
 if bad or not need:raise ValueError(out[name])
freeze=json.loads((D/'freeze.json').read_text())
R=Path('/home/sgusev/repo/discopt-dev')
for row in freeze['feature_files']:
 b=subprocess.check_output(['git','-C',str(R),'show',freeze['head']+':'+row['path']])
 if hashlib.sha256(b).hexdigest()!=row['sha256']:raise ValueError(row['path'])
out['feature_files']=freeze['feature_files']
out['initial_head']=freeze['head']
(HERE/'packet-verification-initial.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
# Reuse the fully read independent raw-NL decoder and tree verifier from the
# accepted prior review, redirecting every write to this review directory.
old=T/'reviews/a/final_checks.py';s=old.read_text()
s=s.replace('HERE = Path(__file__).resolve().parent', 'HERE = Path('+repr(str(HERE))+')')
s=s.replace('D = HERE.parents[1]', 'D = Path('+repr(str(T))+')')
(HERE/'theory_checks_redirected.py').write_text(s)
exec(compile(s,str(old),'exec'),{'__file__':str(old),'__name__':'__main__'})
