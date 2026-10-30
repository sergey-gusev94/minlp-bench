import pathlib,json,hashlib,subprocess,gzip,csv,collections,ast,re,sys,decimal,datetime
O=pathlib.Path(__file__).resolve().parent;W=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030');R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');C='9b332a9fed93a04c11213296581c923cbefb78e5';S='/home/sgusev/repo/discopt-dev'
commands=[]; inventory={}
def save(n,v):(O/n).write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
def digest(b):return hashlib.sha256(b).hexdigest()
def data(p,role='supporting evidence'):
 p=pathlib.Path(p);b=p.read_bytes();inventory[str(p)]={'sha256':digest(b),'bytes':len(b),'role':role};return b
def read(p,role='supporting evidence'):return json.loads(data(p,role))
def git(repo,obj):
 cmd=['git','-C',str(repo),'show',obj];commands.append(cmd);return subprocess.check_output(cmd)
# Authenticate current publication and every bound component using immutable published objects.
b=read(W/'report-batch-next/published-r2-binding.json','ROOT final publication binding')
checks=[]
for k in ['PDF','published_verification','actual_report_gate','custody_closeout','protected_inventory']:
 z=b[k];assert digest(data(z['path']))==z['sha256'];checks.append(k)
for p,h in (b['current_component_files']|b['canonical_R2_artifacts']).items():assert digest(data(R/p,'published R2 component or original observation'))==h==digest(git(R,C+':'+p))
assert digest(git(R,C+':report/main.pdf'))==b['PDF']['sha256']
# All five intake identities and both BASE-origin canonical/download sets.
intake=read(O.parent/'artifact-intake.json')
for n,z in intake['files'].items():
 for p in [z['download'],z['canonical']]:bb=data(p,'R2 original/canonical');assert digest(bb)==z['sha256'] and len(bb)==z['bytes']
origin=pathlib.Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911');canon=R/'report/data/discopt-count-frontier/40616068911'
for p in origin.iterdir():
 if p.is_file():
  bb=data(p,'cached BASE origin downloaded original')
  if (canon/p.name).exists():assert bb==data(canon/p.name,'cached BASE origin canonical')
# Candidate source qualification seals, all95 files/seven external inputs.
P=W/'export-refusal-assessment';manifest=read(P/'candidate-manifest.json');seal=read(P/'seal.json');assert digest(data(P/'candidate-manifest.json'))==seal['candidate_manifest_sha256']
for p,h in manifest['files'].items():assert digest(data(P/p,'repaired-source qualification candidate'))==h
for p,z in manifest['external_inputs'].items():
 h=z['sha256'] if isinstance(z,dict) else z;assert digest(data(p,'external authority/prior evidence'))==h
for z in seal['reviews']:
 assert digest(data(P/z['path'],'whole-source review'))==z['sha256']
for n in ['publication/ready-for-root.json','root-independent-preflight/review.json','root-pre-dispatch-r2.json','repair/qualification.json','repair/build-receipt.json','repair/source-hashes.json','disposition.md','reviews/a/final-whole-review.md','reviews/b/final-whole-review.md','root-independent-preflight/review.md']:data(P/n,'repair qualification/whole-source review; not DATA vote')
build=read(P/'repair/build-receipt.json');rust=build['unchanged_rust_and_build_source_git_blobs']
for f,h in rust.items():
 for c in [build['head'],build['prior_head']]:
  cmd=['git','-C',S,'rev-parse',c+':'+f];commands.append(cmd);assert subprocess.check_output(cmd,text=True).strip()==h
assert digest(data(build['candidate_extension']['path'],'reused unchanged book Rust artifact'))==build['candidate_extension']['sha256']
# Exact narrow repair, verified without importing source.
old=git(S,build['prior_head']+':python/discopt/_relax/book_cuts.py');new=(O/'immutable/16').read_bytes();tree=ast.parse(new)
class Unwrap(ast.NodeTransformer):
 def visit_Try(self,node):
  if len(node.body)==1 and isinstance(node.body[0],ast.Assign) and ast.unparse(node.body[0])=='floating_rhs = float(rhs)':return node.body[0]
  return self.generic_visit(node)
