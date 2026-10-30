from pathlib import Path
from fractions import Fraction as Q
import sys,random,json,hashlib,re
BASE=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(BASE/'checks'))
from projection_check import projection
rng=random.Random(33019);tested=0
for k in range(200):
 n=rng.randrange(2,7);roots=[Q(rng.randrange(0,9),8) for _ in range(n)];z=[x*x for x in roots];caps=[x+Q(rng.randrange(0,9),4) for x in z];d=sum(z);B=sum(roots)
 T=rng.sample(list(range(n)),rng.randrange(1,n));s=sum(z[i] for i in T)
 for depth,bits in [(0,8),(2,24)]:
  pr=projection(caps,d,T,B,depth,bits);assert pr['outer_hull'] is not None and pr['outer_hull'][0]<=s<=pr['outer_hull'][1];tested+=1
source_map=json.loads((BASE/'source-map.json').read_text());blobs=0
for r in source_map:
 if 'blob' not in r:continue
 b=(BASE/r['packet']).read_bytes();v=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert v==r['blob'];blobs+=1
records=[]
for f in sorted((BASE/'sources/official').glob('*.json')):
 data=json.loads(f.read_text());b=(f.with_suffix('.nl')).read_text();ls=b.splitlines();header=list(map(int,ls[1].split('#')[0].split()));d=data['data'];sense=re.findall(r'^O0\s+([01])(?:\s|$)',b,re.M)
 assert (d['n'],d['m'])==tuple(header[:2]) and d['sense']==int(sense[0]);assert len(d['rows'])==d['m'] and len(d['rhs'])==d['m'] and len(d['box'])==d['n']
 numeric=0
 def walk(e):
  global numeric
  if e[0]=='n':
   v=Q(e[1]);assert v.denominator&(v.denominator-1)==0;numeric+=1
  elif e[0]=='v':assert 0<=e[1]<d['n']
  else:
   for a in e[1:]:walk(a)
 walk(d['objective'])
 for e in d['rows']:walk(e)
 records.append({'file':data['file'],'dimensions':[d['n'],d['m']],'sense':d['sense'],'dyadic_numeric_leaves':numeric,'all_rows_domains_present':True})
out={'status':'PASS','independent_exact_square_feasible_point_checks':tested,'random_seed':33019,'frozen_blob_sha1_reconstructions':blobs,'official_structural_checks':records,'scope':'independent necessary checks, not native activation or source qualification'}
Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='official_structural_checks'}))
