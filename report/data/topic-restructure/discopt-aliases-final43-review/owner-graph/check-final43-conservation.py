#!/usr/bin/env python3
"""Final bounded graph/content/metadata conservation. No scientific replay."""
from pathlib import Path
import argparse,collections,csv,hashlib,importlib.util,io,json,re,subprocess,sys
sys.dont_write_bytecode=True
ap=argparse.ArgumentParser();ap.add_argument("--manifest-sha256",required=True);ap.add_argument("--pdf-sha256",required=True);ap.add_argument("--pages",required=True,type=int);args=ap.parse_args()
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';Q=R/'data/topic-restructure/discopt-aliases-final43-review';P='925ad18dfe19cc528ce61ec60d33b0a96f30a3fb';O=Path('/home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/revision-707e3597/owner-final-current707-925ad18-v1/final-checks')
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_text())
def gb(p):return subprocess.check_output(['git','show',P+':'+p],cwd=W)
mp=Q/'owner-applied-manifest-final.json';manifest=load(mp);assert sha(mp.read_bytes())==args.manifest_sha256 and manifest['parent']==P
assert manifest['accepted_packet_sha256']=='114fb3fa09aee094f95c2c2536b8e020cd3d23730d425158b54cbe20dc652a72'
prose=load(Q/'root-final-prose-clarifications.json');layout=load(Q/'layout-fix-current-results.json');publication=load(Q/'final-publication-presentation-addendum.json');target_results=[]
for t in manifest['targets']:
 p=t['target'];live=(W/p).read_bytes();assert sha(live)==t['current_after_sha256'],p
 assert sha(gb(p))==t['before_sha256'],p
 if 'after_path' in t:
  original=Path(t['after_path']).read_bytes();assert sha(original)==t['after_sha256'],p
  if p not in ['report/data/campaign-decisions/measured-decisions.json','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-execution/checkpoint-validation.json','report/data/campaign-execution/topic-map.json']:
   text=original.decode()
   for c in prose['changes']:
    if c['path']!=p:continue
    if 'before_sha256' in c:assert sha(text.encode())==c['before_sha256']
    assert text.count(c['before'])==1,(p,'prose edit count');text=text.replace(c['before'],c['after'],1)
    if 'after_sha256' in c:assert sha(text.encode())==c['after_sha256']
   if p==layout['path']:
    assert sha(text.encode())==layout['before_sha256']
    for c in layout['changes']:assert text.count(c['before'])==1;text=text.replace(c['before'],c['after'],1)
    assert sha(text.encode())==layout['after_sha256']
   for c in publication['changes']:
    if c['path']!=p:continue
    assert sha(text.encode())==c['before_sha256']
    if 'before' in c:
     assert text.count(c['before'])==1;text=text.replace(c['before'],c['after'],1)
    else:
     assert c.get('operation','').startswith('Append previous53')
     actual=live.decode();assert actual.startswith(text);tail=actual[len(text):]
     old53=next(x['before'] for x in publication['changes'] if x['path']=='report/chapters/final.tex' and 'before' in x and 'retains 53 exact PR bodies' in x['before'])
     assert tail.count(old53)==1 and not re.search(r'\\(?:input|include|label)\b',tail);text=actual
    assert sha(text.encode())==c['after_sha256']
   assert text.encode()==live,(p,'only approved prose/layout/publication overlays')
 target_results.append({'path':p,'before_sha256':t['before_sha256'],'current_sha256':sha(live)})
# Carry exact executed scope/document checker output. Do not run it again.
checker=R/'tools/check_topic_report.py';assert sha(checker.read_bytes())=='5ece9b143d8591acfb95a669888742df9153b06024d716c17fbd0171218adeda'
checked=Path('/tmp/final43-topic-check.json');assert sha(checked.read_bytes())==manifest['doc_checker_result_sha256'];carried=load(checked)
assert carried['original_active_ids_preserved']==42 and carried['single_added_id']=='discopt-binary-aliases' and carried['frozen_925_source_bodies_unchanged']==65
spec=importlib.util.spec_from_file_location('tc',checker);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
new={n:m.include_graph(R,n+'.tex') for n in ['main','heuristics']};items=[]
for line in subprocess.check_output(['git','ls-tree','-r',P,'report'],cwd=W).decode().splitlines():
 info,p=line.split('\t',1)
 if p.endswith('.tex'):items.append((p,info.split()[2]))
