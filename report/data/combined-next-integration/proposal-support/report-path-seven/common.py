from pathlib import Path
import hashlib,json,subprocess
O=Path(__file__).resolve().parent
C=O.parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=O/'proposed'
HEAD='a0234554e6d7906b4a3f6e89085dc95883e3253a'
E='report/data/path-seven-evidence'
SPECS=[('OT02','nuclear-root-bounds','report-ready.tex'),('IM02','onehot-transport-monge','report.tex'),('IM04','curvature-allocation','report.tex'),('IM10','onoff-star-certificate','report.tex'),('BT05','coupled-pq-repair','report.tex'),('JC04','shared-scalar-graphs','report.tex'),('DC08','onoff-resource-approximation','report.tex')]
def h(b):return hashlib.sha256(b).hexdigest()
def sha(p):return h(p.read_bytes())
def load(p):return json.loads(p.read_bytes())
def dump(p,j):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2,allow_nan=False)+'\n')
def write(n,s):p=P/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
def put(n,b):p=P/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def ref(n):return {'path':n,'sha256':sha(P/n)}
def git(*args):return subprocess.check_output(['git','-C',str(R),*args])
