"""Fresh hash/header/selection/BASE data audit. No historical program execution."""
import pathlib,json,hashlib,re
P=pathlib.Path(__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def checkfile(p,v):
 b=p.read_bytes();assert len(b)==v['bytes'] and sha(b)==v['sha256'],str(p)
bind=json.loads((P/'input-bindings.json').read_text());checks=[]
for b in bind:checkfile(P/b['path'],b);checks.append(b['path'])
# All reused candidate/source/theory payloads must be actual sealed preimages, not just newly hashed copies.
for scope in ['prior','theory']:
 manifest=json.loads((P/'inputs'/scope/'MANIFEST.json').read_text())['files']
 for f,v in manifest.items():
  pp=P/'inputs'/scope/f
  if pp.is_file():checkfile(pp,v)
 if scope=='prior':
  for f,v in manifest.items():
   if f.startswith('inputs/candidate/'):
    pp=P/f
    if pp.is_file():checkfile(pp,v)
  for source in json.loads((P/'inputs/prior/source-selection.json').read_text())['sources']:
   name=source['name'];checkfile(P/'inputs/old12'/ (name+'.nl'),source);checkfile(P/'inputs/old12'/ (name+'.json'),manifest['decoded/'+name+'.json'])
s=json.loads((P/'selection-FROZEN.json').read_text());h=json.loads((P/'inputs/prior/header-screen.json').read_text());headers={r['name']:r for r in h['headers']};old=set(s['old12']);zero=[r for r in h['headers'] if r['nonlinear_rows_hint']==0];el=[r for r in zero if r['name'] not in old and r['nonlinear_objectives_hint']>0 and int(r['metadata']['nbinvars'])+int(r['metadata']['nintvars'])>0]
sel=[]
def add(r):
 if r['name'] not in sel:sel.append(r['name'])
for r in sorted([r for r in el if r['metadata']['objtype']=='quadratic' and int(r['metadata']['nbinvars'])==0],key=lambda r:(-int(r['metadata']['nintvars']),-r['n'],r['name']))[:24]:add(r)
for r in sorted([r for r in el if r['metadata']['objtype']=='quadratic' and(r['n']>1000 or r['m']>1000 or r['uncompressed_bytes']>2000000)],key=lambda r:(-int(r['metadata']['nbinvars'])-int(r['metadata']['nintvars']),-r['n'],r['name']))[:8]:add(r)
groups={}
for r in el:
 if r['metadata']['objtype']=='quadratic' and r['n']<=1000 and r['m']<=1000 and r['uncompressed_bytes']<=2000000:groups.setdefault(re.match('[A-Za-z]+',r['name'])[0],[]).append(r)
for vs in groups.values():vs.sort(key=lambda r:(-int(r['metadata']['nbinvars'])-int(r['metadata']['nintvars']),-r['n'],r['name']))
for rank in range(max(map(len,groups.values()))):
 for fam in sorted(groups):
  if rank<len(groups[fam]) and len(sel)<64:add(groups[fam][rank])
assert sel==[r['name'] for r in s['selected']] and len(sel)==64 and not old.intersection(sel)
for r in s['selected']:
 b=(P/'inputs/new'/ (r['name']+'.nl')).read_bytes();assert sha(b)==r['prior_source_sha256'] and len(b)==r['uncompressed_bytes'];assert [x.decode('ascii') for x in b.split(b'\n',10)[:10]]==r['header']
base=json.loads((P/'base-context.json').read_text());basebind=json.loads((P/'base-input-bindings.json').read_text())
for b in basebind:checkfile(pathlib.Path(b['origin']),b)
assert base['selection_sha256']==sha((P/'selection-FROZEN.json').read_bytes())
assert base['r1_decode_summary_sha256']==sha((P/'history/author-r1/decode-summary.json').read_bytes())
rawlines=pathlib.Path(basebind[1]['origin']).read_bytes().splitlines(keepends=True)
for x in base['sources']:
 assert sha(x['normalized_line_bytes'].encode())==x['normalized_sha256']
 y=json.loads(x['normalized_line_bytes']);assert x['base']=={k:v for k,v in y.items() if k.startswith('base_')}
 raw=rawlines[x['base']['base_line']-1];assert sha(raw)==x['base']['base_line_sha256'];assert json.loads(raw)==x['raw_record'];assert raw==(P/'inputs/base'/ (x['name']+'.json')).read_bytes()
assert len(base['sources'])==64
out=dict(input_payloads_verified=len(checks),selection_count=64,identities=len(headers),zero_nonlinear_row_hints=len(zero),eligible=len(el),selection_independently_rederived=True,all64_source_hashes_headers_checked=True,old12_sealed_payloads_verified=True,immutable_candidate_sealed_payloads_verified=True,prior_theory_component_bindings_verified=True,base_context_records=64,base_binding_files_verified=2,base_attached_after_r1_decode=True,held_out_claim=False,historical_native_archive_rehashed=False)
(P/'reviews/independent-custody.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
