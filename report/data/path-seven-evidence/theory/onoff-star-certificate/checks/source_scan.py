"""Bounded literal-source screening; not a native admission or absence proof."""
from pathlib import Path
import sys, json, hashlib, collections
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'inputs/historical'))
from exact_objective_only_nl_r1382 import parse
from source_star_saturation_r1393 import candidates
CORPUS=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
names=(ROOT/'inputs/harness/sets/full.txt').read_text().split()
records=[]
for name in names:
 p=CORPUS/(name+'.nl'); raw=p.read_bytes()
 rec={'name':name,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}
 try:
  header=[s.split('#')[0].strip() for s in raw.decode('ascii').splitlines()[:10]]
  h=[None]+[list(map(int,s.split())) for s in header[1:]]
  # Cheap declared prefix of historical schema, with independent fixed budget.
  n,m=h[1][:2];nb=h[6][0]
  eligible=(header[0].startswith('g') and 4<=n<=256 and 1<=m<=5000 and
            0<nb<n and not any(h[6][1:]) and h[2]==[0,1] and
            h[4]==[0,n-nb,0] and not any(h[9]) and len(raw)<=4*1024*1024)
  rec['header']={'n':n,'m':m,'nb':nb,'nlrows':h[2][0],'nlobj':h[2][1]}
  rec['selected']=eligible
  if eligible:
   try:
    roots,dom,meta=parse(p,max_expression_nodes=100000)
    rec['parsed']=True
    # Save all original polynomial rows and domains, including rejected cases.
    rec['literal_model']={'roots':roots,'domains':{str(i):[k,str(l),str(u)] for i,(k,l,u) in dom.items()},'meta':meta}
    try:
     _,_,_,cc=candidates(p)
     rec['recognition']='candidate' if cc else 'no_coupling_candidate'
     rec['candidate_count']=len(cc)
    except Exception as e: rec['recognition']=type(e).__name__+': '+str(e)
   except Exception as e: rec['parse_failure']=type(e).__name__+': '+str(e)
 except Exception as e:rec['header_failure']=type(e).__name__+': '+str(e)
 records.append(rec)
result={'scope':'1609 file byte census, bounded header selection then historical exact parser/recognizer; no native admission','selection_rule':'ASCII, 4<=n<=256,1<=m<=5000, linear-binary suffix only, nonlinear objective only on full continuous prefix, no common expressions, <=4MiB; parser <=100000 expression nodes','records':records}
(ROOT/'evidence/source-scan.json').write_text(json.dumps(result,indent=2)+'\n')
print('files',len(records),'selected',sum(r.get('selected',False)for r in records))
print(collections.Counter(r.get('recognition',r.get('parse_failure','not_selected'))for r in records))
print('selected names:',[r['name']for r in records if r.get('selected')])
