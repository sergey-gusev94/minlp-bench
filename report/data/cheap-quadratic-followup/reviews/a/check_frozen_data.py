"""Verify unchanged headline R1 numbers from captured data only."""
from pathlib import Path
import csv,json,math
O=Path(__file__).resolve().parents[2];D=O/'inputs/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/benchmark-41002436370/download/bench-41002436370'
rows=list(csv.DictReader((D/'instances.csv').open()));assert len(rows)==len({r['instance'] for r in rows})==1609
finished=lambda r,arm:r[arm+'_class'] in ['solved','unverified']
base=sum(finished(r,'base') for r in rows);cand=sum(finished(r,'cand') for r in rows)
losses=[r['instance'] for r in rows if finished(r,'base') and not finished(r,'cand')];gains=[r['instance'] for r in rows if finished(r,'cand') and not finished(r,'base')]
def sgm(arm):return math.exp(sum(math.log1p(float(r[arm+'_time']) if finished(r,arm) else 60) for r in rows)/len(rows))-1
ratio=sgm('cand')/sgm('base');assert (base,cand,gains)==(609,605,[]);assert sorted(losses)==sorted(['cvxnonsep_psig20','squfl020-150','squfl040-080','tspn08']);assert abs(ratio-1.0383383188604651)<1e-12
raw=[json.loads(s) for s in (D/'results.jsonl').read_text().splitlines()];assert len(raw)==len({(r['name'],r['arm']) for r in raw})==3218
kills={a:[r['name'] for r in raw if r['arm']==a and r.get('killed')] for a in ['base','cand']};assert len(kills['base'])==4 and len(kills['cand'])==3
assert 'parabol_p' in set(kills['cand'])-set(kills['base'])
assert any(r['instance']=='ball_mk4_15' and ('unverified' in [r['base_class'],r['cand_class']]) for r in rows)
out={'status':'PASS','instances':len(rows),'raw_records':len(raw),'base_finishes':base,'candidate_finishes':cand,'gains':gains,'losses':losses,'csv_full_sgm_ratio':ratio,'kills':kills,'R1_OFF':'UNCHANGED','scope':'Headline numbers only; complete DATA reports remain captured authority for broader process/reference classifications.'}
(Path(__file__).resolve().parent/'frozen-data-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
