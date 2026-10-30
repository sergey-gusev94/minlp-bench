"""Independent saved-evidence, publication and clock review; never loads Discopt."""
from audit import *
import gzip,ast,re,platform,atexit
atexit.register(save)
INPUTS.update(json.loads((O/'input-inventory-before.json').read_text()));COMMANDS.extend(json.loads((O/'command-inventory.json').read_text()))
def batch(repo,requests):
 args=['git','-C',str(repo),'cat-file','--batch'];query=''.join(s+'\n' for s in requests).encode();r=subprocess.run(args,input=query,capture_output=True,check=True);COMMANDS.append({'argv':args,'stdin':requests,'stdout_sha256':digest(r.stdout),'returncode':r.returncode});f=io.BytesIO(r.stdout);out={}
 for s in requests:
  line=f.readline().decode().strip();h,typ,size=line.split();assert typ=='blob',(s,line);b=f.read(int(size));assert f.read(1)==b'\n';out[s]=(h,b)
 return out
def jtext(p):
 b=read(p,'published saved evidence');return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def check_manifest_hash(p,e,hkey='sha256',bkey='bytes'):
 b=read(p);assert digest(b)==e[hkey] and len(b)==e[bkey],str(p)
# Authenticate complete relevant published paths, not just wrappers.
paths=['report/data/pending-book-r2','report/data/discopt-clock-qualification','report/chapters/pending-book-r2.tex','report/chapters/evidence/discopt-clock-qualification.tex','report/topics/book-star-cuts.tex','report/topics/theory/book-star-cuts.tex','report/topics/discussion/book-star-cuts.tex','report/features/discopt-book-star-cuts.tex','report/results/discopt-book-star-cuts.tex','report/main.tex','report/tools/analyze_run.py','report/tools/source_history.py','report/decisions.csv','PROTOCOL.md']
listing=cmd(['git','-C',str(R),'ls-tree','-r','--name-only',PUB,'--',*paths]).decode().splitlines()
objects=batch(R,[PUB+':'+p for p in listing]);pub=[]
for p in listing:
 h,b=objects[PUB+':'+p];actual=read(R/p,'complete published component');assert b==actual,p;pub.append({'path':p,'sha256':digest(b),'bytes':len(b),'git_blob':h})
put('published-report-inventory.json',{'commit':PUB,'files':pub})
# Clock copy/omission custody, including exact decompression.
clock=R/'report/data/discopt-clock-qualification';cm=js(clock/'copy-omission-manifest.json');cust=[]
for e in cm['files']:
 b=read(e['source'],'clock original packet');assert digest(b)==e['source_sha256'] and len(b)==e['source_bytes']
 if e['action'] in ('copy','gzip'):
  data=read(R/e['destination'],'published clock payload');assert digest(data)==e['payload_sha256'] and len(data)==e['payload_bytes']
  assert (gzip.decompress(data) if e['action']=='gzip' else data)==b
 cust.append({k:e[k] for k in e if k not in ('source','destination')})
put('clock-copy-custody.json',cust)
P=clock/'packet';plan=js(P/'predeclared-plan.json');processes=js(P/'processes.json');auth=jtext(P/'source-authentication.json.gz');states={x['id']:x for x in auth['states']}
req={}
for state in states.values():
 for rel in set(state['python_sources'])|set(state['rust_and_build_Git_blobs']):req[state['head']+':'+rel]=(state,rel)
sourceobj=batch('/home/sgusev/repo/discopt-dev',list(req));so=[]
for key,(state,rel) in req.items():
 blob,b=sourceobj[key]
 if rel in state['python_sources']:assert digest(b)==state['python_sources'][rel]
 if rel in state['rust_and_build_Git_blobs']:assert blob==state['rust_and_build_Git_blobs'][rel]
 so.append({'object':key,'blob':blob,'sha256':digest(b),'bytes':len(b)})
put('clock-immutable-source-inventory.json',so)
for state in states.values():
 e=state['extension'];assert digest(read(e['path'],'source-specific prior qualified native artifact'))==e['sha256']
