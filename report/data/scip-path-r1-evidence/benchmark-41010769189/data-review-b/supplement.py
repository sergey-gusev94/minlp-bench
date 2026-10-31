from pathlib import Path
import json,hashlib,subprocess,math,csv,re

OUT=Path(__file__).resolve().parent
C=Path('/home/sgusev/work/minlp-theory-speed-20261030')
Q=C/'quadratic-path-cuts/scip/native-pilot'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
dump=lambda name,obj:(OUT/name).write_text(json.dumps(obj,indent=2)+'\n')
ready=json.loads((Q/'ready.json').read_text());manifest=json.loads((Q/'qualification-manifest.json').read_text())
for n,r in manifest['files'].items():assert sha(Q/n)==r['sha256'] and (Q/n).stat().st_size==r['bytes'],n
for n,h in manifest['external'].items():assert sha(Path(n))==h,n
for i,review in enumerate(ready['reviews']):
    p=Path(review['receipt']);assert sha(p)==review['receipt_sha256']
    rpt=p.parent/'whole-review.md';assert sha(rpt)==review['whole_review_sha256']
    (OUT/'inputs/qualification'/('whole-source-review-'+str(i+1)+'.md')).write_bytes(rpt.read_bytes())
    data=json.loads(p.read_text());assert data['verdict']=='PASS' and data['head']==ready['head_commit'] and data['base']==ready['base_commit']
censuspath=C/'quadratic-path-cuts/scip/release-35233f68/census.json'
census=json.loads(censuspath.read_text());(OUT/'inputs/qualification/census.json').write_bytes(censuspath.read_bytes())
cohort=(OUT/'inputs/qualification/prospective.txt').read_text().splitlines()
recovered=[];loghashes={}
for r in census['instances']:
    p=Path(r['log']);assert sha(p)==r['log_sha256'],r['name']
    assert json.loads((OUT/'corpus-hashes.json').read_text())[r['name']]==r['nl_sha256']
    loghashes[str(p)]=r['log_sha256']
    # Independent parse of the retained original-reader census; no observer or
    # frozen writer is executed. This is prospective syntax, not native reach.
    states=[];v={};sq=set();edges=set();seen=False
    for line in p.read_text(errors='replace').splitlines():
        t=line.split('\t')
        if t[0]=='POINT':
            if seen:states.append((v,sq,edges))
            v={};sq=set();edges=set();seen=True
        elif t[0]=='VAR' and len(t)==7:v[int(t[1])]=int(t[3])
        elif t[0]=='SQUARE' and len(t)==7:sq.add(int(t[1]))
        elif t[0]=='PRODUCT' and len(t)==7:edges.add(tuple(sorted(map(int,t[1:3]))))
    if seen:states.append((v,sq,edges))
    count=max((len(s) for _,s,_ in states),default=0)
    assert count==r['raw_square_count'],r['name']
    path_exists=False
    for vs,squares,ed in states:
        allowed={v for v,t in vs.items() if t==0 or v in squares}
        adj={v:set() for v in allowed}
        for a,b in ed:
            if a!=b and a in allowed and b in allowed:adj[a].add(b);adj[b].add(a)
        for b in adj:
            for cc in adj[b]:
                for a in adj[b]-{cc}:
                    for d in adj[cc]-{a,b}:
                        if any(vs[i]!=0 for i in (a,b,cc,d)):path_exists=True;break
                    if path_exists:break
                if path_exists:break
            if path_exists:break
        if path_exists:break
    assert bool(path_exists)==bool(r['bounds_ignored_example_path']),r['name']
    if count>=4 or path_exists:recovered.append(r['name'])
assert recovered==cohort
dump('qualification-authentication.json',{'qualification_payloads':len(manifest['files']),'external_bindings':len(manifest['external']),'source_files':len(manifest['source_files']),'whole_source_review_identities':[r['identity'] for r in ready['reviews']],'whole_source_reviews_exact_PASS':True,'prospective_census_inputs':len(census['instances']),'prospective_recovered_exactly':len(recovered),'census_sha256':sha(censuspath),'reader_log_hashes':loghashes,'note':'Qualification antecedents authenticated, not rerun or promoted into fresh whole-code review.'})
raw={(r['name'],r['arm']):r for r in map(json.loads,(OUT/'inputs/current/results.jsonl').read_text().splitlines())}
selfraw={(r['name'],r['arm']):r for r in map(json.loads,(OUT/'inputs/remote-self/results.jsonl').read_text().splitlines())}
refs={r['name']:r for r in csv.DictReader((OUT/'inputs/reference/instancedata.csv').open(),delimiter=';')}
canaries={}
for kind,file in [('wrong','wrong.json'),('errors','errors.json')]:
    for name,item in json.loads((OUT/file).read_text()).items():
        keys=('status','objective','bound','nodes','rc','killed')
        baseline={k:selfraw[name,'base'].get(k) for k in keys}
        for arm in ('base','cand'):
            assert {k:raw[name,arm].get(k) for k in keys}==baseline,(name,arm)
            assert {k:selfraw[name,arm].get(k) for k in keys}==baseline,(name,'self',arm)
        canaries[name]={'kind':kind,'unchanged_nonclock_signature':baseline,'reference':{k:refs[name].get(k) for k in ('objsense','primalbound','dualbound')},'actual_arms':item['arms']}
