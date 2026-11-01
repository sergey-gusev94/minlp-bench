from readers import *
import ast,re,collections,difflib
try:
 safety('entry-safety.json')
 write('discovery-incidents.json',{'initial_absent_output_probe':{'command':'ls -ld '+str(D),'observed_exit_code':2,'meaning':'Expected new output did not yet exist; created once afterward.'},'truncated_discovery':['Initial broad rg emitted 391235 tokens; replaced by bounded directory listings.','Combined prior-report/source-binding display truncated; exact files subsequently bound and scoped readers used.'],'nonexistent_optional_probe':str(O/'final-main-build-03/pass-03/input-state.json'),'recovery':str(O/'final-main-build-03/pass-03/retained-input-state.json'),'incorrect_discovery_prefix_probe':'P.parents[2]/three-accepted-serial-normalizations produced an empty glob; corrected to B/delegated/three-accepted-serial-normalizations.','subject_mutation':False})
 authority={P/'TASK.md':'dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2',B/'ROOT-next-publication-and-intake-20261101/COMMON.md':'6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0'}
 ad=B/'ROOT-review-adoptions-20261101-v2'
 authority.update({ad/'ROOT-11-potts-elimination-adoption.json':'7abc7f923f725c7ba6f8bed167ac537eac3f1f9a005d4f4eb84fc2ab610adc00',ad/'ROOT-10-quadratic-path-cuts-adoption.json':'82904e0f82a1b276e0e3842c84c1736134613a26e3bd7cc92d3596678411b3b5',ad/'MANIFEST.json':'752656237fc4e34e46e21b98f0723d483aab37ba0e19821a68183a5ac9f2031f'})
 for f,h in authority.items():assert sha(read(f))==h,f
 adopt=js(ad/'ROOT-11-potts-elimination-adoption.json')
 for key in ['scientific_ROOT_decision','exact_application','canonical','subject_manifest','SOURCE_before','SOURCE_after','review_manifest_audit','protection']:verify_descriptor(adopt[key])
 admin=adopt['bounded_administrative_review']
 for k in ['review','receipt','manifest','seal','structured_verdict']:verify_descriptor(admin[k])
 acount=verify_manifest(Path(admin['manifest']['path']));assert acount==4541
 reused={}
 for n in ['review-ninth-01','review-path-01','review-potts-01','review-aggregate-final-01','review-tenth-01']:
  d=O/n;s=js(d/'SEAL.json')
  for key,binding in s['bindings'].items():assert desc(read(d/key))==binding,(n,key)
  count=verify_manifest(d/'MANIFEST.json');review=read(d/'review.md').decode();assert 'PASS' in review
  reused[n]={'manifest_members':count,'review_sha256':sha(review.encode()),'seal':desc(read(d/'SEAL.json'))}
 app=js(adopt['exact_application']['path']);can=js(adopt['canonical']['path']);prepared=js(O/'eleventh-application-01/prepared.json');applied=js(O/'eleventh-application-01/applied.json')
 expected={**{n:{'before':d['before'],'after':d['after']} for n,d in app['files'].items()},**{n:{'before':None,'after':d} for n,d in can['files'].items()}}
 assert prepared==expected and len(app['files'])==5 and len(can['files'])==47 and set(applied)==set(expected)
 headpaths=set(git(['ls-tree','-r','--name-only','HEAD']).decode().splitlines())
 protected=js('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')['files']
 owned=js(O/'eleventh-owned-with-build.json')
 for n in owned:
  assert str(Path(n))==n and '..' not in Path(n).parts and not Path(n).is_absolute() and n not in protected
  for a in [R/n,*(R/n).parents]:
   if a==R.parent:break
   assert not a.is_symlink(),str(a)
 for n,v in expected.items():
  after=verify_descriptor(v['after']);assert read(R/n)==after==read(O/'eleventh-application-01/postimages'/n);assert applied[n]==sha(after)
  if v['before']:
   before=verify_descriptor(v['before']);assert before==git(['show','HEAD:'+n])==read(O/'eleventh-application-01/preimages'/n)
  else:assert n not in headpaths
 # Literal and AST proof: only two approved pins changed.
 before=verify_descriptor(adopt['SOURCE_before']);after=read(R/'report/tools/source_history.py')
 oldtree=ast.parse(before);newtree=ast.parse(after)
 oldstrings=[x.value for x in ast.walk(oldtree) if isinstance(x,ast.Constant) and isinstance(x.value,str)]
 newstrings=[x.value for x in ast.walk(newtree) if isinstance(x,ast.Constant) and isinstance(x.value,str)]
 diffs=[(x,y) for x,y in zip(oldstrings,newstrings) if x!=y];assert len(diffs)==2
 expectedpins=[(expected[n]['before']['sha256'],expected[n]['after']['sha256']) for n in ['report/data/source-history/revisions.json','report/data/source-history/later-legacy-releases.json']]
 assert set(diffs)==set(expectedpins)
 transformed=before
 for a,b in diffs:transformed=transformed.replace(a.encode(),b.encode())
 assert transformed==after
 # Loaded retained objects and exact previous prefixes; no private code execution.
 current=js(O/'commands/eleventh-real-loader/stdout');final=js(O/'commands/final-80-real-loader/stdout');prior=js(O/'commands/tenth-real-loader/stdout');assert current==final
 for n in ['eleventh-real-loader','final-80-real-loader']:
  command=js(O/'commands'/n/'command.json'); result=js(O/'commands'/n/'result.json');assert result['returncode']==0 if 'returncode' in result else result['exit_code']==0
  assert not read(O/'commands'/n/'stderr') and "load_campaign(Path('report').resolve())" in command['args'][-1]
 assert [len(current[k]) for k in ['matrix','ledger','current_sources','baseline_events']]==[80,93,51,2]
 assert current['matrix'][:79]==prior['matrix'] and current['ledger'][:92]==prior['ledger'] and current['baseline_events']==prior['baseline_events']
 ledgerold=verify_descriptor(expected['report/decisions.csv']['before']);assert read(R/'report/decisions.csv').startswith(ledgerold)
 for k in ['current_sources','current_decisions']:
  assert isinstance(current[k],dict),type(current[k])
  changed=[n for n in current[k] if current[k][n]!=prior[k][n]];assert changed==['scip-potts-elimination'],changed
 # Report preimages and every retained postimage; source graph independent traversal below.
 edits=O/'eleventh-report-edit-01';edits_verified=[]
 for f in (edits/'preimages').rglob('*'):
  if f.is_file():
   n=str(f.relative_to(edits/'preimages'));assert read(f)==git(['show','HEAD:'+n]);edits_verified.append(n)
 for f in (edits/'postimages').rglob('*'):
  if f.is_file():assert read(f)==read(R/f.relative_to(edits/'postimages'))
 # Protect every unchanged original Potts report member.
 potts='report/data/private-potts-elimination-accepted-41282093488-20261101/'
 exactfiles=[]
 for n in sorted(headpaths):
  if n.startswith(potts):assert read(R/n)==git(['show','HEAD:'+n]);exactfiles.append(n)
 flags={}
 for n in ['ROOT-normalization.json','acceptance.json','SOURCE-1.json','SOURCE-2.json','DATA-1.json','DATA-2.json']:
  d=js(R/'report/data/private-11-potts-elimination-normalization-20261101'/n)
  flags[n]={k:v for k,v in d.items() if any(s in k.lower() for s in ['utc','model','approval','adoption','application','publication','actual_','dispatch'])}
 for d in [app,can,js(R/'report/data/private-11-potts-elimination-normalization-20261101/ROOT-normalization.json')]:
  for k in ['approval','adoption','application','publication','actual_pin_installation','actual_admission','actual_report_review']:assert d[k] is False
  assert d['actual_normalization_adoption_UTC'] is None
 write('audit-results.json',{'authority':{str(f):h for f,h in authority.items()},'admin_members_exact':acount,'reused':reused,'canonical_replacements':5,'canonical_creates':47,'all_live_preimages_and_postimages_exact':True,'owned_paths':len(owned),'new_owned_absent_HEAD':len(set(owned)-headpaths),'two_pin_only_changes':diffs,'counts':[80,93,51,2],'prior_matrix_objects':79,'prior_ledger_objects':92,'exact_ledger_prefix_bytes':len(ledgerold),'other50sources_advice_exact':True,'report_preimages':edits_verified,'unchanged_Potts_tree_files':len(exactfiles),'original_flags_and_clocks':flags})
 print('PASS metadata/authority/preimage/source/projection audit')
except Exception:
 import traceback
 write('audit-failure.json',{'traceback':traceback.format_exc()});raise
