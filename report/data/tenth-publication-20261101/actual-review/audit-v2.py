from pathlib import Path
import ast,collections,difflib,hashlib,json,os,re,subprocess,traceback
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101')
O=B/'delegated/publish-tooling-ninth-and-two-evidence-reports/output'; D=O/'review-tenth-01'; R=Path('/home/sgusev/worktrees/minlp-campaign-report');H=Path('/home/sgusev/repo/minlp-bench')
inputs={};results={};env={k:v for k,v in os.environ.items() if not k.startswith('GIT')};env.update(GIT_OPTIONAL_LOCKS='0',PYTHONDONTWRITEBYTECODE='1')
def digest(b):return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p);b=p.read_bytes();v={'bytes':len(b),'sha256':digest(b)}
 if str(p) in inputs:assert inputs[str(p)]==v,('input drift',p)
 inputs[str(p)]=v;return b
def js(p):return json.loads(read(p))
def write(n,v):
 with (D/n).open('x') as f:json.dump(v,f,indent=2);f.write('\n')
def bound(ref):
 b=read(ref['path']);assert digest(b)==ref['sha256'] and ('bytes' not in ref or len(b)==ref['bytes']),ref;return b
def git(repo,*a):
 q=subprocess.run(['git','--no-optional-locks','-C',str(repo),*a],env=env,capture_output=True);assert q.returncode==0,(a,q.stderr);return q.stdout
def safe(p):
 assert p.is_relative_to(R) and '..' not in p.parts and p.resolve()==p
 assert not any(q.is_symlink() for q in [p,*p.parents]),p

def manifest(p):
 j=js(p);files=j['files'];items=((x['path'],x) for x in files) if isinstance(files,list) else files.items();count=0
 for name,ref in items:
  q=Path(name);q=q if q.is_absolute() else p.parent/q
  b=read(q);assert digest(b)==ref['sha256'] and ('bytes' not in ref or len(b)==ref['bytes']),(p,name);count+=1
 return count

def graph(overrides={}):
 paths=[];labels=collections.defaultdict(list)
 def walk(name,stack):
  assert name not in stack; p=R/name;safe(p)
  text=re.sub(r'(?<!\\)%[^\n]*','',overrides.get(name,read(p)).decode());paths.append(name)
  for label in re.findall(r'\\label\{([^{}]+)\}',text):labels[label].append(name)
  for n in re.findall(r'\\(?:input|include)\{([^{}]+)\}',text):
   q=Path('report')/n;q=q if q.suffix else q.with_suffix('.tex');walk(str(q),[*stack,name])
 walk('report/main.tex',[])
 return {'paths':paths,'labels':dict(labels),'duplicates':{k:v for k,v in labels.items() if len(v)>1}}

def additive(a,b,path=''):
 if isinstance(a,dict):
  assert isinstance(b,dict) and set(a)<=set(b),(path,'keys')
  for k,v in a.items():additive(v,b[k],path+'/'+k)
 elif isinstance(a,list):assert b[:len(a)]==a,(path,'prefix')
 else:assert a==b,(path,a,b)

