import pathlib,json,hashlib,datetime,re,zipfile,subprocess
P=pathlib.Path(__file__).resolve().parents[1]; B=P.parents[1]; S=B/'discopt-restoration-refinement-20261031/source-reach'; T=S.parent/'theory'
def digest(b): return hashlib.sha256(b).hexdigest()
def dump(p,x): (P/p).write_text(json.dumps(x,indent=2)+'\n')
bindings=[]
def cp(src,dst):
 src=pathlib.Path(src); dst=P/dst; dst.parent.mkdir(parents=True,exist_ok=True); b=src.read_bytes(); dst.write_bytes(b); bindings.append(dict(path=str(dst.relative_to(P)),origin=str(src),bytes=len(b),sha256=digest(b)))
for f in ['BINARY-SQUARE-REACH-TASK.md','AUTHORITY.json']: cp(P.parent/f,'inputs/controls/'+f)
a=json.loads((P.parent/'AUTHORITY.json').read_text()); verified=[]
for i,(f,v) in enumerate(a['inputs'].items()):
 b=pathlib.Path(f).read_bytes(); assert len(b)==v['bytes'] and digest(b)==v['sha256']; verified.append(dict(origin=f,**v))
 cp(f,'inputs/authority/'+str(i)+'-'+pathlib.Path(f).name)
dump('authority-verification.json',verified)
for f in ['input-bindings.json','external-input-bindings.json','source-selection.json','header-screen.json','report-component.tex','source-plan.md','HANDOFF.md','reviews/receipt.json','reviews/review.md','inputs/corpus/instancedata.csv','inputs/harness/sets/full.txt','inputs/harness/data/minlplib.sha256','inputs/provenance/prior-census.json']:
 cp(S/f,'inputs/prior/'+f)
for f in ['refinement.tex','v1-derivation.tex','source-plan.md','HANDOFF.md','reviews/a/receipt-r2.json','reviews/b/receipt-r2.json']:
 cp(T/f,'inputs/theory/'+f)
for f in ['crates/discopt-core/src/nl_parser.rs','crates/discopt-core/src/exact_affine.rs','crates/discopt-python/src/expr_bindings.rs','python/discopt/_certified_solve.py','python/discopt/_source_capture.py','python/discopt/_relax/std_form.py','python/discopt/solvers/lp_milp_highs.py']:
 cp(S/'inputs/candidate'/f,'inputs/candidate/'+f)
for f in ['SEAL.json','MANIFEST.json','RECEIPT.json']:
 for name,base in [('prior',S),('theory',T)]: cp(base/f,'inputs/'+name+'/'+f)
# Verify both prior sealed payload manifests by their declared paths, without executing programs.
for base in [S,T]:
 seal=json.loads((base/'SEAL.json').read_text()); assert digest((base/'MANIFEST.json').read_bytes())==seal['manifest_sha256']; assert digest((base/'RECEIPT.json').read_bytes())==seal['receipt_sha256']
h=json.loads((S/'header-screen.json').read_text());old=json.loads((S/'source-selection.json').read_text())['sources'];oldnames={x['name'] for x in old}
for x in old:
 cp(S/x['path'],'inputs/old12/'+x['name']+'.nl');cp(S/'decoded'/ (x['name']+'.json'),'inputs/old12/'+x['name']+'.json')
zero=[x for x in h['headers'] if x['nonlinear_rows_hint']==0]
eligible=[x for x in zero if x['name'] not in oldnames and x['nonlinear_objectives_hint']>0 and int(x['metadata']['nbinvars'])+int(x['metadata']['nintvars'])>0]
selected=[]
def add(x,group):
 if x['name'] not in {a['name'] for a in selected}: selected.append(dict(x,selection_group=group))
