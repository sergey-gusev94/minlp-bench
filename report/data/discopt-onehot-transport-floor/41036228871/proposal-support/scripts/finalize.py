#!/usr/bin/env python3
"""Seal the finite unaccepted report proposal after author text/visual readback."""
import csv,gzip,hashlib,json,pathlib,re,subprocess,xml.etree.ElementTree as ET
P=pathlib.Path(__file__).resolve().parents[1]
PUB=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
SCI='5ca39689ac25abbb248b7b733194f320cbf56f95';CURRENT='9b332a9fed93a04c11213296581c923cbefb78e5'
D='report/data/discopt-onehot-transport-floor/41036228871';OWNER='report/chapters/onehot-transport-monge.tex'
def sha(b):return hashlib.sha256(b).hexdigest()
def w(rel,b):
 p=P/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b.encode() if isinstance(b,str) else b)
def jw(rel,v):w(rel,json.dumps(v,indent=2,sort_keys=True)+'\n')
def gb(c,p):return subprocess.check_output(['git','show',c+':'+p],cwd=PUB)
def rr(c,p):
 b=gb(c,p);return {'repository':str(PUB),'repository_url':'git@github.com:sergey-gusev94/minlp-bench.git','commit':c,'path':p,'bytes':len(b),'sha256':sha(b),'git_blob':subprocess.check_output(['git','rev-parse',c+':'+p],cwd=PUB,text=True).strip()}
def rows(rel):return list(csv.DictReader((P/'proposed'/D/rel).open()))
# Current publication is an additive custody follow-up, not a new scientific base.
delta=subprocess.check_output(['git','diff-tree','--no-commit-id','--name-status','-r',SCI,CURRENT],cwd=PUB,text=True).splitlines();assert delta and all(x.startswith('A\t') for x in delta)
close='report/data/growth-cutoff-r2-integration/custody-followup/root-closeout.json';close_ref=rr(CURRENT,close);assert close_ref['sha256']=='6477c1119bc28ebcbad39bf061e74e681bf946df4b6e1430bdbd7e3c15da8c92'
for p in [OWNER,'report/main.tex','report/main.pdf','report/data/growth-cutoff-r2-integration/root-integration.json']:assert gb(SCI,p)==gb(CURRENT,p),p
context={'science_base_commit':SCI,'current_publication_commit':CURRENT,'role':'Additive custody-only follow-up. Every tracked 5ca path/blob is preserved; no new IM02 science or measurement acceptance.','diff_name_status':delta,'root_closeout':close_ref,'unchanged_science_preimages':[rr(CURRENT,p) for p in [OWNER,'report/main.tex','report/main.pdf','report/data/growth-cutoff-r2-integration/root-integration.json']]}
jw('current-publication.json',context)
w('current-publication-tree-preimage.txt.gz',gzip.compress(subprocess.check_output(['git','ls-tree','-r','-z',CURRENT],cwd=PUB),mtime=0))
# Exact source/display census and complete extracted name checks.
ns={'x':'http://www.w3.org/1999/xhtml'};pages=ET.parse(P/'component-bbox.html').findall('.//x:page',ns);assert len(pages)==79
left=lambda lo,hi,right:''.join(x.text or '' for pg in pages[lo-1:hi] for x in pg.findall('.//x:word',ns) if float(x.attrib['xMin'])<right)
checks={}
for label,rrr,text,col in [('full1609',rows('instances.csv'),left(15,39,205),'instance'),('prospective103',rows('tables/prospective103-rows.csv'),left(39,40,205),'instance'),('directional239',rows('tables/paired-limit-quality-directional.csv'),left(6,12,191),'instance'),('static36',rows('tables/all-source-leadcases.csv'),left(12,13,159),'instance'),('uncapped20',rows('tables/uncapped-wall-increases-over5s.csv'),left(4,5,178),'instance'),('full1609_exact_values',rows('instances.csv'),left(40,79,172),'instance')]:
 missing=[r[col] for r in rrr if r[col] not in text];checks[label]={'rows':len(rrr),'all_names_present_in_pdf':not missing,'missing':missing};assert not missing,(label,missing)
texcounts={}
for rel,n in [('calculator/full1609/affected.tex',1609),('calculator/prospective103/affected.tex',103),('calculator/target-crossdock-15x7/affected.tex',1),('tables/paired-limit-directional-exact.tex',239),('tables/source-leads-36.tex',36),('tables/uncapped-wall-over5.tex',20),('tables/process-risks.tex',5),('tables/full1609-exact-values.tex',1609)]:
 s=(P/'proposed'/D/rel).read_text();count=s.count('\\path{');assert count==n,(rel,count,n);texcounts[rel]=count
