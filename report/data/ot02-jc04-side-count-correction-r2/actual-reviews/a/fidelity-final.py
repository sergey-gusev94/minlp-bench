import pathlib,json,csv,hashlib,collections,subprocess,re
from fractions import Fraction as F
O=pathlib.Path(__file__).parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');D=R/'report/data/ot02-results-41097288193-b883/evidence/intake';load=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest();r1=(D/'canonical/results.jsonl').read_bytes().splitlines(True);r2=(D/'intake/origin40779254550/results.jsonl').read_bytes().splitlines(True);b1=[l for l in r1 if json.loads(l)['arm']=='base'];b2=[l for l in r2 if json.loads(l)['arm']=='base'];assert b1==b2 and len(b1)==1609
C=list(csv.DictReader((D/'canonical/instances.csv').open()));C2={x['instance']:x for x in csv.DictReader((D/'intake/origin40779254550/instances.csv').open())};fields=['ref_primal','ref_dual']+[k for k in C[0] if k.startswith('base_')]
for x in C:
 for k in fields:assert x[k]==C2[x['instance']][k]
plan=load(R/'report/data/ot02-jc04-side-count-correction-r2/work-remaining.json');pc=collections.Counter();complete=0;leafs=0
for fam in plan['families']:
 complete+=fam['full_report_theory_packet'];pc.update(fam['ports'].values())
 if 'report_leaf' in fam:
  z=fam['report_leaf'];assert H((R/z['path']).read_bytes())==z['sha256'];leafs+=1
assert len(plan['families'])==45 and complete==27 and sum(pc.values())==90
# Corrected sign counts are exact signs, significance is independently represented.
j=load(O/'recovered/new/P/results.json');negative=collections.Counter()
M=load(O/'recovered/new/P/source-map.json')
for r in j:
 if r['method']=='fixed':
  tr=M['triples'][str(r['root'])];a,b=map(F,tr['scalar_box']);m,v,t=map(F,tr['query']);sl=t-a*v if r['side']=='A' else b*v-t
  if sl<0:negative[(r['side'],r['status'])]+=1
assert negative=={('A','WEAK'):12,('B','SIGNIFICANT'):24,('B','WEAK'):5}
# Native controls settings and LP category counts including unstable resolve and strong-branching extra field.
q=O/'recovered/new/P/native';runs=['retry1','ordinary2','observer1','observer2'];profiles=[];stats=[]
for run in runs:
 profiles.append((q/run/'all-settings.set').read_bytes());txt=(q/run/'stdout.log').read_text();ls=txt.splitlines();ix=next(i for i,x in enumerate(ls) if re.match(r'^LP\s+:',x));rr=[]
 for x in ls[ix+1:ix+10]:
  label,rest=x.split(':',1);v=rest.split();rr.append([label.strip(),int(v[1]),int(v[2]),int(v[6]) if label.strip() in ['primal LP','dual LP','barrier LP'] else int(v[-1]) if label.strip()=='strong branching' else None])
 stats.append(rr)
assert all(x==profiles[0] for x in profiles);assert all(x==stats[0] for x in stats)
failed=(q/'ordinary1/stdout.log').read_text();assert 'SCIP Status' not in failed and 'not available' in failed
out={'BASE_raw_sequence':len(b1),'BASE_sequence_sha256':H(b''.join(b1)),'BASE_CSV_fields':len(C)*len(fields),'families':45,'complete':complete,'remaining':45-complete,'ports':dict(pc),'theory_leaf_bindings':leafs,'negative_side_significance':[{'side':s,'status':t,'count':n} for (s,t),n in negative.items()],'four_identical_profiles':True,'four_identical_LP_counts':stats[0],'failed_invocation_excluded':True};(O/'fidelity-final.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
