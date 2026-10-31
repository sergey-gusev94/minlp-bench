#!/usr/bin/env python3
"""Bind source qualification and retain every original-source lead case."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess

from intake import ROOT, PILOT, INTAKE, BASE, CAND, binding, dump, read_json, snapshot
from analyze import ARTIFACT, OUT, read_rows, save_csv

SOLVER=Path('/home/sgusev/repo/discopt-dev')
THEORY=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge')

def git(*args):
    return subprocess.check_output(['git','-C',str(SOLVER),*args])

def main():
    ready=read_json(PILOT/'ready.json')
    build=read_json(PILOT/'build.json')
    snapshots={}
    files=['build.json','results/source-consumer-cost.json','results/tests-r3.log',
           'results/controls-nonbinding-summary.json','results/qualify-on-crossdock_15x7-long-r3.json',
           'results/qualify-on-crossdock_15x7-1.json','failures.json','implementation-draft.md',
           'reviews/a/receipt.json','reviews/a/review.md','reviews/b/receipt.json','reviews/b/review.md',
           'dispatch-41036228871.json']
    for f in files:
        snapshots[f]=snapshot(PILOT/f,INTAKE/'source-packet'/f)
    gitfiles=[]
    changed=git('diff','--name-only',BASE,CAND).decode().splitlines()
    assert len(changed)==5
    for f in changed:
        b=git('show',CAND+':'+f)
        dest=INTAKE/'solver-source'/CAND/f
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(b)
        gitfiles.append({'path':f,'commit':CAND,'git_blob':git('rev-parse',CAND+':'+f).decode().strip(),**binding(dest)})
    native_blobs=[]
    for e in build['unchanged_rust_and_build_blobs']:
        b=git('rev-parse',BASE+':'+e['path']).decode().strip()
        c=git('rev-parse',CAND+':'+e['path']).decode().strip()
        assert b==c==e['git_blob']
        native_blobs.append({'path':e['path'],'base_and_cand_blob':b})
    assert len(native_blobs)==140
    descriptors=[]
    def walk(o):
        if isinstance(o,dict):
            if {'path','sha256','bytes'}<=o.keys():
                p=PILOT/o['path'];actual=binding(p)
                assert actual['sha256']==o['sha256'] and actual['bytes']==o['bytes'],o
                descriptors.append(actual)
            for v in o.values():walk(v)
        elif isinstance(o,list):
            for v in o:walk(v)
    walk(ready)
    assert ready['head']==CAND and ready['base']==BASE
    assert ready['tests']['passed']==36 and len(ready['reviews'])==2 and all(r['verdict']=='PASS' for r in ready['reviews'])
    dump(OUT/'source-qualification-binding.json',{
        'source':CAND,'baseline':BASE,'base_is_ancestor':subprocess.run(['git','-C',str(SOLVER),'merge-base','--is-ancestor',BASE,CAND]).returncode==0,
        'changed_files':gitfiles,'unchanged_rust_build_blobs':native_blobs,
        'bound_ready_descriptors_checked':len(descriptors),'ready_descriptors':descriptors,'snapshots':snapshots,
        'tests_passed_in_preserved_log':36,'whole_final_source_reviews':[{k:r[k] for k in ('reviewer','model','scope','verdict')} for r in ready['reviews']],
        'native_build_qualification':build['mode'],'independent_wheel_build_reproduced':False,
        'local_native_extension_sha256':ready['native_extension_sha256'],
        'qualification_limits':'Prior source-bound evidence audit only; no solver/build/native rerun and no server wheel/runtime closure attestation. Local deterministic-clock erratum remains separate from normal measured harness path.'})

    census_path=THEORY/'results/census.json'
    cm=read_json(THEORY/'content-manifest.json')
    assert binding(THEORY/'content-manifest.json')['sha256']==read_json(PILOT/'results/input-validation.json')['manifest_sha256']
    descriptor=next(e for e in cm['files'] if e['path']=='results/census.json')
    assert binding(census_path)['sha256']==descriptor['sha256']
    snapshot(THEORY/'content-manifest.json',INTAKE/'theory/content-manifest.json')
    snapshot(census_path,INTAKE/'theory/census.json')
    census=read_json(census_path)
    original_sources=[r for r in census['records'] if r['status']=='static_source']
    assert len(original_sources)==35
    leads=sorted(set(r['name'] for r in original_sources)|{'crossdock_15x8'})
    rows={r['instance']:r for r in read_rows(ARTIFACT/'instances.csv')}
    raw={(r['name'],r['arm']):r for r in [json.loads(s) for s in (ARTIFACT/'results.jsonl').read_text().splitlines()]}
    q={r['instance']:r for r in read_rows(OUT/'paired-limit-quality-all.csv')}
    byc={r['name']:r for r in census['records']}
    leadrows=[]
    leadjson={}
    for n in leads:
        cr=byc[n]
        qual=q.get(n,{})
        leadrows.append({**rows[n],'source_census_status':cr['status'],
                         'incumbent_change':qual.get('incumbent_change','not_paired_limit'),
                         'bound_change':qual.get('bound_change','not_paired_limit')})
        leadjson[n]={'csv':rows[n],'base_raw':raw[n,'base'],'cand_raw':raw[n,'cand'],'source_census_record':cr}
    save_csv(OUT/'all-source-leadcases.csv',leadrows)
    dump(OUT/'all-source-leadcases.json',leadjson)
    dump(OUT/'all-source-leadcases-binding.json',{'source_census':binding(INTAKE/'theory/census.json'),
         'census_manifest':binding(INTAKE/'theory/content-manifest.json'),'static_original_sources':35,
         'retained_refused_second_crossdock':1,'names':leads,
         'scope':'Every original static source recognized in the prior all1609 census, plus its separately retained second-crossdock work-cap refusal. This 36-row evidence inventory is not a new declared cohort or native activation census. All103 expected candidates and all1609 side effects remain in their own views.'})
    # Descriptive cost inventory preserves every increase above five seconds even
    # though none meets both protocol large-slowdown thresholds.
    costs=read_rows(OUT/'all-uncapped-wall-costs.csv')
    save_csv(OUT/'uncapped-wall-increases-over5s.csv',[r for r in costs if float(r['wall_delta_raw'])>5])
    dump(OUT/'cost-inventory.json',{'raw_uncapped_wall_increases_over5s':sum(float(r['wall_delta_raw'])>5 for r in costs),
         'names':[r['instance'] for r in costs if float(r['wall_delta_raw'])>5],
         'scope':'Descriptive uncapped wall differences only. The protocol strict >2x and >5s conjunction yields zero. No new threshold or score is proposed.',
         'local_costs':ready['native'],'local_cost_interpretation':'Single local recognition/delivery and long-target LP observations are source qualification evidence, not completed-solve speed evidence.'})
    print(json.dumps({'source_ready_descriptors':len(descriptors),'unchanged_native_blobs':len(native_blobs),
                      'all_source_leads':len(leads),'uncapped_wall_increases_over5s':sum(float(r['wall_delta_raw'])>5 for r in costs)},indent=2))

if __name__=='__main__':
    main()
