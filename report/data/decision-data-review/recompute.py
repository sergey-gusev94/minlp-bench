"""Independent decision audit from archived CSVs; imports no report calculator."""
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

ROOT = Path('/home/sgusev/worktrees/minlp-campaign-report')
OUT = Path(__file__).parent
SELF = ROOT/'report/data/discopt-baseline/40441271447'
META = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
metadata = {r['name']: r for r in csv.DictReader(META.open(), delimiter=';')}
FINISHED = {'solved', 'unverified'}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def rows(path):
    records = list(csv.DictReader((path/'instances.csv').open()))
    assert len(records) == len({r['instance'] for r in records}) == 1609
    return records

def number(value):
    try:
        v = float(value)
        return v if math.isfinite(v) else None
    except (ValueError, TypeError):
        return None

def tol(value):
    return 1e-6 + 1e-4 * max(1, abs(value))

def gap(a, b):
    if a is None or b is None:
        return 1.0
    if abs(a-b) <= tol(b):
        return 0.0
    return 1.0 if a*b < 0 else abs(a-b)/max(abs(a), abs(b))

def direction(row, value):
    return None if value is None else value * (-1 if metadata[row['instance']]['objsense']=='max' else 1)

def change(base, cand, higher=False):
    if base is None and cand is None:
        return 'missing_both'
    if base is None:
        return 'better'
    if cand is None:
        return 'worse'
    difference = (cand-base) * (-1 if higher else 1)
    return 'better' if difference < -tol(base) else 'worse' if difference > tol(base) else 'same'

def sgm(records, arm):
    times = [float(r[arm+'_time']) if r[arm+'_class'] in FINISHED else 60.0 for r in records]
    return math.exp(math.fsum(math.log1p(t) for t in times)/len(times))-1

def metrics(records):
    both = [r for r in records if all(r[a+'_class'] in FINISHED for a in ('base','cand'))]
    limited = [r for r in records if all(r[a+'_class']=='limit' for a in ('base','cand'))]
    gains = [r for r in records if r['cand_class'] in FINISHED and r['base_class'] not in FINISHED]
    losses = [r for r in records if r['base_class'] in FINISHED and r['cand_class'] not in FINISHED]
    borderline = [r['instance'] for r in gains+losses if any(r[a+'_class'] in FINISHED and float(r[a+'_time'])>55 for a in ('base','cand'))]
    slow = [r['instance'] for r in records if float(r['cand_time'])>2*float(r['base_time']) and float(r['cand_time'])-float(r['base_time'])>5]
    known = [r for r in limited if number(r['ref_primal']) is not None]
    means = {}
    for arm in ('base','cand'):
        means[arm] = {
            'final_gap': math.fsum(gap(number(r[arm+'_objective']),number(r[arm+'_bound'])) for r in limited)/len(limited) if limited else None,
            'primal_gap': math.fsum(gap(number(r[arm+'_objective']),number(r['ref_primal'])) for r in known)/len(known) if known else None,
            'dual_gap': math.fsum(gap(number(r[arm+'_bound']),number(r['ref_primal'])) for r in known)/len(known) if known else None,
        }
    return {
        'n':len(records),
        'classes':{a:dict(Counter(r[a+'_class'] for r in records)) for a in ('base','cand')},
        'statuses':{a:dict(Counter(r[a+'_status'] for r in records)) for a in ('base','cand')},
        'sgm':{a:sgm(records,a) for a in ('base','cand')},
        'sgm_ratio':sgm(records,'cand')/sgm(records,'base'),
        'common_finished':len(both),
        'common_finished_sgm':{a:sgm(both,a) for a in ('base','cand')} if both else {},
        'common_finished_ratio':sgm(both,'cand')/sgm(both,'base') if both else None,
        'gains':[r['instance'] for r in gains], 'losses':[r['instance'] for r in losses],
        'borderline_flips':borderline,
        'class_flips':[{k:r[k] for k in ('instance','base_class','cand_class','base_time','cand_time','base_status','cand_status')} for r in records if r['base_class']!=r['cand_class']],
        'qualifying_slowdowns_raw_all_rows':slow,
        'both_limited':len(limited), 'limited_reference_known':len(known),
        'incumbents':{a:sum(number(r[a+'_objective']) is not None for r in limited) for a in ('base','cand')},
        'incumbent_change':dict(Counter(change(direction(r,number(r['base_objective'])),direction(r,number(r['cand_objective']))) for r in limited)),
        'bound_change':dict(Counter(change(direction(r,number(r['base_bound'])),direction(r,number(r['cand_bound'])),higher=True) for r in limited)),
        'limit_means':means,
    }

selfrows = rows(SELF)
selfdict = {r['instance']:r for r in selfrows}
fullnames = {line.strip() for line in (ROOT/'sets/full.txt').read_text().splitlines() if line.strip() and not line.startswith('#')}
assert set(selfdict)==fullnames
for feature,runid in [('grid-counts','40457246063'),('integer-energy','40456908790')]:
    folder=ROOT/f'report/data/discopt-{feature}/{runid}'
    current=rows(folder)
    names=set((ROOT/f'report/data/discopt-{feature}/declaration/affected.txt').read_text().split())
    assert {r['instance'] for r in current}==fullnames
    basefields=[k for k in current[0] if k.startswith('base_') or k.startswith('ref_')]
    mismatches=[r['instance'] for r in current if any(r[k]!=selfdict[r['instance']][k] for k in basefields)]
    assert not mismatches
    reference_mismatch=[r['instance'] for r in current if any(number(r[csvkey])!=number(metadata[r['instance']][metakey]) for csvkey,metakey in [('ref_primal','primalbound'),('ref_dual','dualbound')])]
    assert not reference_mismatch
    # Recheck observable wrong-result conditions, independently of CSV class.
    suspect=[]
    for r in current:
        for arm in ('base','cand'):
            obj,bnd,pb,db=[direction(r,number(r[k])) for k in (arm+'_objective',arm+'_bound','ref_primal','ref_dual')]
            status=r[arm+'_status']
            bad=(status=='infeasible' and pb is not None) or (bnd is not None and pb is not None and bnd>pb+tol(pb)) or (obj is not None and db is not None and obj<db-tol(db)) or (status=='optimal' and pb is not None and (obj is None or obj>pb+tol(pb)))
            if bad:suspect.append([r['instance'],arm])
    inputs=[folder/f for f in ('instances.csv','run.json','summary.json','report.md')]+[SELF/f for f in ('instances.csv','run.json','summary.json','report.md')]+[ROOT/f'report/data/discopt-{feature}/declaration/affected.txt',META,ROOT/f'report/features/discopt-{feature}.tex']
    output={
        'feature':feature,'run':runid,'input_sha256':{str(p):digest(p) for p in inputs},
        'run_metadata':json.loads((folder/'run.json').read_text()),
        'base_rows_identical_to_frozen_selfcomparison':True,'reference_columns_match_local_metadata':True,
        'observable_wrong_rechecks':suspect,
        'full':metrics(current), 'affected':metrics([r for r in current if r['instance'] in names]),
        'selfcomparison_full':metrics(selfrows),'selfcomparison_affected':metrics([r for r in selfrows if r['instance'] in names]),
        'affected_rows':[r for r in current if r['instance'] in names],
        'selfcomparison_affected_rows':[r for r in selfrows if r['instance'] in names],
    }
    (OUT/feature/'recomputed.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({k:output[k] for k in ('feature','observable_wrong_rechecks','full','affected','selfcomparison_full','selfcomparison_affected')},indent=2))
