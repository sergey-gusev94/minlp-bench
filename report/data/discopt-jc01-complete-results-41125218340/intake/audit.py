"""Independent saved-data arithmetic and integrity audit. Stdlib only.

Never imports or executes the measured harness, solver, stored packet programs,
calculator, tests, native libraries or scientific checkers. subprocess is used
only for read-only Git object/index queries. All writes stay under OUT.
"""
from pathlib import Path
import ast
import collections
import csv
import datetime
from fractions import Fraction
import gzip
import hashlib
import io
import json
import math
import re
import subprocess
import zipfile

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = Path('/home/sgusev/repo/discopt-dev')
RUN = B / 'benchmarks/discopt-jc01-41125218340'
OUT = RUN / 'intake/independent-20261030'
CAN = RUN / 'artifact-originals'
HIST = RUN / 'historical-noise-originals/canonical'
ORIGIN = R / 'report/data/discopt-onehot-transport-floor/41036228871/packet/intake/origin40616068911'
ORIGCAN = R / 'report/data/discopt-count-frontier/40616068911'
SELFSAVED = R / 'report/data/discopt-baseline/40441271447'
CERT = B / 'native-pilots/discopt-jc01-source-certificate'
DISPATCH = B / 'native-pilots/discopt-jc01-root-dispatch'
HC = '255831890a6a446257916e8f9e2df039976a9456'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
CAND = 'bd5948afd2051bf44833dd07fbbbf405dbbea83c'
sources = {}
findings = []

def digest(b):
    return hashlib.sha256(b).hexdigest()

def read(p):
    p = Path(p)
    b = p.read_bytes()
    sources[str(p)] = {'bytes': len(b), 'sha256': digest(b)}
    return b

def jd(p):
    return json.loads(read(p))

def dump(p, x):
    (OUT / p).write_text(json.dumps(x, indent=2, allow_nan=False) + '\n')

def save(p, b):
    (OUT / p).write_bytes(b)

def lines(p, rows):
    (OUT / p).write_text(''.join(json.dumps(x, allow_nan=False) + '\n' for x in rows))

def check(name, condition, evidence=None):
    findings.append({'check': name, 'pass': bool(condition), 'evidence': evidence})

def git(repo, *args):
    return subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True).stdout

def blob(repo, rev, path):
    b = git(repo, 'show', rev + ':' + path)
    sources['git:' + str(repo) + ':' + rev + ':' + path] = {'bytes': len(b), 'sha256': digest(b)}
    return b

def dataset(folder, compressed=False):
    def data(n):
        p = folder / n
        return read(p) if p.exists() else gzip.decompress(read(folder / (n + '.gz')))
    run = json.loads(data('run.json'))
    rawbytes = data('results.jsonl')
    entries = []
    for k, line in enumerate(rawbytes.splitlines(), 1):
        obj = json.loads(line)
        entries.append({'record': obj, 'line': k, 'line_sha256': digest(line), 'line_bytes': line})
    rows = list(csv.DictReader(io.StringIO(data('instances.csv').decode(), newline='')))
    return run, entries, rows, data

def finite(v):
    try:
        v = float(v)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None

def tolerance(v):
    return 0.000001 + 0.0001 * max(1., abs(v))

def classification(rec, ref):
    status = rec.get('status')
    killed = bool(rec.get('killed'))
    sign = -1 if ref.get('objsense') == 'max' else 1
    primal, dual = finite(ref.get('primalbound')), finite(ref.get('dualbound'))
    obj, bound = finite(rec.get('objective')), finite(rec.get('bound'))
    try:
        known_infeasible = sign * float(ref.get('dualbound')) == math.inf
    except (TypeError, ValueError):
        known_infeasible = False
    violations = []
    if status == 'infeasible' and primal is not None:
        violations.append('claimed_infeasible_with_known_feasible')
    if known_infeasible and obj is not None:
        violations.append('incumbent_on_reference_infeasible')
    if primal is not None and bound is not None and sign * bound - sign * primal > tolerance(primal):
        violations.append('bound_excludes_reference_feasible')
    if dual is not None and obj is not None and sign * dual - sign * obj > tolerance(dual):
        violations.append('objective_beyond_reference_dual')
    if status == 'optimal' and primal is not None and (obj is None or sign * obj - sign * primal > tolerance(primal)):
        violations.append('optimal_without_matching_reference_value')
    if status == 'error' or (status is None and not killed):
        return 'error', violations
    if violations:
        return 'wrong', violations
    if killed:
        return 'limit', violations
    if status == 'optimal':
        return ('unverified' if primal is None else 'solved'), violations
    if status == 'infeasible':
        return ('solved' if known_infeasible else 'unverified'), violations
    return 'limit', violations

def gap(a, b):
    if a is None or b is None:
        return 1.0
    if abs(a - b) <= tolerance(b):
        return 0.0
    if a * b < 0:
        return 1.0
    return abs(a - b) / max(abs(a), abs(b))

def improvement(a, b):
    if a is None or b is None:
        return (a is None) - (b is None)
    if b < a - tolerance(a):
        return 1
    if b > a + tolerance(a):
        return -1
    return 0

