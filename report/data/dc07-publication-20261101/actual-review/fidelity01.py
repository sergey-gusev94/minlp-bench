from pathlib import Path
import json,re,hashlib,unicodedata
O=Path(__file__).parent;U=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=R/'report/data/dc07-scflp-affine-residual-obstruction';texts=(O/'attempt03/main-layout.txt').read_text().split('\f')
def put(n,v):
 with (O/n).open('x') as f:f.write(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def clean(s):
 s=re.sub(r'^\s*\d+\s*$','',s,flags=re.M);return s.replace(',→','')
# Remove only document whitespace outside/inside wrapped strings; compare JSON through its lexical whitespace-free serialization.
parts=[]
for p in range(1515,1533):parts.append(clean(texts[p-1]))
t='\n'.join(parts)
cert=json.loads((A/'author/certificates-v1.json').read_text());objs=[];pos=0;decoder=json.JSONDecoder(strict=False)
# JSON wraps may put literal newlines inside original JSON string. Strip whitespace for exact non-whitespace comparison, not evaluation.
flat=re.sub(r'\s+','',t)
for m in re.finditer(r'\{',flat):
 try:obj,end=decoder.raw_decode(flat[m.start():])
 except json.JSONDecodeError:continue
 if isinstance(obj,dict) and ('state' in obj or 'scope' in obj or 'full_original_completions' in obj or 'identities' in obj or 'checks' in obj or 'state_order' in obj or 'scenario_order' in obj or 'distinct_fixed_Q_cases' in obj):objs.append(obj)
def flatobj(v):return re.sub(r'\s+','',json.dumps(v,separators=(',',':')))
checks=[]
for k,v in cert.items():
 if k=='certificates':
  for i,c in enumerate(v,1):
   expected=json.loads(flatobj(c));found=[ob for ob in objs if ob==expected];assert found,(i,c['state'])
   checks.append(dict(certificate=i,state=c['state'],column=c['demand_column'],physical=1516+i,exact_all_fields=True))
 else:
  expected=json.loads(flatobj({k:v}));assert any(ob==expected for ob in objs),k
put('all16-certificates-and4-completions-actual-equality.json',dict(certificates=checks,metadata=[k for k in cert if k!='certificates'],completions=cert['full_original_completions'],all_fields_equal=True,comparison='Exact JSON values/identifiers after document-only whitespace and continuation markers; no mathematical computation.'))
# Compare full original prose/code/table cells to actual text with narrowly documented typography normalization.
def norm(s):
 s=unicodedata.normalize('NFKC',s).translate(str.maketrans({'’':"'",'‘':"'",'–':'-','—':'-','−':'-','…':'...','“':'"','”':'"'}));s=re.sub(r'-\s*\n\s*','',s)
 return re.sub(r'\s+','',s).replace('`','').replace('**','').replace('*','')
sections=[('development.md',1503,1506),('source-semantic-bindings.md',1507,1508),('execution-and-recovery.md',1513,1514)]
results=[]
for name,start,end in sections:
 s=(A/'author'/name).read_text();target=norm('\n'.join(texts[start-1:end]));units=[]
 for block in re.split(r'\n\s*\n',s):
  if block.startswith('|'):
   for line in block.splitlines():
    if re.match(r'^\|[\s|:-]+\|$',line):continue
    for cell in line.strip('|').split('|'):units.append(cell.strip())
  else:
   block=re.sub(r'^#{1,6} ','',block,flags=re.M);block=re.sub(r'^- ','',block,flags=re.M);units.append(block)
 matches=[dict(original=v,matched=norm(v) in target) for v in units if v.strip()];results.append(dict(original=name,physical=[start,end],units=matches,unmatched=sum(not x['matched'] for x in matches)))
put('complete-prose-code-table-comparison01.json',results)
# Limits: every original leaf, retaining booleans/numbers/nulls separately from formatting.
lim=json.loads((A/'author/limits-and-costs.json').read_text());target=norm('\n'.join(texts[1508:1512]));leaves=[]
def walk(v,path):
 if isinstance(v,dict):
  for k,x in v.items():walk(x,path+[k])
 elif isinstance(v,list):
  for i,x in enumerate(v):walk(x,path+[i])
 else:leaves.append(dict(path=path,value=v,matched=norm(str(v).lower() if isinstance(v,bool) else str(v)) in target))
walk(lim,[]);put('complete-limits-leaf-comparison01.json',leaves)
print('JSON exact; prose unmatched',[(r['original'],r['unmatched']) for r in results],'limits missing',[x for x in leaves if not x['matched']])
