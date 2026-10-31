"""New exact rational threshold arithmetic on the protocol's rounded CSV clock."""
from pathlib import Path
from fractions import Fraction
import csv,json
O=Path(__file__).resolve().parent;D=O/'proposed/report/data/scip-allocation-correction-41167673425'
rows=list(csv.DictReader((D/'41167673425/instances.csv').open()));out=[]
def frac(v):return {'numerator':v.numerator,'denominator':v.denominator}
for r in rows:
 b=Fraction(r['base_time']);c=Fraction(r['cand_time']);f=all(r[a+'_class'] in {'solved','unverified'} for a in ['base','cand']);ratio=(c+1)/(b+1)
 out.append({'instance':r['instance'],'finished_both':f,'base_seconds':r['base_time'],'cand_seconds':r['cand_time'],'shifted_ratio_exact':frac(ratio),'margin_to_0_9_exact':frac(ratio-Fraction(9,10)),'margin_to_1_1_exact':frac(ratio-Fraction(11,10)),'unshifted_ratio_exact':frac(c/b),'unshifted_margin_to_2_exact':frac(c/b-2),'delta_margin_to_5_seconds_exact':frac(c-b-5),'base_margin_to_55_exact':frac(b-55),'cand_margin_to_55_exact':frac(c-55),'report_speedup':f and ratio<Fraction(9,10),'report_slowdown':f and ratio>Fraction(11,10),'large_slowdown':f and c>2*b and c-b>5,'borderline_finished':any(r[a+'_class'] in {'solved','unverified'} and Fraction(r[a+'_time'])>55 for a in ['base','cand'])})
summary={k:[r['instance'] for r in out if r[k]] for k in ['report_speedup','report_slowdown','large_slowdown','borderline_finished']}
assert summary['report_speedup']==[] and summary['report_slowdown']==['squfl010-025persp','tls4','watercontamination0303'] and summary['large_slowdown']==[]
assert summary['borderline_finished']==['blend480','fo8','rsyn0815m04hfsg','squfl030-150persp']
(D/'new-calculation/csv-threshold-margins.json').write_text(json.dumps({'clock':'Protocol rounded CSV; exact rational arithmetic, separate from raw margins','summary':summary,'pairs':out,'feature_ON_OFF_decision_applicable':False},indent=2,sort_keys=True)+'\n')
print(json.dumps(summary,indent=2))
