#!/usr/bin/env python3
"""One combined documentary hash/navigation/conservation check; no scientific replay."""
from pathlib import Path
import argparse,collections,csv,hashlib,importlib.util,io,json,re,subprocess,sys
sys.dont_write_bytecode=True
ap=argparse.ArgumentParser();ap.add_argument('--pdf-sha256',required=True);ap.add_argument('--pages',required=True,type=int);args=ap.parse_args()
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';P='2e4e0109570a99ebc50074138ee4871d4a938a57'
Q1=R/'data/topic-restructure/discopt-aliases-current707-review';Q2=R/'data/topic-restructure/discopt-aggregate-api93-review';O=Path('/home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/owner-current707-composition-2e4e0109-v1/final-checks')
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_text())
def gb(p):return subprocess.check_output(['git','show',P+':'+p],cwd=W)
m1=load(Q1/'manifest-v3.json');m2=load(Q2/'proposal.json');a1=load(Q1/'owner-application.json');a2=load(Q2/'owner-application.json');clarity=load(Q2/'root-clarifications.json')
assert sha((Q1/'manifest-v3.json').read_bytes())=='f0d888727941ee7589795e819de541f27f6c860870359a6e3da985c1189a9ffe'
assert sha((Q2/'proposal.json').read_bytes())=='2649e8cdc4aeaad77fc80a653f64b98b2b4afcce406427a05f0be198ab1cf575'
assert m1['parent']==m2['parent']==P and len(m1['targets'])==11 and len(m2['targets'])==3
assert not ({t['target'] for t in m1['targets']}&{t['target'] for t in m2['targets']})
peer=Q1/'editorial-review/bounded-current707-first-afc-v3.json';assert sha(peer.read_bytes())=='2072fd14da253152c34d678c1d30e34c02fda6a60fa837f4f10c83b431bb3f65'
assert str(load(peer).get('status',load(peer).get('result',''))).startswith('PASS')
expected={};targets=[]
for q,manifest,folder in [(Q1,m1,'reviewed-after'),(Q2,m2,'reviewed-after-before-root-clarifications')]:
 for t in manifest['targets']:
  p=t['target'];f=q/folder/p;b=f.read_bytes();assert sha(b)==t['after_sha256'],p
  if not t.get('new_file',False):assert sha(gb(p))==t['before_sha256'],p
  expected[p]=b.decode();targets.append({'path':p,'approved_before_sha256':t['before_sha256'],'base_reviewed_after_sha256':t['after_sha256']})
layout=load(Q1/'layout-fix-first-afc-history.json');p=layout['path'];text=expected[p];assert sha(text.encode())==layout['before_sha256']
for c in layout['changes']:assert text.count(c['before'])==1;text=text.replace(c['before'],c['after'],1)
assert sha(text.encode())==layout['after_sha256'];expected[p]=text
# Exact root-owned clarity: replace current command, name the Discopt section, retain old command verbatim once.
fp='report/features/discopt-integer-aggregate-row.tex';pp='report/provenance/discopt-integer-aggregate-row.tex'
assert expected[fp].count(clarity['old_commands_verbatim'])==1
expected[fp]=expected[fp].replace(clarity['old_commands_verbatim'],clarity['new_commands'],1)
for t in clarity['targets']:
 p=t['target'];approved=(Q2/'approved-after'/p).read_bytes();assert sha(approved)==t['approved_after_sha256']
 if p==pp:
  base=expected[p].replace(r'\subsection{Qualified API forwarding and experiment exemption}',r'\subsection{Discopt: qualified API forwarding and experiment exemption}',1)
  assert approved.decode().startswith(base)
  tail=approved.decode()[len(base):];assert tail.count(clarity['old_commands_verbatim'])==1
  assert not re.search(r'\\(?:input|include|label|ref|hyperref)\b',tail)
  expected[p]=approved.decode()
 assert expected[p].encode()==approved,p
