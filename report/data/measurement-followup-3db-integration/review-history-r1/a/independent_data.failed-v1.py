from pathlib import Path
from fractions import Fraction as F
import json,csv,math,collections,hashlib
R=Path('/home/sgusev/worktrees/minlp-campaign-report/report');A=Path(__file__).parent
out={}
for feature,run in [('discopt-onehot-transport-floor','41036228871'),('scip-shared-scalar-graphs','41048856763')]:
 p=R/'data'/feature/run;rows=list(csv.DictReader((p/'instances.csv').open()));raw=[json.loads(s) for s in (p/'results.jsonl').read_text().splitlines()];d={(x['name'],x['arm']):x for x in raw}
 assert len(d)==len(raw)==3218 and len({r['instance'] for r in rows})==1609
 assert {r['instance'] for r in rows}=={n for n,a in d}
 finish=lambda r,a:r[a+'_class'] in ('solved','unverified')
 sgm=lambda scope,a:math.expm1(sum(math.log1p(float(r[a+'_time']) if finish(r,a) else 60) for r in scope)/len(scope))
 gains=[r['instance'] for r in rows if finish(r,'cand') and not finish(r,'base')];loss=[r['instance'] for r in rows if finish(r,'base') and not finish(r,'cand')]
 slow=[r['instance'] for r in rows if F(r['cand_time'])>2*F(r['base_time']) and F(r['cand_time'])-F(r['base_time'])>5]
 for r in rows:
  for arm in ('base','cand'):
   x=d[r['instance'],arm]
   assert float(r[arm+'_time'])==round(x['wall'],2)
   for k in ('objective','bound','nodes'):
    assert (r[arm+'_'+k]=='' and x.get(k) is None) or (r[arm+'_'+k]!='' and float(r[arm+'_'+k])==x[k])
 # Read frozen objective sense from the captured complete per-pair references.
 if feature.startswith('scip'):
  pairs=json.loads((p/'independent-audit/all-paired-observations.json').read_bytes());senses={x['name']:x['reference']['objsense'] for x in pairs}
 else:
  refpath=next((R/'data/im02-first-admission-evidence').rglob('*reference*.csv'),None)
  senses={}
  if refpath:senses={x.get('name',x.get('instance')):x['objsense'] for x in csv.DictReader(refpath.open())}
 def direction(a,b,higher):
  if a is None and b is None:return 'missing'
  if a is None:return 'better'
  if b is None:return 'worse'
  delta=b-a;tol=1e-6+1e-4*max(1,abs(a))
  if abs(delta)<=tol:return 'same'
  return 'better' if (delta>0)==higher else 'worse'
 quality={};union=[];adverse=[]
 for r in rows:
  if r['base_class']==r['cand_class']=='limit' and r['instance'] in senses:
   b=d[r['instance'],'base'];c=d[r['instance'],'cand'];sen=senses[r['instance']]
   ds=[direction(b.get(k),c.get(k),(k=='bound')==(sen=='min')) for k in ('objective','bound')]
   for k,x in zip(('objective','bound'),ds):quality.setdefault(k,collections.Counter())[x]+=1
   if any(x in ('better','worse') for x in ds):union.append(r['instance'])
   if 'worse' in ds:adverse.append(r['instance'])
 scopes={}
 if feature.startswith('discopt'):
  decl=(R/'data/discopt-im02-local-pilot/packet/affected.txt').read_text().splitlines();cohort={s.strip().removesuffix('.nl') for s in decl if s.strip() and not s.startswith('#')};assert len(cohort)==103
 else:cohort={'waterno2_'+s for s in ['01','02','03','04','06','09','12','18','24']}
 subset=[r for r in rows if r['instance'] in cohort];assert len(subset)==len(cohort)
 out[feature]={'raw':len(raw),'CSV':len(rows),'finished':{a:sum(finish(r,a) for r in rows) for a in ('base','cand')},'classes':{a:dict(collections.Counter(r[a+'_class'] for r in rows)) for a in ('base','cand')},'full_ratio':sgm(rows,'cand')/sgm(rows,'base'),'prospective_count':len(subset),'prospective_ratio':sgm(subset,'cand')/sgm(subset,'base'),'gains':gains,'losses':loss,'borderline':[r['instance'] for r in rows if r['instance'] in loss and float(r['base_time'])>55],'strict_slowdown':slow,'kills':{a:sorted(x['name'] for x in raw if x['arm']==a and x.get('killed')) for a in ('base','cand')},'paired_quality':quality,'directional_union':len(union),'adverse_union':len(adverse),'all_numeric_cells_reconciled':True}
(A/'independent-data.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