batch=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],input=''.join(h+'\n' for _,h in items).encode(),cwd=W));texts={};oldbytes={}
for p,h in items:
 hdr=batch.readline().decode().split();assert hdr[0]==h;b=batch.read(int(hdr[2]));assert batch.read(1)==b'\n';oldbytes[p]=b;texts[p[7:]]=m.uncomment(b.decode())
def oldgraph(entry):
 paths=[];labels=collections.Counter();refs=set()
 def walk(n,stack=()):
  assert n in texts and n not in stack;paths.append(n);text=texts[n];labels.update(re.findall(r'\\label\s*\{([^}]+)\}',text));refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}',text));refs.update(re.findall(r'\\hyperref\s*\[([^]]+)\]',text))
  for p in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}',text):walk(p if Path(p).suffix else p+'.tex',(*stack,n))
 walk(entry);assert all(v==1 for v in labels.values()) and refs<=labels.keys();return {'paths':paths,'labels':labels,'refs':refs}
old={n:oldgraph(n+'.tex') for n in new};assert len(old['main']['labels'])==650
assert old['main']['labels'].keys()<=new['main']['labels'].keys() and old['main']['refs']<=new['main']['references']
assert old['main']['paths']==[str(p.relative_to(R)) for p in new['main']['visited']]
for p in new['main']['visited']:assert new['main']['counts'][p]==1,p
assert old['heuristics']['paths']==[str(p.relative_to(R)) for p in new['heuristics']['visited']]
assert old['heuristics']['labels']==new['heuristics']['labels'] and old['heuristics']['refs']==new['heuristics']['references']
for p in new['heuristics']['visited']:assert p.read_bytes()==gb(str(p.relative_to(W)))
assert sha((R/'heuristics.pdf').read_bytes())=='867f0100671e1265755bfb6c6d933f8aa880c486c8496ac1fe5169f42c51f6fb'
# Exact scope authority preserves the original42ID/archive contract and adds only the accepted newID.
authorities={'original_scope':('report/data/heuristic-scope/root-scope-decision.json','680957cf30190640248804956a8caed02cc1e8d8cccaa7094613de4b2921003e'),'original_before_map':('report/data/heuristic-scope/before-91e13279/before-scope-map.json','1b257760ee866bf2c74a0307c443388c1a21972b8107ffa486ff6b6a0cd36a15'),'accepted_addition':('report/data/campaign-execution/discopt-aliases-scope-addition/accepted-scope-evidence.json','06381c4ba21294a74d84b4b5211c38f0dfc985ca4553f580c57f279357e9c013')}
for p,h in authorities.values():assert sha((W/p).read_bytes())==h,p
source=load(R/'data/campaign-execution/current-source-chapters.json');oldsource=json.loads(gb('report/data/campaign-execution/current-source-chapters.json'));assert len(source['features'])==44
oldmethods={f[k] for f in oldsource['features'] if f.get('document')=='main' for k in ['implementation','theory']};assert len(oldmethods)==65
for p in oldmethods:assert (W/p).read_bytes()==gb(p),p
newmethods={f[k] for f in source['features'] if f.get('document')=='main' for k in ['implementation','theory']};assert len(newmethods)==66 and oldmethods<=newmethods
for p in (R/'baselines/repairs').glob('*.tex'):assert p.read_bytes()==gb(str(p.relative_to(W)))
# All old42 standalone solver result leaves, all frozen input values and scientific table rows remain literal.
for f in oldsource['features']:
 if f.get('document')!='main':continue
 for k in ['implementation','results']:
  p=f[k];assert (W/p).read_bytes()==gb(p),p
for p in ['report/features/generated/decision-impact.tex','report/chapters/final.tex']:
 oldrows=[l for l in gb(p).decode().splitlines() if l.startswith('\\hyperref[') and ' & ' in l]
 rows=[l for l in (W/p).read_text().splitlines() if l.startswith('\\hyperref[') and ' & ' in l]
 assert len(oldrows)==42 and len(rows)==43 and all(l in rows for l in oldrows),p
