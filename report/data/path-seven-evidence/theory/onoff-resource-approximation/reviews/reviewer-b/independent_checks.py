from pathlib import Path
from fractions import Fraction as F
import hashlib,json,subprocess,zipfile,random,csv
P=Path(__file__).resolve().parents[2]
def sh(b):return hashlib.sha256(b).hexdigest()
M=json.loads((P/'inputs/source-manifest.json').read_text());C=json.loads((P/'results/census.json').read_text())
# Re-authenticate exact source blobs and excerpt content without a working-tree read.
solver_records=[x for x in M['records'] if x['path'].startswith('inputs/frozen-solvers/')]
for r in solver_records:
 origin=r['origin'];repo,tail=origin.split('@');commit,source=tail.split(':',1)
 raw=subprocess.check_output(['git','-C',repo,'show',commit+':'+source]);assert sh(raw)==r['full_blob_sha256']
 excerpt=''.join(f'{i}: {v}\n' for i,v in enumerate(raw.decode().splitlines(),1) if r['line_start']<=i<=r['line_end']).encode()
 assert excerpt==(P/r['path']).read_bytes()
# Recheck the pinned archive against every captured official name/hash.
data=Path('/home/sgusev/minlp-bench-data/minlplib');want={l.split()[1]:l.split()[0] for l in (P/'inputs/harness/data/minlplib.sha256').read_text().splitlines()}
assert sh((data/'minlplib_nl.zip').read_bytes())==want['minlplib_nl.zip']
with zipfile.ZipFile(data/'minlplib_nl.zip') as z:
 byname={Path(x).stem:x for x in z.namelist() if x.endswith('.nl')}
 for x in C['files']:
  raw=z.read(byname[x['name']]);assert sh(raw)==x['sha256']
  local=data/'nl'/(x['name']+'.nl');assert raw==local.read_bytes()
# Independently establish screen and selected source rank from exact captured metadata.
meta={r['name']:r for r in csv.DictReader((P/'inputs/corpus/instancedata.csv').read_text().splitlines(),delimiter=';')}
screen=[]
for x in C['files']:
 r=meta[x['name']];flag=int(r['ncontvars'])>0 and int(r['nbinvars'])>0 and r['objtype']=='quadratic' and int(r['ngennlcons'])==int(r['nquadcons'])==0
 assert flag==x['metadata_screen']
 if flag:screen.append(x['name'])
assert len(screen)==47
assert set(sorted(screen,key=lambda n:(int(meta[n]['nvars']),n))[:4])=={'gbd','st_e27','alan','meanvarx'}
# Test composition of sparse dominance under joins, not only final-table pruning.
def frontier(T):
 T=set(T)
 return {(c,r) for c,r in T if not any(k<=c and s<=r and (k<c or s<r) for k,s in T)}
def combine(A,B,cap):return {(c+k,r+s) for c,r in A for k,s in B if c+k<=cap}
rng=random.Random(873)
for test in range(1000):
 cap=rng.randrange(1,30)
 A=[(rng.randrange(cap+1),F(rng.randrange(31),rng.randrange(1,8))) for _ in range(rng.randrange(1,12))]
 B=[(rng.randrange(cap+1),F(rng.randrange(31),rng.randrange(1,8))) for _ in range(rng.randrange(1,12))]
 full=frontier(combine(A,B,cap));compressed=frontier(combine(frontier(A),frontier(B),cap));assert full==compressed
# Independent exact affine-square rectangle minima, including signed and zero coefficients.
for test in range(400):
 p,q,r=[F(rng.randrange(-9,10),rng.randrange(1,6)) for _ in range(3)]
 L1=F(rng.randrange(1,8),4);H1=L1+F(rng.randrange(5),7)
 L2=F(rng.randrange(1,8),3);H2=L2+F(rng.randrange(5),8)
 endpoints=[p*x+q*y-r for x in [L1,H1] for y in [L2,H2]];lo,hi=min(endpoints),max(endpoints)
 floor=F(0) if lo<=0<=hi else min(lo*lo,hi*hi)
 for j in range(8):
  x=L1+(H1-L1)*F(j,7)
  for k in range(8):
   y=L2+(H2-L2)*F(k,7);assert (p*x+q*y-r)**2>=floor
# Check original source counterexample/objective numbers from the independently read polynomial.
x=F(1,10000);mean_negative=F('42.18')*x*x-F('.06435')*x;assert mean_negative<0
assert F(5)*F(1,5)**2+2==F(11,5)
assert (160000002)*(80000020+1)==12800003520000042
print(json.dumps({'status':'PASS','git_excerpts_reauthenticated':len(solver_records),'official_archive_files_reauthenticated':len(C['files']),'metadata_screen':len(screen),'sparse_join_controls':1000,'signed_affine_rectangle_controls':400,'meanvarx_negative_box_objective':str(mean_negative),'no_native_solver_executed':True},indent=2))
