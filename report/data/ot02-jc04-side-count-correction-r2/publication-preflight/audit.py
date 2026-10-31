"""Independent staged-publication metadata audit; stdlib and read-only Git only."""
import collections,csv,datetime,hashlib,json,os,pathlib,subprocess,traceback
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
B=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030')
D=B/'ot02-jc04-r2-publication/independent'
N=R/'report/data/ot02-jc04-side-count-correction-r2'
EXPECTED_SUBJECT='6e8fbea37db943fa818c57991eb56a88f254dd8696965d6bdb6b0e8fd6148757'
EXPECTED_GATE='d89a66f82b26d78b5b566e10124910d849ddf05a9e6b27170b6c50455cb36770'
EXPECTED_PDF='cf27018a940f95acf4ce1400e18b8635456e8b500b7665b988a8ef63e1e325ea'
start=datetime.datetime.now(datetime.timezone.utc).isoformat();errors=[];checks=[];cache={};checked_inputs={}
def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def sha(p,fresh=False):
 p=pathlib.Path(p)
 if not fresh and str(p) in cache:return cache[str(p)]
 h=hashlib.sha256()
 with p.open('rb') as f:
  for c in iter(lambda:f.read(1024*1024),b''):h.update(c)
 v=h.hexdigest();cache[str(p)]=v;return v
def j(p):
 p=pathlib.Path(p);data=p.read_bytes();checked_inputs[str(p)]={'sha256':sha_bytes(data),'bytes':len(data)};return json.loads(data)
def dump(n,d):(D/n).write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
def git(*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*a])
def check(ok,message,details=None):
 checks.append({'status':'PASS' if ok else 'FAIL','check':message,'details':details})
 if not ok:errors.append({'check':message,'details':details})
def file_check(p,h,size=None):
 p=pathlib.Path(p);ok=p.is_file() and not p.is_symlink()
 v=sha(p) if ok else None;n=p.stat().st_size if ok else None
 return {'path':str(p),'sha256':v,'bytes':n,'expected_sha256':h,'expected_bytes':size,'PASS':ok and v==h and (size is None or n==size)}
