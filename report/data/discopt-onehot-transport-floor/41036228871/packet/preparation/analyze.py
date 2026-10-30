#!/usr/bin/env python3
"""Preparation only: analyze saved records with the immutable measured harness."""
import collections
import contextlib
import csv
from fractions import Fraction
import hashlib
import importlib.util
import io
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys

from intake import ROOT, PILOT, INTAKE, HARNESS_REPO, HARNESS, ARTIFACT, FILES, binding, dump, read_json

OUT = ROOT/'analysis'
HROOT = INTAKE/'harness'/HARNESS
ARMS = ('base', 'cand')
FINISHED = {'solved', 'unverified'}

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def read_rows(p):
    return list(csv.DictReader(p.open(newline='')))

def save_csv(p, rows):
    if not rows:
        p.write_text('')
        return
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def main():
    commands = []
    run = read_json(ARTIFACT/'run.json')
    rows = read_rows(ARTIFACT/'instances.csv')
    csv_by_name = {r['instance']: r for r in rows}
    lines = (ARTIFACT/'results.jsonl').read_bytes().splitlines(keepends=True)
    records = [json.loads(s) for s in lines]
    raw = {(r['name'],r['arm']):r for r in records}
    bench = load_module('im02_measured_harness_25583189', HROOT/'bench.py')
    bench.DATA = INTAKE/'reference'
    ref = bench.reference()
    for r in records:
        r['class'] = bench.classify(r, ref.get(r['name'],{}))
    names = sorted(csv_by_name)
    affected = [s.strip() for s in (INTAKE/'source-packet/affected.txt').read_text().splitlines() if s.strip()]
    assert len(affected) == len(set(affected)) == 103 and set(affected) <= set(names)

    # Actual supported report calculator; freeze the tool separately from harness.
    for label, cohort, summarize in [('full1609', HROOT/'sets/full.txt', True),
                                      ('prospective103', INTAKE/'source-packet/affected.txt', True),
                                      ('target-crossdock-15x7', INTAKE/'target-crossdock_15x7.txt', False)]:
        cmd = [sys.executable, str(INTAKE/'calculator/analyze_run.py'), str(ARTIFACT),
               '--affected', str(cohort), '--self-comparison', str(INTAKE/'historical-self40441271447'),
               '--historical-noise-reference', '--label', 'discopt-im02-'+label, '--out', str(OUT/'calculator'/label)]
        if summarize:
            cmd.append('--summarize-affected')
        p = subprocess.run(cmd, capture_output=True, text=True)
        (OUT/('calculator-'+label+'.log')).write_text(p.stdout+p.stderr)
        commands.append({'argv': cmd, 'returncode': p.returncode, 'log': 'analysis/calculator-'+label+'.log'})
        assert p.returncode == 0

    # Run only the report() function on copies. This invokes no build/solve/fetch.
    replay = OUT/'measured-harness-report'
    replay.mkdir(exist_ok=True)
    for f in ('run.json','results.jsonl'):
        shutil.copyfile(ARTIFACT/f,replay/f)
    with (OUT/'measured-harness-report.log').open('w') as f, contextlib.redirect_stdout(f):
        bench.report(replay)
    replay_equality = {f: (ARTIFACT/f).read_bytes() == (replay/f).read_bytes() for f in ('summary.json','instances.csv','report.md')}
    assert all(replay_equality.values()), replay_equality
    commands.append({'python_call': 'immutable bench.report(analysis/measured-harness-report); bench.DATA=intake/reference',
                     'module': binding(HROOT/'bench.py'), 'no_solver_execution': True,
                     'generated_bytes_match_original': replay_equality})

    # All raw records are checked against the emitted CSV, not just summaries.
    mismatches = []
    for n in names:
        row = csv_by_name[n]
        for k, source in [('ref_primal','primalbound'),('ref_dual','dualbound')]:
            if row[k] != ref[n].get(source,''):
                mismatches.append([n,k,row[k],ref[n].get(source,'')])
        for a in ARMS:
            r = raw[n,a]
            expected = {'class':r['class'], 'status':r.get('status'), 'time':round(r['wall'],2),
                        'objective':r.get('objective'), 'bound':r.get('bound'), 'nodes':r.get('nodes'),
                        'gap':round(bench.gap(bench.fnum(r.get('objective')),bench.fnum(r.get('bound'))),6) if r['class']=='limit' else None}
            for k,v in expected.items():
                if row[a+'_'+k] != ('' if v is None else str(v)):
                    mismatches.append([n,a+'_'+k,row[a+'_'+k],v])
    assert not mismatches, mismatches[:10]

    origin = INTAKE/'origin40616068911'
    origin_lines = (origin/'results.jsonl').read_bytes().splitlines(keepends=True)
    current_base_lines = [s for s in lines if json.loads(s)['arm']=='base']
    origin_base_lines = [s for s in origin_lines if json.loads(s)['arm']=='base']
    objects = lambda ls: {json.loads(s)['name']:json.loads(s) for s in ls}
    ob, cb = objects(origin_base_lines),objects(current_base_lines)
    origin_csv = {r['instance']:r for r in read_rows(origin/'instances.csv')}
    base_keys = ['instance','ref_primal','ref_dual'] + [k for k in rows[0] if k.startswith('base_')]
    csv_origin_diff = [n for n in names if any(csv_by_name[n][k] != origin_csv[n][k] for k in base_keys)]
    origin_run = read_json(origin/'run.json')
    profile_keys = ('solver','set','time_limit','workers','cpus','memory_mb','host','shift','results_recipe','bench_commit')
    base_identity = {
        'current_origin_descriptor':run['base_reused_from'],
        'origin_run':origin_run,
        'profile_equality':{k:run[k]==origin_run[k] for k in profile_keys},
        'source_and_opts_equal': run['arms']['base']['sha']==origin_run['arms']['base']['sha'] and run['arms']['base']['opts']==origin_run['arms']['base']['opts']=={},
        'origin_itself_did_not_reuse_base':origin_run['base_reused_from'] is None and origin_run['arms']['base']['build'] is not None,
        'descriptor_measured_equals_origin_naive_run_finished':run['base_reused_from']['measured']==origin_run['finished'],
        'raw_base_records_each': [len(origin_base_lines),len(current_base_lines)],
        'raw_base_original_line_sequence_byte_equal': current_base_lines==origin_base_lines,
        'raw_base_full_objects_keyed_equal':cb==ob,
        'raw_base_joined_sha256':hashlib.sha256(b''.join(current_base_lines)).hexdigest(),
        'csv_base_and_reference_fields_checked':len(names)*len(base_keys),
        'csv_base_and_reference_mismatch_names':csv_origin_diff,
        'canonical_origin_artifacts_equal_download':{f:(origin/f).read_bytes()==(INTAKE/'canonical40616068911'/f).read_bytes() for f in FILES if (INTAKE/'canonical40616068911'/f).exists()},
        'origin_candidate_role':'Unrelated count-frontier CAND 10e73b336cc44b802d879c5f1f8251b974dcb3fc, option DISCOPT_COUNT_FRONTIER=1; retained as origin-run history only, never substituted for IM02 BASE, CAND or self noise.',
        'cache_evidence_limit':'Raw/CSV/artifact identity and measured harness cache contract; remote cache filesystem and server build/runtime closure were not read.',
    }
    assert all(base_identity['profile_equality'].values()) and base_identity['source_and_opts_equal']
    assert base_identity['raw_base_original_line_sequence_byte_equal'] and base_identity['raw_base_full_objects_keyed_equal'] and not csv_origin_diff
    assert all(base_identity['canonical_origin_artifacts_equal_download'].values())
    dump(OUT/'base-identity.json',base_identity)

    def sgm(v):
        return math.expm1(math.fsum(math.log1p(x) for x in v)/len(v)) if v else None

    def metric(ns, use_csv=False):
        def cls(n,a): return csv_by_name[n][a+'_class'] if use_csv else raw[n,a]['class']
        def wall(n,a): return float(csv_by_name[n][a+'_time']) if use_csv else raw[n,a]['wall']
        both = [n for n in ns if all(cls(n,a) in FINISHED for a in ARMS)]
        gain = [n for n in ns if cls(n,'cand') in FINISHED and cls(n,'base') not in FINISHED]
        lost = [n for n in ns if cls(n,'base') in FINISHED and cls(n,'cand') not in FINISHED]
        all_sgm = {a:sgm([wall(n,a) if cls(n,a) in FINISHED else run['time_limit'] for n in ns]) for a in ARMS}
        both_sgm = {a:sgm([wall(n,a) for n in both]) for a in ARMS}
        slow = [n for n in ns if Fraction(str(wall(n,'cand'))) > 2*Fraction(str(wall(n,'base'))) and Fraction(str(wall(n,'cand')))-Fraction(str(wall(n,'base'))) > 5]
        return {'instances':len(ns),'class_counts':{a:dict(collections.Counter(cls(n,a) for n in ns)) for a in ARMS},
                'finished':{a:sum(cls(n,a) in FINISHED for n in ns) for a in ARMS}, 'gained':gain,'lost':lost,'net_finished':len(gain)-len(lost),
                'borderline_flips':[n for n in gain+lost if any(cls(n,a) in FINISHED and wall(n,a)>55 for a in ARMS)],
                'all_sgm':all_sgm,'all_sgm_ratio':all_sgm['cand']/all_sgm['base'], 'both_finished':len(both),
                'both_finished_sgm':both_sgm,'both_finished_sgm_ratio':both_sgm['cand']/both_sgm['base'] if both_sgm['base'] else None,
                'strict_large_slowdown_names':slow,
                'killed':{a:sum(bool(raw[n,a].get('killed')) for n in ns) for a in ARMS}}

    metrics={scope:{kind:metric(ns,use_csv=(kind=='csv')) for kind in ('raw','csv')}
             for scope,ns in [('full1609',names),('prospective103',affected),('target_crossdock_15x7',['crossdock_15x7'])]}
    calc = read_json(OUT/'calculator/prospective103/analysis.json')
    for scope,section in [('full1609','full'),('prospective103','affected')]:
        mine=metrics[scope]['csv']; theirs=calc[section]
        assert mine['finished']==theirs['finished'] and mine['gained']==theirs['gained'] and mine['lost']==theirs['lost']
        assert math.isclose(mine['all_sgm_ratio'],theirs['sgm_ratio'],rel_tol=1e-14)
        assert mine['strict_large_slowdown_names']==[r['instance'] for r in theirs['large_slowdowns']]
    dump(OUT/'independent-metrics.json',metrics)

    quality=[]
    normalized = lambda n,v: None if bench.fnum(v) is None else (-1 if ref[n].get('objsense')=='max' else 1)*bench.fnum(v)
    label={1:'better',-1:'worse',0:'same'}
    for n in names:
        if not all(raw[n,a]['class']=='limit' for a in ARMS): continue
        ob,oc=(normalized(n,raw[n,a].get('objective')) for a in ARMS)
        bb,bc=(normalized(n,raw[n,a].get('bound')) for a in ARMS)
        neg=lambda x:None if x is None else -x
        ci='missing' if ob is None and oc is None else label[bench.compare(ob,oc)]
        cd='missing' if bb is None and bc is None else label[bench.compare(neg(bb),neg(bc))]
        r=csv_by_name[n]
        quality.append({'instance':n,'prospective103':n in affected,'objsense':ref[n].get('objsense'),
                        'incumbent_change':ci,'bound_change':cd,
                        'base_objective':r['base_objective'],'cand_objective':r['cand_objective'],
                        'base_bound':r['base_bound'],'cand_bound':r['cand_bound'],
                        'base_gap':r['base_gap'],'cand_gap':r['cand_gap'],
                        'base_wall_raw':raw[n,'base']['wall'],'cand_wall_raw':raw[n,'cand']['wall'],
                        'base_nodes':r['base_nodes'],'cand_nodes':r['cand_nodes']})
    save_csv(OUT/'paired-limit-quality-all.csv',quality)
    changed=[r for r in quality if r['incumbent_change'] in ('better','worse') or r['bound_change'] in ('better','worse')]
    save_csv(OUT/'paired-limit-quality-directional.csv',changed)
    qcounts={}
    for scope,ns in [('full1609',set(names)),('prospective103',set(affected)),('target_crossdock_15x7',{'crossdock_15x7'})]:
        qs=[r for r in quality if r['instance'] in ns]
        qcounts[scope]={'paired_limits':len(qs),'directional_rows':sum(r in changed for r in qs),
                        'incumbent_change':dict(collections.Counter(r['incumbent_change'] for r in qs)),
                        'bound_change':dict(collections.Counter(r['bound_change'] for r in qs)),
                        'interpretation':'Direction uses immutable harness tolerance 1e-6 + 1e-4*max(1,abs(base)); missing is worse than any finite value. No added materiality threshold.'}
    for key in ('incumbent_change','bound_change'):
        assert qcounts['full1609'][key]==read_json(ARTIFACT/'summary.json')['limits'][key]
    dump(OUT/'quality-counts.json',qcounts)

    risks=[]
    for n in names:
        b,c=raw[n,'base'],raw[n,'cand']
        if any(r.get('killed') or r.get('rc')!=0 or r.get('status') in (None,'error') for r in (b,c)):
            risks.append({'instance':n,'csv':csv_by_name[n],'base_raw':b,'cand_raw':c})
    dump(OUT/'process-risks.json',risks)
    save_csv(OUT/'process-risks.csv',[{'instance':r['instance'],**{a+'_'+k:r[a+'_raw'].get(k) for a in ARMS for k in ('class','status','wall','rc','killed','objective','bound','nodes','load_time','solver_time')}} for r in risks])

    slow_csv=set(metrics['full1609']['csv']['strict_large_slowdown_names'])
    slow_raw=set(metrics['full1609']['raw']['strict_large_slowdown_names'])
    flips=set(metrics['full1609']['raw']['gained']+metrics['full1609']['raw']['lost'])
    audit_names=sorted(slow_csv|slow_raw|flips)
    audit=[]
    for n in audit_names:
        r=csv_by_name[n]
        audit.append({'instance':n,'prospective103':n in affected,'loss':n in flips,'csv_strict_slowdown':n in slow_csv,'raw_strict_slowdown':n in slow_raw,
                      **{a+'_'+k:r[a+'_'+k] for a in ARMS for k in ('class','status','time','objective','bound','gap','nodes')},
                      **{a+'_'+k+'_raw':raw[n,a].get(k) for a in ARMS for k in ('wall','load_time','solver_time','killed','rc')}})
    save_csv(OUT/'losses-and-large-slowdowns.csv',audit)
    dump(OUT/'losses-and-large-slowdowns.json',[{'instance':n,'csv':csv_by_name[n],'base_raw':raw[n,'base'],'cand_raw':raw[n,'cand']} for n in audit_names])
    wall_rows=[]
    for n in names:
        b,c=raw[n,'base'],raw[n,'cand']
        wall_rows.append({'instance':n,'prospective103':n in affected,'base_class':b['class'],'cand_class':c['class'],
                          'base_wall_raw':b['wall'],'cand_wall_raw':c['wall'],'wall_delta_raw':c['wall']-b['wall'],
                          'base_load_time':b.get('load_time'),'cand_load_time':c.get('load_time'),
                          'base_solver_time':b.get('solver_time'),'cand_solver_time':c.get('solver_time'),
                          'base_killed':b['killed'],'cand_killed':c['killed']})
    save_csv(OUT/'all-uncapped-wall-costs.csv',sorted(wall_rows,key=lambda r:r['wall_delta_raw'],reverse=True))
    save_csv(OUT/'prospective103-rows.csv',[csv_by_name[n] for n in sorted(affected)])
    leadnames=['crossdock_15x7','crossdock_15x8','color_lab3_3x0']
    leadcases={n:{'csv':csv_by_name[n],'base_raw':raw[n,'base'],'cand_raw':raw[n,'cand']} for n in leadnames}
    dump(OUT/'source-leadcases.json',leadcases)
    save_csv(OUT/'source-leadcases.csv',[csv_by_name[n] for n in leadnames])

    # Cache-key reconstruction is a source-contract check, not a remote read.
    key={'solver':run['solver'],'sha':run['arms']['base']['sha'],'recipe':run['results_recipe'],'opts':run['arms']['base']['opts'],
         'instances':sorted(names),'time_limit':run['time_limit'],'workers':run['workers'],'memory_mb':run['memory_mb'],
         'cpus':run['cpus'],'host':run['host']}
    old=read_json(INTAKE/'historical-self40441271447/run.json')
    recipe_files=['solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt','solvers/discopt_worker.py']
    recipe_diff=[]
    for f in recipe_files:
        cmd=['git','-C',str(HARNESS_REPO),'diff',old['bench_commit'],HARNESS,'--',f]
        p=subprocess.run(cmd,capture_output=True,text=True,check=True)
        recipe_diff.append({'path':f,'old_blob':subprocess.check_output(['git','-C',str(HARNESS_REPO),'rev-parse',old['bench_commit']+':'+f]).decode().strip(),
                            'measured_blob':subprocess.check_output(['git','-C',str(HARNESS_REPO),'rev-parse',HARNESS+':'+f]).decode().strip(),'diff':p.stdout})
        commands.append({'argv':cmd,'returncode':p.returncode,'output_in':'analysis/harness-contract.json#recipe_file_diffs'})
    dump(OUT/'harness-contract.json',{'measured_harness':HARNESS,'cache_key':key,
         'expected_stored_key_prefix':hashlib.sha256(json.dumps(key,sort_keys=True).encode()).hexdigest()[:16],
         'recipe_file_diffs':recipe_diff,
         'results_recipe_recorded':run['results_recipe'],'historical_results_recipe_recorded':old['results_recipe'],
         'recipe_reconstruction_limit':'Recipe hashing also consumes remote conda lock package lines, absent from original artifacts. No full server recipe or wheel rebuild is claimed. Source files and actual matching BASE/current recipe metadata are bound.',
         'worker_contract':'clean_env clears ambient solver options; one thread; crossover default 0; Model.solve(time_limit=...,threads=1) does not request deterministic mode.',
         'memory_contract':'16000 MB is recorded and in cache key. Discopt solve() does not add a process memory limit; do not describe it as a measured RSS cap.',
         'hard_limit_seconds':1.5*run['time_limit']+30,
         'time_contract':'Naive datetime.now run values; workflow timestamps with Z are UTC; no invented arm start/finish boundaries.'})
    dump(OUT/'raw-csv-reconciliation.json',{'raw_csv_fields_checked':len(names)*16,'mismatches':mismatches,'replayed_measured_harness_bytes_equal':replay_equality,
          'strict_slowdown_rounding_difference':{'raw_only':sorted(slow_raw-slow_csv),'csv_only':sorted(slow_csv-slow_raw)},
          'classification_source':binding(HROOT/'bench.py'),'reference':binding(INTAKE/'reference/instancedata.csv'),
          'no_wrong_class_is_not_global_correctness_proof':True})
    dump(OUT/'commands.json',commands)
    print(json.dumps({'metrics':metrics,'quality':qcounts,'process_risk_names':[r['instance'] for r in risks],
                      'leadcases':leadcases,'strict_csv_slowdowns':sorted(slow_csv),'base_identity_checked':True},indent=2))

if __name__=='__main__':
    main()
