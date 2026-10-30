#!/usr/bin/env python3
import collections,csv,hashlib,json,math,pathlib,statistics,zipfile
P=pathlib.Path
O=P(__file__).resolve().parent
W=P('/home/sgusev/worktrees/minlp-campaign-report')
Q=P('/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/release-35233f68/final-194824b5')
def js(p):return json.loads(p.read_text())
def save(n,x):(O/n).write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
def f(v):return '—' if v is None else format(v,'.10g') if isinstance(v,(int,float)) else str(v)
def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','|'+'|'.join(['---']*len(headers))+'|']+['| '+' | '.join(f(x) for x in r)+' |' for r in rows])+'\n'
def csvwrite(name,rows):
    with (O/name).open('w') as out:
        w=csv.DictWriter(out,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
m=js(O/'metrics.json');i=js(O/'identity.json'); pairs=js(O/'paired-limit-all.json');pro=js(O/'process.json');rowev=js(O/'row-evidence.json')
artifact=js(O/'workflow-artifacts.json')['artifacts'][0]
b=(O/'github-artifact.zip').read_bytes();assert 'sha256:'+hashlib.sha256(b).hexdigest()==artifact['digest']
matches={}
with zipfile.ZipFile(O/'github-artifact.zip') as z:
    for n in ['run.json','summary.json','report.md','instances.csv','results.jsonl']:
        matches[n]=z.read(n)==(O.parent/'download/bench-41002436370'/n).read_bytes()
assert all(matches.values())
assert js(O/'github-candidate-commit.json')['sha']==i['run']['arms']['cand']['sha']
save('remote-authentication.json',{'workflow_id':41002436370,'workflow_head':js(O/'workflow-run.json')['head_sha'],'status':'completed','conclusion':'success','artifact_id':artifact['id'],'artifact_digest':artifact['digest'],'artifact_bytes':len(b),'fresh_download_matches':matches,'candidate_commit_remote_matches':True})
union=[];gapcounts=collections.Counter();gaponly=[]
for r in pairs:
    changed=[k for k in ['final_gap','primal_gap','dual_gap'] if r[k] is not None and r[k][1]>r[k][0]+1e-12]
    gapcounts.update(changed)
    r['gap_increases']=changed
    adverse=r['incumbent_change']=='worse' or r['bound_change']=='worse'
    if changed and not adverse:gaponly.append(r['name'])
    if adverse or changed:union.append(r)
save('paired-limit-quality-union.json',union)
lines=['# Every adverse paired-limit row','',f'There are {len(pairs)} paired-limit rows. The harness tolerance marks 66 incumbent and 235 bound deteriorations, on 278 distinct rows. This appendix also retains {len(gaponly)} further rows with an increased reported gap distance (>1e-12); those are diagnostics, not extra tolerance-significant value losses. Incumbent and bound comparisons use objective sense and missing-value ordering. Higher distance to the reference can occur for an incumbent better than the reference. Exact raw records, finite-reference normalization and both-arm gap values are in paired-limit-all.json; every adverse raw record is in paired-limit-quality-union.json.','', 'All costs below are uncapped raw wall seconds. Causes cannot be assigned to path cuts from these fields. The BASE is cached and server callbacks/rows/routes are absent.','']
lines += [table(['Instance','Incumbent change','Bound change','Objective B → C','Bound B → C','Wall B → C','Increased distance'],[[r['name'],r['incumbent_change'],r['bound_change'],f(r['base']['objective'])+' → '+f(r['cand']['objective']),f(r['base']['bound'])+' → '+f(r['cand']['bound']),f(r['base']['wall'])+' → '+f(r['cand']['wall']),', '.join(r['gap_increases']) or '—'] for r in union])]
(O/'adverse-rows.md').write_text('\n'.join(lines))
csvwrite('paired-limit-all.csv',[{'instance':r['name'],'sense':r['sense'],'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'incumbent_change':r['incumbent_change'],'bound_change':r['bound_change'],**{a+'_'+k:r[a].get(k) for a in ['base','cand'] for k in ['class','status','wall','objective','bound','nodes','rc','killed','load_time','solver_time']},**{a+'_'+k:(r[k][j] if r[k] is not None else None) for k in ['final_gap','primal_gap','dual_gap'] for j,a in enumerate(['base','cand'])}} for r in pairs])
raw=[json.loads(l) for l in (O.parent/'download/bench-41002436370/results.jsonl').read_text().splitlines()];R={(r['name'],r['arm']):r for r in raw};census=js(Q/'structural-census.json');leads=(Q/'raw-source-leads.txt').read_text().splitlines()
csvwrite('verified-census.csv',[{'instance':r['name'],'input_sha256':r['input_sha256'],'input_bytes':r['bytes'],'scan_refusal':r.get('scan_refusal',''),'scan_error':r.get('scan_error',''),'n_original':r.get('n_original'),'raw_source_lead':r.get('raw_nonbinary_path_lead',False),'primary_affected':True} for r in census['rows']])
with (O.parent/'download/bench-41002436370/instances.csv').open() as stream:csvrows=list(csv.DictReader(stream))
csvwrite('prospective45.csv',[r for r in csvrows if r['instance'] in leads])
quality45=[r for r in pairs if r['name'] in leads]
quality45summary={'instances':len(quality45),'with_reference':sum(r['reference_primal'] is not None for r in quality45),'incumbent_change':dict(collections.Counter(r['incumbent_change'] for r in quality45)), 'bound_change':dict(collections.Counter(r['bound_change'] for r in quality45)), 'adverse_names':[r['name'] for r in quality45 if r['incumbent_change']=='worse' or r['bound_change']=='worse']}
timing={}
for a in ['base','cand']:
    rs=[R[r['instance'],a] for r in csvrows]
    residual=[r['wall']-r['load_time']-r['solver_time'] for r in rs if all(k in r for k in ['load_time','solver_time'])]
    timing[a]={'wall_over60':len(pro[a]['over60']),'wall_over120':sum(r['wall']>120 for r in rs),'max_wall':max(r['wall'] for r in rs),'wall_sum':sum(r['wall'] for r in rs),'wall_sgm_uncapped_all':pro[a]['wall_sgm_uncapped_all'],'over60_excess_sum':sum(max(0,r['wall']-60) for r in rs),'finished_over60':[r['name'] for r in pro[a]['finished_over60']], 'timing_fields':pro[a]['timing_fields'],'residual_count':len(residual),'residual_sum':sum(residual),'residual_median':statistics.median(residual),'residual_max':max(residual)}
processnames=sorted({r['name'] for a in pro for r in pro[a]['killed']})
(O/'process-rows.md').write_text('# Process terminations and uncapped runtime\n\nAll seven hard-kill records have rc=-9 and killed=true. Their classifier result is limit. Most have no status or worker timing; all have no incumbent/bound. The BASE acopf worker did write time_limit and timing before the process group was killed, so a worker status is not proof that the process exited cleanly. Only these recorded fields are evidence; cause of hangs/resource pressure is unresolved.\n\n'+table(['Instance','Base status / wall / killed','Cand status / wall / killed'],[[n,' / '.join([f(R[n,'base']['status']),f(R[n,'base']['wall']),str(R[n,'base']['killed'])]),' / '.join([f(R[n,'cand']['status']),f(R[n,'cand']['wall']),str(R[n,'cand']['killed'])])] for n in processnames])+'\nThe 120-second watchdog can return later because scheduling, SIGKILL delivery and process-group reap add delay. This is an explanation of what the harness measures, not an attribution of the observed delay.\n\nFinished runs retain their full time in protocol SGM, including BASE camcns (63.6985103961 s) and squfl020-150 (67.3097286660 s), and CAND camcns (65.7148383150 s). Candidate squfl020-150 is unfinished and is charged 60 s despite 64.4610870010 actual seconds. Every arm over 60 s is retained in process.json, with all fields and raw precision.\n')
missing=set(m['reference']['missing_finite_primal']+m['reference']['missing_finite_dual'])
(O/'reference-limits.md').write_text('# Missing or nonfinite reference values\n\nAll 1609 names have a pinned metadata row. Finite primal references exist for 1560 and finite dual references for 1551. The table retains all names with either missing/nonfinite reference. Missing, infinite infeasibility markers and finite values have distinct classification effects; the original CSV strings remain below. No returned original feasibility vectors exist in the server artifact.\n\n'+table(['Instance','Primal reference string','Dual reference string','Base class','Cand class'],[[r['instance'],r['ref_primal'],r['ref_dual'],r['base_class'],r['cand_class']] for r in csvrows if r['instance'] in missing]))
save('supplemental-metrics.json',{'paired_gap_increases_diagnostic':dict(gapcounts),'gap_increase_only_names':gaponly,'adverse_value_union':278,'adverse_value_or_gap_union':len(union),'prospective45_limits':quality45summary,'timing':timing,'wall_sum_increase':timing['cand']['wall_sum']-timing['base']['wall_sum'],'load_time_difference':timing['cand']['timing_fields']['load_time']['sum']-timing['base']['timing_fields']['load_time']['sum'],'solver_time_difference':timing['cand']['timing_fields']['solver_time']['sum']-timing['base']['timing_fields']['solver_time']['sum']})
print(json.dumps(js(O/'supplemental-metrics.json'),indent=2))
