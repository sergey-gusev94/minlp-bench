#!/usr/bin/env python3
"""Secondary comparisons, run only after independent recompute.py completed."""
import contextlib,csv,gzip,hashlib,io,json,pathlib,shutil,subprocess,sys
P=pathlib.Path
O=P(__file__).resolve().parent
T=P('/home/sgusev/work/minlp-theory-speed-20261030')
W=P('/home/sgusev/worktrees/minlp-campaign-report')
Q=T/'quadratic-path-cuts/discopt/release-35233f68/final-194824b5'
R=O.parent/'download/bench-41002436370'
H='255831890a6a446257916e8f9e2df039976a9456'
REPORTHEAD='a0234554e6d7906b4a3f6e89085dc95883e3253a'
def sha(b):return hashlib.sha256(b).hexdigest()
def js(p):return json.loads(p.read_text())
def save(n,x):(O/n).write_text(json.dumps(x,indent=2)+'\n')
b=subprocess.check_output(['git','-C',str(W),'show',H+':bench.py'])
(O/'pinned-bench.py').write_bytes(b)
ns={'__name__':'independent_bench_report_replay','__file__':str(O/'pinned-bench.py')}
exec(compile(b,str(O/'pinned-bench.py'),'exec'),ns)
ns['DATA']=P('/home/sgusev/minlp-bench-data/minlplib')
replay=O/'report-replay';replay.mkdir(exist_ok=True)
for n in ['run.json','results.jsonl']:shutil.copyfile(R/n,replay/n)
with (O/'report-replay.log').open('w') as f,contextlib.redirect_stdout(f):ns['report'](replay)
replaymatches={n:(R/n).read_bytes()==(replay/n).read_bytes() for n in ['run.json','results.jsonl','instances.csv','summary.json','report.md']}
assert all(replaymatches.values()),replaymatches
tool_results={}
for cohort,label in [('affected.txt','full'),('raw-source-leads.txt','raw-leads')]:
    cmd=[sys.executable,'-B',str(W/'report/tools/analyze_run.py'),str(R),'--affected',str(Q/cohort),'--self-comparison',str(W/'report/data/discopt-baseline/40441271447'),'--historical-noise-reference','--summarize-affected','--label','data-review-b-'+label,'--out',str(O/('calculator-'+label))]
    r=subprocess.run(cmd,check=True,capture_output=True,text=True)
    a=js(O/('calculator-'+label)/'analysis.json'); old=js(O.parent/('analysis-'+label)/'analysis.json')
    same={k:a[k]==old[k] for k in ['full','affected','self_comparison','self_comparison_affected','full_limit_comparison_from_summary','historical_noise_reference']}
    assert all(same.values()),same
    m=js(O/'metrics.json'); ours=m['full_csv' if label=='full' else 'prospective45_csv']; theirs=a['affected']
    assert abs(ours['sgm_ratio']-theirs['sgm_ratio'])<1e-13
    assert abs(ours['both_finished_sgm_ratio']-theirs['both_finished_sgm_ratio'])<1e-13
    assert ours['lost']==theirs['lost'] and ours['gained']==theirs['gained'] and ours['large_slowdowns']==[r['instance'] for r in theirs['large_slowdowns']]
    tool_results[label]={'command':cmd,'exit_code':r.returncode,'root_analysis_comparison':same,'independent_metrics_match':True}
inventory=js(O/'source-inventory.json')
published={}
for name in ['PROTOCOL.md','README.md','report/tools/analyze_run.py','report/chapters/quadratic-path-qualified.tex','report/chapters/evidence/jc02-discopt-draft.tex','report/topics/theory/quadratic-path-cuts.tex','report/data/next-results-evidence/copy-omission-manifest.json']:
    b=subprocess.check_output(['git','-C',str(W),'show',REPORTHEAD+':'+name])
    published[name]={'commit':REPORTHEAD,'sha256':sha(b),'current_bytes_match':b==(W/name).read_bytes()}
    inventory['git:'+str(W)+'@'+REPORTHEAD+':'+name]={'sha256':sha(b),'bytes':len(b)}
assert all(v['current_bytes_match'] for v in published.values())
manifest=js(W/'report/data/next-results-evidence/copy-omission-manifest.json')
publication=[]
for e in manifest['files']:
    if not e['source'].startswith(str(Q)+'/'):continue
    source=P(e['source']);assert sha(source.read_bytes())==e['source_sha256']
    dest=e.get('destination')
    item={'source':e['source'],'sha256':e['source_sha256'],'action':e['action']}
    if dest:
        b=(W/dest).read_bytes(); assert sha(b)==e['destination_sha256']
        if dest.endswith('.gz'):b=gzip.decompress(b)
        assert b==source.read_bytes()
        item['destination']=dest;item['status']='PASS'
    else:item.update(status='REFERENCE_ONLY',details=e)
    publication.append(item)
old=subprocess.check_output(['git','-C',str(W),'show','172fd5139b7ad508a3a459cbb5027ff51644623a:solvers/discopt_worker.py'])
new=subprocess.check_output(['git','-C',str(W),'show',H+':solvers/discopt_worker.py'])
assert [l for l in old.splitlines() if not l.lstrip().startswith(b'#')]==[l for l in new.splitlines() if not l.lstrip().startswith(b'#')]
profile_recipe={}
for path in ['solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt']:
    oldb=subprocess.check_output(['git','-C',str(W),'show','172fd5139b7ad508a3a459cbb5027ff51644623a:'+path]);newb=subprocess.check_output(['git','-C',str(W),'show',H+':'+path]);assert oldb==newb;profile_recipe[path]=sha(newb)
save('tool-verification.json',{'replay_matches':replaymatches,'calculator':tool_results,'published_document_identities':published,'publication_entries':publication,'historical_recipe_same_build_files':profile_recipe,'historical_worker_only_comment_difference':True})
save('source-inventory.json',inventory)
print(json.dumps({'replay_matches':replaymatches,'calculator_matches':{k:v['root_analysis_comparison'] for k,v in tool_results.items()},'publication_entries':len(publication),'reference_only':sum(e['status']=='REFERENCE_ONLY' for e in publication)},indent=2))