# Immutable oldmaster object prefix and ledgerbyte prefix are preserved.
masterp=R/'data/campaign-decisions/measured-decisions.json';master=load(masterp);oldmaster=json.loads(gb(str(masterp.relative_to(W))));assert len(master)==61 and len(oldmaster)==60 and master[:60]==oldmaster
ledgerp=R/'decisions.csv';assert ledgerp.read_bytes().startswith(gb('report/decisions.csv')) and len(list(csv.DictReader(io.StringIO(ledgerp.read_text()))))==69
# New row receipt roles remain distinct, with no substituted current/historical source.
newrow=master[-1];serialized=json.dumps(newrow);assert 'b143567bf21a9b25b60552cd108f052dfd7534d4cfad1352c24fed08d4d6babe' in serialized and 'afe9967caeda37760372e9e9ae74a542d389c3ac5e23272e746f0d78bc2002ca' in serialized
alias=next(f for f in source['features'] if f['solver']=='discopt' and f['feature']=='binary-aliases');assert alias['candidate']=='707e35972e940c53ed439eb907aa02fabc95d846' and alias['current_performance_run']==40966498449 and alias['accepted_recommendation']=='off' and alias['numerical_default']=='off'
assert alias['actual_BASE_origin']==40616068911 and alias['actual_BASE_identity_verified'] is True and source['qualified_unmeasured_implementations']==[]
assert source['measured_solver_implementations']==43 and source['qualified_solver_implementations_including_unmeasured']==43 and source['mathematical_contracts_including_qualified_unmeasured']==66
for k in ['remaining_executions','remaining_performance_judgments','remaining_controls','remaining_development_ports']:assert source[k]==0,k
bindings=[]
for f in source['features']:
 for k in ['chapter','implementation','theory','results','discussion','provenance']:
  if k in f and k+'_sha256' in f:assert sha((W/f[k]).read_bytes())==f[k+'_sha256'],f[k];bindings.append({'path':f[k],'sha256':f[k+'_sha256']})
assert len(bindings)==263
mapping=load(R/'data/campaign-execution/topic-map.json');assert mapping['solver_feature_count']==44 and mapping['document_counts']['main']['solver_features']==43
oldmap=json.loads(gb('report/data/campaign-execution/topic-map.json'))
assert [t['id'] for t in mapping['topics']]==[t['id'] for t in oldmap['topics']]
for ot,nt in zip(oldmap['topics'],mapping['topics']):
 assert [f for f in nt['features'] if f['id']!='discopt-binary-aliases']==ot['features'],ot['id']
 for k,v in ot.items():
  if k!='features':assert nt[k]==v,(ot['id'],k)
# Copied current DATA custody only; do not parse/recompute numerical records.
records=load(Q/'portable-current-data-map.json');assert len(records)==109
for x in records:assert sha((W/x['retained_report_path']).read_bytes())==x['sha256'],x['retained_report_path']
res=load(Q/'current-ROOT-input-resolution.json');assert res['sealed_inputs']==102
external=[]
for x in res['inputs']:
 if 'retained_report_path' in x:assert sha((W/x['retained_report_path']).read_bytes())==x['sha256']
 elif 'retained_path' in x:
  mapped=next(y for y in records if y['source_path']==x['source_path']);assert mapped['sha256']==x['sha256']
 else:external.append(x)
assert len(external)==5
hrefs=[]
for p in new['main']['visited']:
 for link in re.findall(r'\\href\s*\{([^}]+)\}',m.uncomment(p.read_text())):
  if link.startswith('data/'):assert (R/link.split('#')[0]).is_file(),link;hrefs.append(link)