assert ast.dump(Unwrap().visit(tree),include_attributes=False)==ast.dump(ast.parse(old),include_attributes=False)
# Historical R1 scoped history only, read after R2 calculations.
H1=W/'book-star-cuts/discopt/benchmark-40995788260'
for f in ['data-review-a/review.md','data-review-a/review.json','data-review-b/review.md','data-review-b/review.json','root-r1-data-judgment.json','root-interpretation-corrections.json']:data(H1/f,'R1 source-bound history, not R2 evidence')
# Historical execution recipe semantics: worker AST identical, three build inputs byte-identical.
assert ast.dump(ast.parse((O/'immutable/1').read_text()))==ast.dump(ast.parse((O/'immutable/9').read_text()))
for i,j in [(2,10),(3,11),(4,12)]:assert (O/'immutable'/str(i)).read_bytes()==(O/'immutable'/str(j)).read_bytes()
# Independently computed results versus both calculator outputs, after derivation seal.
I=read(O/'independent-results.json');hs=read(O/'historical-self.json')
comparisons=[]
for folder,affected_key,hkey in [(O.parent/'analysis-full','primary_csv','full_csv'),(O.parent/'review-preparation/analysis-raw-leads','leads_csv','leads_csv')]:
 a=read(folder/'analysis.json','author calculator; consulted after independent derivation')
 for ak,m in [('full',I['metrics']['full_csv']),('affected',I['metrics'][affected_key]),('self_comparison',hs['full_csv']),('self_comparison_affected',hs[hkey])]:
  x=a[ak];assert x['instances']==m['n'] and x['net_finished']==m['net'] and x['gained']==m['gains'] and x['lost']==m['losses']
  assert [x['sgm'][arm] for arm in ['base','cand']]==m['sgm'] and x['sgm_ratio']==m['ratio'] and x['both_finished_sgm_ratio']==m['common_ratio']
  assert x['borderline_flips']==[f['name'] for f in m['flips'] if f['borderline']]
 comparisons.append(str(folder))
# Every quality row, complete adverse union and exact-gap/CSV threshold differences.
qs=read(O/'quality-all.json');qmap={q['name']:q for q in qs};pub=R/'report/data/pending-book-r2';pq=read(pub/'derived/paired-limits.json','published author derivation; verified independently')
print('published quality keys',pq[0].keys())
material={q['name'] for q in qs if q['adverse_scalar']};gaps={q['name'] for q in qs if any(q[k+'_worse_exact'] for k in ['final','primal','dual'])};union=material|gaps
rows={q['instance']:q for q in csv.DictReader(open(O.parent/'download/bench-41010901828/instances.csv'))}
csvgaps={n for n in qmap if float(rows[n]['cand_gap'])>float(rows[n]['base_gap'])};rawgap={q['name'] for q in qs if q['final_worse_exact']}
t=dict(material=sorted(material),exact_gap=sorted(gaps),intersection=sorted(material&gaps),gap_only=sorted(gaps-material),material_only=sorted(material-gaps),complete_union=sorted(union),raw_final_gap_increases=sorted(rawgap),csv_final_gap_increases=sorted(csvgaps),rounding_hidden=sorted(rawgap-csvgaps),rounding_created=sorted(csvgaps-rawgap))
pt=read(pub/'derived/quality-threshold-differences.json');assert pt['material_adverse']==len(material) and pt['exact_gap_increase']==len(gaps);assert pt['exact_only']==t['gap_only'] and pt['material_only']==t['material_only'] and pt['raw_final_only_vs_CSV']==t['rounding_hidden'];save('quality-thresholds.json',t)
# All actual published report inputs, their immutable identities and full TeX include closure.
reportpaths=set(b['current_component_files'])|set(b['canonical_R2_artifacts'])|{'report/main.pdf','report/main.tex','report/features/discopt-book-star-cuts.tex','report/results/discopt-book-star-cuts.tex','report/tools/analyze_run.py','report/tools/README.md','report/decisions.csv'}
for folder in ['report/data/pending-book-r2','report/data/discopt-clock-qualification','report/data/growth-cutoff-r2-integration']:
 reportpaths.update(str(p.relative_to(R)) for p in (R/folder).rglob('*') if p.is_file())
reportbindings={}
for f in sorted(reportpaths):
 bb=data(R/f,'actual published report/provenance'); obj=git(R,C+':'+f);assert obj==bb,f;reportbindings[f]={'sha256':digest(bb),'bytes':len(bb),'commit':C}
save('report-inventory.json',reportbindings)
# Verify every clock publication-copy/omission binding, including gzip decoding.
CP=R/'report/data/discopt-clock-qualification';om=read(CP/'copy-omission-manifest.json');decoded={};omitted=[]
for z in om['files']:
 if z['action']=='omit':omitted.append(z);continue
 bb=data(R/z['destination'],'clock correction published payload');assert len(bb)==z['payload_bytes'] and digest(bb)==z['payload_sha256']
 raw=gzip.decompress(bb) if z['action']=='gzip' else bb
 assert digest(raw)==z['source_sha256'] and len(raw)==z['source_bytes'];decoded[z['source_relative']]=raw
clockmanifest=json.loads(decoded['payload-manifest.json']) if 'payload-manifest.json' in decoded else read(CP/'packet/payload-manifest.json')
for z in clockmanifest['files']:
 raw=decoded[z['path']];assert digest(raw)==z['sha256'] and len(raw)==z['bytes']