def sgm(vs, exact_harness=False):
    if not vs:
        return None
    if exact_harness:
        return math.exp(sum(math.log(v + 1) for v in vs) / len(vs)) - 1
    return math.expm1(math.fsum(math.log1p(v) for v in vs) / len(vs))

def metrics(names, recmap, rounded):
    finished = {'solved', 'unverified'}
    def time(n, a):
        v = recmap[(n, a)]['wall']
        return round(v, 2) if rounded else v
    both = [n for n in names if all(recmap[(n, a)]['class'] in finished for a in ['base', 'cand'])]
    gains = [n for n in names if recmap[(n, 'base')]['class'] not in finished and recmap[(n, 'cand')]['class'] in finished]
    losses = [n for n in names if recmap[(n, 'base')]['class'] in finished and recmap[(n, 'cand')]['class'] not in finished]
    all_sgm = [sgm([time(n, a) if recmap[(n, a)]['class'] in finished else 60 for n in names]) for a in ['base', 'cand']]
    both_sgm = [sgm([time(n, a) for n in both]) for a in ['base', 'cand']]
    return {'names': len(names), 'finished': [sum(recmap[(n, a)]['class'] in finished for n in names) for a in ['base', 'cand']],
            'gained': gains, 'lost': losses, 'net_finished': len(gains) - len(losses),
            'borderline_flips': [n for n in sorted(gains + losses) if any(recmap[(n, a)]['class'] in finished and time(n, a) > 55 for a in ['base', 'cand'])],
            'all_sgm': all_sgm, 'all_sgm_ratio': all_sgm[1] / all_sgm[0], 'both_finished': len(both),
            'both_sgm': both_sgm, 'both_sgm_ratio': both_sgm[1] / both_sgm[0] if both and both_sgm[0] else None}

# Authenticate canonical zip and receipt without extracting executable content.
receipt = jd(RUN / 'download-receipt.json')
with zipfile.ZipFile(io.BytesIO(read(RUN / 'artifact-13013710485.zip'))) as z:
    check('canonical_artifact_exact_five_members', sorted(z.namelist()) == sorted(['run.json','results.jsonl','summary.json','instances.csv','report.md']))
    for item in receipt['files']:
        p = RUN / item['path']
        b = read(p)
        check('canonical_' + p.name, len(b) == item['bytes'] and digest(b) == item['sha256'] and z.read(p.name) == b, item)
check('canonical_zip_receipt_hash', digest(read(RUN / 'artifact-13013710485.zip')) == receipt['zip_sha256'])

workflow = jd(RUN / 'workflow-run.json')
jobs = jd(RUN / 'workflow-jobs.json')
arts = jd(RUN / 'workflow-artifacts.json')
check('workflow_completed_success_exact_harness', all([workflow['id'] == 41125218340, workflow['status'] == 'completed', workflow['conclusion'] == 'success', workflow['head_sha'] == HC, workflow['event'] == 'workflow_dispatch', workflow['run_attempt'] == 1]))
check('single_job_success_exact_run_harness', jobs['total_count'] == 1 and all(j['run_id'] == 41125218340 and j['head_sha'] == HC and j['status'] == 'completed' and j['conclusion'] == 'success' for j in jobs['jobs']))
check('artifact_api_digest_identity', arts['total_count'] == 1 and arts['artifacts'][0]['id'] == 13013710485 and arts['artifacts'][0]['digest'] == 'sha256:' + receipt['zip_sha256'] and arts['artifacts'][0]['workflow_run']['id'] == 41125218340)
logmembers = []
with zipfile.ZipFile(io.BytesIO(read(RUN / 'workflow-logs.zip'))) as z:
    for info in z.infolist():
        b = z.read(info.filename)
        logmembers.append({'member': info.filename, 'bytes': len(b), 'sha256': digest(b)})
        if info.filename == 'bench/3_Run benchmark.txt':
            log = b.decode('utf-8-sig')
            save('captured/workflow-benchmark-log.txt', b)
        if info.filename == 'bench/2_Run actions_checkout@v4.txt':
            save('captured/workflow-checkout-log.txt', b)
            checkout_log = b.decode('utf-8-sig')
dump('captured/log-member-manifest.json', logmembers)

captured_blobs = {}
for p in ['bench.py','solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt','data/minlplib.sha256','sets/full.txt','.github/workflows/bench.yml']:
    b = blob(R, HC, p)
    captured_blobs[p] = b
    save('captured/measured-' + p.replace('/', '__') + '.txt', b)
for p in ['PROTOCOL.md','report/tools/README.md']:
    save('captured/context-' + p.replace('/', '__') + '.txt', read(R / p))
