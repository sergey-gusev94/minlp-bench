from common_reader import *
save('START.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'One complete bounded affected energy14 review','R':'READ_ONLY parent owned','initial_discovery':'Preceded START; some tool displays truncated. No claim of strict all-session output retention. All subsequent command artifacts retained.'})
head=git('R-entry-head','rev-parse','HEAD').decode().strip();assert head=='f01aa5a6968aafc25bbe1f8a016044e27a0fc392'
index=git('R-entry-index','diff','--cached','--name-only');assert not index
status=git('R-entry-status','status','--porcelain=v1','--untracked-files=all')
assert git('H-entry-head','rev-parse','HEAD',root=H).decode().strip()=='255831890a6a446257916e8f9e2df039976a9456'
assert not git('H-entry-status','status','--porcelain=v1','--untracked-files=all',root=H)
protected=js('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')['files'];assert len(protected)==476
for p,h in protected.items():assert digest(read(R/p))==h,p
# Exact report inventory, not a copied tree. Also binds all loader dependencies and frozen sources.
inv={}
for p in sorted((R/'report').rglob('*')):
 if p.is_file() and '__pycache__' not in p.parts:inv[str(p.relative_to(R))]={'sha256':digest(p.read_bytes()),'bytes':p.stat().st_size}
save('R-entry-inventory.json',inv)
a=js(F/'ROOT-four-admissions-adoption-20261101/ROOT-14-scip-finite-energy-cover-adoption.json')
for key in ['exact_application','canonical','subject_manifest','scientific_ROOT_decision','review_integrity_and_retention_disposition']:
 ref=a[key];assert digest(read(ref['path']))==ref['sha256'],key
for key,ref in a['bounded_administrative_review'].items():
 if isinstance(ref,dict) and 'path'in ref:assert digest(read(ref['path']))==ref['sha256'],key
# Read full narrative and receipt as data; preserve their exact scope.
for key in ['review','receipt']:
 ref=a['bounded_administrative_review'][key];(D/('admin-'+key+Path(ref['path']).suffix)).write_bytes(read(ref['path']))
app=js(a['exact_application']['path']);canon=js(a['canonical']['path']);prep=js(O/'energy14-application-01/prepared.json');applied=js(O/'energy14-application-01/applied.json')
save('application-shape.json',{'app_keys':list(app),'canonical_keys':list(canon),'app_files_type':type(app['files']).__name__,'app_first_file':next(iter(app['files'].items())),'canonical_sample':str(canon)[:2000]})
assert len(prep)==68
results={}
for i,(p,v) in enumerate(prep.items()):
 live=read(R/p);post=read(O/'energy14-application-01/postimages'/p);assert live==post==read(v['after']['path']),p
 assert digest(live)==v['after']['sha256']==applied[p],p
 rc,b=run('preimage-%02d'%i,['git','-C',R,'show','HEAD:'+p])
 if v['before'] is None:assert rc!=0 and not b,p
 else:assert rc==0 and b==read(v['before']['path'])==read(O/'energy14-application-01/preimages'/p),p
 cur=R
 for part in Path(p).parts:cur=cur/part;assert not cur.is_symlink(),str(cur)
 results[p]={'create':v['before'] is None,'head_before':digest(b) if rc==0 else None,'live_after':digest(live)}
assert sum(x['create'] for x in results.values())==63
save('application-verification.json',results)
# Exact descriptor-only source delta.
src=read(R/'report/tools/source_history.py');before=read(O/'energy14-application-01/preimages/report/tools/source_history.py')
import difflib,re
(D/'source-pin.diff').write_text(''.join(difflib.unified_diff(before.decode().splitlines(True),src.decode().splitlines(True))))
normal=lambda b:re.sub(rb"(?m)^(REVISION_SHA256|LEGACY_RELEASES_SHA256) = '[a-f0-9]+'",rb"\1 = 'PIN'",b)
save('source-delta-diagnostic.json',{'delta':(D/'source-pin.diff').read_text(),'normalization_equal':normal(src)==normal(before)})
for p in ['report/tools/test_legacy_admission.py','report/tools/measured_extension.py','report/tools/check_topic_report.py','report/tools/decision_impact_table.py','report/data/campaign-execution/topic-map.json','report/data/campaign-execution/current-source-chapters.json','report/data/measured-topic-extension/tranche.json']:
 b=read(R/p);assert b==git('unchanged-'+Path(p).stem,'show','HEAD:'+p),p
assert digest(read(R/'report/tools/test_legacy_admission.py'))=='0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58'
save('entry-result.json',{'head':head,'protected_originals':476,'index_empty':True,'H_clean':True,'five_replacements':5,'absent_HEAD_creates':63,'inventory_files':len(inv)})
print('Entry, authority, protected originals and 68 exact application files verified. See source delta diagnostic.')
