import contextlib,csv,hashlib,io,json,math,subprocess,sys,zipfile
from pathlib import Path
O=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=O.parent;D=B/'download/bench-40995788260';C=R/'report/data/discopt-book-star-cuts/40995788260';L=B.parent/'release-87540072';SHA='255831890a6a446257916e8f9e2df039976a9456'
hashes=json.loads((O/'input-hashes.json').read_text());results={}
def sha(b):return hashlib.sha256(b).hexdigest()
def bind(p):
 p=Path(p);b=p.read_bytes();hashes[str(p)]={'sha256':sha(b),'bytes':len(b)};return b
def obj(repo,commit,p):
 b=subprocess.check_output(['git','-C',str(repo),'show',commit+':'+p]);hashes[f'git:{repo}@{commit}:{p}']={'sha256':sha(b),'bytes':len(b)};return b
def save(name,v):(O/name).write_text(json.dumps(v,indent=2)+'\n')
i=json.loads((O/'independent-metrics.json').read_text())
# Replay only the frozen reporting function against copied preserved inputs.
repro=O/'pinned-report-reproduction';repro.mkdir(exist_ok=True)
for p in ['run.json','results.jsonl']:(repro/p).write_bytes(bind(D/p))
env={'__file__':str(O/'pinned_bench.py'),'__name__':'review_report_only'}
exec(compile(obj(R,SHA,'bench.py'),'pinned_bench.py','exec'),env)
env['DATA']=Path('/home/sgusev/minlp-bench-data/minlplib')
with contextlib.redirect_stdout(io.StringIO()):env['report'](repro)
results['pinned_report_byte_equality']={p:(repro/p).read_bytes()==bind(D/p) for p in ['instances.csv','summary.json','report.md']}
assert all(results['pinned_report_byte_equality'].values())
# Only now compare independently frozen metrics with coordinator's analyses and tool.
tool=R/'report/tools/analyze_run.py';bind(tool)
for view,decl in [('full','affected.txt'),('raw-leads','raw-source-leads.txt')]:
 out=O/('calculator-'+view)
 cmd=[sys.executable,'-B',str(tool),str(C.relative_to(R)),'--affected',str(L/decl),'--self-comparison','report/data/discopt-baseline/40441271447','--historical-noise-reference','--summarize-affected','--label','data-review-a-'+view,'--out',str(out)]
 if view=='full':cmd.remove('--summarize-affected')
 subprocess.run(cmd,check=True,capture_output=True,cwd=R)
 generated=json.loads(bind(out/'analysis.json'));root=json.loads(bind(B/('analysis-'+view)/'analysis.json'))
 pair={'full':'full','affected':'primary_affected' if view=='full' else 'prospective_raw_leads','self_comparison':'historical_noise_full','self_comparison_affected':'historical_noise_full' if view=='full' else 'historical_noise_raw_leads'}
 results[view]={'commands':cmd,'independent_metrics_equal_tool':all(generated[k]==i[v] for k,v in pair.items()),'root_analysis_exact_json_equal':generated==root,'profile_note':generated['historical_noise_reference']}
 assert results[view]['independent_metrics_equal_tool'] and results[view]['root_analysis_exact_json_equal']
 # Generated TeX labels differ by design. Compare after exact label replacement.
 for p in ['summary.tex','affected.tex']:
  a=bind(out/p).decode();b=bind(B/('analysis-'+view)/p).decode()
  # Ignore only the explicit label identifiers, never scientific content.
  import re
  normalize=lambda t:re.sub(r'\\label\{tab:[^}]*\}',r'LABEL',t)
  results[view][p+'_equal_except_labels']=normalize(a)==normalize(b)
  assert results[view][p+'_equal_except_labels']
# Canonical references are immutable Git-bound snapshots, not neighboring outcomes.
for path in ['discopt-baseline/40441271447','discopt-count-frontier/40616068911']:
 for p in ['run.json','instances.csv','summary.json','report.md']:
  f=R/'report/data'/path/p;results['git-bound '+path+'/'+p]=bind(f)==obj(R,'629bc42','report/data/'+path+'/'+p)
  assert results['git-bound '+path+'/'+p]
# Reconstruct recipes using immutable files and an available local resolved lock.
lock=Path('/home/sgusev/build-scip/highs-node-lp/bench-home/conda/discopt-deps.lock')
lb=bind(lock);packages=b''.join(s for s in lb.splitlines(keepends=True) if not s.startswith((b'#',b'@')))
recipes={}
for commit in [SHA,'172fd5139b7ad508a3a459cbb5027ff51644623a']:
 for extra in [False,True]:
  h=hashlib.sha256()
  for p in ['solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt']+(['solvers/discopt_worker.py'] if extra else []):h.update(p.encode()+b'\0'+obj(R,commit,p))
  h.update(packages);recipes[commit+(' results' if extra else ' build')]=h.hexdigest()[:12]
results['recipes_with_available_local_lock']=recipes
results['recipe_reconstruction_limitation']='The available local lock is not the server resolved lock: its recipes do not match measured IDs. Server lock is not in benchmark artifact; actual dependency installation cannot be independently recovered. Metadata/source recipe contract and exact cache records are checked; do not represent the local lock as the server lock.'
# Complete ready/qualification seals and build binaries, without executing code.
ready=json.loads(bind(L/'ready.json'));q=json.loads(bind(ready['qualification']['path']));build=json.loads(bind(ready['build']['path']))
seals=[]
def sealed(p,expected):
 b=bind(p);ok=sha(b)==expected;seals.append({'path':str(p),'expected':expected,'actual':sha(b),'pass':ok});assert ok
