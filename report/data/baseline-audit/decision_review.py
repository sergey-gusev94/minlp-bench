import csv,json,math,statistics
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'data/report-calculator'
F={'solved','unverified'}
def load(path): return list(csv.DictReader(path.open()))
def sgm(vals): return math.prod([x+1 for x in vals])**(1/len(vals))-1 if vals else None
# fsum/log only where products would overflow for 1609 rows.
def stable_sgm(vals): return math.exp(math.fsum(math.log(x+1) for x in vals)/len(vals))-1 if vals else None

def metric(rows):
 b=[r for r in rows if r['base_class'] in F]; c=[r for r in rows if r['cand_class'] in F]
 gain=[r for r in rows if r['cand_class'] in F and r['base_class'] not in F]
 lost=[r for r in rows if r['base_class'] in F and r['cand_class'] not in F]
 both=[r for r in rows if r['base_class'] in F and r['cand_class'] in F]
 def times(rs,arm,capped): return [float(r[arm+'_time']) if not capped or r[arm+'_class'] in F else 60 for r in rs]
 full=[stable_sgm(times(rows,a,True)) for a in ('base','cand')]
 common=[stable_sgm(times(both,a,False)) for a in ('base','cand')]
 def slow(rs): return [r['instance'] for r in rs if float(r['cand_time'])>2*float(r['base_time']) and float(r['cand_time'])-float(r['base_time'])>5]
 return dict(n=len(rows),classes={a:dict(Counter(r[a+'_class'] for r in rows)) for a in ('base','cand')},finished=[len(b),len(c)],gain=[r['instance'] for r in gain],lost=[r['instance'] for r in lost],borderline=[r['instance'] for r in gain+lost if any(r[a+'_class'] in F and float(r[a+'_time'])>55 for a in ('base','cand'))],sgm=full,sgm_ratio=full[1]/full[0],common_n=len(both),common_sgm=common,common_ratio=common[1]/common[0] if common[0] else None,slowdowns_common_finished=slow(both),slowdowns_raw_all=slow(rows),wrong=[r for r in rows if r['base_class']=='wrong' or r['cand_class']=='wrong'])
noise=load(ROOT/'data/discopt-baseline/40441271447/instances.csv'); noise_by={r['instance']:r for r in noise}
output={}
for name,run in [('discopt-integer-energy','40456908790'),('discopt-grid-counts','40457246063')]:
 rows=load(ROOT/'data'/name/run/'instances.csv'); by={r['instance']:r for r in rows}
 names=(ROOT/'data'/name/'declaration/affected.txt').read_text().splitlines()
 cohort=[by[n] for n in names]; no_cohort=[noise_by[n] for n in names]
 output[name]={'run':run,'full':metric(rows),'affected':metric(cohort),'noise_full':metric(noise),'noise_affected':metric(no_cohort),'affected_rows':cohort,'noise_affected_rows':no_cohort,'reused_base_rows_identical':all(all(r[k]==noise_by[r['instance']][k] for k in r if k.startswith('base_')) for r in rows),'affected_candidate_times_equal_noise_candidate_times':all(r['cand_time']==noise_by[r['instance']]['cand_time'] for r in cohort)}
(OUT/'report-data-review.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps(output,indent=2))