try:
 assert git(R,'rev-parse','HEAD').decode().strip()=='2e77f9d05dbf74854984429d413a3e8673d6f81a'
 initial={'R_head':git(R,'rev-parse','HEAD').decode().strip(),'R_status':git(R,'status','--porcelain=v1').decode(),'R_index':git(R,'diff','--cached','--name-only').decode(),'H_head':git(H,'rev-parse','HEAD').decode().strip(),'H_status':git(H,'status','--porcelain=v1').decode()}
 assert initial['R_index']=='' and initial['H_status']=='' and initial['H_head']=='255831890a6a446257916e8f9e2df039976a9456';write('entry-safety-v2.json',initial)
 protected=js('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')['files'];assert len(protected)==476
 for n,h in protected.items():assert digest(read(R/n))==h
 results['protection']={'originals_exact_unstaged':len(protected),'H_clean':True,'git_environment_stripped':True}
 authority=B/'ROOT-review-adoptions-20261101-v2/ROOT-10-quadratic-path-cuts-adoption.json';assert digest(read(authority))=='82904e0f82a1b276e0e3842c84c1736134613a26e3bd7cc92d3596678411b3b5'
 assert digest(read(authority.parent/'MANIFEST.json'))=='752656237fc4e34e46e21b98f0723d483aab37ba0e19821a68183a5ac9f2031f'
 assert digest(read(O.parent/'TASK.md'))=='dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2'
 assert digest(read(B/'ROOT-next-publication-and-intake-20261101/COMMON.md'))=='6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0'
 a=js(authority);app=json.loads(bound(a['exact_application']));can=json.loads(bound(a['canonical']));bound(a['scientific_ROOT_decision']);bound(a['SOURCE_before']);bound(a['SOURCE_after']);read(O/'ROOT-tenth-eleventh-extension-receipt.json')
 assert len(app['files'])==5 and len(app['creates'])==48
 for k in ['approval','adoption','application','publication','actual_pin_installation','actual_admission','actual_report_review']:assert app[k] is False
 assert app['actual_normalization_adoption_UTC'] is None
 admin=a['bounded_administrative_review']
 for k in ['review','receipt','manifest','seal','structured_verdict']:bound(admin[k])
 assert admin['verdict']=='PASS' and admin['full_scope']
 prior={}
 for name in ['review-ninth-01','review-path-01','review-potts-01','review-aggregate-final-01']:
  root=O/name;read(root/'review.md');seal=js(root/'SEAL.json');count=manifest(root/'MANIFEST.json');read(root/'receipt.json')
  for v in seal.get('bindings',{}).values():pass
  prior[name]={'manifest_members_verified':count,'review_sha256':inputs[str(root/'review.md')]['sha256'],'manifest_sha256':inputs[str(root/'MANIFEST.json')]['sha256']}
 results['reused_reviews']=prior
 results['admin_manifest_members_verified']=manifest(Path(admin['manifest']['path']))
 results['ROOT_batch_manifest_members_verified']=manifest(authority.parent/'MANIFEST.json')
 prepared=js(O/'tenth-application-01/prepared.json');applied=js(O/'tenth-application-01/applied.json');assert set(prepared)==set(app['files'])|set(app['creates'])==set(applied)
 tracked=set(git(R,'ls-tree','-r','--name-only','HEAD').decode().splitlines())
 for n,ref in {**app['files'],**app['creates']}.items():
  safe(R/n);b=bound(ref['after']);assert read(R/n)==read(O/'tenth-application-01/postimages'/n)==b
  assert applied[n]==digest(b) and prepared[n]['before']==ref['before'] and prepared[n]['after']==ref['after']
  if n in app['files']:
   old=bound(ref['before']);assert read(O/'tenth-application-01/preimages'/n)==git(R,'show','HEAD:'+n)==old
  else:
   assert ref['before'] is None and n not in tracked and can['files'][n]==ref['after'] and not (O/'tenth-application-01/preimages'/n).exists()
 assert set(can['files'])==set(app['creates'])
 oldsrc=bound(a['SOURCE_before']).decode();newsrc=read(R/'report/tools/source_history.py').decode()
 oldast=ast.parse(oldsrc);newast=ast.parse(newsrc)
 changes=[]
 for x,y in zip(ast.walk(oldast),ast.walk(newast)):
  if ast.dump(x)!=ast.dump(y) and isinstance(x,ast.Constant):
   assert isinstance(x.value,str) and isinstance(y.value,str) and re.fullmatch('[a-f0-9]{64}',x.value) and re.fullmatch('[a-f0-9]{64}',y.value);changes.append([x.value,y.value]);y.value=x.value
 assert len(changes)==2 and ast.dump(oldast)==ast.dump(newast)
 assert digest(read(R/'report/data/source-history/revisions.json'))==changes[0][1] or digest(read(R/'report/data/source-history/revisions.json')) in [x[1] for x in changes]
 # A second, byte-level comparison permits only the same two exact digest literals.
 normalized=newsrc
 for before,after in changes:assert normalized.count(after)==1;normalized=normalized.replace(after,before)
 assert normalized==oldsrc
 for n in ['report/data/source-history/revisions.json','report/data/source-history/later-legacy-releases.json']:
  additive(json.loads(bound(app['files'][n]['before'])),js(R/n),n)
 old=js(O/'commands/final-real-loader/stdout');new=js(O/'commands/tenth-real-loader/stdout');cmd=js(O/'commands/tenth-real-loader/command.json');res=js(O/'commands/tenth-real-loader/result.json')
 assert res['exit_code']==0 and read(O/'commands/tenth-real-loader/stderr')==b''
 assert cmd['cwd']==str(R) and 'from measured_extension import load_campaign' in cmd['args'][-1] and 'c=load_campaign(Path(\'report\').resolve())' in cmd['args'][-1]
 assert [len(new['matrix']),len(new['ledger']),len(new['current_sources']),new['baseline_events']]==[79,92,51,2]
 assert new['matrix'][:-1]==old['matrix'] and new['ledger'][:-1]==old['ledger'] and new['baseline_events']==old['baseline_events']
 for k in ['current_sources','current_decisions']:assert {f:v for f,v in new[k].items() if f!='scip-quadratic-path-cuts'}=={f:v for f,v in old[k].items() if f!='scip-quadratic-path-cuts'}
 ledger=read(R/'report/decisions.csv');prefix=bound(app['files']['report/decisions.csv']['before']);assert ledger.startswith(prefix) and len(ledger.splitlines())==len(prefix.splitlines())+1
 src=new['current_sources']['scip-quadratic-path-cuts'];prv=old['current_sources']['scip-quadratic-path-cuts'];assert {k:v for k,v in src.items() if k!='candidate'}=={k:v for k,v in prv.items() if k!='candidate'}
 for k in ['chapter','theory','discussion','implementation','results','provenance']:assert digest(read(R/src[k]))==src[k+'_sha256']
 dec=new['current_decisions']['scip-quadratic-path-cuts'];assert dec['accepted_recommendation']=='off' and dec['numerical_default']=='off' and dec['judgment_override'] is False and dec['losses_explained'] is False and dec['affected']['instances']==295
 assert dec['full']['gained']==dec['full']['lost']==[] and dec['adverse_evidence']['adverse_quality_total']==93
 results['metadata']={'five_replacements':5,'create_only_destinations':48,'all_preimages_HEAD_exact':True,'all_postimages_live_exact':True,'two_pin_literals':changes,'counts':[79,92,51,2],'previous_matrix_objects':78,'previous_ledger_objects':91,'exact_ledger_byte_prefix':len(prefix),'other_source_advice_selections_exact':50,'frozen_source_map_exact':True,'original_proposal_flags_unchanged':True}
 # Original imported science and all old advice stay exact to merged HEAD.
 original_prefix='report/data/scip-quadratic-path-cuts-b4-accepted-41281921456/'
 old_files=[n for n in tracked if n.startswith(original_prefix)]
 for n in old_files:assert read(R/n)==git(R,'show','HEAD:'+n),n
 results['unchanged_original_report_tree_files']=len(old_files)
 # Actual report edits: captured preimages equal HEAD, installed postimages exact.
 edits={str(p.relative_to(O/'tenth-report-edit-01/preimages')):read(p) for p in (O/'tenth-report-edit-01/preimages').rglob('*') if p.is_file()}
 assert len(edits)==4
 for n,b in edits.items():assert b==git(R,'show','HEAD:'+n) and read(R/n)==read(O/'tenth-report-edit-01/postimages'/n)
 before=graph(edits);after=graph();assert before==js(O/'tenth-report-edit-01/graph-before.json') and after==js(O/'tenth-report-edit-01/graph-after.json')
 assert after['duplicates']==before['duplicates'] and len(after['duplicates'])==7 and after['labels']==before['labels'] and len(after['paths'])==len(set(after['paths']))==920
 expected_replace={'report/data/scip-quadratic-path-cuts-b4-accepted-41281921456/current-integration-advice.tex':'report/data/scip-quadratic-path-cuts-b4-accepted-41281921456/current-tenth-advice.tex','report/chapters/evidence/current-campaign-conclusion-status-20261101.tex':'report/data/tenth-publication-20261101/current-conclusion-status.tex'}
 assert [expected_replace.get(n,n) for n in before['paths']]==after['paths']
 old_bindings=js(O/'final-main-build-02/source-bindings.json');unaffected=[]
 for n,ref in old_bindings.items():
  if n not in edits:
   b=read(R/n);assert digest(b)==ref['sha256'] and len(b)==ref['bytes'];unaffected.append(n)
 overview=read(R/'report/features/generated/decision-impact.tex').decode();final=read(R/'report/features/generated/decision-impact-final.tex').decode();assert final==overview.replace('tab:decision-impact','tab:final-decision-impact')
 links=re.findall(r'\\hyperref\[([^\]]+)\]',overview);assert len(links)==47 and all(len(after['labels'][x])==1 for x in links)
 preamble=read(R/'report/main.tex').split(b'\\begin{document}')[0];assert digest(preamble)=='6078049362aee2e28621ddeb57a258598228a2dbfc44418537e14781ffce8bb0'
 assert read(O/'tenth-report-preview-01/wrapper.tex').split(b'\\begin{document}')[0]==preamble
 safe_paths=set(prepared)|set(edits)|set(after['paths'])|set(js(O/'tenth-owned.json'))
 for n in safe_paths:safe(R/n)
 owned=js(O/'tenth-owned.json');new_owned=[n for n in owned if n not in tracked];assert len(new_owned)==55
 assert not set(owned)&set(protected)
 for n in new_owned:assert not git(R,'ls-tree','HEAD','--',n)
 pub=R/'report/data/tenth-publication-20261101'
 assert read(pub/'ROOT-10-quadratic-path-cuts-adoption.json')==read(authority)
 assert read(pub/'ROOT-quadratic-path-cuts-decision.json')==bound(a['scientific_ROOT_decision']) and read(pub/'review.md')==bound(admin['review'])
 index_links=[]
 for f in [pub/'INDEX.md',R/'report/data/path-publication-20261101/INDEX.md']:
  for target in re.findall(r'\]\(([^)]+)\)',read(f).decode()):
   q=(f.parent/target.split('#')[0]).resolve();assert q.exists(),(f,target);read(q) if q.is_file() else None;index_links.append({'source':str(f),'target':str(q)})
 original_advice=read(R/(original_prefix+'current-integration-advice.tex')).decode();current_advice=read(R/(original_prefix+'current-tenth-advice.tex')).decode()
 write('advice-diff.json',{'unified_diff':''.join(difflib.unified_diff(original_advice.splitlines(True),current_advice.splitlines(True)))})
 for n,b in edits.items():
  write('report-diff-'+Path(n).name+'.json',{'path':n,'diff':''.join(difflib.unified_diff(b.decode().splitlines(True),read(R/n).decode().splitlines(True)))})
 historical=read(R/'report/main.pdf');assert digest(historical)=='3cc20e79f2fdf74531825a4e191b5d2f3751eb4184abc22fa894864a669017e0' and historical==git(R,'show','HEAD:report/main.pdf')
 results['source_graph']={'paths':920,'all_unique':True,'labels':len(after['labels']),'new_labels':0,'unchanged_current_table_target_occurrences':47,'unique_table_destinations':len(set(links)),'duplicates_actual_FAIL':after['duplicates'],'prior_build_sources_exact_excluding_four_edits':len(unaffected),'same_preamble':True,'only_two_input_targets_replaced':expected_replace,'new_owned_absent_HEAD':len(new_owned),'all_owned_paths':len(owned),'symlink_and_protected_collision_checks':True}
 results['index_links']=index_links
 results['historical_main']={'pages':2175,'bytes':len(historical),'sha256':digest(historical),'equals_HEAD':True,'current_final_main_certified':False}
 for f in [O/'normalizations.py',O/'reports.py',O/'admin.py',O/'administrative-incidents-02.json',O/'administrative-incidents-03.json',O/'administrative-incidents-04.json',O/'administrative-incidents-05.json',O/'tenth-projection-preservation.json',O/'tenth-report-preview-01/wrapper.log',O/'tenth-report-preview-01/wrapper.pdf',O/'tenth-report-preview-01/wrapper.txt',pub/'status.json',pub/'current-conclusion-status.tex']:read(f)
 write('audit-results.json',results)
 print(json.dumps({'status':'PASS','metadata':results['metadata'],'source_paths':920,'prior_reviews':prior,'input_files':len(inputs)},indent=2))
except BaseException:
 write('audit-failure-02.json',{'traceback':traceback.format_exc(),'completed_results':results});raise
finally:write('input-bindings-audit-v2.json',inputs)