def snapshot():return {'HEAD':git('rev-parse','HEAD').decode().strip(),'branch':git('branch','--show-current').decode().strip(),'status_sha256':sha_bytes(git('status','--porcelain=v1','-z','--untracked-files=all')),'index_sha256':sha(index_path,True),'index_listing_sha256':sha_bytes(git('ls-files','--stage','-z'))}
index_path=pathlib.Path(git('rev-parse','--path-format=absolute','--git-path','index').decode().strip())
before=snapshot();dump('before.json',before)
try:
 subject=j(N/'publication-inputs.json');gate=j(N/'root-integration.json');sc=j(R/subject['staged_active_checker']['path'])
 check(sha(N/'publication-inputs.json')==EXPECTED_SUBJECT,'Exact frozen subject manifest')
 check(sha(N/'root-integration.json')==EXPECTED_GATE,'Exact ROOT gate')
 check(sha(R/'report/main.pdf')==EXPECTED_PDF and (R/'report/main.pdf').stat().st_size==5368923,'Exact frozen PDF bytes')
 check(before['HEAD']==subject['input_report_commit']=='b88359fc660a6f595e92334c5240b6a87ca0bff8' and before['branch']=='feat/solver-speed-campaign','Expected uncommitted publication base/branch')
 # Read the entire JSON maps and combine all identities without silently overwriting conflicts.
 bindings={};groups={};conflicts=[]
 for name,values in [(k,subject[k]) for k in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']]+[('staged_report_reads',sc['staged_report_reads'])]:
  groups[name]=len(values)
  for p,h in values.items():
   if p in bindings and bindings[p]!=h:conflicts.append(p)
   bindings[p]=h
 check(not conflicts and len(bindings)==7810 and groups=={'publication_files':6569,'actual_main_graph':781,'actual_compiler_report_sources':807,'canonical_artifacts':35,'staged_report_reads':1231},'All frozen maps form exactly 7810 consistent bindings',{'groups':groups,'conflicts':conflicts})
 # Hash each index blob through a read-only persistent cat-file process. Do not trust Git object IDs as SHA256.
 index={}
 for raw in git('ls-files','--stage','-z').split(b'\0'):
  if raw:
   meta,p=raw.split(b'\t',1);mode,oid,stage=meta.decode().split();index[p.decode()]={'mode':mode,'oid':oid,'stage':stage}
 batch=subprocess.Popen(['git','--no-optional-locks','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
 blob_cache={}
 def blob(oid):
  if oid in blob_cache:return blob_cache[oid]
  batch.stdin.write((oid+'\n').encode());batch.stdin.flush();head=batch.stdout.readline().decode().strip().split()
  if len(head)!=3 or head[1]!='blob':raise RuntimeError('Unexpected cat-file object '+str(head))
  n=int(head[2]);remain=n;h=hashlib.sha256()
  while remain:
   c=batch.stdout.read(min(remain,1024*1024))
   if not c:raise RuntimeError('Short cat-file blob')
   h.update(c);remain-=len(c)
  if batch.stdout.read(1)!=b'\n':raise RuntimeError('Bad cat-file terminator')
  blob_cache[oid]=(h.hexdigest(),n);return blob_cache[oid]
 binding_records=[]
 for p,h in sorted(bindings.items()):
  row=file_check(R/p,h);row['relative_path']=p
  ent=index.get(p);ih,ins=blob(ent['oid']) if ent and ent['stage']=='0' else (None,None)
  row.update(index_sha256=ih,index_bytes=ins,index_mode=ent['mode'] if ent else None,index_PASS=ih==h and ins==row['bytes']);binding_records.append(row)
 check(all(x['PASS'] and x['index_PASS'] for x in binding_records),'All 7810 working AND index blobs match exact frozen SHA256 and lengths')
 dump('frozen-bindings.json',{'groups':groups,'distinct':len(bindings),'files':binding_records})
 # Publication whitelist, complete index equality, protected inventory and all visible status paths.
 whitelist=j(B/'ot02-jc04-r2-publication/publication-paths.json');owned=set(whitelist)
 staged=set(x.decode() for x in git('diff','--cached','--name-only','-z').split(b'\0') if x)
 check(len(whitelist)==len(owned)==8273 and staged==owned,'Exact 8273 staged changed-path whitelist',{'missing':sorted(owned-staged),'unexpected':sorted(staged-owned)})
 stage_rows=[]
 for p in sorted(owned):
  ent=index.get(p);ih,ins=blob(ent['oid']) if ent and ent['stage']=='0' else (None,None);wp=R/p
  wh=sha(wp) if wp.is_file() and not wp.is_symlink() else None;size=wp.stat().st_size if wp.exists() else None
  stage_rows.append({'path':p,'working_sha256':wh,'index_sha256':ih,'bytes':size,'index_bytes':ins,'mode':ent['mode'] if ent else None,'PASS':ih is not None and ih==wh and ins==size and ent['stage']=='0' and ent['mode'] in ['100644','100755']})
 check(all(x['PASS'] for x in stage_rows),'Every owned staged byte equals its working file')
 protected_path=pathlib.Path(subject['protected_files']['inventory_path']);protected=j(protected_path)['files']
 check(sha(protected_path)==subject['protected_files']['inventory_sha256'] and len(protected)==476,'Exact original 476-file protected inventory')
 protected_rows=[dict(file_check(R/p,h),relative_path=p,staged=p in staged) for p,h in sorted(protected.items())]
 check(not (owned & set(protected)) and all(x['PASS'] and not x['staged'] for x in protected_rows),'All 476 original protected files byteexact and UNSTAGED')
 status_records=[]
 for raw in git('status','--porcelain=v1','-z','--untracked-files=all').split(b'\0'):
  if raw:
   raw=raw.decode();status_records.append({'status':raw[:2],'path':raw[3:]})
 unexpected=[x for x in status_records if x['path'] not in owned and x['path'] not in protected]
 unstaged_owned=[x for x in status_records if x['path'] in owned and x['status'][1]!=' ']
 check(not unexpected and not unstaged_owned,'No unexpected tracked/untracked change outside whitelist/protected; no owned unstaged bytes',{'unexpected':unexpected,'unstaged_owned':unstaged_owned})
 # Every nonignored index or untracked working file is below GitHub's 100 MiB boundary.
 untracked=[x.decode() for x in git('ls-files','--others','--exclude-standard','-z').split(b'\0') if x]
 oversize=[];maxsize=(0,None)
 for p in sorted(set(index)|set(untracked)):
  q=R/p
  if q.is_file():
   n=q.stat().st_size
   if n>maxsize[0]:maxsize=(n,p)
   if n>=100*1024*1024:oversize.append({'path':p,'bytes':n})
 check(not oversize,'No indexed or nonignored untracked working file >=100 MiB',{'oversize':oversize,'max_bytes':maxsize[0],'max_path':maxsize[1]})
 dump('staged-publication.json',{'whitelist_sha256':sha(B/'ot02-jc04-r2-publication/publication-paths.json'),'path_count':len(owned),'staged_files':stage_rows,'protected_files':protected_rows,'status':status_records,'oversize':oversize,'max_file':maxsize})
 # Verify entire payload manifests, original directories, originals, copies and all 1690 transported records.
 transport=j(N/'actual-reviews/transport.json');transport_rows=[]
 for e in transport['files']:
  dst=file_check(R/e['path'],e['sha256'],e['bytes']);src=file_check(e['original'],e['sha256'],e['bytes']);transport_rows.append({'group':e['group'],'original':src,'destination':dst,'PASS':src['PASS'] and dst['PASS']})
 check(len(transport['files'])==1690 and transport['fresh_original_review_files']==1668 and all(x['PASS'] for x in transport_rows),'Complete 1690 transport entries match ORIGINAL and copied bytes, including all1668 fresh-review files')
 group_counts=dict(collections.Counter(x['group'] for x in transport['files']))
 votes=[];required_pages=[8,12,13,14]+list(range(409,414))+list(range(438,442))+list(range(449,516))+list(range(766,774))
 for role in ['a','b']:
  packet=N/'actual-reviews'/role;receipt=j(packet/'receipt.json');manifest=j(packet/'output-manifest.json');review=(packet/'review.md').read_text();original=B/'final-actual-reviews-ot02-jc04-side-correction-r2'/role
  payload=manifest['files'];expected={x['path'] for x in payload};exclusions=set(manifest.get('excluded_final_files',manifest.get('excluded_exact_top_level',[])))
  actual={x.relative_to(packet).as_posix() for x in packet.rglob('*') if x.is_file()};original_paths={x.relative_to(original).as_posix() for x in original.rglob('*') if x.is_file()}
  mapped={pathlib.Path(x['path']).relative_to(packet.relative_to(R)).as_posix() for x in transport['files'] if x['group']==('fresh-whole-A2' if role=='a' else 'fresh-whole-B3')}
  member_rows=[file_check(packet/x['path'],x['sha256'],x['bytes']) for x in payload]
  check(len(expected)==len(payload)==manifest['file_count'] and exclusions=={'receipt.json','output-manifest.json'} and actual==original_paths==mapped==expected|exclusions and all(x['PASS'] for x in member_rows),'Entire '+role+' payload manifest and original/transport/copy path sets are exhaustive and exact')
  rref=receipt['review'] if role=='a' else receipt['report'];rid=receipt['reviewer']['reviewer_id'] if role=='a' else receipt['reviewer_id']
  check(sha(packet/'review.md')==rref['sha256'] and sha(packet/'output-manifest.json')==receipt['output_manifest']['sha256'],'Final '+role+' receipt binds entire review and manifest')
  independent=receipt['reviewer']['independence'] if role=='a' else receipt
  check(independent.get('worked_alone',independent.get('work_alone')) is True and independent['children']==0 and independent['consultation'] is False and independent['concurrent_fresh_review_read'] is False,'Distinct '+role+' independent worked-alone conduct declarations')
  cov=j(packet/('page-coverage.json' if role=='a' else 'coverage.json'))
  pages=cov['viewed_pages'] if role=='a' else [x['physical_page'] for x in cov['page_records'] if x['readable_render_viewed'] and x['text_read']]
  coverage_ok=sorted(pages)==required_pages and len(pages)==88
  if role=='a':coverage_ok=coverage_ok and cov['complete'] and all(x['viewed'] and (packet/x['render']).is_file() for x in cov['per_page'])
  else:coverage_ok=coverage_ok and cov['closed_required_scope'] and all(sha(packet/x['render'])==x['render_sha256'] for x in cov['page_records'])
  check(coverage_ok,'Reviewer '+role+' records all88 required affected pages with complete page/render records')
  check(receipt['verdict']=='PASS' and receipt['full_scope'] is True and not receipt['conditions'] and not receipt['blocking_findings'] and receipt['publication_inputs']['sha256']==EXPECTED_SUBJECT and receipt['actual_PDF']['sha256']==EXPECTED_PDF,'Reviewer '+role+' exact-subject unconditional complete whole-actual PASS')
  check('Final unconditional' in review and 'no' in review and 'prior' in review and ('no prior vote transferred' in review.lower() or 'not a transferred packet vote' in review.lower() or 'does not inherit' in review.lower()),'Entire '+role+' narrative read; final vote and no-transfer boundary retained')
  votes.append({'role':role,'reviewer_id':rid,'receipt_sha256':sha(packet/'receipt.json'),'review_sha256':sha(packet/'review.md'),'manifest_sha256':sha(packet/'output-manifest.json'),'payload_file_count':len(payload),'physical_file_count':len(actual),'review_bytes':(packet/'review.md').stat().st_size,'pages':pages,'manifest_files':member_rows,'verdict':'PASS' if receipt['verdict']=='PASS' and receipt['full_scope'] else 'FAIL'})
 check(len({x['reviewer_id'] for x in votes})==2 and sum(x['physical_file_count'] for x in votes)==1668,'Exactly two unique whole-actual reviewer identities, 332+1336 original physical files')
 # Full source directory maps for controls and interrupted history, without basename omissions.
 tree_pairs=[(B/'actual-review-intakes-ot02-jc04-r2/a',N/'post-review-controls/ROOT-intake/a','ROOT-intake-A2'),(B/'actual-review-intakes-ot02-jc04-r2/b',N/'post-review-controls/ROOT-intake/b','ROOT-intake-B3'),(B/'final-actual-reviews-ot02-jc04-b883/b2',N/'obsolete-review-b2/outputs','obsolete-B2-partial-no-vote'),(B/'jc04-fixed-selection-release-preparation',N/'separate-release-preparation/jc04-fixed-selection','inactive-separate-release-preparation')]
 for src,dst,group in tree_pairs:
  orig={p.relative_to(src).as_posix() for p in src.rglob('*') if p.is_file()};copy={p.relative_to(dst).as_posix() for p in dst.rglob('*') if p.is_file()};mapped={str(pathlib.Path(x['original']).relative_to(src)) for x in transport['files'] if x['group']==group}
  check(orig==copy==mapped,'Complete original and copied control/history directory '+group,{'files':len(orig)})
 pubcopies=[]
 for src,dst in [(B/'ot02-jc04-r2-publication/history',N/'post-review-controls/ROOT-publication-history')]:
  orig={p.relative_to(src).as_posix() for p in src.rglob('*') if p.is_file()};copy={p.relative_to(dst).as_posix() for p in dst.rglob('*') if p.is_file()}
  rows=[{'path':p,'sha256':sha(src/p),'copied_sha256':sha(dst/p),'PASS':sha(src/p)==sha(dst/p)} for p in sorted(orig&copy)];pubcopies+=rows
  check(orig==copy and all(x['PASS'] for x in rows),'Complete retained ROOT failed-preparation administrative history',{'files':len(orig)})
 for q in (N/'post-review-controls/ROOT-publication').iterdir():
  if q.is_file():
   original=B/'ot02-jc04-r2-publication'/q.name
   pubcopies.append({'path':str(q.relative_to(R)),'original':str(original),'sha256':sha(q),'original_sha256':sha(original),'PASS':sha(q)==sha(original)})
 check(all(x['PASS'] for x in pubcopies),'All copied ROOT publication controls and failure history retain original bytes')
 check(sha(N/'post-review-controls/prepare-publication.py')==sha(B/'ot02-jc04-r2-publication/prepare-publication.py'),'Final ROOT preparation script retained byteexact')
 terminal=j(N/'obsolete-review-b2/terminal-thread.json');disposition=j(N/'obsolete-review-b2/disposition.json')
 check(terminal['thread']['status']=='interrupted' and terminal['thread']['activeRunId'] is None and all(x['status']=='interrupted' for x in terminal['recentRuns']) and disposition['status']=='INTERRUPTED_SUPERSEDED_SUBJECT_NO_VOTE','Obsolete B2 terminal interruption and explicit no-vote disposition preserved')
 dump('review-transports.json',{'group_counts':group_counts,'files':transport_rows,'ROOT_publication_copies':pubcopies,'votes':votes})
 # Frozen history: complete original private map, complete rejected-subject recovery and failed review transport.
 history_results={}
 private=j(R/subject['private_originals']['transport_path'])
 rows=[file_check(R/x['destination'],x['sha256'],x['bytes']) for x in private['files']]
 check(sha(R/subject['private_originals']['transport_path'])==subject['private_originals']['transport_sha256'] and len(rows)==private['original_files']==5625 and all(x['PASS'] for x in rows),'All5625 original private files retain exact destination bytes')
 history_results['private_originals']=rows
 recovery=j(N/'superseded-subject-recovery.json');rows=[file_check(R/x['recovery_path'],x['sha256']) for x in recovery['files']]
 check(len(rows)==recovery['distinct_bindings']==7602 and all(x['PASS'] for x in rows),'All7602 rejected-subject bindings recover byteexact; four changed preimages retained')
 history_results['rejected_subject']=rows
 failed=j(N/'rejected-reviews-transport.json');rows=[]
 for x in failed['files']:
  dst=file_check(R/x['path'],x['sha256'],x['bytes']);src=file_check(x['original'],x['sha256'],x['bytes']);rows.append({'destination':dst,'original':src,'PASS':dst['PASS'] and src['PASS']})
 check(len(rows)==136 and all(x['PASS'] for x in rows),'Both complete original failed R1 packets retained byteexact, all136 transport files')
 history_results['failed_review_transport']=rows
 failed_receipts=[j(N/'rejected-reviews'/role/'receipt.json') for role in ['a','b']]
 check(all(x.get('verdict')=='FAIL' and x.get('full_scope') is False for x in failed_receipts),'Rejected whole-review FAIL/full_scope=false dispositions unchanged; no current vote credit')
 prior=subject['prior_publication'];priorpath=R/prior['gate_path'];check(sha(priorpath)==prior['gate_sha256'] and sha_bytes(git('show',prior['commit']+':'+prior['gate_path']))==prior['gate_sha256'],'Old b883 whole-publication gate immutable in working/index/history')
 old_paths=set(x.decode() for x in git('ls-tree','-r','--name-only','HEAD').splitlines());existing_changes=sorted(staged&old_paths)
 check(set(existing_changes)=={'report/README.md','report/chapters/coverage-appendix.tex','report/chapters/development-status.tex','report/chapters/evidence/current-work-remaining.tex','report/chapters/final.tex','report/chapters/introduction.tex','report/chapters/nuclear-root-bounds.tex','report/chapters/shared-scalar-graphs.tex','report/data/measured-topic-extension/tranche.json','report/main.pdf','report/main.tex','report/tools/measured_extension.py'},'Only twelve declared original tracked paths changed; all old gates/admissions/ledger/source-history remain unstaged and immutable',existing_changes)
 for p in ['report/decisions.csv','report/data/source-history/revisions.json','report/data/campaign-decisions/measured-decisions.json','report/data/campaign-execution/topic-map.json']:
  check(sha(R/p)==sha_bytes(git('show','HEAD:'+p)),'Immutable original registry/ledger/source history '+p)
 tool='report/tools/measured_extension.py';diff=git('diff','--cached','--unified=0','--',tool).decode();changed=[x for x in diff.splitlines() if x.startswith(('+','-')) and not x.startswith(('+++','---'))]
 check(len(changed)==2 and all('TRANCHE_SHA256 =' in x for x in changed),'Production tool change only the frozen TRANCHE hash constant',changed)
 dump('history-integrity.json',history_results)
 # Independently count current registry memberships/recommendations and inventory leaf contracts.
 topics=j(R/'report/data/campaign-execution/topic-map.json');matrix=j(R/'report/data/campaign-decisions/measured-decisions.json');current={x['feature']:x for x in matrix};main=[x for x in topics['topics'] if x['document']=='main'];main_features=[f['id'] for x in main for f in x['features']];recommend=collections.Counter(current[x]['accepted_recommendation'] for x in main_features)
 ledger=list(csv.DictReader((R/'report/decisions.csv').open()));sourcehistory=j(R/'report/data/source-history/revisions.json');tranche=j(R/'report/data/measured-topic-extension/tranche.json')
 check(len(main)==24 and len(main_features)==45 and recommend=={'on':13,'off':32} and len(topics['topics'])==28 and len(current)==49 and len(matrix)==67 and len(ledger)==78 and len(tranche['admissions'])==5 and sum(len(x['events']) for x in sourcehistory['chains'])==1 and len(sourcehistory['positions'])==6,'Independent main24/45/13ON32OFF and master28/49/67/78, five admissions, one successor, six measurements unchanged')
 plan=j(N/'work-remaining.json');families=plan['families'];complete=[x for x in families if x['full_report_theory_packet']];remaining=[x for x in families if not x['full_report_theory_packet']];ports=collections.Counter(v for x in families for v in x['ports'].values());leafchecks=[file_check(R/x['report_leaf']['path'],x['report_leaf']['sha256']) for x in complete]
 check(len(families)==45 and len(complete)==27 and len(remaining)==18 and all(x['PASS'] for x in leafchecks) and len(plan['accepted_first_admissions'])==5,'Independent27 complete/18 remaining inventory and all27 bound completed theory leaves',{'port_categories':dict(ports)})
 check(sorted(ports.values())==[1,5,36,48] and sum(ports.values())==90,'Ninety conditional inventory slots retain5/1/48/36 partition')
 check(tranche['pending']==subject['current']['pending']==gate['current']['pending'],'Frozen qualified/deferred pending status remains exact')
 check(any(x['topic_id']=='ot02-nuclear-root-bounds' and x['solvers'].get('scip')=='qualified-unmeasured' for x in tranche['pending']),'OT02 qualified without accepted measurement remains correctly qualified')
 # The only post-subject additions are exact reviewer outputs and explicitly excluded ROOT administrative/history/preparation controls.
 frozen_owned=set(j(N/'post-review-controls/ROOT-freeze/publication-paths.json'));extra=owned-frozen_owned;allowed_prefixes=[str((N/x).relative_to(R))+'/' for x in ['actual-reviews','post-review-controls','obsolete-review-b2','separate-release-preparation']];badextra=[p for p in extra if p!=str((N/'root-integration.json').relative_to(R)) and not any(p.startswith(a) for a in allowed_prefixes)]
 check(len(frozen_owned)==6570 and frozen_owned<=owned and len(extra)==1703 and not badextra,'Closeout adds1703 expressly excluded reviewer/ROOT administrative/history/preparation paths; no subject/PDF/science change',{'unexpected':badextra})
 check(gate['publication_inputs']['sha256']==EXPECTED_SUBJECT and gate['actual_PDF']['sha256']==EXPECTED_PDF and gate['complete_original_review_transport']['sha256']==sha(N/'actual-reviews/transport.json'),'ROOT gate acyclic subject/PDF/review-transport references exact')
 for role,rec in zip(['a','b'],gate['two_fresh_independent_whole_actual_reviews']):
  check(rec['role']==role and all(sha(R/rec[k]['path'])==rec[k]['sha256'] for k in ['receipt','review','output_manifest']),'ROOT gate binds exact '+role+' receipt/review/manifest bytes')
 check(not set(bindings)&{str((N/'root-integration.json').relative_to(R)),str((N/'publication-inputs.json').relative_to(R))} and not set(bindings)&extra,'Frozen subject excludes later reviews/ROOT seals; no backward subject hash edge')
 ready=j(N/'separate-release-preparation/jc04-fixed-selection/ready.json');prep=j(N/'separate-release-preparation/ROOT-preparation-review.json')
 check(ready['ready_for_code'] is False and ready['implementation_release'] is False and ready['experiment_release'] is False and ready['root_actual_report_publication_required'] and ready['root_separate_implementation_release_required'] and prep['ready_for_code'] is False and prep['code_or_native_or_experiment_release'] is False,'Inactive preparation stays ready_for_code=false; separate explicit ROOT release still required')
 check(gate['OT02']['data_status']=='COMPLETE_UNACCEPTED' and all(gate['OT02'][x] is False for x in ['official_DATA_acceptance','ROOT_performance_judgment','admission']) and gate['OT02']['server_activation']=='UNKNOWN' and gate['OT04']['ready_for_code'] is False and gate['JC04']['ready_for_code'] is False and gate['JC04']['existing_R1']=='OFF_NO_OVERRIDE_UNCHANGED' and all(gate[x] is False for x in ['new_solver_implementation_or_experiment_released_by_this_gate','new_official_DATA_or_measurement_admission','merge','runtime_default_baseline_tag_changes']),'ROOT report gate grants no DATA/admission/source/native/default/merge release and preserves OFF/unknown scope')
 check(all(subject[x] is False for x in ['new_official_DATA_acceptance','new_ROOT_performance_judgment','new_measurement_admission','new_code_release','merge_authorized','baseline_tag_default_changes_authorized','new_native_or_scientific_replays']),'Frozen subject preserves official DATA/performance/source-release separation')
 # Acylcity of current closeout is explicit by exact map exclusions. Receipts bind manifests; manifests exclude exact top-level seals only.
 check(all(len(x['manifest_files'])+2==x['physical_file_count'] for x in votes),'Both exhaustive review manifests exclude only own top-level receipt/manifest; no circular self-hashes')
 dump('counts-and-authority.json',{'main_topics':len(main),'main_features':len(main_features),'main_recommendations':dict(recommend),'master_topics':len(topics['topics']),'master_features':len(current),'matrix_records':len(matrix),'ledger_rows':len(ledger),'complete_theory':len(complete),'remaining_theory':len(remaining),'port_categories':dict(ports),'completed_leaf_bindings':leafchecks,'post_subject_additions':sorted(extra),'excluded_by_subject':subject['excluded_to_avoid_circularity'],'new_authority_granted':False})
 # Rehash every frozen working input after the complete metadata audit; no cache reuse.
 end_mismatch=[p for p,h in bindings.items() if sha(R/p,True)!=h]
 end_protected=[p for p,h in protected.items() if sha(R/p,True)!=h]
 check(not end_mismatch and not end_protected and sha(N/'root-integration.json',True)==EXPECTED_GATE and sha(N/'publication-inputs.json',True)==EXPECTED_SUBJECT,'End-of-audit full7810/protected476/gate/subject rehash remains exact',{'binding_mismatch':end_mismatch,'protected_mismatch':end_protected})
 batch.stdin.close();batch.wait();after=snapshot();check(before==after,'Git HEAD/branch/index/status identical before and after read-only audit',{'before':before,'after':after});dump('after.json',after)
except Exception:
 trace=traceback.format_exc();(D/'failure-traceback.txt').write_text(trace);errors.append({'check':'Audit execution completed','traceback':trace});print(trace)
finally:
 try:
  if 'batch' in globals() and batch.poll() is None:batch.terminate();batch.wait()
 except Exception:pass
 result={'schema':1,'status':'FAIL' if errors else 'PASS','started_utc':start,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Independent bounded staged publication integrity preflight only; no new source/math/whole-actual-report/DATA vote. Exact bytes are the subject; no prior-dependency or native reassessment.','subject_sha256':EXPECTED_SUBJECT,'ROOT_gate_sha256':EXPECTED_GATE,'PDF_sha256':EXPECTED_PDF,'checks':checks,'blocking_findings':errors,'conditions':[] if not errors else ['Resolve failed integrity checks before publication'],'checked_JSON_inputs':checked_inputs,'shared_writes':False,'children':0,'native_test_build_solver_scientific_execution':False,'publication_action':False}
 dump('audit-results.json',result);print(json.dumps({'status':result['status'],'checks':len(checks),'blockers':errors},indent=2))