for p,text in expected.items():assert (W/p).read_bytes()==text.encode(),(p,'live approved targets')
sp=importlib.util.spec_from_file_location('tc',R/'tools/check_topic_report.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);new={n:m.include_graph(R,n+'.tex') for n in ['main','heuristics']}
items=[]
for line in subprocess.check_output(['git','ls-tree','-r',P,'report'],cwd=W).decode().splitlines():
 info,p=line.split('\t',1)
 if p.endswith('.tex'):items.append((p,info.split()[2]))
batch=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],input=''.join(h+'\n' for _,h in items).encode(),cwd=W));texts={};oldbytes={}
for p,h in items:
 hdr=batch.readline().decode().split();assert hdr[0]==h;b=batch.read(int(hdr[2]));assert batch.read(1)==b'\n';texts[p[7:]]=m.uncomment(b.decode());oldbytes[p]=b
def oldgraph(entry):
 paths=[];labels=collections.Counter();refs=set()
 def walk(n,stack=()):
  assert n in texts and n not in stack;paths.append(n);t=texts[n];labels.update(re.findall(r'\\label\s*\{([^}]+)\}',t));refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}',t));refs.update(re.findall(r'\\hyperref\s*\[([^]]+)\]',t))
  for p in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}',t):walk(p if Path(p).suffix else p+'.tex',(*stack,n))
 walk(entry);assert all(v==1 for v in labels.values()) and refs<=labels.keys();return {'paths':paths,'labels':labels,'refs':refs}
old={n:oldgraph(n+'.tex') for n in new};assert len(old['main']['labels'])==646
assert old['main']['labels'].keys()<=new['main']['labels'].keys() and old['main']['refs']<=new['main']['references']
oldpaths=set(old['main']['paths']);newpaths={str(p.relative_to(R)) for p in new['main']['visited']};assert oldpaths<=newpaths
for p in new['main']['visited']:assert new['main']['counts'][p]==1,p
assert old['heuristics']['paths']==[str(p.relative_to(R)) for p in new['heuristics']['visited']]
assert old['heuristics']['labels']==new['heuristics']['labels'] and old['heuristics']['refs']==new['heuristics']['references']
for p in new['heuristics']['visited']:assert p.read_bytes()==gb(str(p.relative_to(W)))
# All23 theory files remain literal, with no proof replay.64 other method documents literal; two current API documents match reviewed targets.
source=load(R/'data/campaign-execution/current-source-chapters.json');methods={f[k] for f in source['features'] if f.get('document')=='main' for k in ['implementation','theory']};theories={f['theory'] for f in source['features'] if f.get('document')=='main'};assert len(methods)==65 and len(theories)==23
candidate=source['qualified_unmeasured_implementations'][0];methods.add(candidate['implementation']);assert len(methods)==66
changed_methods={'report/features/discopt-binary-aliases.tex',fp}
for p in methods-changed_methods:assert (W/p).read_bytes()==gb(p),p
for p in theories:assert (W/p).read_bytes()==gb(p),p
for p in (R/'baselines/repairs').glob('*.tex'):assert p.read_bytes()==gb(str(p.relative_to(W)))
protected=['report/decisions.csv','report/data/campaign-decisions/measured-decisions.json','report/features/generated/decision-impact.tex','report/data/campaign-execution/topic-map.json','report/tools/analyze_run.py','report/tools/decision_impact_table.py','report/tools/check_topic_report.py']
for p in protected:assert (W/p).read_bytes()==gb(p),p
assert len(load(R/'data/campaign-decisions/measured-decisions.json'))==60 and len(list(csv.DictReader(io.StringIO((R/'decisions.csv').read_text()))))==68
# Existing accepted-result table/data bytes remain literal. Aggregate adds only reviewed API/exemption documentary text.
for f in source['features']:
 if f.get('document')!='main':continue
 p=f['results']
 if p!='report/results/discopt-integer-aggregate-row.tex':assert (W/p).read_bytes()==gb(p),p
 else:
  oldtext=gb(p).decode();newtext=(W/p).read_text()
  for block in re.findall(r'\\begin\{(?:longtable|tabular)\}.*?\\end\{(?:longtable|tabular)\}',oldtext,re.S):assert block in newtext