# Independent checks of every original observed event, no author verifier execution.
assert len(plan['observations'])==len(processes)==16
assert collections.Counter((i['source'],i['case']) for i in plan['observations'])==collections.Counter({(s,c):2 for s in states for c in ('continuous','nvs13')})
clockrows=[];results={};nlpstatus=collections.Counter();margins=[];slacks=[]
for item in plan['observations']:
 d=P/'observations'/item['id'];x=js(d/'result.json');process=next(p for p in processes if p['id']==item['id']);job=js(d/'job.json');state=states[item['source']]
 assert process['returncode']==0 and process['outcome']=='EXIT' and process['wall_seconds']<90
 for log in ('stdout','stderr'):assert digest(read(d/(log+'.log')))==process[log+'_sha256']
 assert x['job']['head']==item['head']==state['head'] and x['job']['observer_sha256']==digest(read(P/'observer.py'))
 assert all(x['settings'][k]==plan['settings'][k] for k in ('deterministic','threads','max_nodes','time_limit','DISCOPT_MILP_CONCURRENT_CROSS'))
 assert x['native_extension']['sha256']==state['extension']['sha256']
 assert x['DISCOPT_environment']=={'DISCOPT_MILP_CONCURRENT_CROSS':'0'} and not x['unexpected_DISCOPT_flags'] and not x['feature_modules_imported'] and x['dont_write_bytecode']
 for m in x['modules'].values():
  if m['path'].endswith('.py'):assert m['sha256']==state['python_sources'][str(Path(m['path']).relative_to('/home/sgusev/repo/discopt-dev'))]
 assert len(x['horizon_calls'])==len(x['seed_calls'])==1
 for y in x['horizon_calls']:
  assert y['actual']>y['returned'] and y['role1_deadline']>y['returned'];assert abs(y['actual']-y['role1_remaining'])<.1;margins.append(y['actual']-y['returned'])
 for y in x['seed_calls']:assert y['completed_naturally'] and y['finished']<y['deadline'] and y['yielded']=={'continuous':2,'nvs13':11}[item['case']]
 assert len(x['NLP_calls'])=={'continuous':18,'nvs13':33}[item['case']]
 for y in x['NLP_calls']:
  assert y['seconds']==y['finished']-y['entered'] and 0<y['seconds']<y['max_wall_time'] and 'TIME' not in y['status'].upper();slacks.append(y['max_wall_time']-y['seconds']);nlpstatus[y['status']]+=1
 assert len(x['native_calls'])==2
 for y in x['native_calls']:assert 0<y['seconds']<y['time_limit_s'] and y['returned_status'] in ('optimal','node_limit') and not y['book_callback_present'] and not y['path_callback_present']
 if item['case'] not in results:results[item['case']]=x['result']
 assert results[item['case']]==x['result'] and x['result']['node_count']==1 and x['qualified'] and all(x['checks'].values())
 clockrows.append({'id':item['id'],'source':item['head'],'result':x['result'],'horizons':x['horizon_calls'],'seeds':x['seed_calls'],'nlp_calls':x['NLP_calls'],'native_calls':x['native_calls'],'native_extension':x['native_extension'],'python_modules_checked':len(x['modules']),'wall':x['wall_seconds']})
rest=js(P/'checkout-restoration.json');assert rest['PASS'] and rest['all_local_refs_unchanged'] and rest['all_selected_remote_refs_unchanged']
helper={}
for s in states:
 for name in ('_role2_horizon','_native_kernel_seed','_native_kernel_seed_candidates'):
  b=read(P/'source-contracts'/s/(name+'.py'));helper.setdefault(name,[]).append(digest(b))
assert all(len(set(v))==1 for v in helper.values())
put('clock-independent-review.json',{'observations':16,'predeclared_counts_match':True,'source_objects_checked':len(so),'NLP_calls':sum(nlpstatus.values()),'NLP_statuses':dict(nlpstatus),'native_calls':32,'min_horizon_margin':min(margins),'min_NLP_slack':min(slacks),'matching_results':results,'source_helper_hashes':helper,'restoration_receipt':rest,'rows':clockrows,'limits':['Saved observations only; no new native call.','Local nonbinding qualification does not establish server activation or speed.','168 internal NLP errors retained, not successful NLP solves.']})
# Source qualification seal and matching build reuse.
E=W/'export-refusal-assessment';man=js(E/'candidate-manifest.json');seal=js(E/'seal.json');assert digest(read(E/'candidate-manifest.json'))==seal['candidate_manifest_sha256'] and len(man['files'])==95
for p,h in man['files'].items():assert digest(read(E/p))==h
for e in seal['reviews']:
 assert digest(read(E/e['path']))==e['sha256'];review=js(E/e['path']);assert review['head']==C and review['candidate_manifest_sha256']==seal['candidate_manifest_sha256'] and not review['blocking_findings']