reference_compressed = read(R / 'report/data/discopt-onehot-transport-floor/41036228871/packet/intake/reference/instancedata.csv.gz')
reference_bytes = gzip.decompress(reference_compressed)
save('captured/instancedata.csv.gz', reference_compressed)
pins = dict(line.split()[::-1] for line in captured_blobs['data/minlplib.sha256'].decode().splitlines() if line.strip())
check('authoritative_reference_matches_measured_git_pin', digest(reference_bytes) == pins['instancedata.csv'], {'pin': pins['instancedata.csv'], 'bytes': len(reference_bytes)})
reference = {r['name']: r for r in csv.DictReader(io.StringIO(reference_bytes.decode()), delimiter=';')}
names = sorted(n.strip() for n in captured_blobs['sets/full.txt'].decode().splitlines() if n.strip() and not n.startswith('#'))
check('full_instance_set_exact_1609_unique', len(names) == len(set(names)) == 1609)
check('workflow_checkout_measured_harness', HC in checkout_log)
log_inputs = {'SOLVER':'discopt','BASE':'baseline','CAND':'feat/reciprocal-resource-certificate','SET':'full','TIME_LIMIT':'60','WORKERS':'24','BASE_OPTS':'','CAND_OPTS':'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE=1','CPUS':'','FRESH_BASE':'false'}
for k, v in log_inputs.items():
    check('workflow_log_input_' + k, re.search(r'Z   ' + re.escape(k) + ': ' + re.escape(v) + r'\r?\n', log) is not None)

run, entries, csvrows, canread = dataset(CAN)
check('run_exact_profile', all(run[k] == v for k,v in {'solver':'discopt','set':'full','time_limit':60.,'memory_mb':16000,'workers':24,'cpus':None,'shift':1.,'host':'dantzig.ecn.purdue.edu','bench_commit':HC,'results_recipe':'ef1da1dff85c'}.items()))
check('run_exact_source_options', run['arms']['base']['sha'] == BASE and run['arms']['base']['opts'] == {} and run['arms']['cand']['sha'] == CAND and run['arms']['cand']['opts'] == {'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE':'1'})
ready = jd(CERT / 'ready.json')
cohort = jd(CERT / 'cohort.json')
source = jd(CERT / 'source.json')
rootpre = jd(DISPATCH / 'ROOT-pre-dispatch.json')
seal = jd(DISPATCH / 'ROOT-dispatch-seal.json')
inputs = jd(DISPATCH / 'workflow-inputs.json')
check('qualified_dispatch_contracts_match_run', ready['head'] == CAND and ready['base'] == BASE and rootpre['source'] == CAND and rootpre['baseline'] == BASE and rootpre['harness'] == HC and seal['run'] == '41125218340' and ready['option'] == 'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE=1')
check('source_ready_hash_bound_by_dispatch', digest(read(CERT / 'ready.json')) == rootpre['ready_sha256'])
check('declared_cohort_singleton_fixed_before_run', ready['prospective_cohort'] == cohort['prospective'] == rootpre['prospective_cohort'] == ['stockcycle'] and cohort['full1609_sha256'] == digest(captured_blobs['sets/full.txt']))
check('workflow_dispatch_inputs_exact', inputs == rootpre['workflow_inputs'] and inputs['fresh_base'] == 'false' and inputs['base_opts'] == '' and inputs['cand_opts'] == ready['option'])
for key in ['cohort','source_CONTENT','source_manifest','runtime_manifest','qualification','report','report_ready_LaTeX']:
    item = ready[key]
    b = read(CERT / item['path'])
    check('ready_payload_' + key, len(b) == item['bytes'] and digest(b) == item['sha256'])
source_checks = []
for item in source['changed_files']:
    b = blob(D, CAND, item['path'])
    source_checks.append({'path': item['path'], 'pass': len(b) == item['bytes'] and digest(b) == item['sha256'], 'sha256': digest(b)})
    if item['path'].endswith('/core.py'):
        text = b.decode()
        excerpt = text.splitlines(keepends=True)
        save('captured/candidate-core-final-owner-excerpt.txt', ''.join(excerpt[6150:6225] + excerpt[10600:10655]).encode())
check('qualified_changed_source_git_objects', all(x['pass'] for x in source_checks), source_checks)
check('candidate_ancestry_baseline', subprocess.run(['git','-C',str(D),'merge-base','--is-ancestor',BASE,CAND]).returncode == 0)

read(CERT / 'report.md'); read(CERT / 'report-ready.tex')
for p in ['independent/review.md','independent/receipt.json','independent/integrity.json','root/ROOT-local-verification.json','root/remote-preflight-summary.json','root/PR-body-live.md']:
    read(B / 'jc01-root-dispatch-preflight' / p)
read(CERT / 'candidate3-baseline-cancellation.json')
read(CERT / 'candidate3-baseline-cancellation.log')
limitation = B / 'diagnostics/discopt-affine-native-acquisition'
for p in ['development.md','report-ready.tex','diagnostic-disposition.json','ready.json']:
    read(limitation / p)
limit_disposition = jd(limitation / 'diagnostic-disposition.json')
check('affine_baseline_limitation_remains_deferred', limit_disposition['ready_for_code'] is False and limit_disposition['implementation_disposition'] == 'DEFER' and limit_disposition['solver_speed_evidence'] is False)