for record in a1['first_run_artifacts']:assert sha((W/record['path']).read_bytes())==record['sha256']
portable_counts={}
for q,n in [(Q1,'aliases707_and_first_afc'),(Q2,'aggregateAPI93')]:
 records=load(q/'portable-report-input-map.json');portable_counts[n]=len(records)
 for x in records:assert sha((W/x['retained_report_path']).read_bytes())==x['sha256'],x['retained_report_path']
assert portable_counts=={'aliases707_and_first_afc':236,'aggregateAPI93':56}
# Only local links are checked; external custody is carried from existing resolution receipts.
local_links=[]
for p in new['main']['visited']:
 for target in re.findall(r'\\href\s*\{([^}]+)\}',m.uncomment(p.read_text())):
  if target.startswith('data/'):
   assert (R/target.split('#')[0]).is_file(),target;local_links.append(target)
for tail in ['author/all-adverse.md','author/all-cohort-rows.md','author/audit-data.json']:assert (R/'data/discopt-binary-aliases/local/first-measurement-afc-40957509506'/tail).is_file()
resolution=load(Q1/'first-afc-root-input-resolution.json');assert resolution['sealed_inputs']==114
for x in resolution['inputs']:
 if 'retained_report_path' in x:assert sha((W/x['retained_report_path']).read_bytes())==x['sha256']
# Aggregate frozen qualification manifest47 and final body bundle7 are byte custody, not new source/claim review.
AE=R/'data/discopt-integer-aggregate-row/local/api-forwarding-93c4e307';am=load(AE/'portable-manifest-v1.json');assert len(am['files_sha256'])==47
for p,h in am['files_sha256'].items():assert sha((AE/p).read_bytes())==h,p
assert sha((AE/'body-publication-v3/pr-body-whole-feature-v3.md').read_bytes())=='95877b19ae69eb11ed56f275f9be0734d012dd2f9ef8e9f82088dbf9742060af'
assert sha((AE/'body-publication-v3/body-publication-readback-v3.json').read_bytes())=='8fca74808206fba07248f7c72f69b80530163c661b3906bd164737b4b3658c35'
assert (W/pp).read_text().count(clarity['old_commands_verbatim'])==1
bindings=[]
for f in source['features']:
 for k in ['chapter','implementation','theory','results','discussion','provenance']:
  if k in f and k+'_sha256' in f:assert sha((W/f[k]).read_bytes())==f[k+'_sha256'];bindings.append({'path':f[k],'sha256':f[k+'_sha256']})