build=js(E/'repair/build-receipt.json');old=js(build['prior_build_receipt']['path']);assert digest(read(build['prior_build_receipt']['path']))==build['prior_build_receipt']['sha256'];assert digest(read(build['candidate_extension']['path']))==build['candidate_extension']['sha256']
requests=[head+':'+rel for head in (C,build['prior_head']) for rel in build['unchanged_rust_and_build_source_git_blobs']];bg=batch('/home/sgusev/repo/discopt-dev',requests)
for head in (C,build['prior_head']):
 for rel,h in build['unchanged_rust_and_build_source_git_blobs'].items():assert bg[head+':'+rel][0]==h
put('qualification-review.json',{'manifest':seal['candidate_manifest_sha256'],'candidate_bindings':len(man['files']),'source_review_bindings':seal['reviews'],'build_mode':build['mode'],'unchanged_Rust_build_inputs':len(build['unchanged_rust_and_build_source_git_blobs']),'candidate_extension':build['candidate_extension'],'qualification':js(E/'repair/qualification.json'),'preflight':js(E/'root-independent-preflight/review.json'),'dispatch_release':js(E/'root-pre-dispatch-r2.json'),'clock_correction_required_for_old_600s_nonbinding_claim':True})
# Compare derived results with both calculator views, then reproduce their tables with published calculator code.
ind=js(O/'independent-results.json');hist=js(O/'historical-analysis.json');comp=[]
for view,label in [('full','full'),('leads','leads')]:
 p=(B/'analysis-full') if view=='full' else (PRE/'analysis-raw-leads');a=js(p/'analysis.json','author calculator read after independent results');ours=ind['full' if view=='full' else 'leads'];theirs=a['full' if view=='full' else 'affected'];assert ours['finished']==[theirs['finished'][x] for x in ('base','cand')] and ours['sgm']==[theirs['sgm'][x] for x in ('base','cand')] and ours['ratio']==theirs['sgm_ratio'] and ours['common_ratio']==theirs['both_finished_sgm_ratio'] and ours['lost']==theirs['lost'] and ours['gained']==theirs['gained']
 tool=O/'published-analyze_run.py';tool.write_bytes(read(R/'report/tools/analyze_run.py'))
 caption=read(p/'summary.tex').decode();lab=re.search(r'\\label\{tab:([^}]+)-summary\}',caption).group(1)
 out=O/('calculator-replay-'+view);args=[sys.executable,str(tool),str(D),'--affected',str(DECL/('affected.txt' if view=='full' else 'raw-source-leads.txt')),'--self-comparison',str(R/'report/data/discopt-baseline/40441271447'),'--historical-noise-reference',*(['--summarize-affected'] if view=='leads' else []),'--label',lab,'--out',str(out)];cmd(args)
 eq={n:read(p/n)==(out/n).read_bytes() for n in ('summary.tex','affected.tex')};assert all(eq.values());comp.append({'view':view,'independent_metrics_equal':True,'table_replay_exact':eq,'argv':args})
put('calculator-comparison.json',comp)
# Complete author per-row comparison, including every adverse criterion and rounding distinction.
Q=js(O/'quality-full.json');qby={x['instance']:x for x in Q['rows']};author=js(R/'report/data/pending-book-r2/derived/paired-limits.json');assert len(author)==len(qby)==1000
for x in author:
 y=qby[x['name']];assert {k:([None,None] if v is None else v) for k,v in x['gaps'].items()}==y['gaps'] and x['incumbent_change']==y['changes']['incumbent'] and x['bound_change']==y['changes']['bound']
