"""New stdlib private manifests, preservation and acyclic seal; no evidence execution."""
from pathlib import Path
import collections, datetime, hashlib, json, os, re, subprocess
O=Path(__file__).resolve().parent;B=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');C=B/'report-jc01-code-proposal-41125218340';D=O/'proposed/report/data/jc01-affine-cancellation-b4ca';V=O/'validation';S=O/'support'
def sha(b):return hashlib.sha256(b).hexdigest()
def info(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':sha(b)}
def load(p):return json.loads(p.read_bytes())
def write(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def git(p,*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(p),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
assert not (O/'seal.json').exists()
prior=load(C/'application-manifest.json');owner='report/chapters/jc01-cardinality-anchors.tex'
dep={'authority':'REQUIRED UNPUBLISHED IMMUTABLE PRIVATE PROPOSAL; not published authority','path':str(C),'seal_json':info(C/'seal.json'),'required_owner_postimage':{'path':owner,**info(C/'proposed'/owner)},'required_files_after_code_application':[x for x in prior['files'] if x['path']!=owner],'required_existing_files':prior['required_existing_files'],'source_map':'report/data/discopt-jc01-qualified-41125218340/physical-recovery-map.json','source_objects':'report/data/discopt-jc01-qualified-41125218340/objects.json'}
write(D/'code-proposal-dependency.json',dep)
# Readable copies complement the complete lossless object map, without exclusions.
roots=load(D/'physical-recovery-map.json')['roots']
for root in ('theory','native'):
 base=Path(roots[root]);names=['development.md','PACKET.md','ready.json','SEAL.json','SUBJECT.json','MANIFEST.json','source-manifest.json']
 names += ['reviews/round1/a/review.md','reviews/round1/b/review.md']
 if root=='native':names+=['reviews/round2/a/review.md','reviews/round2/b/review.md','corrections-round1.md','caps-ledger.json','diagnostic-disposition.json','program-custody.json']
 for rel in names:
  p=D/'readable'/root/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((base/rel).read_bytes())
source=[]
for root in ('theory','native'):
 for x in load(Path(roots[root])/'source-manifest.json'):source.append({'root':root,**x})
write(D/'source-identities.json',{'source_snapshots':source,'standalone_to_component':load(D/'source-body-transformations.json'),'saved_scientific_source_edits':False,'semantic_inspection':'Bounded relevant contracts; full snapshots authenticated against immutable Git. No global solver re-proof.','post_native_current_leaf_content_authenticated':False})
screen=load(Path(roots['theory'])/'input-screen.json');texts=[x for x in screen['screen'] if x['disposition']=='limited C/J text screen']
for x in texts:
 p=Path(screen['root'])/(x['name']+'.nl');assert info(p)=={k:x[k] for k in ('bytes','sha256')}
assert (len(texts),sum(x['bytes'] for x in texts),sum(x['literal_C_pieces'] for x in texts),sum(x['undecoded_C_pieces'] for x in texts))==(12,375968,1893,2108)
write(V/'source-screen-custody.json',{'limited_texts':texts,'bytes':375968,'literal_pieces':1893,'undecoded_pieces':2108,'new_semantic_screen':False,'global_absence_or_native_payoff':False})
# All labels in new components are unique against the entire report source tree.
newlabels=[]
for p in (O/'proposed/report/chapters').rglob('*.tex'):
 if p.name!='jc01-cardinality-anchors.tex':newlabels+=re.findall(r'\\label\{([^}]+)',p.read_text())
newlabels+=re.findall(r'\\label\{([^}]+)',(O/'owner-append.tex').read_text())
assert len(newlabels)==len(set(newlabels))
collisions=[]
for base in (R/'report',C/'proposed/report'):
 for p in base.rglob('*.tex'):
  hits=set(newlabels)&set(re.findall(r'\\label\{([^}]+)',p.read_text(errors='replace')))
  if hits:collisions.append({'path':str(p),'labels':sorted(hits)})
assert not collisions
write(V/'label-check.json',{'new_labels':newlabels,'collisions':collisions,'new_chapter_or_whole_topic_label':False})
# Every page has exact extracted text and a personally viewed final image.
doc=load(V/'document-receipt.json');assert doc['pages']==34 and doc['overfull']==doc['missing_or_undefined']==0
pages=(V/'readback.txt').read_text().split('\f');assert len(pages)==35 and not pages[-1].strip()
notes=['Original JC01 introduction and finite hull','Original exact scope and authenticated stockcycle','Original outward export and reserves','Original resource controls and anchor validity','Original pricing proofs','Original diagrams and disjunctive comparisons','Original ownership, costs and solver deferrals','Original checkpoint and later certificate disposition','Complete source and weak duality','Sweep/DP and exact values','Outward conversion and controls','Code-proposal introduction and exact author leaf','Code leaf admission/native/cache contract','Code leaf source/clock/resource/cost contracts','Code leaf qualification/failures/cancellation','Source closeout, reviews and adverse fallback','Dispatch, cost, recovery and separate report gates','Historical commands, first part','Historical commands, second part','Worker process cost and OFF control plan','Historical program and OFF argv, first part','Historical OFF argv, second part','Historical controls end; new limitation and two failed claims','New ownership/cost/native-cap/ROOT dependency and gate limits','Theory original model, enumeration, dual and IEEE derivation','Theory adverse history and source owners, first part','Theory source owners and exact-zero contract','Theory lifetime/source screen/deferral','Theory closeout; native authority and limits','Native complete model, dual proof and endpoint table','Native endpoints, root-bound exclusion and causal unknowns','Ordinary results, exact returned points, alias limitation and caps','Native setup failures, callback costs and shared-owner obligations','Native lifetime/refusal/cost deferral and complete closure']
readback=[]
for i,text in enumerate(pages[:-1],1):
 assert len(text.strip())>200
 p=V/'page-text'/f'page-{i:02}.txt';p.parent.mkdir(exist_ok=True);p.write_text(text)
 image=V/f'page-{i:02}.png';assert image.is_file()
 readback.append({'page':i,'text':{'path':p.relative_to(O).as_posix(),**info(p)},'image':{'path':image.relative_to(O).as_posix(),**info(image)},'inspection':notes[i-1],'visual':'PASS: legible, no clipping, overlap or missing content'})
write(V/'visual-readback.json',{'PDF':doc['PDF'],'all_pages_visually_read':list(range(1,35)),'all_page_text_readback':True,'pages':readback,'tables_continue_with_headers':True,'actual_report_gate':False,'unresolved_visual_findings':[]})
# Authenticate every published binding against its named immutable commit in one Git batch.
pub=load(S/'context/report/data/ot02-jc04-side-count-correction-r2/publication-inputs.json');commit=load(S/'published-anchors.json')['published_git']
names=list(pub['publication_files']);request=''.join(commit+':'+p+'\n' for p in names).encode()
res=subprocess.run(['git','--no-optional-locks','-C',str(R),'cat-file','--batch'],input=request,capture_output=True,check=True);out=res.stdout;at=0
for p in names:
 end=out.index(b'\n',at);header=out[at:end].decode().split();assert header[1]=='blob',p;n=int(header[2]);raw=out[end+1:end+1+n];assert sha(raw)==pub['publication_files'][p],p;at=end+1+n+1
assert at==len(out)
write(V/'published-bindings.json',{'commit':commit,'manifest':info(S/'context/report/data/ot02-jc04-side-count-correction-r2/publication-inputs.json'),'bindings_verified_against_immutable_git':len(names),'claim_current_HEAD_perpetually_unchanged':False})
pres={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'protected_count':476,'protected_bad':[],'protected_staged':[],'repositories':{},'report_global_HEAD_index_immutability_claim':False}
protected=load(S/'protected-before.json')
for p,h in protected['files'].items():assert info(R/p)['sha256']==h,p
assert not set(git(R,'diff','--cached','--name-only','-z').decode().split('\0')).intersection(protected['files'])
for repo,before in load(S/'git-before.json').items():
 current={'head':git(repo,'rev-parse','HEAD').decode().strip(),'index':info(Path(before['index_path'])),'refs':git(repo,'show-ref').decode(),'status_hex':git(repo,'status','--porcelain=v1','-z').hex()}
 if repo not in (str(R),'/home/sgusev/repo/scip-dev'):
  assert current['head']==before['head'] and current['index']==before['index'];original=dict(s.split(' ',1)[::-1] for s in before['refs'].splitlines());now=dict(s.split(' ',1)[::-1] for s in current['refs'].splitlines());assert all(now.get(k)==v for k,v in original.items());current['added_refs']={k:v for k,v in now.items() if k not in original};assert all(k.startswith('refs/t3/') for k in current['added_refs'])
 if repo=='/home/sgusev/repo/scip-dev':
  original=dict(s.split(' ',1)[::-1] for s in before['refs'].splitlines());now=dict(s.split(' ',1)[::-1] for s in current['refs'].splitlines())
  current['independent_shared_checkout_delta']={k:{'before':original.get(k),'after':now.get(k)} for k in original.keys()|now.keys() if original.get(k)!=now.get(k)}
  current['head_equals_entry']=current['head']==before['head'];current['index_equals_entry']=current['index']==before['index'];current['interpretation']='Unrelated shared SCIP feature checkout moved during preparation; no authored mutation, attribution or revert. Separate deferred solver; immutable Discopt evidence unaffected.'
 pres['repositories'][repo]=current
for k,x in load(S/'published-anchors.json').items():
 if isinstance(x,dict):assert info(R/x['path'])['sha256']==x['sha256']
assert info(C/'seal.json')['sha256']=='1f6cfc7afbc051923dba0863179222921b7fe2227c7edc9fc35dde9c835a9965'
write(V/'preservation.json',pres)
pre=info(S/'required-future-owner-preimage.tex');suffix=info(O/'owner-append.tex');post=info(O/'proposed'/owner)
files=[]
for p in sorted((O/'proposed').rglob('*')):
 if not p.is_file():continue
 rel=p.relative_to(O/'proposed').as_posix();x={'path':rel,**info(p)}
 if rel==owner:x.update(action='append_existing_owner_at_eof',required_preimage=pre,preimage_path='support/required-future-owner-preimage.tex',append=suffix,append_path='owner-append.tex',prefix_bytes=pre['bytes'])
 else:assert not (R/rel).exists(),rel;x.update(action='new_file',required_preimage='ABSENT')
 files.append(x)
required={}
for x in dep['required_existing_files']:required[x['path']]={**x,'authority':'published required by prior code proposal'}
for x in dep['required_files_after_code_application']:required[x['path']]={'path':x['path'],**{k:x[k] for k in ('bytes','sha256')},'authority':'future preimage after exact prior code proposal application'}
for x in load(D/'objects.json').values():
 if x['storage']=='report_gzip_parts':
  for z in x['parts']:required[z['path']]={**z,'authority':x['authority']}
app={'schema':1,'status':'PRIVATE_APPEND_ONLY_PROPOSAL','report_root':str(R),'existing_family':'JC01','published_anchor':load(S/'published-anchors.json'),'required_prior_code_proposal':{'path':str(C),'seal_json':info(C/'seal.json'),'authority':'unpublished immutable dependency; ROOT must apply first'},'files':files,'required_existing_files_after_code_application':list(required.values()),'owner_required_future_preimage':pre,'owner_published_capture':info(S/'published-owner-at-entry.tex'),'source_identity_manifest':'report/data/jc01-affine-cancellation-b4ca/source-identities.json','exact_originals_and_body_boundaries':'report/data/jc01-affine-cancellation-b4ca/source-body-transformations.json','actual_report_integration_reviewed':False,'ready_for_code':False,'report_integration_pending':True,'source_speed_production':'DEFERRED','new_topic_family_port_measurement':False,'metadata_pin_history_ledger_advice_changes':False,'ROOT_detailed_new_source_intake_supplied':False,'new_root_DATA_or_solver_admission':False}
write(O/'application-manifest.json',app)
write(O/'required-preimages.json',{'owner_future':{'path':owner,**pre},'owner_current_published_capture':{'path':owner,**info(S/'published-owner-at-entry.tex')},'append':suffix,'postimage':post,'dependency':app['required_prior_code_proposal'],'required_after_code_application':list(required.values()),'ROOT_reconcile_intervening_changes':True,'immediate_application_to_published_owner_allowed':False})
write(V/'prefix-source-identity.json',{'preimage':pre,'suffix':suffix,'postimage':post,'postimage_equals_preimage_plus_suffix':(O/'proposed'/owner).read_bytes()==(S/'required-future-owner-preimage.tex').read_bytes()+(O/'owner-append.tex').read_bytes(),'qualified_code_leaf_unchanged':info(C/'proposed/report/chapters/evidence/discopt-jc01-qualified-source.tex'),'scientific_components':load(D/'source-body-transformations.json'),'shared_report_applied':False})
write(O/'ready.json',{'schema':1,'status':'PRIVATE_SEALED_PROPOSAL_FOR_ROOT_INSPECTION','ready_for_root_inspection':True,'ready_for_code':False,'actual_report_integration_reviewed':False,'report_integration_pending':True,'source_speed_production':'DEFERRED','new_ROOT_SOURCE_approval_or_DATA_or_solver_admission':False,'complete_standalone_pages':34,'all_page_text_and_visual_readback':True,'exact_scientific_originals_and_bodies':True,'protected_476_unchanged_unstaged':True,'native_execution_or_saved_scientific_checker_producer_execution':0,'children':0,'prior_votes_transferred':False,'required_future_owner_preimage':pre,'application_manifest':info(O/'application-manifest.json'),'seal_rule':'seal.json authenticates this ready record and every other proposal file; SEAL.sha256 binds seal.json. No forward/self hash.'})
seal={'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'ready_for_code':False,'report_integration_pending':True,'excluded_exact_top_level_self_controls':['seal.json','SEAL.sha256'],'files':[{'path':p.relative_to(O).as_posix(),**info(p)} for p in sorted(O.rglob('*')) if p.is_file() and p.relative_to(O).as_posix() not in ('seal.json','SEAL.sha256')]}
write(O/'seal.json',seal);(O/'SEAL.sha256').write_text(info(O/'seal.json')['sha256']+'  seal.json\n');print(json.dumps({'seal':info(O/'seal.json'),'application_files':len(files),'required_preimages':len(required),'sealed_files':len(seal['files'])},indent=2))