log=(P/'build/attempt-3/report-component.log').read_text();assert 'Overfull' not in log and 'Warning:' not in log and not re.search('undefined references|Undefined control',log)
bi=json.loads((P/'build-inputs.json').read_text())
for path,v in bi['inputs'].items():
 if v['kind']=='proposal-source':assert sha(pathlib.Path(path).read_bytes())==v['sha256'],path
readback={'status':'PASS_AUTHOR_READBACK_ONLY','independent_review':False,'PDF':{'path':'component.pdf','bytes':(P/'component.pdf').stat().st_size,'sha256':sha((P/'component.pdf').read_bytes()),'pages':79},'text':{'path':'component.txt','sha256':sha((P/'component.txt').read_bytes()),'complete_page_readback':True,'name_inventory_checks':checks,'exact_source_table_name_counts':texcounts},'visual':{'author_viewed_final_physical_pages':[2,4,6,12,14,38,40,79],'images_directory':'readback/attempt-3','result':'Legible names, exact numeric cells, target narrative, loss/cost discussion, watchdog/missing timers and complete-table endpoints. No clipping observed.','not_an_independent_review':True},'build':{'attempt':3,'passes':2,'exit_codes':[0,0],'overfull_boxes':0,'LaTeX_warnings':0,'undefined_references':False,'earlier_build_layout_attempts_preserved':[1,2]},'scope':'Standalone new owning-topic results section only; shared report and PDFs untouched.'}
jw('readback.json',readback)
# Public transport includes the complete generation/readback identities and procedures.
support=P/'proposed'/D/'proposal-support';support.mkdir(parents=True,exist_ok=True)
copyfiles=['README.md','ROOT-APPLY.md','owner-append.tex','report-component.tex','component.pdf','build-inputs.json','inputs-check.json','readback.json','protected-preimages.json','current-publication.json','published-tree-preimage.txt.gz','current-publication-tree-preimage.txt.gz','scripts/prepare.py','scripts/build.py','scripts/verify.py','scripts/finalize.py']
for rel in copyfiles:
 dest=support/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((P/rel).read_bytes())
(support/'component.txt.gz').write_bytes(gzip.compress((P/'component.txt').read_bytes(),mtime=0))
(support/'root-local-protection.json.gz').write_bytes(gzip.compress((P/'custody/preserved-worktree.json').read_bytes(),mtime=0))
for n in [2,4,6,12,14,38,40,79]:
 p=support/'visual'/f'page-{n}.png';p.parent.mkdir(exist_ok=True);p.write_bytes((P/'readback/attempt-3'/f'page-{n}.png').read_bytes())
# Explicit action/preimage for every planned report path.
files=[]
for p in sorted((P/'proposed').rglob('*')):
 if p.is_file():
  dst=p.relative_to(P/'proposed').as_posix();b=p.read_bytes();files.append({'source':p.relative_to(P).as_posix(),'destination':dst,'bytes':len(b),'sha256':sha(b),'action':'append-exact-section-to-existing-owner' if dst==OWNER else 'add-new-file','preimage_sha256':sha(gb(CURRENT,OWNER)) if dst==OWNER else None})
assert len([f for f in files if f['action'].startswith('append')])==1
application={'schema':1,'status':'READY_FOR_ROOT_INSPECTION_UNACCEPTED','base_commit':SCI,'current_publication_commit':CURRENT,'reference_repository':str(PUB),'source': '90d0dd45e64262ca1977cc7a8eaf3004b34b5200','baseline':'8740242d1688072bd9b444cc106a5b2370ccad86','run':'41036228871','owner_append':{'destination':OWNER,'prepared_wrapper':'proposed/'+OWNER,'append_file':'owner-append.tex','preimage_sha256':sha(gb(CURRENT,OWNER)),'preimage_bytes':len(gb(CURRENT,OWNER)),'append_sha256':sha((P/'owner-append.tex').read_bytes()),'new_wrapper_sha256':sha((P/'proposed'/OWNER).read_bytes()),'old_entire_wrapper_is_exact_prefix':True},'files':files,'no_main_include_change':True,'new_results_leaf':'report/results/discopt-im02-41036228871.tex','new_data_root':D,'protected_local_inventory':{'path':'custody/preserved-worktree.json','sha256':sha((P/'custody/preserved-worktree.json').read_bytes()),'count':476,'published_git_claim':False},'preserve':['Every 5ca tracked path/blob except the explicit additive owner section','Every current custody-followup path/blob','All accepted R1 evidence and old actual report versions','Pending book R2 and its open gates','Matrix, ledger, tranche, 22/43/13/30 measured counts, admission registries and source-history advice'],'forbidden_changes':['solver/index/PR/workflow/default/baseline/tag','reviewed admission descriptor or pin','measurement admission or advice','shared PDF before ROOT actual application gate'],'remaining_root_gates':['ROOT inspection and exact additive actual report application','Full actual report build, transitive input/PDF text and visual readback and two fresh whole actual-integration reviews','Two subsequent fresh independent official DATA reviews including gpt-6.1-sol','ROOT performance judgment'],'actual_integration_reviews':'NOT_STARTED','official_DATA_reviews':'NOT_STARTED','ROOT_performance_judgment':'NOT_STARTED','independent_review_claimed':False}
jw('application-manifest.json',application)
# An exhaustive packet seal has explicit self-reference exclusions.
exclude={'packet-manifest.json','receipt.json','verification-final.json'}
payload=[]
for p in sorted(P.rglob('*')):
 if p.is_file() and p.relative_to(P).as_posix() not in exclude:
  b=p.read_bytes();payload.append({'path':p.relative_to(P).as_posix(),'bytes':len(b),'sha256':sha(b)})