exact={x['instance'] for x in Q['rows'] if any(v[0] is not None and v[1]>v[0] for v in x['gaps'].values())};material=set(Q['material_scalar_adverse_union']);rawfinal={x['instance'] for x in Q['rows'] if x['gaps']['final'][1]>x['gaps']['final'][0]};rows=js(O/'all-rows.json');rowby={x['instance']:x for x in rows};csvfinal={n for n in qby if float(rowby[n]['cand_gap'])>float(rowby[n]['base_gap'])}
threshold={'material':len(material),'exact':len(exact),'combined_union':len(material|exact),'intersection':len(material&exact),'exact_only':sorted(exact-material),'material_only':sorted(material-exact),'raw_final':len(rawfinal),'csv_final':len(csvfinal),'rounding_hides':sorted(rawfinal-csvfinal),'rounding_creates':sorted(csvfinal-rawfinal)}
at=js(R/'report/data/pending-book-r2/derived/quality-threshold-differences.json');assert at['material_adverse']==len(material) and at['exact_gap_increase']==len(exact) and at['raw_final_only_vs_CSV']==threshold['rounding_hides']
put('quality-rounding-review.json',threshold)
# Read all required R1 materials solely as history, after independent R2 derivation.
r1=W/'book-star-cuts/discopt/benchmark-40995788260';rh={}
for n in ['data-review-a/review.json','data-review-a/review.md','data-review-b/review.json','data-review-b/review.md','root-r1-data-judgment.json','root-interpretation-corrections.json']:
 b=read(r1/n,'historical R1 only, never R2 evidence');rh[n]={'sha256':digest(b),'bytes':len(b)}
put('R1-history-read.json',{'files':rh,'judgment':js(r1/'root-r1-data-judgment.json'),'correction':js(r1/'root-interpretation-corrections.json'),'R2_vote_reused':False})
# Actual PDF readback. No build or substituted standalone PDF.
args=['pdftotext','-layout',str(R/'report/main.pdf'),str(O/'published-full-pdf.txt')];cmd(args);pdftext=(O/'published-full-pdf.txt').read_text();pages=pdftext.split('\f');hits={}
for term in ['Book/star cuts: measured','Pending Discopt book/star repaired-source R2 evidence','Correction to Discopt native OFF qualification','Every completion loss','Every paired-limit adverse','Pending R2 provenance','qap']:
 hits[term]=[i+1 for i,p in enumerate(pages) if term in p]
put('PDF-readback.json',{'PDF':{'sha256':digest(read(R/'report/main.pdf')),'bytes':len(read(R/'report/main.pdf'))},'pdfinfo':cmd(['pdfinfo',str(R/'report/main.pdf')]).decode(),'page_hits':hits,'extracted_pages':len(pages)-1})
# Full semantic recipe diff retained; worker executable ASTs equal.
histhead='172fd5139b7ad508a3a459cbb5027ff51644623a';d=cmd(['git','-C',str(R),'diff',histhead,H,'--','bench.py','solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt']);(O/'historical-harness-diff.patch').write_bytes(d)
worker=[ast.dump(ast.parse(read(O/'immutable'/h/'solvers/discopt_worker.py')),include_attributes=False) for h in (histhead,H)];assert worker[0]==worker[1]
put('historical-recipe-review.json',{'worker_executable_AST_equal':True,'build_script_toolchain_constraints_identical':all(read(O/'immutable'/H/p)==read(O/'immutable'/histhead/p) for p in ('solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt')),'recorded_recipe_difference':'worker comment bytes; worker executable AST unchanged','remaining_invariants':hist['remaining_invariants'],'remote_dependency_lock_attested':False,'historical_raw_JSONL_available':False,'profile_difference':'48 pinned CPUs0..47 versus24 automatic/null; disclosed historical-noise-reference, not current variability'})
# Physical build inputs are authenticated; local lock is not substituted for remote recipe attestation.
put('tool-environment.json',{'python':sys.version,'executable':sys.executable,'platform':platform.platform(),'git':cmd(['git','--version']).decode().strip(),'pdftotext':subprocess.run(['pdftotext','-v'],capture_output=True,text=True).stderr.strip(),'solver_imports':False,'native_runs':0,'builds':0,'children':0})
save();print('REPORT_VERIFICATION_PASS',len(pub),'published files;',len(so),'clock source objects;',len(cust),'clock copy/omission entries');print('PDF',hits);print('ROUNDING',threshold)
