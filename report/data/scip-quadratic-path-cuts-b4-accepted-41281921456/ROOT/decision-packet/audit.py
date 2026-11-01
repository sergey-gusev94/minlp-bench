"""Fresh bounded ROOT audit. Saved readers, calculators and harness are data only."""
import csv
import hashlib
import json
import math
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone

F = Path(__file__).resolve().parent.parent
D = F / 'delegated'
OUT = Path(__file__).resolve().parent

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def bind(p):
    p = Path(p)
    return {'path': str(p), 'sha256': sha(p), 'bytes': p.stat().st_size}

def check_manifest(path, expected):
    assert sha(path) == expected, str(path)
    data = json.loads(path.read_text())
    records = data.get('files', data)
    root = Path(data.get('root', path.parent))
    if isinstance(records, list):
        records = {r['path']: r for r in records}
    for name, rec in records.items():
        p = Path(name)
        if not p.is_absolute():
            p = root / p
        assert sha(p) == rec['sha256'], str(p)
        assert p.stat().st_size == rec['bytes'], str(p)
    return len(records)

reviews = [
 ('DATA-integer-aggregate-row-a','OUTPUT_MANIFEST.json','12457ce59e03f193434d3201b295ca36ec5948c1d08da0ef4b78319d36c35ebd'),
 ('DATA-integer-aggregate-row-b','MANIFEST.json','f5b440e61d715dd1d095d7248bdf7a96c7a3e523cbdb32dc26d3d505748e49a5'),
 ('DATA-quadratic-path-cuts-a','MANIFEST.json','6787f04ee3d3f4682f317b1772637d0c9b8bc7a974280533b6cc0d34fad8f7d7'),
 ('DATA-quadratic-path-cuts-b','MANIFEST.json','b74a8aecc73898a2843c9bffba059fb90d45228bcb8c61a0677ab8ee752dd0b9'),
 ('DATA-potts-elimination-a','output-manifest.json','4dc80d9ce5ad8a3a3057f2649ddf2287ae65c2fb5ff05e48f80fc16b4c2b5da7'),
 ('DATA-potts-elimination-b','MANIFEST.json','3acdb413061786a4c7b5c539aa8058a5aa1de480f9b165429df06fbec08077f4'),
]
verified = {name: {'manifest': bind(D/name/manifest), 'members': check_manifest(D/name/manifest, expected), 'seal': bind(D/name/'SEAL.json')} for name,manifest,expected in reviews}

refpath = D/'DATA-intake-potts-elimination/local/attempts/0018-capture-final-inputs/reference/instancedata.csv'
refs = {r['name']: r for r in csv.DictReader(refpath.open(), delimiter=';')}

def finite(v):
    try:
        v = float(v)
        return v if math.isfinite(v) else None
    except (ValueError, TypeError):
        return None

def tol(v):
    return 1e-6 + 1e-4 * max(1, abs(v))

def classify(rec, ref):
    status, killed = rec.get('status'), bool(rec.get('killed'))
    if status == 'error' or status is None and not killed:
        return 'error'
    sign = -1 if ref.get('objsense') == 'max' else 1
    primal, dual = finite(ref.get('primalbound')), finite(ref.get('dualbound'))
    obj, bound = finite(rec.get('objective')), finite(rec.get('bound'))
    try:
        infeasible = sign * float(ref.get('dualbound')) == math.inf
    except (ValueError, TypeError):
        infeasible = False
    if status == 'infeasible' and primal is not None or infeasible and obj is not None:
        return 'wrong'
    if primal is not None and bound is not None and sign*bound > sign*primal+tol(primal):
        return 'wrong'
    if dual is not None and obj is not None and sign*obj < sign*dual-tol(dual):
        return 'wrong'
    if status == 'optimal':
        if primal is None:
            return 'limit' if killed else 'unverified'
        if obj is None or sign*obj > sign*primal+tol(primal):
            return 'wrong'
        return 'limit' if killed else 'solved'
    if status == 'infeasible':
        return 'limit' if killed else 'solved' if infeasible else 'unverified'
    return 'limit'

def worse(base, cand, sense, endpoint):
    b, c = finite(base), finite(cand)
    if b is None or c is None:
        return b is not None and c is None
    # For minimization, larger incumbents and smaller bounds are worse.
    sign = -1 if sense == 'max' else 1
    return sign*c > sign*b+tol(b) if endpoint == 'objective' else sign*c < sign*b-tol(b)

def sgm(xs):
    return math.expm1(sum(math.log1p(x) for x in xs)/len(xs))