def clock(n):return json.loads(decoded[n])
plan=clock('predeclared-plan.json');processes=clock('processes.json');states={s['id']:s for s in clock('source-authentication.json')['states']};counts=collections.Counter();values={};margins=[];slacks=[];observations=[]
assert len(plan['observations'])==len(processes)==16
assert collections.Counter((p['source'],p['case']) for p in plan['observations'])==collections.Counter({(s,c):2 for s in states for c in ['continuous','nvs13']})
for item in plan['observations']:
 id=item['id'];proc=next(p for p in processes if p['id']==id);q=clock('observations/'+id+'/result.json');state=states[item['source']]
 assert proc['outcome']=='EXIT' and proc['returncode']==0 and proc['result_present'] and proc['wall_seconds']<90
 for f in ['stdout','stderr']:assert digest(decoded['observations/'+id+'/'+f+'.log'])==proc[f+'_sha256']
 assert q['job']['head']==state['head']==item['head'] and q['job']['observer_sha256']==digest(decoded['observer.py'])
 assert not q['feature_modules_imported'] and not q['unexpected_DISCOPT_flags'] and q['DISCOPT_environment']=={'DISCOPT_MILP_CONCURRENT_CROSS':'0'} and q['dont_write_bytecode']
 assert q['native_extension']['sha256']==state['extension']['sha256']
 assert q['settings']['time_limit']==1e9 and q['settings']['threads']==1 and q['settings']['max_nodes']==1 and q['settings']['deterministic']
 assert len(q['horizon_calls'])==len(q['seed_calls'])==1
 for x in q['horizon_calls']:assert x['actual']>x['returned'] and x['role1_deadline']>x['returned'];margins.append(x['actual']-x['returned'])
 for x in q['seed_calls']:assert x['completed_naturally'] and x['finished']<x['deadline'] and x['yielded']=={'continuous':2,'nvs13':11}[item['case']]
 for x in q['NLP_calls']:assert x['seconds']==x['finished']-x['entered'] and 0<x['seconds']<x['max_wall_time'] and 'TIME' not in x['status'].upper();slacks.append(x['max_wall_time']-x['seconds']);counts[x['status']]+=1
 assert len(q['NLP_calls'])=={'continuous':18,'nvs13':33}[item['case']] and len(q['native_calls'])==2
 for x in q['native_calls']:assert 0<x['seconds']<x['time_limit_s'] and x['returned_status'] in ['optimal','node_limit'] and not x['book_callback_present'] and not x['path_callback_present']
 for n,m in q['modules'].items():
  if m['path'].endswith('.py'):assert m['sha256']==state['python_sources'][str(pathlib.Path(m['path']).relative_to(S))]
 result=q['result'];assert result['algorithm_route'].startswith('native-spatial') and result['node_count']==1
 if item['case'] in values:assert result==values[item['case']]
 values[item['case']]=result
 assert q['qualified'] and all(q['checks'].values())
 observations.append(dict(id=id,result=result,minimum_margin=min(x['actual']-x['returned'] for x in q['horizon_calls']),source=state['head'],extension=state['extension']['sha256']))
# Authenticate all source maps via immutable Git batch, not the mutable checkout.
items=[]
for state in states.values():
 for f,h in state['python_sources'].items():items.append((state['head']+':'+f,h,'sha256'))
 for f,h in state['rust_and_build_Git_blobs'].items():items.append((state['head']+':'+f,h,'git'))
p=subprocess.Popen(['git','-C',S,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE);commands.append(['git','-C',S,'cat-file','--batch'])
for obj,h,kind in items:
 p.stdin.write((obj+'\n').encode());p.stdin.flush();header=p.stdout.readline().decode().split();bb=p.stdout.read(int(header[2]));assert p.stdout.read(1)==b'\n';assert (digest(bb) if kind=='sha256' else header[0])==h,obj
p.stdin.close();assert p.wait()==0
save('clock-source-inventory.json',[dict(object=obj,expected=h,hash_kind=kind,verified=True) for obj,h,kind in items])
save('clock-review.json',dict(status='PASS_SAVED_NONBINDING_LOCAL_OFF_EVIDENCE',observations=observations,manifest_members=len(clockmanifest['files']),copy_bindings=len(om['files']),omissions=omitted,source_objects_verified=len(items),NLP_statuses=dict(counts),minimum_horizon_margin=min(margins),minimum_NLP_slack=min(slacks),results=values,native_calls=32,seed_generators=16,no_native_execution=True,limits=['Not a current server activation rate or speed comparison','600-second prior outer flags do not establish seed clocks','Normal measured harness is not deterministic','Source-specific binaries reused; no new builds or full transitive remote attestation']))
save('support-input-inventory.json',inventory);save('support-commands.json',commands)
save('support-checks.json',dict(publication_commit=C,published_components_verified=True,original_five_intake_verified=True,base_origin_artifacts_verified=True,candidate_manifest_files=len(manifest['files']),candidate_external_inputs=len(manifest['external_inputs']),rust_build_inputs=len(rust),narrow_AST_repair=True,recipe_worker_AST_identical=True,recipe_build_files_identical=True,calculators_match=comparisons,quality_thresholds={k:len(v) for k,v in t.items()},clock_status='PASS'))
print('PASS support',len(reportbindings),'report bindings;',len(inventory),'files;',len(items),'clock source objects;',len(clockmanifest['files']),'clock manifest members')