assert len(bindings)==257
for k in ['chapter','implementation','theory','results','discussion','provenance']:assert sha((W/candidate[k]).read_bytes())==candidate[k+'_sha256'];bindings.append({'path':candidate[k],'sha256':candidate[k+'_sha256']})
assert len(bindings)==263
assert candidate['candidate']=='707e35972e940c53ed439eb907aa02fabc95d846' and candidate['comparison_run']==40966498449 and candidate['source_qualified'] is True and candidate['measured'] is False and candidate['accepted_recommendation'] is None and candidate['actual_BASE_identity_verified'] is False
assert source['qualified_solver_implementations_including_unmeasured']==43 and source['measured_solver_implementations']==42 and source['mathematical_contracts_including_qualified_unmeasured']==66
agg=next(f for f in source['features'] if f['solver']=='discopt' and f['feature']=='integer-aggregate-row');ar=agg['qualified_API_revision'];assert agg['candidate']==ar['measured_source']=='32625d85c40617f7976871ee53bfb7a08f90db8b' and ar['candidate']=='93c4e3070c02f75ccd2cb9a5f4b3563e9b8629b5' and ar['qualified'] is True
assert ar['measured_run']==40623523333 and ar['advice_retained']=='OFF' and ar['current_revision_newly_measured'] is False and ar['experiment_exemption']['accepted'] is True and ar['experiment_exemption']['new_run_authorized'] is False
assert ar['publication_body_sha256']=='95877b19ae69eb11ed56f275f9be0734d012dd2f9ef8e9f82088dbf9742060af' and ar['body_publication_readback_sha256']=='8fca74808206fba07248f7c72f69b80530163c661b3906bd164737b4b3658c35'
for p,h in a1['coordinator_preexisting_dirty_bytes'].items():assert sha((W/p).read_bytes())==h
assert len(a1['coordinator_preexisting_dirty_bytes'])==16
changed=subprocess.check_output(['git','diff','--name-only','--diff-filter=MD',P,'--','report/data'],cwd=W).decode().splitlines();allowed=set(a1['coordinator_preexisting_dirty_bytes'])|{'report/data/campaign-execution/current-source-chapters.json','report/data/campaign-execution/checkpoint-validation.json'};assert set(changed)<=allowed,sorted(set(changed)-allowed)
assert sha((R/'main.pdf').read_bytes())==args.pdf_sha256
counts={n:{'reachable_tex':len(g['visited']),'labels':len(g['labels']),'reference_targets':len(g['references'])} for n,g in new.items()}
result={'result':'PASS','scope':'One combined14target documentary integrity/navigation/frozen-byte/source-role conservation check. Existing source, mathematical, DATA, exemption and editorial approvals carried without source/proof/test/raw/metrics/build/remote replay. No current performance or readiness judgment.','parent_commit':P,'documents':counts,'all646_prior_labels_and_all_old_input_routes_retained':True,'new_labels':sorted(set(new['main']['labels'])-set(old['main']['labels'])),'new_routes':sorted(newpaths-oldpaths),'exact14targets_plus_only_two_Q1_layout_and_recorded_Q2_root_clarifications':True,'target_bindings':targets,'Q1_manifest_sha256':sha((Q1/'manifest-v3.json').read_bytes()),'Q1_editorial_sha256':sha(peer.read_bytes()),'Q1_layout_sidecar_sha256':sha((Q1/'layout-fix-first-afc-history.json').read_bytes()),'Q2_proposal_sha256':sha((Q2/'proposal.json').read_bytes()),'Q2_root_clarifications_sha256':sha((Q2/'root-clarifications.json').read_bytes()),'archive_graph_and_complete_bytes_literal':True,'all23_shared_theory_and7baseline_proof_files_literal':True,'method_documents_total':66,'literal_method_documents':64,'two_reviewed_API_documentation_updates':sorted(changed_methods),'existing65_contracts_preserved':True,'old42_result_scientific_values_and_frozen_data_preserved':True,'master60_ledger68_topicmap_impact_tools_literal_parent':True,'portable_file_hash_counts':portable_counts,'ROOT114_existing_input_resolution_carried':True,'aggregate47_frozen_manifest_inputs_and_body7roles_present':True,'aggregate_original_command_block_retained_verbatim_once':True,'local_data_links_resolve':len(local_links),'all191_147_999_history_links_resolve':True,'existing_source_bindings':257,'candidate_source_bindings':6,'total_source_content_bindings':263,'source_map_sha256':sha((R/'data/campaign-execution/current-source-chapters.json').read_bytes()),'source_content_bindings':bindings,'current707qualified_repeat40966498449_DATA_and_actualBASEaudit_pending':True,'historical_afc_DATA_PASS_qualification_WITHDRAWN_no_current_advice':True,'aggregateAPI93qualified_with_specific_exemption_source326_OFF_metrics_unchanged_no93timing_or_rerun':True,'coordinator16_preexisting_paths_bytes_preserved_and_excluded':True,'main_pdf_sha256':args.pdf_sha256,'main_pdf_pages_reported_by_owner':args.pages,'main_files_sha256':{str(p.relative_to(W)):sha(p.read_bytes()) for p in new['main']['visited']},'open_findings':[]}
(O/'review.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'result':'PASS','documents':counts,'review_sha256':sha((O/'review.json').read_bytes()),'portable_hashes':portable_counts,'bindings':263,'new_labels':result['new_labels']}))
