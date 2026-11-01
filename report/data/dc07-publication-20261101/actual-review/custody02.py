from pathlib import Path
import hashlib,json,re,os
U=Path(__file__).parent.parent;O=Path(__file__).parent/'custody02';O.mkdir();B=U.parents[2];P=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/dc07-private-report');R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def h(b):return hashlib.sha256(b).hexdigest()
def put(n,v):
 p=O/n;p.parent.mkdir(exist_ok=True,parents=True)
 with p.open('x') as f:f.write(json.dumps(v,indent=2,default=str,ensure_ascii=False)+'\n')
inputs=[]
def read(p):
 p=Path(p);assert p.is_absolute() and p.resolve(strict=True)==p,p;b=p.read_bytes();inputs.append(dict(path=str(p),bytes=len(b),sha256=h(b)));return b
def J(p):return json.loads(read(p))
try:
 g=J(P/'bindings/input-dependency-graph-v1.json');ext=[]
 for e in g['files']:
  b=read(e['path']);assert h(b)==e['sha256'] and len(b)==e['bytes'];ext.append(e)
 put('748-original-dependency-identities.json',ext)
 # Authenticate all available actual predecessor packets, keeping precise original verdicts and closure compositions.
 prior=J(U/'review-bt11-01/exact-prior-actual-reuse-map.json');dirs=[Path(e['review']['path']).parent for e in prior]+[U/'review-bt11-01'];reuses=[]
 for d in dirs:
  m=J(d/'MANIFEST.json');seal=J(d/'SEAL.json');review=read(d/'review.md').decode();receipt=J(d/'receipt.json')
  entries=m.get('files',m.get('payload_files',[]));entries=[dict(path=k,**v) for k,v in entries.items()] if isinstance(entries,dict) else entries;assert isinstance(entries,list)
  for e in entries:
   path=e.get('path',e.get('relative_path'));q=Path(path) if Path(path).is_absolute() else d/path;b=read(q);assert h(b)==e['sha256'],q
  reuses.append(dict(directory=str(d),manifest_sha=h((d/'MANIFEST.json').read_bytes()),seal_sha=h((d/'SEAL.json').read_bytes()),review_sha=h(review.encode()),original_review=review,receipt=receipt,files_verified=len(entries),reuse='Exact original assigned scope and exact composed closure only; actual current geometry/navigation rechecked separately.'))
 put('exact-17-prior-actual-reuse-map.json',reuses)
 # Full source graph, immutable source, caller and current serialized pins are read only.
 graph=J(U/'final-main-build-06/source-graph.json');bindings=J(U/'final-main-build-06/source-bindings.json')
 for n,e in bindings.items():
  b=read(R/n);expected=e if isinstance(e,str) else e['sha256'];assert h(b)==expected,n
 visited=[];edges=[];labels={};cycles=[]
 def visit(n,stack):
  if n in stack:cycles.append(stack+[n]);return
  if n in visited:return
  s=read(R/n).decode();visited.append(n)
  s=re.sub(r'(?<!\\)%[^\n]*','',s)
  for label in re.findall(r'\\label\{([^{}]+)\}',s):labels.setdefault(label,[]).append(n)
  for target in re.findall(r'\\(?:input|include)\{([^{}]+)\}',s):
   if '\\' in target or '#' in target:continue
   q='report/'+target+('' if Path(target).suffix else '.tex');edges.append([n,q]);visit(q,stack+[n])
 visit('report/main.tex',[])
 put('fresh-actual-source-graph.json',dict(paths=visited,edges=edges,cycles=cycles,duplicates={k:v for k,v in labels.items() if len(v)>1}))
 put('source-graph-comparison.json',dict(fresh_paths=len(visited),bound_paths=len(graph['paths']),missing=sorted(set(graph['paths'])-set(visited)),extra=sorted(set(visited)-set(graph['paths']))))
 assert not cycles and set(visited)==set(graph['paths'])
 for path,expected in [('report/tools/source_history.py','e1e8c51332e648e3529c31ecdadeee9bf095fcc22e52e73904895ce4e76020c5'),('report/tools/test_legacy_admission.py','0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58')]:assert h(read(R/path))==expected
 # Bind administrative records as evidence, never execute them.
 incident=[]
 for q in sorted(U.iterdir()):
  if q.is_file() and q.suffix in ['.json','.txt'] and any(w in q.name.lower() for w in ['incident','outside','placeholder','link-timing','recovery','preservation','integrity','equivalence','13-16','13-application','current-whole']):
   b=read(q);incident.append(dict(path=str(q),bytes=len(b),sha256=h(b)))
 put('inherited-administration-inputs.json',incident)
 # Full old2122 exact handoff/seal and accepted ROOT compositions appear in authenticated predecessor inventories.
 print('Custody/exact scopes verified',len(ext),len(reuses),len(visited))
finally:put('custody01-inputs.json',inputs)
