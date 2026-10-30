from pathlib import Path
import hashlib,json,subprocess
O=Path(__file__).resolve().parent;repo='/home/sgusev/repo/discopt-dev';sha='8740242d1688072bd9b444cc106a5b2370ccad86'
base=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/bt03-objective-stopping/source-gate');prov=json.loads((base/'runtime-provenance.json').read_text());rows=[]
files=subprocess.check_output(['git','-C',repo,'ls-tree','-r',sha,'python/discopt']).decode().splitlines();wanted=[(line.split()[2],line.split('\t')[1]) for line in files if line.endswith('.py')]
proc=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for obj,name in wanted:
 proc.stdin.write((obj+'\n').encode());proc.stdin.flush();header=proc.stdout.readline();size=int(header.split()[2]);data=proc.stdout.read(size);assert proc.stdout.read(1)==b'\n';target=base/'runtime'/name[len('python/'):];assert target.read_bytes()==data,name;rows.append({'path':str(target),'git_blob':obj,'sha256':hashlib.sha256(data).hexdigest()})
proc.stdin.close();assert proc.wait()==0
# Recheck prior frozen native source facility and binary/wheel bindings, without building.
for item in prov['verified_files']:
 for target in item['targets']:
  assert hashlib.sha256(Path(target).read_bytes()).hexdigest()==item['sha256'],target
ext=base/'runtime/discopt/_rust.abi3.so';assert hashlib.sha256(ext.read_bytes()).hexdigest()==prov['extension_sha256']
for solver in json.loads((O/'inputs/solver-manifest.json').read_text()):
 data=subprocess.check_output(['git','-C','/home/sgusev/repo/'+solver['solver']+'-dev','show',solver['commit']+':'+solver['path']]);assert data==(O/'inputs'/solver['solver']/solver['path']).read_bytes()
result={'status':'PASS','baseline':sha,'python_files':len(rows),'python_git_bindings':rows,'prior_manifest_sha256':hashlib.sha256((base/'runtime-provenance.json').read_bytes()).hexdigest(),'extension_sha256':prov['extension_sha256'],'wheel':prov['wheel'],'wheel_sha256':prov['wheel_sha256'],'caveat':'Exact installed Python/native source facility recheck and prior wheel binding; no independent binary rebuild/attestation and no native arithmetic proof.'}
with (O/'diagnostics/source-verification.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
(O/'inputs/prior-runtime-provenance.json').write_bytes((base/'runtime-provenance.json').read_bytes())
print('PASS Python git blobs',len(rows),'native facility entries',len(prov['verified_files']))
