from pathlib import Path
import json,hashlib,zipfile,csv,subprocess
P=Path(__file__).resolve().parents[1]; T=Path('/home/sgusev/work/minlp-theory-speed-20261030'); H=Path('/home/sgusev/repo/minlp-bench'); C=Path('/home/sgusev/minlp-bench-data/minlplib'); Q=T/'theory/discopt-numerical-primal-restoration'
def sha(b): return hashlib.sha256(b).hexdigest()
records=[]
def save(rel,b,origin,**kw):
 p=P/'inputs'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b); records.append(dict(path=str(p.relative_to(P)),origin=str(origin),bytes=len(b),sha256=sha(b),**kw))
for name in ['SOURCE-REACH-TASK.md','AUTHORITY.json']: save('controls/'+name,(P.parent/name).read_bytes(),P.parent/name)
for p in ['sets/full.txt','data/minlplib.sha256']:save('harness/'+p,(H/p).read_bytes(),H/p)
meta=(C/'instancedata.csv').read_bytes(); pins={x.split()[1]:x.split()[0] for x in (H/'data/minlplib.sha256').read_text().splitlines()}
assert sha(meta)==pins['instancedata.csv'];save('corpus/instancedata.csv',meta,C/'instancedata.csv')
h=hashlib.sha256()
with (C/'minlplib_nl.zip').open('rb') as f:
 for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
assert h.hexdigest()==pins['minlplib_nl.zip']
names=[s.strip() for s in (H/'sets/full.txt').read_text().splitlines() if s.strip() and not s.startswith('#')];assert len(names)==len(set(names))==1609
census=json.loads((T/'theory/onoff-resource-approximation/results/census.json').read_text()); cmap={r['name']:r for r in census['files']};assert set(cmap)==set(names)
save('provenance/prior-census.json',(T/'theory/onoff-resource-approximation/results/census.json').read_bytes(),T/'theory/onoff-resource-approximation/results/census.json')
rows={r['name']:r for r in csv.DictReader(meta.decode().splitlines(),delimiter=';')}; headers=[]
with zipfile.ZipFile(C/'minlplib_nl.zip') as z:
 members={}
 for i in z.infolist():
  if i.filename.endswith('.nl'):members.setdefault(Path(i.filename).stem,[]).append(i)
 for name in names:
  assert len(members[name])==1
  info=members[name][0]
  with z.open(info) as f: raw=b''.join(f.readline(4096) for _ in range(10))
  lines=raw.decode().splitlines();assert len(lines)==10
  vals=[list(map(int,x.split('#')[0].split())) for x in lines[1:]]
  n,m,no=vals[0][:3]; nc,oo=vals[1][:2]
  headers.append(dict(name=name,member=info.filename,uncompressed_bytes=info.file_size,header=lines,n=n,m=m,objectives=no,nonlinear_rows_hint=nc,nonlinear_objectives_hint=oo,zero_nonlinearity_hint=nc==oo==0,metadata={k:rows[name][k] for k in ['objtype','objcurvature','nvars','ncons','nquadcons','ngennlcons','nbinvars','nintvars','ncontvars']},prior_source_sha256=cmap[name]['sha256']))
(P/'header-screen.json').write_text(json.dumps(dict(count=len(headers),authority='Authenticated pinned NL zip, first ten lines only; no semantic exclusion',archive_path=str(C/'minlplib_nl.zip'),archive_bytes=(C/'minlplib_nl.zip').stat().st_size,archive_sha256=h.hexdigest(),headers=headers),indent=2)+'\n')
# Capture immutable complete parser and consumer files, never import them.
paths=['crates/discopt-core/src/nl_parser.rs','crates/discopt-core/src/exact_affine.rs','python/discopt/_certified_solve.py','python/discopt/_source_capture.py','python/discopt/_relax/problem_classifier.py','python/discopt/_relax/std_form.py','python/discopt/solvers/lp_milp_highs.py','python/discopt/modeling/core.py','python/discopt/solver.py','crates/discopt-python/src/expr_bindings.rs']
for rel in paths:
 b=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','show','ef4ab0d18d430cbd432eee2e9b21202f4dbea30c:'+rel]); assert b==(Q/'inputs/candidate'/rel).read_bytes()
 save('candidate/'+rel,b,'Git ef4ab0d18d430cbd432eee2e9b21202f4dbea30c:'+rel,git_blob=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','rev-parse','ef4ab0d18d430cbd432eee2e9b21202f4dbea30c:'+rel],text=True).strip())
(P/'input-bindings.json').write_text(json.dumps(records,indent=2)+'\n')
print('header screen',len(headers),'zero nonlinear hint',[r['name'] for r in headers if r['zero_nonlinearity_hint']]);print('metadata affine constraints',sum(int(r['metadata']['nquadcons'])==int(r['metadata']['ngennlcons'])==0 for r in headers))
print('smallest zero-nonlinear-row hints',[(r['name'],r['n'],r['m'],r['nonlinear_objectives_hint'],r['metadata']['objcurvature']) for r in sorted(headers,key=lambda r:r['uncompressed_bytes']) if r['nonlinear_rows_hint']==0][:35])
