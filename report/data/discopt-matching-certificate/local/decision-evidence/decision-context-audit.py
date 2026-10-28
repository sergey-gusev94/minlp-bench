"""Saved measurement/source-context audit; no solver or harness imports/calls."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json
import runpy
import subprocess

ROOT = Path('/home/sgusev/work/minlp-campaign/matching-certificate/discopt')
DATA = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data')
RUN = DATA / 'discopt-matching-certificate/40598708912'
REF = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
RAW = Path('/home/sgusev/work/minlp-campaign/downloads/40598708912/bench-40598708912/results.jsonl')
SNAPSHOT = ROOT / 'decision-root-metrics-prejudgment.json'
SHA = '1b79181049233acf46875e594eec0bf60dfce34c'
assert hashlib.sha256(SNAPSHOT.read_bytes()).hexdigest() == '13523696ccd7ca6b72b849842092a369f3c4270e2b0d556cf0c797909fd675e3'
a = runpy.run_path(str(ROOT / 'decision-raw-audit.py'))
raw, cohort, compact, classify = [a[k] for k in ['raw','cohort','compact','classify']]
with REF.open() as f:
    refs = {r['name']:r for r in csv.DictReader(f,delimiter=';')}
declared_from_metadata = sorted(n for n in a['csvrows']
    if int(refs[n]['nbinvars']) + int(refs[n]['nintvars']) in [16,25,36]
    and int(refs[n]['nvars']) - int(refs[n]['nbinvars']) - int(refs[n]['nintvars']) in [0,1]
    and 1 <= int(refs[n]['ncons']) <= 16)
assert declared_from_metadata == sorted(cohort)
assert (ROOT/'affected.txt').read_bytes() == (DATA/'discopt-matching-certificate/declaration/affected.txt').read_bytes()
assert len(cohort) == 9

meta = json.loads((RUN/'run.json').read_text())
assert meta['solver'] == 'discopt' and meta['set'] == 'full'
assert meta['time_limit'] == 60 and meta['memory_mb'] == 16000
assert meta['workers'] == 48 and meta['cpus'] == list(range(48))
assert meta['arms']['base']['sha'] == '8740242d1688072bd9b444cc106a5b2370ccad86'
assert meta['arms']['base']['opts'] == {}
assert meta['arms']['cand']['sha'] == SHA
assert meta['arms']['cand']['opts'] == {'DISCOPT_MATCHING_CERTIFICATE':'1'}
assert meta['results_recipe'] == 'c83b22f43a69'
assert meta['base_reused_from']['run'].endswith('40441271447-discopt-full')
assert meta['base_reused_from']['measured'] == '2026-10-27T00:07:36.205065'
assert meta['host'] == 'dantzig.ecn.purdue.edu'
assert meta['bench_commit'] == 'e8843128c3c362e74ff9658ec190a2cfb4e2a9da'
for r in raw.values():
    assert type(r['rc']) is int and r['rc'] in [0,-9]
    assert type(r['killed']) is bool and (r['rc'] == -9) == r['killed']
    assert type(r['cpu']) is int and 0 <= r['cpu'] < 48
    assert r['wall'] >= 0
    if not r['killed']:
        assert r['milp_concurrent_cross'] == '0' and r['discopt_version'] == '0.9.1.dev0'

summary = json.loads((RUN/'summary.json').read_text())
q = a['quality']
for field in ['instances','with_reference','incumbents','final_gap','primal_gap','dual_gap','incumbent_change','bound_change']:
    assert q[field] == summary['limits'][field],field
assert sorted(summary['gained']) == sorted(z['instance'] for z in a['gains'])
assert sorted(summary['lost']) == sorted(z['instance'] for z in a['losses'])
assert all(not z['beyond_tolerance'] for z in a['inversions'])
inversions = {}
for z in a['inversions']:
    inversions.setdefault(z['name'],{})[z['arm']] = z['difference']
assert all(d.get('base') == d.get('cand') for d in inversions.values())
kills = {arm:sorted(n for (n,b),r in raw.items() if b==arm and r['killed']) for arm in ['base','cand']}
assert kills['base'] == kills['cand']
cohort_rows, counts = [], {arm:Counter() for arm in ['base','cand']}
for n in cohort:
    row = {'instance':n,'reference':{k:refs[n][k] for k in ['objsense','primalbound','dualbound']}}
    for arm in ['base','cand']:
        row[arm] = compact(raw[n,arm])
        counts[arm][raw[n,arm]['class']] += 1
    cohort_rows.append(row)
unverified = sorted(n for n in a['csvrows'] if any(raw[n,arm]['class']=='unverified' for arm in ['base','cand']))

source_context = {}
for f,ranges in [('python/discopt/solvers/matching_certificate.py',[(176,219),(256,279),(565,570),(624,630)]),
                 ('python/discopt/solver.py',[(14684,14707)])]:
    blob = subprocess.run(['git','-C','/home/sgusev/worktrees/minlp-discopt-matching-certificate',
        'show',SHA+':'+f],check=True,capture_output=True).stdout
    lines = blob.decode().splitlines()
    source_context[f] = {'sha256':hashlib.sha256(blob).hexdigest(),
        'bounded_read_only_excerpts':[{str(i):lines[i-1] for i in range(lo,hi+1)} for lo,hi in ranges]}
focus = []
for n in ['smallinvDAXr5b100-110','m7_ar5_1']:
    header = Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(n+'.nl')
    row = {'instance':n,'reference_and_metadata':{k:refs[n][k] for k in
        ['objsense','primalbound','dualbound','nvars','ncons','nbinvars','nintvars','ncontvars','objtype']},
        'nl_header':header.read_text().splitlines()[:10],
        'base':compact(raw[n,'base']),'cand':compact(raw[n,'cand']),
        'wall_delta':raw[n,'cand']['wall']-raw[n,'base']['wall'],
        'wall_ratio':raw[n,'cand']['wall']/raw[n,'base']['wall'],
        'solver_time_delta':raw[n,'cand']['solver_time']-raw[n,'base']['solver_time']}
    focus.append(row)

files = [RAW,REF,SNAPSHOT,Path(__file__),ROOT/'decision-raw-audit.py',ROOT/'decision-raw-audit.json',
    ROOT/'affected.txt',DATA/'discopt-matching-certificate/declaration/affected.txt',
    ROOT/'manifest.json',ROOT/'mathematics.md',ROOT/'structural-census.json',
    ROOT/'review-independent.md',ROOT/'review-gpt-6.1-sol.md',
    Path('/home/sgusev/work/minlp-campaign/ready/discopt-matching-certificate.json'),
    DATA/'discopt-baseline/40441271447/instances.csv']
files.extend(RUN/f for f in ['summary.json','instances.csv','report.md','run.json'])
files.extend(ROOT/f for f in ['local_checks.py','activation.json','decision-opportunity-assessment.md'])
files.extend(Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(n+'.nl') for n in cohort)
files.extend(Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(n+'.nl') for n in ['smallinvDAXr5b100-110','m7_ar5_1'])
result = {'run':40598708912,'candidate':SHA,'metadata_assertions':'All passed',
    'cohort_reconstructed_from_pinned_metadata':declared_from_metadata,'cohort_counts':counts,
    'cohort_rows':cohort_rows,'unverified_names':unverified,'killed_names':kills,
    'summary_quality_exactly_matches_independent_raw_calculation':True,
    'all_strict_inversions_are_inherited_and_within_tolerance':True,
    'required_loss_and_severe_context':focus,'bounded_source_context':source_context,
    'source_context_limit':'Original m7 fails size gate; original smallinv has30 integer coordinates and fails square count before expression capture. This is no blanket import/refusal/descendant-cost bound and does not identify timing causes. No solver or source-policy probe was run.',
    'input_hashes':{str(f):hashlib.sha256(f.read_bytes()).hexdigest() for f in files}}
(ROOT/'decision-context-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print('CONTEXT',json.dumps({k:result[k] for k in ['metadata_assertions','cohort_counts','unverified_names','killed_names']},indent=2))