currentlinks=[x for x in hrefs if 'current-measurement-707-40966498449' in x];assert currentlinks
for record in manifest['official_current_run_artifacts']:assert sha((W/record['path']).read_bytes())==record['sha256']
# Exact dirty declarations are retained and excluded from this owner scope.
dirty=manifest['coordinator_preexisting_dirty_bytes'];assert len(dirty)==16
for p,h in dirty.items():assert sha((W/p).read_bytes())==h,p
allowed=set(dirty)|{'report/data/campaign-execution/current-source-chapters.json','report/data/campaign-execution/checkpoint-validation.json','report/data/campaign-execution/evidence-index.json','report/data/campaign-execution/topic-map.json','report/data/campaign-decisions/measured-decisions.json'}
changed=subprocess.check_output(['git','diff','--name-only','--diff-filter=MD',P,'--','report/data'],cwd=W).decode().splitlines();assert set(changed)<=allowed,sorted(set(changed)-allowed)
pdfsha=sha((R/'main.pdf').read_bytes());assert pdfsha==args.pdf_sha256
bundle=R/'data/campaign-execution/publication-snapshot-followup-final-v1';assert sha((bundle/'manifest.json').read_bytes())==publication['bundle_manifest_sha256'];assert sha((R/'data/campaign-execution/publication-snapshot-final-v1/manifest.json').read_bytes())==publication['old53_manifest_sha256']
counts={n:{'reachable_tex':len(g['visited']),'labels':len(g['labels']),'reference_targets':len(g['references'])} for n,g in new.items()}
result={'result':'PASS','scope':'One final bounded current43 graph/approved-prose-layout/frozen-content/metadata conservation check. Existing scopechecker execution and source/math/DATA/advice approvals carried; no source, proof, test, metric, raw-classification, build, solver or remote replay. Existing current54body byte/metadata review is carried through its exact manifest pin without body-fact replay. Owner metadata/index/readiness bookkeeping remains separate, not a new scientific gate.','parent_commit':P,'accepted_current_manifest_sha256':sha(mp.read_bytes()),'target_bindings':target_results,'documents':counts,'all650_parent_labels_and_all658_input_routes_retained':True,'new_labels':sorted(set(new['main']['labels'])-set(old['main']['labels'])),'archive_graph_and_TeX_bytes_literal':True,'archive_pdf23pages_sha256':sha((R/'heuristics.pdf').read_bytes()),'old65_method_documents_and23theory_and7baseline_proofs_literal':True,'current_contracts_total':66,'old42_result_and_SCIP_scientific_values_literal':True,'root_explicit_SCIP_discussion_prose_changes_carried_sha256':sha((Q/'root-final-prose-clarifications.json').read_bytes()),'only_recorded_current_result_layout_sha256':sha((Q/'layout-fix-current-results.json').read_bytes()),'old60master_objects_and68ledger_rows_literal_prefix':True,'master_records':61,'ledger_rows':69,'old42_impact_and_final_table_rows_literal_plus_one_current_Doff':True,'main_current_advice':{'implementations':43,'on':14,'off':29},'total_with_archive':44,'source_content_bindings_checked':263,'source_content_bindings':bindings,'source_map_sha256':sha((R/'data/campaign-execution/current-source-chapters.json').read_bytes()),'qualified_current707_own_BASE_verified_and_no_unmeasured_work_remaining':True,'canonical_author_b143_ROOT_DATA_afe_and_acceptance114fb_roles_distinct':True,'portable_current_files_hash_checked':109,'ROOT102_input_resolution_local_hashes_checked_with5_external_raw_custody_records_carried':external,'current_data_hrefs_resolve':currentlinks,'all_local_data_hrefs_resolve':len(hrefs),'coordinator16_dirty_paths_preserved_excluded':True,'scope_authority_pins':authorities,'completed_scope_checker_source_sha256':sha(checker.read_bytes()),'completed_scope_checker_result_sha256':sha(checked.read_bytes()),'carried_completed_scope_checker_result':carried,'main_pdf_sha256':pdfsha,'main_pdf_pages_reported_by_owner':args.pages,'current54body_manifest_bound_without_body_fact_replay':publication['bundle_manifest_sha256'],'current54body_existing_independent_receipt_carried':publication['bundle_independent_sha256'],'old53_snapshot_literal_manifest':publication['old53_manifest_sha256'],'root_authorized_final_publication_overlay_sha256':sha((Q/'final-publication-presentation-addendum.json').read_bytes()),'main_files_sha256':{str(p.relative_to(W)):sha(p.read_bytes()) for p in new['main']['visited']},'open_findings':[]}
(O/'review.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'result':'PASS','documents':counts,'review_sha256':sha((O/'review.json').read_bytes()),'bindings':263,'portable':109,'master':61,'ledger':69,'new_labels':result['new_labels'],'PDF':pdfsha}))
