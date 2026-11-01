from reader import *
base_run=run
def run(n,args,cwd=R):return base_run("v3-"+n,args,cwd)
try:
 D=F/'ROOT-schema-and-twelfth-adoption-20261101'
 expected={'ROOT-schema-tooling-adoption.json':'24cd434931efca567d7b19dbf8411e8a701430f8c06c583da8efff10b363738b','ROOT-twelfth-normalization-and-application-adoption.json':'45ff05d9a99ebc69e54cf13da66a2b5a302a212aa58a387dcc73592e42f57d29','MANIFEST.json':'fb4381ad82fd6afdd9e6d77e9152bbd935585a534cb6b98717875d478091b1e1','two-current-tooling-SOURCE-compositions.json':'6f2fd81d97acf2c82f872555be877fbe3f924c48cecc88107054d3b319272708'}
 for n,h in expected.items():assert sha(read(D/n))==h
 adoption=js(D/'ROOT-twelfth-normalization-and-application-adoption.json');refs(adoption)
 app=js(F/'ROOT-legacy-layer-consumer-repair-20261101/APPLICATION-twelfth-after-consumer-repair.json');assert sha(read(F/'ROOT-legacy-layer-consumer-repair-20261101/APPLICATION-twelfth-after-consumer-repair.json'))=='669c96949a6fb34bceb3ad98a0726e9a01f1cce9cef464608e8154e43006a196';refs(app,R)
 comps=js(D/'two-current-tooling-SOURCE-compositions.json');refs(comps)
 reused={}
 for i,c in enumerate(comps['compositions']):
  for phase in ['original_complete_review','affected_closure']:
   t=c[phase];reused[f'SOURCE-{i+1}-{phase}']=manifest(t['manifest']['path'])
 assert [c['original_complete_review']['original_verdict'] for c in comps['compositions']]==['REQUEST_CHANGES']*2
 assert [c['affected_closure']['original_verdict'] for c in comps['compositions']]==['PASS_AFFECTED_ONLY']*2
 head=run('R-head',['git','rev-parse','HEAD']).stdout.decode().strip();assert head=='43285a352d330f6ad0f370ecd89744c68164471a'
 put('v3-R-entry-status.json',{'HEAD':head,'status':run('R-status',['git','status','--porcelain=v1','--untracked-files=all']).stdout.decode(),'staged':run('R-staged',['git','diff','--cached','--name-only','-z']).stdout.decode()})
 tree=run('R-HEAD-tree',['git','ls-tree','-r','--name-only','-z','HEAD']).stdout.decode().split('\0');tree=set(tree)
 prepared=js(P/'twelfth-application-01/prepared.json');applied=js(P/'twelfth-application-01/applied.json')
 checks={}
 assert len(app['files'])==5 and len(app['creates'])==54
 for rel,item in {**app['files'],**app['creates']}.items():
  dest=R/rel;guard(dest);before=item['before'];post=bind(item['after']);assert read(dest)==post
  assert read(P/'twelfth-application-01/postimages'/rel)==post
  assert applied[rel]==sha(post);assert prepared[rel]['before']==before and prepared[rel]['after']==item['after']
  if before:
   b=bind(before);assert read(P/'twelfth-application-01/preimages'/rel)==b
   q=run('head-preimage-'+str(len(checks)),['git','show','HEAD:'+rel]);assert q.returncode==0 and q.stdout==b
  else:assert rel not in tree
  checks[rel]={'installed_sha256':sha(post),'bytes':len(post),'HEAD_exact_preimage':bool(before),'create_absent_HEAD':before is None,'prepared_post_applied_exact':True}
 put('v3-application-checks.json',checks)
 assert sha(read(R/'report/tools/source_history.py'))=='7182fbbdaa069ba53d48337faf8b38701b6c6d596297e88979ae9a35bc779bdb'
 caller=read(R/'report/tools/test_legacy_admission.py');assert sha(caller)=='0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58';assert caller==run('HEAD-caller',['git','show','HEAD:report/tools/test_legacy_admission.py']).stdout
 code="import sys,json;from pathlib import Path;sys.path.insert(0,'/home/sgusev/worktrees/minlp-campaign-report/report/tools');from measured_extension import load_campaign;c=load_campaign(Path('/home/sgusev/worktrees/minlp-campaign-report/report'));print(json.dumps({k:c[k] for k in ['matrix','ledger','current_sources','current_decisions','baseline_events']},indent=2))"
 q=run('fresh-installed-loader',['/home/sgusev/miniconda3/bin/python3','-B','-c',code]);assert q.returncode==0 and not q.stderr
 c=json.loads(q.stdout);parent=js(P/'commands/twelfth-real-loader/stdout');assert c==parent
 prefix=js(P/'commands/schema-real-loader/stdout') if (P/'commands/schema-real-loader/stdout').exists() else None
 if prefix is None:
  names=[x.name for x in (P/'commands').iterdir() if 'schema' in x.name or 'eleventh' in x.name];put('loader-prefix-discovery.json',names)
 else:
  assert c['matrix'][:80]==prefix['matrix'] and c['ledger'][:93]==prefix['ledger'];assert c['baseline_events']==prefix['baseline_events']
 counts=[len(c[k]) for k in ['matrix','ledger','current_sources']]+[c['baseline_events']];assert counts==[81,94,51,2]
 # exact prior object prefixes independent of loader prefix command name
 for rel,key,size in [('report/data/campaign-decisions/measured-decisions.json','matrix',80),('report/decisions.csv','ledger',93)]:
  b=read(P/'twelfth-application-01/preimages'/rel)
  if key=='matrix':assert c[key][:size]==json.loads(b)
  else:
   import csv,io
   assert read(R/rel).startswith(b);assert c[key][:size]==list(csv.DictReader(io.StringIO(b.decode())))
 protected=js('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json');assert len(protected['files'])==476
 staged=set(run('R-staged-paths',['git','diff','--cached','--name-only','-z']).stdout.decode().split('\0'))
 for rel,h in protected['files'].items():assert sha(read(R/rel))==h and rel not in staged,rel
 hh=run('H-head',['git','rev-parse','HEAD'],H).stdout.decode().strip();hs=run('H-status',['git','status','--porcelain=v1','--untracked-files=all'],H).stdout;assert hh=='255831890a6a446257916e8f9e2df039976a9456' and not hs
 for n in ['review-schema-01','review-eleventh-final-01','review-aggregate-final-01']:
  seal=js(P/n/'SEAL.json');reused[n]=manifest(P/n/'MANIFEST.json');read(P/n/'review.md')
 put('audit-results.json',{'counts':counts,'projection_exact_parent':True,'reused_manifest_members':reused,'protected_originals_exact_unstaged':476,'H_clean':hh,'R_HEAD':head,'replacements':5,'creates':54,'consumer_unchanged':True})
except Exception as e:
 put('audit-03-failure.json',{'type':type(e).__name__,'message':str(e),'traceback':traceback.format_exc()});raise
finally:finish('audit-03')