subjects = [
 {'label':'quadratic-path-cuts','root':'DATA-intake-quadratic-path-cuts','original':'attempt-006-safe-extraction/benchmark','manifest':'f9cbdd7f85bbadaef1dfaa9be8f589c9d4327f7fcb051a4e54f2ffe2bafaa682','candidate':'15e2f70100d06a7789e16d08263f157efb90b3d9','cohort':'attempt-014-completeness/cohort-raw-endpoints.csv','cohort_hash':'eec531a6cc5e783f4cbe8c5f06347928ed0e1919a4d628b3aa1b7e3b160a5e14','cohort_n':295,'adverse':93},
 {'label':'potts-elimination','root':'DATA-intake-potts-elimination','original':'local/attempts/0008-artifact-validation/extracted','manifest':'bbdb5227cebf1ec0ea8e91094ceccc4c920568a4db1d2d9433a712739b5a89cf','candidate':'e897c8a8c114df8e296fe9965bd90d04a05ce38f','cohort':'local/attempts/0018-capture-final-inputs/cohort/prospective-cohort.txt','cohort_hash':'b1acc2a336eb6b826e159f5264861e80c47346e50d271427c44d30d70c71ce86','cohort_n':31,'adverse':92},
]
results = {}
for sub in subjects:
    p = D/sub['root']; original = p/sub['original']
    members = check_manifest(p/'MANIFEST.json', sub['manifest'])
    lines = (original/'results.jsonl').read_bytes().splitlines(keepends=True)
    records = [json.loads(line) for line in lines]
    assert len(records) == 3218
    raw = {(r['name'],r['arm']):r for r in records}
    assert len(raw) == 3218
    names = [r['name'] for r in records if r['arm']=='base']
    assert len(names) == len(set(names)) == 1609
    base_lines = b''.join(line for line,r in zip(lines, records) if r['arm']=='base')
    assert hashlib.sha256(base_lines).hexdigest() == '5776632c68f369a912047dd8947fb388078e987c8c87dad82dfe6f63374d43d6'
    run = json.loads((original/'run.json').read_text())
    assert run['arms']['base']['sha'] == 'b4a481d944097755c652877421d4d40ba043f3fa'
    assert run['arms']['cand']['sha'] == sub['candidate'] and run['arms']['base']['opts'] == {}
    assert run['bench_commit'] == '255831890a6a446257916e8f9e2df039976a9456'
    assert run['time_limit'] == 60 and run['workers'] == 24 and run['memory_mb'] == 16000 and run['shift'] == 1 and run['cpus'] is None
    cohortpath = p/sub['cohort']
    cohort = [r['instance'] for r in csv.DictReader(cohortpath.open())] if cohortpath.suffix=='.csv' else cohortpath.read_text().splitlines()
    assert len(cohort) == len(set(cohort)) == sub['cohort_n']
    assert hashlib.sha256(('\n'.join(cohort)+'\n').encode()).hexdigest() == sub['cohort_hash']
    cohortset = set(cohort)
    rows = {r['instance']:r for r in csv.DictReader((original/'instances.csv').open(newline=''))}
    classes = {(name,arm):classify(raw[name,arm],refs[name]) for name in names for arm in ['base','cand']}
    for name in names:
        for arm in ['base','cand']:
            assert rows[name][arm+'_class'] == classes[name,arm]
    counts = {arm:dict(Counter(classes[name,arm] for name in names)) for arm in ['base','cand']}
    assert counts['base'] == counts['cand'] == {'solved':796,'limit':802,'wrong':4,'error':7}
    assert all(classes[name,'base']==classes[name,'cand'] for name in names)
    views = {}
    for label, selection in [('full',names),('cohort',cohort),('complement',[n for n in names if n not in cohortset])]:
        modes = {}
        for precision in ['raw','CSV']:
            times = {}
            for arm in ['base','cand']:
                times[arm] = [float(raw[n,arm]['wall']) if precision=='raw' else float(rows[n][arm+'_time']) for n in selection]
                charged = [v if classes[n,arm] in ['solved','unverified'] else 60.0 for n,v in zip(selection,times[arm])]
                times[arm+'_charged'] = charged
            bs,cs = sgm(times['base_charged']),sgm(times['cand_charged'])
            modes[precision] = {'n':len(selection),'base_sgm':bs,'cand_sgm':cs,'charged_sgm_ratio':cs/bs,'raw_wall_sum_base':sum(times['base']),'raw_wall_sum_cand':sum(times['cand'])}
        views[label] = modes
    adverse = []
    positive = []
    for n in names:
        base,cand = raw[n,'base'],raw[n,'cand']
        bad = [k for k in ['objective','bound'] if worse(base.get(k),cand.get(k),refs[n]['objsense'],k)]
        if bad:
            adverse.append({'name':n,'in_cohort':n in cohortset,'worse':bad,'base':{k:base.get(k) for k in ['objective','bound','status']},'cand':{k:cand.get(k) for k in ['objective','bound','status']}})
        delta = cand['wall']-base['wall']
        if delta > 0:
            positive.append({'name':n,'base':base['wall'],'cand':cand['wall'],'delta':delta})
    assert len(adverse) == sub['adverse']
    assert not [r for r in positive if r['delta']>5]
    numerical_on = views['full']['CSV']['charged_sgm_ratio'] <= 1.01 and min(views[x]['CSV']['charged_sgm_ratio'] for x in ['full','cohort']) <= 0.98
    assert numerical_on == (sub['label']=='potts-elimination')
    rr={'originals': {name:bind(original/name) for name in ['run.json','results.jsonl','instances.csv','summary.json','report.md']},'subject_manifest':bind(p/'MANIFEST.json'),'manifest_members':members,'cohort':bind(cohortpath),'counts':counts,'finish_gains':[],'finish_losses':[],'views':views,'adverse':adverse,'positive_wall_costs':positive,'numerical_ON_predicate':numerical_on,'accepted_BASE_original_LF_matches':True,'CPU_time_exported':False,'physical_cache_binary_activation_attested':False,'raw_reference':bind(refpath)}
    results[sub['label']] = rr
    with (OUT/(sub['label']+'-audit.json')).open('x') as s:
        json.dump(rr,s,indent=2);s.write('\n')
with (OUT/'review-bindings.json').open('x') as s:
    json.dump({'UTC':datetime.now(timezone.utc).isoformat(),'all_six_complete_reviews_read':True,'verified_review_manifests':verified,'no_saved_code_imported_or_executed':True,'aggregate_finding':'Cache key uses string instead of integer parser version; successor correction and affected closures remain separate.'},s,indent=2);s.write('\n')
print(json.dumps({label:{'numerical_ON_predicate':r['numerical_ON_predicate'],'full_CSV_ratio':r['views']['full']['CSV']['charged_sgm_ratio'],'cohort_CSV_ratio':r['views']['cohort']['CSV']['charged_sgm_ratio'],'adverse':len(r['adverse'])} for label,r in results.items()}))
