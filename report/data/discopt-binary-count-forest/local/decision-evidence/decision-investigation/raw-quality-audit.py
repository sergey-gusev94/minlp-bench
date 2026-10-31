"""Read retained binary-count-forest records. No solver/test/source/remote action."""
import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = Path('/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949')
ARTIFACTS = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-binary-count-forest/40593625949')
HARNESS = Path('/home/sgusev/repo/minlp-bench/bench.py')
spec = importlib.util.spec_from_file_location('retained_bench_audit', HARNESS)
bench = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bench)
refs = bench.reference()
raw = {}
for line, text in enumerate((RUN / 'results.jsonl').read_text().splitlines(), 1):
    r = json.loads(text)
    key = (r['name'], r['arm'])
    assert key not in raw
    raw[key] = dict(record=r, line=line)
names = sorted({n for n,a in raw})
assert len(names) == 1609 and len(raw) == 3218
classes = {key: bench.classify(value['record'], refs[key[0]]) for key,value in raw.items()}

def finite(x):
    try:
        f = float(x)
        return f if math.isfinite(f) else None
    except (TypeError, ValueError):
        return None

def signed(name, x):
    x = finite(x)
    return None if x is None else x * (-1 if refs[name]['objsense'] == 'max' else 1)

def change(b, c):
    if b is None and c is None:
        return 'missing'
    k = bench.compare(b, c)
    return 'better' if k == 1 else 'worse' if k == -1 else 'same'

def neg(x):
    return None if x is None else -x

quality = []
severe = []
flips = []
for name in names:
    b = raw[(name,'base')]['record']; c = raw[(name,'cand')]['record']
    if c['wall'] > 2*b['wall'] and c['wall']-b['wall'] > 5:
        severe.append(dict(instance=name, base=raw[(name,'base')],candidate=raw[(name,'cand')]))
    if (classes[(name,'base')] in bench.FINISHED) != (classes[(name,'cand')] in bench.FINISHED):
        flips.append(dict(instance=name, base=raw[(name,'base')], candidate=raw[(name,'cand')],
                          base_class=classes[(name,'base')],candidate_class=classes[(name,'cand')],
                          borderline=any(r['wall']>55 for a,r in (('base',b),('cand',c)) if classes[(name,a)] in bench.FINISHED),
                          reference=refs[name]))
    if not (classes[(name,'base')] == classes[(name,'cand')] == 'limit'):
        continue
    ob,oc = signed(name,b['objective']), signed(name,c['objective'])
    bb,bc = signed(name,b['bound']), signed(name,c['bound'])
    pb,db = signed(name,refs[name]['primalbound']),signed(name,refs[name]['dualbound'])
    q=dict(instance=name,sense=refs[name]['objsense'],reference_primal=finite(refs[name]['primalbound']),
           reference_dual=finite(refs[name]['dualbound']),
           base=raw[(name,'base')],candidate=raw[(name,'cand')],
           incumbent_change=change(ob,oc),bound_change=change(neg(bb),neg(bc)),
           final_gap=[bench.gap(ob,bb),bench.gap(oc,bc)],
           primal_gap=None if pb is None else [bench.gap(ob,pb),bench.gap(oc,pb)],
           dual_gap=None if pb is None else [bench.gap(bb,pb),bench.gap(bc,pb)],
           source_metadata={k:refs[name][k] for k in ('nvars','ncons','nbinvars','nintvars','ncontvars')})
    quality.append(q)

def mean(xs):
    return sum(xs)/len(xs) if xs else None

counts = {field:{k:sum(q[field]==k for q in quality) for k in ('better','worse','same','missing')}
          for field in ('incumbent_change','bound_change')}
known=[q for q in quality if q['primal_gap'] is not None]
summary=dict(instances=len(quality),with_reference=len(known),
             incumbents=[sum(q[a]['record']['objective'] is not None for q in quality) for a in ('base','candidate')],
             final_gap=[mean([q['final_gap'][a] for q in quality]) for a in (0,1)],
             primal_gap=[mean([q['primal_gap'][a] for q in known]) for a in (0,1)],
             dual_gap=[mean([q['dual_gap'][a] for q in known]) for a in (0,1)],**counts)
retained=json.loads((ARTIFACTS/'summary.json').read_text())
for k,v in summary.items():
    exp=retained['limits'][k]
    if isinstance(v,list):
        assert all(abs(x-y)<1e-12 for x,y in zip(v,exp)),(k,v,exp)
    else:
        assert v == exp,(k,v,exp)
adverse=[q for q in quality if q['incumbent_change']=='worse' or q['bound_change']=='worse']
worst_bound=sorted([q for q in quality if q['bound_change']=='worse' and q['dual_gap'] is not None],
                   key=lambda q:q['dual_gap'][1]-q['dual_gap'][0], reverse=True)
paths=[RUN/'results.jsonl',*[ARTIFACTS/x for x in ('summary.json','instances.csv','report.md','run.json')],
       HARNESS,Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),
       HERE/'predecision-binding.json',Path('/home/sgusev/work/minlp-campaign/binary-count-forest/discopt/manifest.json')]
result=dict(scope='Read-only raw-process/loss/paired-limit audit. No solver or test run; no recommendation. Summary compare is validation only; immutable root input is not modified.',run='40593625949',
            candidate='a153e65970b4efbbc4879a59fcd1a76bfe98cc06',
            paired_limits=summary,severe_actual_wall_all_rows=severe,finished_flips=flips,
            all_paired_limit_rows=quality,all_adverse_rows=adverse,
            worst_bound_reference_gap_increase=[dict(instance=q['instance'],dual_gap=q['dual_gap']) for q in worst_bound[:10]],
            hash={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
p=HERE/'raw-quality-audit.json'
if p.exists():
    assert json.loads(p.read_text())==result
else:
    with p.open('x') as f:f.write(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(paired_limits=summary,severe_actual_wall_all_rows=severe,
                     incumbent_adverse=[q for q in quality if q['incumbent_change']=='worse'],
                     worst_bound_reference_gap_increase=result['worst_bound_reference_gap_increase']),indent=2))