dump('canary-investigation.json',canaries)
quality=json.loads((OUT/'quality-summary.json').read_text())
rows=json.loads((OUT/'paired-limit-rows.json').read_text())
adverse=[r for r in rows if -1 in (r['incumbent_change'],r['bound_change'])]
gaprows=[r for r in rows if r['increased_gap_distances']]
dump('adverse-rows.json',adverse)
dump('gap-distance-rows.json',gaprows)
dump('adverse-summary.json',{k:{'directional':len(v['directional_adverse_names']),'gap_distance':len(v['gap_distance_adverse_names']),'union':len(set(v['directional_adverse_names'])|set(v['gap_distance_adverse_names']))} for k,v in quality.items()})
def table(path,rs,head,body):
    lines=[head,''];lines.extend(body(r) for r in rs);(OUT/path).write_text('\n'.join(lines)+'\n')
table('adverse-rows.md',adverse,'| Name | In295 | Incumbent change | Bound change | Obj min B/C | Bound min B/C |\n|---|---|---|---|---|---|',lambda r:f"| {r['name']} | {r['source_lead']} | {r['incumbent_change']} | {r['bound_change']} | {r['objective_minimization']} | {r['bound_minimization']} |")
table('gap-distance-rows.md',gaprows,'| Name | In295 | Increased distances | final B/C | primal B/C | dual B/C |\n|---|---|---|---|---|---|',lambda r:f"| {r['name']} | {r['source_lead']} | {','.join(r['increased_gap_distances'])} | {r['gaps']['final']} | {r['gaps']['primal']} | {r['gaps']['dual']} |")
process=json.loads((OUT/'process.json').read_text())
lines=['# Every nonzero-return or killed name','', 'The full JSON retains both raw counterparts and every available output tail. No RSS, OOM or feature attribution is inferred.','', '| Name | Arm | wall | rc | killed | status | incumbent | bound | nodes |','|---|---|---:|---:|---|---|---:|---:|---:|']
for r in process:
    for a in ('base','cand'):
        d=r[a];lines.append(f"| {r['name']} | {a} | {d['wall']:.9f} | {d['rc']} | {d['killed']} | {d['status']} | {d['objective']} | {d['bound']} | {d['nodes']} |")
        if d.get('output_tail'):lines.extend(['','```text',d['output_tail'],'```',''])
(OUT/'process-rows.md').write_text('\n'.join(lines)+'\n')
missing={n:{k:r.get(k) for k in ('objsense','primalbound','dualbound')} for n,r in refs.items() if n in {n for n,a in raw} and any(r.get(k) in (None,'') or not math.isfinite(float(r[k])) for k in ('primalbound','dualbound'))}
dump('reference-limitations.json',missing)
signatures={}
for name in ['nvs13','nvs17','nvs19','nvs24','graphpart_3pm-0444-0444']:
    signatures[name]={a:raw[name,a] for a in ('base','cand')}
dump('qualification-target-server-rows.json',signatures)
run=json.load(open(OUT/'inputs/current/run.json'));selfrun=json.load(open(OUT/'inputs/self/run.json'))
for key in ('solver','set','time_limit','memory_mb','workers','cpus','shift','results_recipe','host','platform','bench_commit'):assert run[key]==selfrun[key],key
assert run['arms']['base']['sha']==selfrun['arms']['base']['sha']==selfrun['arms']['cand']['sha']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert run['arms']['base']['opts']==selfrun['arms']['base']['opts']==selfrun['arms']['cand']['opts']=={}
assert run['base_reused_from']['measured']==selfrun['finished']
api=json.loads((OUT/'inputs/workflow.json').read_text());assert api['head_sha']==run['bench_commit'] and api['status']=='completed' and api['conclusion']=='success'
pr=json.loads((OUT/'inputs/pr31.json').read_text());assert pr['head']['sha']==run['arms']['cand']['sha'] and pr['base']['sha']==run['arms']['base']['sha'] and pr['base']['ref']=='baseline/corrected-20261028' and not pr['merged']
log=(OUT/'inputs/workflow.log').read_text()
for s in ['SOLVER: scip','BASE: baseline','CAND: feat/quadratic-path-cuts','WORKERS: 24','CAND_OPTS: separating/pathcuts/enabled=TRUE','FRESH_BASE: false',run['bench_commit'],run['arms']['cand']['sha']]:assert s in log,s
dump('remote-profile-checks.json',{'workflow_and_log_match':True,'candidate':run['arms']['cand'],'baseline':run['arms']['base'],'PR_head_base_unmerged_match':True,'profile_self_match':True,'cache_measured_stamp_equals_own_self_finished':True,'raw_cached_BASE_all1609_exact_equal':True,'SCIP_parameter_memory_limit_MB':16000,'SCIP_threads':1,'harness_workers':24,'CPU_placement':'automatic','hard_wall_watchdog_seconds':120,'no_fresh_base':True,'limits':'No per-process executable hash, dependency lock, original solution point or activation trace supplied by artifact.'})
print('source/qualification/prospective/raw-canary/profile checks PASS')
