"""Read-only bounded acquisition; writes exclusively below this packet."""
from pathlib import Path
import hashlib,json,subprocess,csv,shutil
P=Path(__file__).resolve().parents[1]; N=Path('/home/sgusev/repo/minlp-notes'); H=Path('/home/sgusev/repo/minlp-bench'); C=Path('/home/sgusev/minlp-bench-data/minlplib')
def sha(b):return hashlib.sha256(b).hexdigest()
records=[]
def save(dst,b,origin,**kw):
 p=P/'inputs'/dst;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 records.append(dict(path=str(p.relative_to(P)),origin=str(origin),sha256=sha(b),bytes=len(b),**kw))
base='research-20261026-decomposition/'
files=['AGENTS.md',base+'directions/ellipsoid-resource-fptas.md',base+'directions/tracking-resource-fptas.md',base+'checks/ellipsoid_resource_fptas/support_bits.md',base+'checks/ellipsoid_zero_fee_frontier/addendum.md',base+'checks/heterogeneous_bands_prior/scout.md',base+'checks/tracking_resource_native_frontier/scout.md',base+'checks/weighted_resource_prior/scout.md']
for f in ['ellipsoid-resource-fptas-bindings.json','tracking-resource-fptas-bindings.json','tracking-resource-fptas-original-reviews.json','tracking-resource-native-audit.json','weighted-equality-fptas-bindings.json','quartic-resource-fptas-bindings.json']:
 files.append(base+'checks/continuation_parent/'+f)
for f in ['ellipsoid-resource-a-r1.md','ellipsoid-resource-b-r1.md','tracking-resource-fptas-a-r1.md','tracking-resource-fptas-b-r1.md','tracking-resource-fptas-a-r2.md','tracking-resource-fptas-b-r2.md']:
 files.append(base+'reviews/'+f)
for f in files:save('notes/'+f,(N/f).read_bytes(),N/f)
for f in ['PROTOCOL.md','report/topics/theory/resource-band.tex','report/topics/theory/count-frontier.tex','report/topics/theory/binary-count-forest.tex','report/topics/theory/cardinality-core.tex','report/topics/theory/constrained-counts.tex','report/topics/theory/grid-counts.tex','report/topics/theory/finite-fibers.tex']:
 q=Path('/home/sgusev/worktrees/minlp-campaign-report')/f;save('prior-report/'+f,q.read_bytes(),q)
for f in ['sets/full.txt','data/minlplib.sha256','solvers/discopt_worker.py','solvers/build_scip.sh']:
 save('harness/'+f,(H/f).read_bytes(),H/f)
for f in ['expanded-topic-common.md','expanded-topic-specs.json']:
 q=Path('/home/sgusev/work/minlp-theory-speed-20261030/handoffs')/f;save('authorization/'+f,q.read_bytes(),q)
for f in ['root-authorization.json','theory-first-gate.md','protocol-preflight.md']:
 q=Path('/home/sgusev/work/minlp-theory-speed-20261030')/f;save('authorization/'+f,q.read_bytes(),q)
q=Path('/tmp/minlp-audit-decomposition.md');save('authorization/decomposition-audit.md',q.read_bytes(),q)
commits={'discopt':'8740242d1688072bd9b444cc106a5b2370ccad86','scip':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'}
# Excerpts bind the full Git blob; no source-absence inference is made.
excerpts={'discopt':[('python/discopt/modeling/core.py',14016,14095),('python/discopt/solver.py',3969,4227)],'scip':[('src/scip/reader_nl.cpp',400,900),('src/scip/reader_nl.cpp',1590,1640),('src/scip/nlhdlr_perspective.c',1,120),('src/scip/nlhdlr_quadratic.c',1,150),('src/scip/nlhdlr_convex.c',1,130)]}
for solver,items in excerpts.items():
 repo=Path('/home/sgusev/repo')/(solver+'-dev');commit=commits[solver]
 for f,lo,hi in items:
  b=subprocess.check_output(['git','-C',str(repo),'show',commit+':'+f]);blob=subprocess.check_output(['git','-C',str(repo),'rev-parse',commit+':'+f],text=True).strip()
  out=''.join(f'{i}: {line}\n' for i,line in enumerate(b.decode().splitlines(),1) if lo<=i<=hi).encode()
  save('frozen-solvers/'+solver+'/'+Path(f).name+f'.{lo}-{hi}.excerpt',out,f'{repo}@{commit}:{f}',full_blob_sha256=sha(b),git_blob=blob,line_start=lo,line_end=hi)
# Authenticate official archive/data and every full-set file, without inferring grammar.
meta_bytes=(C/'instancedata.csv').read_bytes();save('corpus/instancedata.csv',meta_bytes,C/'instancedata.csv')
expected=dict((l.split()[1],l.split()[0]) for l in (H/'data/minlplib.sha256').read_text().splitlines())
assert sha(meta_bytes)==expected['instancedata.csv']
assert sha((C/'minlplib_nl.zip').read_bytes())==expected['minlplib_nl.zip']
import zipfile
names=[x.strip() for x in (H/'sets/full.txt').read_text().splitlines() if x.strip() and not x.startswith('#')]
rows={r['name']:r for r in csv.DictReader(meta_bytes.decode().splitlines(),delimiter=';')};census=[]
with zipfile.ZipFile(C/'minlplib_nl.zip') as z:
 archive={Path(i).stem:i for i in z.namelist() if i.endswith('.nl')}
 for name in names:
  b=(C/'nl'/(name+'.nl')).read_bytes();assert b==z.read(archive[name])
  r=rows[name]
  eligible=int(r['ncontvars'])>0 and int(r['nbinvars'])>0 and r['objtype']=='quadratic' and int(r['ngennlcons'])==0 and int(r['nquadcons'])==0
  census.append(dict(name=name,sha256=sha(b),metadata_screen=eligible,metadata={k:r[k] for k in ['nvars','nbinvars','ncontvars','ncons','objtype','objcurvature','application']}))
(P/'results/census.json').write_text(json.dumps(dict(rule='mixed binary and continuous; metadata quadratic objective; zero general/quadratic constraints. Ranking is a candidate screen, not grammar admission.',count=len(census),screen_count=sum(x['metadata_screen'] for x in census),files=census),indent=2)+'\n')
for name in ['alan','gbd','meanvarx','fac3','st_e27']:
 q=C/'nl'/(name+'.nl');save('corpus/'+name+'.nl',q.read_bytes(),q)
(P/'inputs/source-manifest.json').write_text(json.dumps(dict(notes_head=subprocess.check_output(['git','-C',str(N),'rev-parse','HEAD'],text=True).strip(),solver_sources=commits,records=records),indent=2)+'\n')
print(json.dumps({'inputs':len(records),'official_files':len(census),'screened':sum(x['metadata_screen'] for x in census),'archive_sha256':expected['minlplib_nl.zip']}))