jw('packet-manifest.json',{'schema':1,'status':'READY_FOR_ROOT_INSPECTION_UNACCEPTED','files':payload,'excluded_to_avoid_self_reference':sorted(exclude),'all_build_attempts_retained':True,'all_preparation_payloads_mapped':109,'canonical_originals':5,'original_science_base':SCI,'current_additive_publication':CURRENT})
receipt={'schema':1,'author':'/root/im02_unaccepted_results_proposal','worked_alone':True,'children':0,'status':'ready_for_root_inspection','packet_manifest':{'path':'packet-manifest.json','sha256':sha((P/'packet-manifest.json').read_bytes()),'files':len(payload)},'application_manifest':{'path':'application-manifest.json','sha256':sha((P/'application-manifest.json').read_bytes()),'planned_report_paths':len(files)},'PDF':readback['PDF'],'source_hashes':{rel:sha((P/rel).read_bytes()) for rel in ['proposed/'+OWNER,'proposed/report/results/discopt-im02-41036228871.tex','proposed/'+D+'/provenance/copy-omission-manifest.json','proposed/'+D+'/provenance/published-dependencies.json.gz','proposed/'+D+'/provenance/measured-source-references.json','inputs-check.json','build-inputs.json','readback.json','protected-preimages.json','current-publication.json']},'preparation':{'manifest_sha256':'c9489878ede6d6e2230556ecf49bccf0150de10f56a163fceacd87258e0768e8','all109_payloads_verified':True,'all_five_originals_unchanged':True},'preservation':{'pilot_entries':415,'IM02_theory_entries':417,'published_dependency_references':647,'current_local_protected':476,'current_local_custody_sha256':'3e41cc6798fb5f9970b4dccfaea487fcbafc6f8645e7f2211e57d137f75cd9c4','science_commit':SCI,'current_publication_commit':CURRENT,'current_custody_closeout_sha256':close_ref['sha256'],'historical_snapshot_not_misrepresented_as_current':True},'results':{'full1609':True,'prospective103':True,'static_context36':True,'directional_quality_union':239,'rows_with_any_adverse_quality_change':212,'uncapped_wall_increases_over5':20,'borderline_losses':2,'gains':0,'strict_protocol_slowdowns':0,'computed_protocol_default':'OFF_ARITHMETIC_ONLY'},'authority':{'official_DATA_vote':False,'measurement_admission':False,'ROOT_performance_judgment':False,'actual_integration_review':False,'accepted_recommendation':False,'server_activation_attribution':False,'independent_review_claimed':False,'new_production_variant':False},'remaining_root_gates':application['remaining_root_gates'],'writes_confined_to':str(P),'prohibited_actions_performed':{'shared_report_or_PDF_edit':0,'index_solver_PR_workflow_tag_default_edit':0,'native_solver_test_build_run':0,'remote_action':0,'rerun':0,'watch_poll':0},'verification_command':'PYTHONDONTWRITEBYTECODE=1 python3 scripts/verify.py'}
jw('receipt.json',receipt)
print(json.dumps({'status':receipt['status'],'planned_report_paths':len(files),'packet_files':len(payload),'packet_manifest_sha256':receipt['packet_manifest']['sha256'],'application_manifest_sha256':receipt['application_manifest']['sha256'],'PDF':receipt['PDF'],'results_leaf_sha256':receipt['source_hashes']['proposed/report/results/discopt-im02-41036228871.tex']}))
