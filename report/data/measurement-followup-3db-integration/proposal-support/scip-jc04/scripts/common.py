from pathlib import Path
import hashlib,json,subprocess
P=Path(__file__).resolve().parents[1]
B=P.parent/'benchmark-41048856763'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
PUB='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
H='255831890a6a446257916e8f9e2df039976a9456'
BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
CAND='8cb2898625bb82136e9276f7037ace461912f7fb'
D='report/data/scip-shared-scalar-graphs/41048856763'
OWNER='report/chapters/shared-scalar-graphs.tex'
LEAF='report/results/scip-jc04-41048856763.tex'
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_text())
def write(p,b):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b.encode() if isinstance(b,str) else b)
def jw(p,v):write(p,json.dumps(v,indent=2,sort_keys=True)+'\n')
def git(c,p):return subprocess.check_output(['git','-C',str(R),'show',c+':'+p])
def ident(p):return {'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())}
