"""Saved-data and execution-profile audit; no solver/harness imports or runs."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json
import runpy
import subprocess

ROOT = Path('/home/sgusev/work/minlp-campaign/count-frontier/discopt')
DATA = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data')
RUN = DATA / 'discopt-count-frontier/40616068911'
RAW = Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911/results.jsonl')
REF = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
SHA = '10e73b336cc44b802d879c5f1f8251b974dcb3fc'
HARNESS = '255831890a6a446257916e8f9e2df039976a9456'
SNAPSHOT = ROOT/'decision-root-metrics-prejudgment.json'
assert hashlib.sha256(SNAPSHOT.read_bytes()).hexdigest() == '4479fcf2aae0bb485eca485fd3b8bcd2fa372db698502b9469b14f063386036e'
assert hashlib.sha256((ROOT/'decision-audit-preparation.json').read_bytes()).hexdigest() == '6f81b7ff667b44eec663e38d369cecdeb20a7cabd552c63396a321c684f47a94'
assert hashlib.sha256((ROOT/'decision-execution-profile-24workers.json').read_bytes()).hexdigest() == '44af023a04b7deaca3bb4ff88f44e3f77bdfaef5bba1103c55a61a3201fee487'
a = runpy.run_path(str(ROOT/'decision-raw-audit.py'))
raw, cohort, compact = [a[k] for k in ['raw','cohort','compact']]
with REF.open() as f:
    refs = {r['name']:r for r in csv.DictReader(f,delimiter=';')}
metadata_cohort = sorted(n for n in a['csvrows']
    if 2 <= int(refs[n]['nbinvars']) + int(refs[n]['nintvars']) <= 64
    and int(refs[n]['nsemi']) == 0 and int(refs[n]['ncontvars']) <= 1
    and 1 <= int(refs[n]['ncons']) <= 3 and int(refs[n]['nlincons']) >= 1)
assert metadata_cohort == sorted(cohort) and len(cohort) == 10
assert (ROOT/'affected.txt').read_bytes() == (DATA/'discopt-count-frontier/declaration/affected.txt').read_bytes()
meta = json.loads((RUN/'run.json').read_text())
assert meta['solver'] == 'discopt' and meta['set'] == 'full'
assert meta['workers'] == 24 and meta['cpus'] is None
assert meta['time_limit'] == 60 and meta['memory_mb'] == 16000
assert meta['arms']['base']['sha'] == '8740242d1688072bd9b444cc106a5b2370ccad86'
assert meta['arms']['base']['opts'] == {} and meta['arms']['base']['build'] is not None
assert meta['arms']['cand']['sha'] == SHA
assert meta['arms']['cand']['opts'] == {'DISCOPT_COUNT_FRONTIER':'1'}
assert meta['base_reused_from'] is None and meta['results_recipe'] == 'ef1da1dff85c'
assert meta['bench_commit'] == HARNESS
assert meta['host'] == 'dantzig.ecn.purdue.edu'
for r in raw.values():
    assert r['cpu'] is None
    assert type(r['killed']) is bool and type(r['rc']) is int
    assert r['rc'] in [0,-9] and (r['rc'] == -9) == r['killed']
    assert r['wall'] >= 0
    if not r['killed']:
        assert r['milp_concurrent_cross'] == '0' and r['discopt_version'] == '0.9.1.dev0'
summary = json.loads((RUN/'summary.json').read_text())
for field in ['instances','with_reference','incumbents','incumbent_change','bound_change','final_gap','primal_gap','dual_gap']:
    assert a['quality'][field] == summary['limits'][field],field
assert not a['gains'] and not a['losses'] and not summary['gained'] and not summary['lost']
assert not a['severe']  # Uncapped actual-wall check over every class, including hard kills.
inversions = {}
for z in a['inversions']:
    assert not z['beyond_tolerance']
    inversions.setdefault(z['name'],{})[z['arm']] = z['difference']
assert all(d.get('base') == d.get('cand') for d in inversions.values())
kills = {arm:sorted(n for (n,b),r in raw.items() if b==arm and r['killed']) for arm in ['base','cand']}
assert kills['base'] == kills['cand']
cohort_rows, counts = [], {arm:Counter() for arm in ['base','cand']}
for n in cohort:
    row = {'instance':n,'reference':{k:refs[n][k] for k in ['objsense','primalbound','dualbound']}}
    for arm in ['base','cand']:
        row[arm] = compact(raw[n,arm]);counts[arm][raw[n,arm]['class']] += 1
    for field in ['class','objective','bound','nodes']:
        assert row['base'][field] == row['cand'][field],(n,field)
    cohort_rows.append(row)

# Preserve the observed dispatch record inside this immutable review output;
# do not bind future contents of the shared mutable registry as a frozen input.
registry_path = Path('/home/sgusev/work/minlp-campaign/run-registry.json')
registry_bytes = registry_path.read_bytes()
registry = json.loads(registry_bytes)
entry, = [r for r in registry['runs'] if r['run_id'] == 40616068911]
assert entry['settings']['workers'] == '24' and entry['settings']['cpus'] == ''
assert entry['settings']['other_inputs'] == 'defaults; no base_opts or fresh_base'
assert entry['base_reused_from'] is None and entry['artifact_validation_errors'] == []
assert entry['comparison_base_source']['run'] == meta['dir']
assert entry['measured_execution_profile']['bench_commit'] == HARNESS
harness = subprocess.run(['git','-C','/home/sgusev/repo/minlp-bench','show',HARNESS+':bench.py'],check=True,capture_output=True).stdout
lines = harness.decode().splitlines()
history = DATA/'discopt-baseline/40441271447/run.json'
old = json.loads(history.read_text())
assert old['workers'] == 48 and old['cpus'] == list(range(48))
assert old['results_recipe'] == 'c83b22f43a69'
census = json.loads((ROOT/'affected-structure.json').read_text())
assert sorted(r['instance'] for r in census['records']) == sorted(cohort)
assert Counter(r['source_check'] for r in census['records']) == {'literal integer range':3,'declared variable scope':7}
files = [RAW,REF,SNAPSHOT,Path(__file__),ROOT/'decision-raw-audit.py',ROOT/'decision-raw-audit.json',
    ROOT/'decision-audit-preparation.json',ROOT/'decision-execution-profile-24workers.json',
    ROOT/'affected.txt',DATA/'discopt-count-frontier/declaration/affected.txt',
    ROOT/'manifest.json',ROOT/'affected-structure.json',ROOT/'review-independent.md',ROOT/'review-gpt-6.1-sol.md',history]
files.extend(RUN/f for f in ['summary.json','instances.csv','report.md','run.json'])
result = {'run':40616068911,'candidate':SHA,'metadata_assertions':'All passed',
    'actual_comparison_base':'Base arm newly measured in this24-worker run; not old40441271447 data',
    'registry_record_observed':entry,'registry_whole_file_sha256_at_read':hashlib.sha256(registry_bytes).hexdigest(),
    'harness_blob_sha256':hashlib.sha256(harness).hexdigest(),
    'harness_cache_and_execution_excerpts':{str(i):lines[i-1] for i in range(293,379)},
    'historical_reference_scope':'Old48-worker/pinned-CPU/c83 recipe remains historical only; not an execution-matched24-worker noise estimate or comparison base.',
    'profile_differences':{k:{'actual':meta[k],'historical':old[k]} for k in ['workers','cpus','results_recipe','bench_commit']},
    'cohort_reconstructed_from_pinned_metadata':metadata_cohort,'cohort_counts':counts,'cohort_rows':cohort_rows,
    'source_refusal_records_existing':census['records'],
    'source_scope':'Reuse existing census only. No confirmed useful original activation or cheap significant correction is established by these records; no feature-source review or new probe performed.',
    'all_classes_uncapped_actual_wall_severe_count':len(a['severe']),
    'unverified_names':sorted(n for n in a['csvrows'] if any(raw[n,arm]['class']=='unverified' for arm in ['base','cand'])),
    'killed_names':kills,'summary_quality_exactly_matches_independent_raw_calculation':True,
    'all_strict_inversions_are_shared_and_within_tolerance':True,
    'input_hashes':{str(f):hashlib.sha256(f.read_bytes()).hexdigest() for f in files}}
(ROOT/'decision-context-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print('CONTEXT',json.dumps({k:result[k] for k in ['actual_comparison_base','metadata_assertions','cohort_counts','unverified_names','killed_names']},indent=2))