# Integer-only quadratics are plausible diagonal companions to the known seed.
for x in sorted([x for x in eligible if x['metadata']['objtype']=='quadratic' and int(x['metadata']['nbinvars'])==0],key=lambda x:(-int(x['metadata']['nintvars']),-x['n'],x['name']))[:24]: add(x,'integer-only quadratic')
# Reserve eight high-scale boundary examples; deliberate cap refusals remain visible.
for x in sorted([x for x in eligible if x['metadata']['objtype']=='quadratic' and (x['n']>1000 or x['m']>1000 or x['uncompressed_bytes']>2000000)],key=lambda x:(-int(x['metadata']['nbinvars'])-int(x['metadata']['nintvars']),-x['n'],x['name']))[:8]: add(x,'large boundary quadratic')
# Family round-robin: take largest within each lexical alphabetic prefix; avoids filling with graphpart variants.
groups={}
for x in eligible:
 if x['metadata']['objtype']!='quadratic' or x['n']>1000 or x['m']>1000 or x['uncompressed_bytes']>2000000: continue
 groups.setdefault(re.match('[A-Za-z]+',x['name'])[0],[]).append(x)
for xs in groups.values(): xs.sort(key=lambda x:(-int(x['metadata']['nbinvars'])-int(x['metadata']['nintvars']),-x['n'],x['name']))
for rank in range(max(map(len,groups.values()))):
 for fam in sorted(groups):
  if rank<len(groups[fam]) and len(selected)<64:add(groups[fam][rank],'bounded quadratic family round-robin')
assert len(selected)==64 and not oldnames.intersection(x['name'] for x in selected)
dump('selection-FROZEN.json',dict(frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rule='24 integer-only quadratic maximum; 8 largest out-of-cap quadratics; fill to64 by alphabetic family round-robin among bounded quadratics, each family ranked by descending metadata discrete count, n, then name; see checks/prepare.py. Header and metadata only. No new BASE body opened before this file.',prior_exposure='Brief disclosed st_miqp1 BASE0.67s and aggregate/diagnostic history; old12 prior report reviewed. Campaign data are not held out.',identities=1609,zero_nonlinear_row_hints=len(zero),additional_eligible=len(eligible),old12=sorted(oldnames),selected=selected))
# Capture exact original streams only after freeze. Authenticate all selected member identities against prior census hashes.
zpath=pathlib.Path(h['archive_path']); zh=hashlib.sha256()
with zpath.open('rb') as f:
 while b:=f.read(1024*1024):zh.update(b)
assert zh.hexdigest()==h['archive_sha256'] and zpath.stat().st_size==h['archive_bytes']
with zipfile.ZipFile(zpath) as z:
 for x in selected:
  b=z.read(x['member']);assert len(b)==x['uncompressed_bytes'] and digest(b)==x['prior_source_sha256'];dst='inputs/new/'+x['name']+'.nl';(P/dst).parent.mkdir(parents=True,exist_ok=True);(P/dst).write_bytes(b);bindings.append(dict(path=dst,origin=str(zpath)+'!'+x['member'],bytes=len(b),sha256=digest(b)))
dump('archive-binding.json',dict(path=str(zpath),bytes=zpath.stat().st_size,sha256=zh.hexdigest(),historical_native_archive_rehashed=False))
dump('input-bindings.json',bindings)
p=json.loads((B/'preserved-worktree.json').read_text()); checked=[]
for f,h in p['files'].items():
 b=(pathlib.Path(p['root'])/f).read_bytes(); assert digest(b)==h; checked.append(dict(path=f,sha256=h))
staged=subprocess.check_output(['git','-C',p['root'],'diff','--cached','--name-only','-z']).decode().split('\0');assert not set(staged).intersection(p['files'])
dump('protected-before.json',dict(count=len(checked),files=checked,staged_protected=[],historical_native_archive_rehashed=False))
print(json.dumps(dict(selected=len(selected),groups={g:sum(x['selection_group']==g for x in selected) for g in {x['selection_group'] for x in selected}},names=[x['name'] for x in selected]),indent=2))