for rec in [*q['activation'],q['off'],q['build'],q['tests'],*q['reviews']]:sealed(rec.get('path',rec.get('log')),rec['sha256'])
for key in ['baseline_source_receipt','baseline_extension','candidate_extension']:sealed(build[key]['path'],build[key]['sha256'])
sealed(build['build_log'],build['build_log_sha256'])
for p in [L/'final-e6e0e0e8/qualification.json',L/'final-e6e0e0e8/off-summary.json',L/'final-e6e0e0e8/solver-implementation-draft.md',L/'declare_cohort.py',R/'PROTOCOL.md',Path('/home/sgusev/work/minlp-theory-speed-20261030/protocol-preflight.md'),Path('/home/sgusev/work/minlp-theory-speed-20261030/handoffs/book-discopt-data-r1.md'),R/'README.md',R/'report/tools/README.md',R/'report/topics/theory/book-star-cuts.tex',R/'report/chapters/book-star-theory.tex',R/'report/data/theory-development/jc03-solver-qualification/root-dispatch.json']:bind(p)
results['qualification_and_build_seals']=seals
# Published packet files: Discopt selection only. Source B DATA/cost research is never read.
pubroot=R/'report/data/theory-development/jc03-solver-qualification';pub=json.loads(bind(pubroot/'publication-manifest.json'));pubchecks=[]
for rec in pub['entries']:
 rel=rec['publication_relative_path']
 if not rel.startswith('discopt/'):continue
 b=bind(pubroot/rel);source=bind(rec['source']);ok=sha(b)==rec['publication_sha256'] and sha(source)==rec['original_sha256'] and b==source
 pubchecks.append({'path':rel,'pass':ok});assert ok
results['published_discopt_packet_checks']=pubchecks
pres=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json');p=json.loads(bind(pres));diff=[]
for rel,expected in p['files'].items():
 path=Path(p['root'])/rel
 if not path.exists() or sha(path.read_bytes())!=expected:diff.append(rel)
results['preservation']={'manifest':str(pres),'count':len(p['files']),'changed_or_missing':diff,'read_only':True};assert not diff
# Descriptive paired timing deltas, including nuisance startup/teardown residual.
raw=[json.loads(s) for s in bind(D/'results.jsonl').decode().splitlines()];by={(r['name'],r['arm']):r for r in raw};names=sorted(n for n,a in by if a=='base')
rows=list(csv.DictReader(io.StringIO(bind(C/'instances.csv').decode(),newline='')));cls={r['instance']:r for r in rows};leads=set((L/'raw-source-leads.txt').read_text().splitlines())
times=[]
for name in names:
 b,c=by[name,'base'],by[name,'cand'];r={'instance':name,'base_class':cls[name]['base_class'],'cand_class':cls[name]['cand_class'],'prospective_lead':name in leads}
 for arm,x in [('base',b),('cand',c)]:
  for f in ['wall','load_time','solver_time','nodes']:r[arm+'_'+f]=x.get(f)
  r[arm+'_residual']=x['wall']-x['load_time']-x['solver_time'] if 'load_time' in x and 'solver_time' in x else None
 for f in ['wall','load_time','solver_time','residual','nodes']:
  r['delta_'+f]=r['cand_'+f]-r['base_'+f] if r['cand_'+f] is not None and r['base_'+f] is not None else None
 times.append(r)
with (O/'all-paired-timings.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(times[0]));w.writeheader();w.writerows(times)
results['paired_timing_totals']={}
for title,subset in [('full',times),('both_finished',[x for x in times if x['base_class'] in {'solved','unverified'} and x['cand_class'] in {'solved','unverified'}]),('raw_leads',[x for x in times if x['prospective_lead']])]:
 results['paired_timing_totals'][title]={}
 for field in ['wall','load_time','solver_time','residual','nodes']:
  valid=[x for x in subset if x['delta_'+field] is not None];results['paired_timing_totals'][title][field]={'paired_n':len(valid),'base_sum':math.fsum(x['base_'+field] for x in valid),'cand_sum':math.fsum(x['cand_'+field] for x in valid),'sum_delta':math.fsum(x['delta_'+field] for x in valid),'increases':sum(x['delta_'+field]>0 for x in valid),'decreases':sum(x['delta_'+field]<0 for x in valid),'same':sum(x['delta_'+field]==0 for x in valid)}
results['largest_uncapped_wall_increases']=sorted(times,key=lambda x:x['delta_wall'],reverse=True)[:20]
results['local_activation_server_rows']=[{'instance':n,'base':by[n,'base'],'cand':by[n,'cand']} for n in ['nvs13','nvs18','st_iqpbk1']]
save('comparison.json',results);save('input-hashes.json',hashes)
print(json.dumps({'report_reproduction':results['pinned_report_byte_equality'],'full':results['full'],'raw_leads':results['raw-leads'],'recipes':recipes,'published_discopt_checks':len(pubchecks),'preservation':results['preservation'],'paired_timing_totals':results['paired_timing_totals'],'top_wall_increases':results['largest_uncapped_wall_increases'][:5],'local_activation_server_rows':results['local_activation_server_rows']},indent=2))