# Bind historical original zip to previously published self-comparison files.
hist_receipt = jd(RUN / 'historical-noise-originals/download-receipt.json')
hist_zip = read(RUN / 'historical-noise-originals/artifact-12708978196.zip')
check('historical_zip_receipt_hash', digest(hist_zip) == hist_receipt['zip_sha256'])
with zipfile.ZipFile(io.BytesIO(hist_zip)) as z:
    for item in hist_receipt['members']:
        p = RUN / 'historical-noise-originals' / item['path']
        b = read(p)
        check('historical_zip_member_' + p.name, z.read(p.name) == b and digest(b) == item['sha256'] and len(b) == item['bytes'])
for n in ['run.json','instances.csv','summary.json','report.md']:
    check('historical_published_identity_' + n, read(HIST / n) == read(SELFSAVED / n))
hrun, hentries, hrows, hread = dataset(HIST)
orun, oentries, orows, oread = dataset(ORIGIN)
for n in ['run.json','instances.csv','summary.json','report.md']:
    check('origin_published_identity_' + n, oread(n) == read(ORIGCAN / n))
check('origin_not_reused_exact_source_profile', orun['base_reused_from'] is None and orun['arms']['base']['sha'] == BASE and orun['arms']['base']['opts'] == {} and all(orun[k] == run[k] for k in ['solver','set','time_limit','memory_mb','workers','cpus','shift','host','results_recipe','bench_commit']))
check('current_origin_descriptor_exact', run['base_reused_from'] == {'run':orun['dir'],'measured':orun['finished']})
base_lines = [e['line_bytes'] for e in entries if e['record']['arm'] == 'base']
origin_lines = [e['line_bytes'] for e in oentries if e['record']['arm'] == 'base']
check('all_1609_base_raw_lines_identical_in_original_order', base_lines == origin_lines and len(base_lines) == 1609, {'filtered_base_sha256': digest(b'\n'.join(base_lines) + b'\n')})
save('captured/current-base-filtered.jsonl', b'\n'.join(base_lines) + b'\n')
basecols = ['instance','ref_primal','ref_dual'] + [k for k in csvrows[0] if k.startswith('base_')]
check('all_1609_base_csv_fields_identical', [{k:r[k] for k in basecols} for r in csvrows] == [{k:r[k] for k in basecols} for r in orows] and len(orows) == 1609)
cachekey = {'solver':run['solver'],'sha':BASE,'recipe':run['results_recipe'],'opts':{},'instances':names,'time_limit':run['time_limit'],'workers':24,'memory_mb':16000,'cpus':None,'host':run['host']}
cacheid = digest(json.dumps(cachekey, sort_keys=True).encode())[:16]
dump('cache-contract.json', {'key':cachekey,'serialized_key_sha256':digest(json.dumps(cachekey,sort_keys=True).encode()),'derived_cache_id':cacheid,'derived_cache_path':str(Path(run['dir']).parents[1] / 'baselines/discopt' / cacheid),'cache_read_performed':False,'evidence':'Measured bench.py fresh-write/source descriptor contract and exact retained origin BASE raw/CSV identity. No remote cache file was read.'})

check('historical_same_baseline_both_arms_empty_options', all(hrun['arms'][a]['sha'] == BASE and hrun['arms'][a]['opts'] == {} for a in ['base','cand']))
profile_fields = ['solver','set','time_limit','memory_mb','workers','cpus','shift','host','results_recipe','bench_commit']
profile_diff = {k:{'historical':hrun[k],'current':run[k]} for k in profile_fields if hrun[k] != run[k]}
check('historical_profile_exemption_only_approved_differences', set(profile_diff) == {'workers','cpus','results_recipe','bench_commit'}, profile_diff)
# bench_commit identifies the documented harness revision, not an extra exempt setting.
old_worker = blob(R, hrun['bench_commit'], 'solvers/discopt_worker.py')
check('historical_worker_only_comment_difference', [l for l in old_worker.splitlines() if not l.lstrip().startswith(b'#')] == [l for l in captured_blobs['solvers/discopt_worker.py'].splitlines() if not l.lstrip().startswith(b'#')])
old_bench = blob(R, hrun['bench_commit'], 'bench.py')
old_tree, new_tree = ast.parse(old_bench), ast.parse(captured_blobs['bench.py'])
old_functions={n.name:ast.dump(n,include_attributes=False) for n in old_tree.body if isinstance(n,ast.FunctionDef)}
new_functions={n.name:ast.dump(n,include_attributes=False) for n in new_tree.body if isinstance(n,ast.FunctionDef)}
check('historical_reference_classification_quality_report_recipe_functions_unchanged', all(old_functions[k]==new_functions[k] for k in ['reference','load_set','recipe','build','clean_env','fnum','tol','classify','gap','compare','sgm','report']))
save('captured/historical-to-measured-harness-diff.txt',git(R,'diff',hrun['bench_commit'],HC,'--','bench.py','solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt'))
for p in ['solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt']:
    check('historical_unchanged_recipe_' + p, blob(R, hrun['bench_commit'], p) == captured_blobs[p])

