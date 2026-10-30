import pathlib,json,hashlib,gzip,subprocess,tarfile,collections,ast
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');D=R/'report/data';B=pathlib.Path(__file__).parent
h=lambda x:hashlib.sha256(x).hexdigest()
def ck(x,m):
 if not x:raise ValueError(m)
def read(p):return gzip.decompress(p.with_name(p.name+'.gz').read_bytes()) if not p.exists() else p.read_bytes()
out={}
for rel in ['im08-bt02-bt10-theory/packets/IM08/source-manifest.json','im08-bt02-bt10-theory/packets/BT02/source-manifest.json','ot05-calibration/packet/source-identities.json']:
 p=D/rel;x=json.loads(p.read_bytes());rows=x.get('records',x.get('files'));n=0
 for a in rows:
  if 'commit' not in a:continue
  if 'repository' in a:repo=a['repository'];name=a['path']
  else:repo,name=a['origin'].split(':',1)
  raw=subprocess.check_output(['git','-C',repo,'show',a['commit']+':'+name]);ck(h(raw)==a['sha256'],'immutable source');n+=1
 out[rel]={'captured_sources':len(rows),'Git_blobs_verified':n}
# Independently validate every member of both JC04 immutable source archives against Git blob tree.
p=D/'scip-shared-scalar-graphs/41048856763/evidence/intake/solver-source'
for d in p.iterdir():
 if not d.is_dir():continue
 tree=subprocess.check_output(['git','-C','/home/sgusev/repo/scip-dev','ls-tree','-rz',d.name]);expected={}
 for e in tree.split(b'\0'):
  if not e:continue
  meta,name=e.split(b'\t');mode,typ,oid=meta.split()
  if typ==b'blob':expected[name.decode()]=oid.decode()
 count=0
 with tarfile.open(d/'source.tar.gz') as tar:
  for a in tar:
   if not (a.isfile() or a.issym()):continue
   raw=a.linkname.encode() if a.issym() else tar.extractfile(a).read();name=a.name.removeprefix('./');ck(name in expected,('archive path',name));oid=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();ck(oid==expected[name],('archive blob',name));count+=1
 ck(count==len(expected),'archive completeness');out[d.name]={'archive_members':count}
# Exact original official DATA preservation, decoded transport back to both original directories.
x=json.loads((D/'im02-first-admission-evidence/copy-omission-manifest.json').read_bytes());n=0
for a in x['entries']:
 raw=(R/a['destination']).read_bytes();ck(h(raw)==a['destination_sha256'],'DATA stored');dec=gzip.decompress(raw) if 'gzip' in a['reconstruction'] else raw;ck(h(dec)==a['source_sha256'],'DATA decoded');ck(pathlib.Path(a['source']).read_bytes()==dec,'official original');n+=1
out['official_DATA_transport']={'exact_all_entries':n,'payloads':x['payload_counts']}
# Immutable old accepted gate, prior receipts and old owning IM02 bytes against 3db.
old='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79';names=['report/data/next-theory-im02-integration/root-integration.json','report/data/next-theory-im02-integration/publication-inputs.json','report/chapters/onehot-transport-monge.tex','report/chapters/evidence/onehot-transport-monge.tex','report/chapters/evidence/discopt-im02-integer-floor.tex','report/results/discopt-im02-41036228871.tex']
for name in names:ck(subprocess.check_output(['git','-C',str(R),'show',old+':'+name])==(R/name).read_bytes(),'old published owner')
out['immutable_3db_owners']=names
# Whole clock source diff and its five final copies.
p=D/'discopt-absolute-deadlines-followup/packet';head='784f986e92b6b76f45c915d3fd928ce80c923100';base='8740242d1688072bd9b444cc106a5b2370ccad86';repo='/home/sgusev/repo/discopt-dev';diff=subprocess.check_output(['git','-C',repo,'diff',base,head]);ck(diff==(p/'final.patch').read_bytes(),'clock full diff');files=subprocess.check_output(['git','-C',repo,'diff','--name-only',base,head]).decode().splitlines()
for name in files:ck(subprocess.check_output(['git','-C',repo,'show',head+':'+name])==(p/'final-source'/name).read_bytes(),'clock final file')
oldsolver=subprocess.check_output(['git','-C',repo,'show',base+':python/discopt/solver.py']).decode();newsolver=subprocess.check_output(['git','-C',repo,'show',head+':python/discopt/solver.py']).decode();helper_names=['_role1_deadline','_role1_remaining','_role2_deadline','_role2_horizon','_role1_scope'];oldtree=ast.parse(oldsolver);newtree=ast.parse(newsolver);oldfunc={n.name:n for n in oldtree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))};newfunc={n.name:n for n in newtree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))}
helper_equal=[]
for name in oldfunc:
 if name.startswith('_role'):
  ck(ast.dump(oldfunc[name],include_attributes=False)==ast.dump(newfunc[name],include_attributes=False),'clock helper');helper_equal.append(name)
out['clock']={'full_diff_exact':True,'changed_files':files,'unchanged_clock_helpers':helper_equal,'head':head,'native_execution':False}
(B/'provenance-checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
