"""Read-only authenticated three-source audit. No modeling or solver imports."""
from pathlib import Path
import hashlib, json, zipfile
OUT=Path(__file__).resolve().parent
OLD=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/product-category-endpoints')
BENCH=Path('/home/sgusev/repo/minlp-bench')
sha=lambda b:hashlib.sha256(b).hexdigest()
manifest=json.loads((OUT/'source-manifest.json').read_text())
def freeze(path, dest):
    b=path.read_bytes(); p=OUT/dest;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
    manifest['records'].append(dict(origin=str(path),snapshot=dest,sha256=sha(b),bytes=len(b)))
for src,dest in [(OLD/'source-scan.json','inputs/index/source-scan.json'),(OLD/'coarse-source-check.json','inputs/index/coarse-source-check.json'),(BENCH/'sets/full.txt','inputs/index/full.txt'),(BENCH/'data/minlplib.sha256','inputs/index/minlplib.sha256')]:freeze(src,dest)
archive=Path('/home/sgusev/minlp-bench-data/minlplib/minlplib_nl.zip')
with archive.open('rb') as f: ah=hashlib.file_digest(f,'sha256').hexdigest()
expected=dict(line.split()[::-1] for line in (BENCH/'data/minlplib.sha256').read_text().splitlines())
if ah!=expected['minlplib_nl.zip']:raise ValueError('archive mismatch')
index={r['name']:r for r in json.loads((OLD/'source-scan.json').read_text())['rows']}
def parse(data):
    lines=[l.split('#')[0].strip() for l in data.decode().splitlines()]; n,m=map(int,lines[1].split()[:2]); i=10
    result=dict(header=lines[:10],variables=n,rows_count=m,bounds=[],row_bounds=[],rows={},jacobian={},gradient={})
    def expr():
        nonlocal i
        t=lines[i];i+=1
        if t[0] in 'nv':return [t[0],t[1:]]
        if t[0]!='o':raise ValueError('expression '+t)
        op=int(t[1:]);arity=2 if op in [0,1,2,3,5] else 1 if op in [39,43,44] else None
        if op==54:arity=int(lines[i]);i+=1
        if arity is None:raise ValueError('opcode '+str(op))
        return ['o'+str(op)]+[expr() for _ in range(arity)]
    while i<len(lines):
        t=lines[i];i+=1
        if not t:continue
        if t in ['b','r']:
            count=n if t=='b' else m;result['bounds' if t=='b' else 'row_bounds']=lines[i:i+count];i+=count
        elif t[0]=='C':result['rows'][t[1:]]=expr()
        elif t[0]=='O':result['objective_header']=t;result['objective']=expr()
        elif t[0] in 'JG':
            ordinal,count=map(int,t[1:].split()); vals=[l.split() for l in lines[i:i+count]];i+=count
            result['jacobian' if t[0]=='J' else 'gradient'][str(ordinal)]=vals
        elif t[0] in 'kx':
            count=int(t[1:]);result[t[0]]=lines[i:i+count];i+=count
        else:raise ValueError('unhandled record '+t)
    if len(result['bounds'])!=n or len(result['row_bounds'])!=m or set(result['rows'])!={str(j) for j in range(m)}:raise ValueError('incomplete original records')
    return result
records=[]
with zipfile.ZipFile(archive) as z:
    members={Path(p).stem:p for p in z.namelist() if p.endswith('.nl')}
    for name in ['procsel','supplychainp1_020306','supplychainr1_020306']:
        b=z.read(members[name]);h=sha(b)
        if h!=index[name]['sha256'] or b!=(OLD/'inputs/official'/(name+'.nl')).read_bytes():raise ValueError('instance mismatch')
        dest='inputs/official/'+name+'.nl';freeze(OLD/'inputs/official'/(name+'.nl'),dest)
        parsed=parse(b);(OUT/('inputs/official/'+name+'-complete.json')).write_text(json.dumps(parsed,indent=2)+'\n')
        nonlinear=[int(k) for k,v in parsed['rows'].items() if v[0]!='n']
        records.append(dict(name=name,member=members[name],sha256=h,variables=parsed['variables'],rows=parsed['rows_count'],nonconstant_nonlinear_row_indices=nonlinear,disposition='DEFER: no literal shared-state activity-product equations in full original row set',complete_parse=True))
missing=[]
p=Path('/home/sgusev/repo/minlp-notes/solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/research/concave_resource')
for f in ['warm2204_results.json','warm2225_results.json']:
    missing.append(dict(path=str(p/f),exists=(p/f).exists()))
(OUT/'source-admission.json').write_text(json.dumps(dict(archive=str(archive),archive_sha256=ah,selection='Three leads only from existing official source index: process selection and two singleton-root supply-chain models; not an exhaustive search or prevalence count.',records=records,missing_historical_results=missing,solver_imports=False,native_runs=False),indent=2)+'\n')
manifest['records']=list({r['snapshot']:r for r in manifest['records']}.values())
(OUT/'source-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(records,indent=2))