maps = {}
serialized_rows = None
reference_anomalies = []
for n in names:
    rr=reference.get(n,{})
    pb,db=finite(rr.get('primalbound')),finite(rr.get('dualbound'))
    sign=-1 if rr.get('objsense')=='max' else 1
    if pb is not None and db is not None and sign*(db-pb)>0:
        reference_anomalies.append({'instance':n,'objsense':rr.get('objsense'),'primalbound_text':rr.get('primalbound'),'dualbound_text':rr.get('dualbound'),'dual_over_primal_in_minimization':sign*(db-pb),'primal_tolerance':tolerance(pb),'dual_tolerance':tolerance(db),'beyond_either_tolerance':sign*(db-pb)>min(tolerance(pb),tolerance(db))})
lines('registers/reference-primal-dual-inversions.jsonl',reference_anomalies)
for label, es, rs in [('measured',entries,csvrows),('historical',hentries,hrows),('origin',oentries,orows)]:
    recmap = {}
    class_register = []
    for entry in es:
        rec = dict(entry['record'])
        kind, violations = classification(rec, reference.get(rec['name'], {}))
        rec['class'] = kind
        key = (rec['name'],rec['arm'])
        check(label + '_unique_' + str(entry['line']), key not in recmap) if key in recmap else None
        recmap[key] = rec
        rr = reference.get(rec['name'], {})
        sign=-1 if rr.get('objsense')=='max' else 1
        pb,db=finite(rr.get('primalbound')),finite(rr.get('dualbound'))
        obj,bnd=finite(rec.get('objective')),finite(rec.get('bound'))
        class_register.append({'name':rec['name'],'arm':rec['arm'],'raw_line':entry['line'],'raw_line_sha256':entry['line_sha256'],'class':kind,'wrong_reasons':violations,'status':rec.get('status'),'killed':bool(rec.get('killed')),'reference':{k:rr.get(k) for k in ['objsense','primalbound','dualbound']},'bound_above_reference_primal':sign*(bnd-pb) if bnd is not None and pb is not None else None,'reference_dual_above_objective':sign*(db-obj) if db is not None and obj is not None else None,'objective_above_reference_primal':sign*(obj-pb) if obj is not None and pb is not None else None,'primal_tolerance':tolerance(pb) if pb is not None else None,'dual_tolerance':tolerance(db) if db is not None else None})
    maps[label] = recmap
    check(label + '_exact_3218_unique_records', len(es) == len(recmap) == 3218 and set(recmap) == {(n,a) for n in names for a in ['base','cand']})
    check(label + '_csv_classifications_all_3218', len(rs) == 1609 and [r['instance'] for r in rs] == names and all(recmap[(r['instance'],a)]['class'] == r[a+'_class'] for r in rs for a in ['base','cand']))
    output_rows = []
    for n in names:
        rr = reference.get(n,{})
        row = {'instance':n,'ref_primal':rr.get('primalbound'),'ref_dual':rr.get('dualbound')}
        for a in ['base','cand']:
            r = recmap[(n,a)]
            for k,v in {'class':r['class'],'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'gap':round(gap(finite(r['objective']),finite(r['bound'])),6) if r['class']=='limit' else None,'nodes':r['nodes']}.items():
                row[a+'_'+k] = v
        output_rows.append(row)
    fields = ['instance','ref_primal','ref_dual'] + [a+'_'+k for a in ['base','cand'] for k in ['class','status','time','objective','bound','gap','nodes']]
    sio = io.StringIO(newline='')
    writer = csv.DictWriter(sio,fieldnames=fields)
    writer.writeheader(); writer.writerows(output_rows)
    expected_csv = sio.getvalue().encode()
    check(label + '_csv_exact_serialization_all_fields', expected_csv == (canread if label=='measured' else hread if label=='historical' else oread)('instances.csv'), {'reconstructed_sha256':digest(expected_csv)})
    if label == 'measured':
        lines('registers/classifications-3218.jsonl',class_register)
        serialized_rows = output_rows
        save('reconstructed-instances.csv',expected_csv)

M = maps['measured']
hm = maps['historical']
raw_metrics = metrics(names,M,False)
csv_metrics = metrics(names,M,True)
hist_raw_metrics = metrics(names,hm,False)
hist_csv_metrics = metrics(names,hm,True)
affected_raw = metrics(['stockcycle'],M,False)
affected_csv = metrics(['stockcycle'],M,True)
affected_noise_raw = metrics(['stockcycle'],hm,False)
affected_noise_csv = metrics(['stockcycle'],hm,True)
save('captured/historical-stockcycle-raw.jsonl', b''.join(e['line_bytes'] + b'\n' for e in hentries if e['record']['name']=='stockcycle'))
check('raw_cpus_automatic_all_current', all(e['record']['cpu'] is None for e in entries))
progress = []
for line in log.splitlines():
    match = re.search(r'^(\S+) \[(\d+)/(\d+)\] (\S+) (base|cand): (\S+) ([0-9.]+)s$',line)
    if match:
        stamp,seq,total,n,a,status,wall = match.groups()
        progress.append({'utc':stamp,'sequence':int(seq),'total':int(total),'name':n,'arm':a,'status_text':status,'wall_1decimal':wall})
check('workflow_progress_exact_candidate_only_1609', len(progress)==1609 and [r['sequence'] for r in progress] == list(range(1,1610)) and {r['name'] for r in progress} == set(names) and all(r['arm']=='cand' and r['total']==1609 for r in progress))
check('workflow_progress_raw_status_and_wall_identity', all(str(M[(r['name'],'cand')]['status'])==r['status_text'] and format(M[(r['name'],'cand')]['wall'],'.1f')==r['wall_1decimal'] for r in progress))
lines('registers/candidate-progress-1609.jsonl',progress)

paired_limits = []
pairs = []
wrong_errors = []
kills = []
overruns = []
warnings = []
alltimer = []
slow = []
strict_speedups = []
losses = []
gains = []
for i,n in enumerate(names):
    b,c = M[(n,'base')], M[(n,'cand')]
    rr=reference.get(n,{})
    sign=-1 if rr.get('objsense')=='max' else 1
    def orient(v):
        v=finite(v)
        return sign*v if v is not None else None
    bo,co,bb,cb=orient(b['objective']),orient(c['objective']),orient(b['bound']),orient(c['bound'])
    inc=improvement(bo,co)
    bd=improvement(None if bb is None else -bb,None if cb is None else -cb)
    bw,cw=Fraction(csvrows[i]['base_time']),Fraction(csvrows[i]['cand_time'])
    strictslow=cw>2*bw and cw-bw>5
    strictfast=bw>2*cw and bw-cw>5
    rawdiff=c['wall']-b['wall']
    pair={'instance':n,'csv_row':i+2,'reference':{k:rr.get(k) for k in ['objsense','primalbound','dualbound']},'base':b,'cand':c,'transition':b['class']+'->'+c['class'],'wall_delta':rawdiff,'csv_wall_delta_exact':str(cw-bw),'wall_ratio':c['wall']/b['wall'],'shifted_wall_ratio':(c['wall']+1)/(b['wall']+1),'incumbent_change':inc,'bound_change':bd,'strict_large_slowdown_csv':strictslow,'strict_large_speedup_csv':strictfast,'base_final_gap_raw':gap(bo,bb),'cand_final_gap_raw':gap(co,cb),'favorable_observations':[],'adverse_observations':[]}
    if rawdiff<0: pair['favorable_observations'].append('lower_recorded_wall')
    if rawdiff>0: pair['adverse_observations'].append('higher_recorded_wall')
    if inc>0: pair['favorable_observations'].append('better_incumbent')
    if inc<0: pair['adverse_observations'].append('worse_incumbent')
    if bd>0: pair['favorable_observations'].append('better_bound')
    if bd<0: pair['adverse_observations'].append('worse_bound')
    if n in raw_metrics['lost']:
        pair['adverse_observations'].append('lost_finish')
        losses.append({**pair,'borderline':n in csv_metrics['borderline_flips'],'cause':'Runtime cause not established from canonical stdout. Candidate final owner replacement at expiry is a source-consistent mechanism for missing fallback fields; placement/load and route remain unmeasured.'})
    if n in raw_metrics['gained']:
        pair['favorable_observations'].append('gained_finish')
        gains.append({**pair,'borderline':n in csv_metrics['borderline_flips'],'activation':'UNKNOWN from canonical run; exact local source-certificate qualification is separate.'})
    if strictslow: slow.append(pair)
    if strictfast: strict_speedups.append(pair)
    pairs.append(pair)
    if b['class']==c['class']=='limit':
        pref=orient(rr.get('primalbound'))
        q={k:pair[k] for k in ['instance','reference','incumbent_change','bound_change','base_final_gap_raw','cand_final_gap_raw']}
        for arm,rec,obj,bnd in [('base',b,bo,bb),('cand',c,co,cb)]:
            q[arm]={'raw_objective':rec['objective'],'raw_bound':rec['bound'],'minimization_objective':obj,'minimization_bound':bnd,'reference_primal_minimization':pref,'primal_gap':gap(obj,pref) if pref is not None else None,'dual_gap':gap(bnd,pref) if pref is not None else None,'nodes':rec['nodes'],'status':rec['status'],'wall':rec['wall'],'solver_time':rec.get('solver_time'),'killed':rec['killed']}
        q['gap_direction']={key:('missing_reference' if x is None or y is None else 'better' if y<x else 'worse' if y>x else 'same') for key,x,y in [('final_gap',q['base_final_gap_raw'],q['cand_final_gap_raw']),('primal_gap',q['base']['primal_gap'],q['cand']['primal_gap']),('dual_gap',q['base']['dual_gap'],q['cand']['dual_gap'])]}
        paired_limits.append(q)
    for a,rec in [('base',b),('cand',c)]:
        if rec['class'] in ['wrong','error']:
            wrong_errors.append({'instance':n,'arm':a,'record':rec,'candidate_new':a=='cand' and b['class']!=rec['class']})
        if rec.get('killed'):
            kills.append({'instance':n,'arm':a,'record':rec,'new_candidate_kill':a=='cand' and not b.get('killed'),'base_only_kill':a=='base' and not c.get('killed')})
        load,solve=rec.get('load_time'),rec.get('solver_time')
        timer={'instance':n,'arm':a,'wall':rec['wall'],'load_time':load,'solver_time':solve,'wall_less_load_solver':rec['wall']-load-solve if load is not None and solve is not None else None,'wall_over_60':rec['wall']>60,'solver_over_60':solve is not None and solve>60,'wall_over_hard_120':rec['wall']>120,'killed':rec.get('killed'),'status':rec['status'],'class':rec['class']}
        alltimer.append(timer)
        if timer['wall_over_60'] or timer['solver_over_60'] or timer['wall_over_hard_120']:
            overruns.append(timer)
        if any(k in rec for k in ['output_tail','error','traceback']):
            warnings.append({'instance':n,'arm':a,'class':rec['class'],'status':rec['status'],**{k:rec[k] for k in ['output_tail','error','traceback'] if k in rec}})

for file,items in [('pairs-1609',pairs),('paired-limit-quality-999',paired_limits),('large-slowdowns-all-classes',slow),('large-speedups-all-classes',strict_speedups),('losses',losses),('gains',gains),('wrong-errors',wrong_errors),('kills',kills),('timers-3218',alltimer),('overruns',overruns),('saved-output-tails-warnings',warnings),('favorable-observations',[p for p in pairs if p['favorable_observations']]),('adverse-observations',[p for p in pairs if p['adverse_observations']])]:
    lines('registers/'+file+'.jsonl',items)

def mean(values):
    return sum(values)/len(values) if values else None

def changes(items,field):
    counts=collections.Counter(q[field] for q in items if q['base']['minimization_'+('objective' if field=='incumbent_change' else 'bound')] is not None or q['cand']['minimization_'+('objective' if field=='incumbent_change' else 'bound')] is not None)
    return {'better':counts[1],'worse':counts[-1],'same':counts[0],'missing':len(items)-sum(counts.values())}

known=[q for q in paired_limits if q['base']['reference_primal_minimization'] is not None]
limits={'instances':len(paired_limits),'with_reference':len(known),'incumbents':[sum(q[a]['minimization_objective'] is not None for q in paired_limits) for a in ['base','cand']],
        'final_gap':[mean([q[a+'_final_gap_raw'] for q in paired_limits]) for a in ['base','cand']],
        'primal_gap':[mean([q[a]['primal_gap'] for q in known]) for a in ['base','cand']],
        'dual_gap':[mean([q[a]['dual_gap'] for q in known]) for a in ['base','cand']],
        'incumbent_change':changes(paired_limits,'incumbent_change'),'bound_change':changes(paired_limits,'bound_change')}
classes=['solved','unverified','limit','wrong','error']
summary={'names':len(names),'wrong':[n for n in names if any(M[(n,a)]['class']=='wrong' for a in ['base','cand'])],'gained':raw_metrics['gained'],'lost':raw_metrics['lost'],
         'classes':{k:[sum(M[(n,a)]['class']==k for n in names) for a in ['base','cand']] for k in classes},
         'killed':[sum(bool(M[(n,a)].get('killed')) for n in names) for a in ['base','cand']],
         'sgm':[sgm([M[(n,a)]['wall'] if M[(n,a)]['class'] in ['solved','unverified'] else 60. for n in names],True) for a in ['base','cand']],'limits':limits}
check('summary_every_field_reconstructed_exact', summary==jd(CAN/'summary.json'))
summary_bytes=json.dumps(summary,indent=1).encode()
check('summary_exact_serialization', summary_bytes==canread('summary.json'),{'sha256':digest(summary_bytes)})
save('reconstructed-summary.json',summary_bytes)

# Report table is separately checked against every reconstructed row and report
# summary phrases. No measured report function is executed.
report=canread('report.md').decode()
reportrows=[line for line in report.splitlines() if re.match(r'^\| [^|]+ \| (solved|unverified|limit|wrong|error) \|',line)]
expected_reportrows=[f"| {r['instance']} | {r['base_class']} | {r['cand_class']} | {r['base_time']} | {r['cand_time']} | {r['base_objective']} | {r['cand_objective']} |" for r in serialized_rows]
check('report_all_1609_table_rows_exact',reportrows==expected_reportrows)
check('report_aggregate_times_and_counts',f"ratio **{summary['sgm'][1]/summary['sgm'][0]:.3f}**" in report and all(f"| {cl} | {summary['classes'][cl][0]} | {summary['classes'][cl][1]} |" in report for cl in classes))

timer_summary={a:{'records':sum(t['arm']==a for t in alltimer),'wall_over_60':sum(t['arm']==a and t['wall_over_60'] for t in alltimer),'solver_over_60':sum(t['arm']==a and t['solver_over_60'] for t in alltimer),'wall_over_120':sum(t['arm']==a and t['wall_over_hard_120'] for t in alltimer),'missing_load_solver':sum(t['arm']==a and (t['load_time'] is None or t['solver_time'] is None) for t in alltimer),'max_wall':max(t['wall'] for t in alltimer if t['arm']==a),'max_solver_time':max(t['solver_time'] for t in alltimer if t['arm']==a and t['solver_time'] is not None),'sum_wall':sum(t['wall'] for t in alltimer if t['arm']==a)} for a in ['base','cand']}
quality_sets={'adverse_union':[q['instance'] for q in paired_limits if q['incumbent_change']<0 or q['bound_change']<0], 'favorable_union':[q['instance'] for q in paired_limits if q['incumbent_change']>0 or q['bound_change']>0], 'adverse_incumbent_and_bound':[q['instance'] for q in paired_limits if q['incumbent_change']<0 and q['bound_change']<0]}
empty_limits={a:sum(q[a]['raw_objective'] is None and q[a]['raw_bound'] is None and q[a]['nodes']==0 for q in paired_limits) for a in ['base','cand']}
check('no_canonical_stockcycle_activation_stdout', all('output_tail' not in M[('stockcycle',a)] for a in ['base','cand']))

protected=jd(B/'preserved-worktree.json')
protectedchecks=[]
staged=set(git(R,'diff','--cached','--name-only','-z').decode().split('\0'))
for p,h in protected['files'].items():
    actual=digest(read(Path(protected['root'])/p))
    protectedchecks.append({'path':p,'expected_sha256':h,'actual_sha256':actual,'exact':actual==h,'staged':p in staged})
check('all_476_protected_exact_unstaged',len(protectedchecks)==476 and all(p['exact'] and not p['staged'] for p in protectedchecks))
dump('protected-files.json',protectedchecks)

analysis={'status':'PRELIMINARY_UNACCEPTED','official_DATA_vote':False,'ROOT_judgment_or_admission':False,'run':run,'workflow_identity':{k:workflow.get(k) for k in ['id','status','conclusion','head_sha','created_at','run_started_at','updated_at']},'raw_metrics':raw_metrics,'csv_metrics':csv_metrics,'declared_cohort':['stockcycle'],'cohort_raw_metrics':affected_raw,'cohort_csv_metrics':affected_csv,'historical_noise_raw_full':hist_raw_metrics,'historical_noise_csv_full':hist_csv_metrics,'historical_noise_raw_cohort':affected_noise_raw,'historical_noise_csv_cohort':affected_noise_csv,'historical_profile_differences':profile_diff,'summary_reconstructed':summary,'timers':timer_summary,'paired_limit_quality_sets':quality_sets,'paired_limit_empty_objective_bound_nodes0':empty_limits,'strict_large_slowdowns':[p['instance'] for p in slow],'strict_large_speedups':[p['instance'] for p in strict_speedups],'new_candidate_kills':[q['instance'] for q in kills if q['new_candidate_kill']],'base_only_kills':[q['instance'] for q in kills if q['base_only_kill']],'wrong_errors':wrong_errors,'unverified':[p['instance'] for p in pairs if any(p[a]['class']=='unverified' for a in ['base','cand'])],'numerical_default':'OFF','numerical_default_basis':'Net finished -3 and full rounded-CSV all-instance SGM ratio exceeds 1.01. Even excluding all four borderline losses, full-ratio gate fails. Loss explanations remain unresolved; no ON admission.','server_activation':'UNKNOWN: no actual solver activation line for stockcycle in canonical raw/workflow progress. Local exact-source qualification is separate.','cache_id_derived':cacheid,'arm_finish_times':'Not recorded. run.finished is a naive host timestamp for the complete harness run, and source.measured is the origin run.finished descriptor. Workflow/progress UTC stamps are separate observations.','measurement_duration_seconds':(datetime.datetime.fromisoformat(run['finished'])-datetime.datetime.fromisoformat(run['started'])).total_seconds(),'read_only_data_processing_only':True,'unresolved':['Official independent DATA acceptance and ROOT performance judgment/admission remain separate.','Server activation/route not established: no complete solver stdout/profile/point in canonical artifact.','Exact runtime causes of losses, per-case timing variation, kill changes and quality erasure require source/consumer investigation; no new solve authorized by this intake.','Historical self supplies contextual same-source noise under approved profile exemption; it does not estimate current-profile variation or establish current BASE identity.','Remote cache files/build contents were not read; source/cache metadata and retained exact BASE records are the available evidence.','Baseline affine/cancellation limitation remains adverse, deferred and unrepaired; no global exact-source solver correctness claim.']}
dump('analysis.json',analysis)
dump('findings.json',findings)
dump('input-manifest.json',sources)
print(json.dumps({'status':'PRELIMINARY_UNACCEPTED','findings':len(findings),'failed':[x for x in findings if not x['pass']],'csv_metrics':csv_metrics,'raw_metrics':raw_metrics,'timers':timer_summary,'slowdowns':analysis['strict_large_slowdowns'],'quality_adverse_union':len(quality_sets['adverse_union']),'quality_adverse_both':len(quality_sets['adverse_incumbent_and_bound']),'empty_limits':empty_limits,'self_cohort_raw':affected_noise_raw,'self_cohort_csv':affected_noise_csv,'newkills':analysis['new_candidate_kills'],'baseonlykills':analysis['base_only_kills']},indent=2))
