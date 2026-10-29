#!/usr/bin/env python3
"""One bounded qualified-aliases assembly check; no source, proof or DATA replay."""
import collections,csv,hashlib,importlib.util,io,json,re,subprocess,sys
from pathlib import Path
sys.dont_write_bytecode=True
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report'
Q=R/'data/topic-restructure/discopt-binary-aliases-qualified-review'
O=Path('/home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/owner-qualified-composition-3f2dd349-v1/checks')
P='3f2dd34986200be88977a7d81ecd1ddb7ab970e6'
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_text())
def gb(p):return subprocess.check_output(['git','show',P+':'+p],cwd=W)
manifest=load(Q/'manifest-v2.json');app=load(Q/'owner-application.json')
assert sha((Q/'manifest-v2.json').read_bytes())=='25059efbdaebdb6baaeaf5088c836422a03fed19962efc12cfe28e5bce298185'
assert manifest['parent']==app['parent']==P and manifest['target_count']==len(app['targets'])==13
for t in manifest['targets']:
 p=t['target'];assert sha((W/p).read_bytes())==t['after_sha256'],p
 if not t['new_file']:assert sha(gb(p))==t['before_sha256'],p
 frozen=Q/'approved-after-v2'/p
 if not frozen.exists():frozen=Q/'approved-after-v1'/p
 assert sha(frozen.read_bytes())==t['after_sha256'],p
peers={}
for n in ['boundedmetadata-peer-v1.json','bounded-owner-delta-peer-v1.json','reviewed-source-packet/focused-tex-review.json','reviewed-source-packet/static-transcription-check.json']:
 d=load(Q/n);assert str(d.get('status',d.get('result',d.get('verdict','')))).startswith('PASS'),n;peers[n]=sha((Q/n).read_bytes())
sp=importlib.util.spec_from_file_location('tc',R/'tools/check_topic_report.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
new={n:m.include_graph(R,n+'.tex') for n in ['main','heuristics']};items=[]
for line in subprocess.check_output(['git','ls-tree','-r',P,'report'],cwd=W).decode().splitlines():
 info,p=line.split('\t',1)
 if p.endswith('.tex'):items.append((p,info.split()[2]))
batch=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],input=''.join(h+'\n' for _,h in items).encode(),cwd=W));texts={};oldbytes={}
for p,h in items:
 hdr=batch.readline().decode().split();assert hdr[0]==h;b=batch.read(int(hdr[2]));assert batch.read(1)==b'\n';texts[p[7:]]=m.uncomment(b.decode());oldbytes[p]=b
def graph(entry):
 paths=[];labels=collections.Counter();refs=set()
 def walk(n,stack=()):
  assert n in texts and n not in stack;paths.append(n);t=texts[n];labels.update(re.findall(r'\\label\s*\{([^}]+)\}',t));refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}',t));refs.update(re.findall(r'\\hyperref\s*\[([^]]+)\]',t))
  for p in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}',t):walk(p if Path(p).suffix else p+'.tex',(*stack,n))
 walk(entry);assert all(v==1 for v in labels.values()) and refs<=labels.keys();return {'paths':paths,'labels':labels,'refs':refs}
old={n:graph(n+'.tex') for n in new};assert len(old['main']['labels'])==644
assert old['main']['labels'].keys()<=new['main']['labels'].keys() and old['main']['refs']<=new['main']['references']
oldpaths=set(old['main']['paths']);newpaths={str(p.relative_to(R)) for p in new['main']['visited']}
assert oldpaths<=newpaths
assert newpaths-oldpaths=={'features/discopt-binary-aliases.tex','results/discopt-binary-aliases.tex','provenance/discopt-binary-aliases.tex'}
for p in new['main']['visited']:assert new['main']['counts'][p]==1,p
assert old['heuristics']['paths']==[str(p.relative_to(R)) for p in new['heuristics']['visited']]
assert old['heuristics']['labels']==new['heuristics']['labels'] and old['heuristics']['refs']==new['heuristics']['references']
for p in new['heuristics']['visited']:assert p.read_bytes()==gb(str(p.relative_to(W)))
for p,h in manifest['protected_scientific_artifacts'].items():assert sha((W/p).read_bytes())==h and (W/p).read_bytes()==gb(p),p
# Old SCIP implementation, metrics and provenance are literal; shared theory only expands reviewed material.
scip_aliases=['report/features/scip-binary-aliases.tex','report/results/scip-binary-aliases.tex','report/provenance/scip-binary-aliases.tex']
for p in scip_aliases:assert (W/p).read_bytes()==gb(p),p
oldtheory=gb('report/topics/theory/binary-aliases.tex').decode();newtheory=(R/'topics/theory/binary-aliases.tex').read_text()
displays=re.findall(r'\\\[.*?\\\]|\\begin\{(?:equation|align|gather)\*?\}.*?\\end\{(?:equation|align|gather)\*?\}',oldtheory,re.S);pos=0
for display in displays:
 at=newtheory.find(display,pos);assert at>=0,'old SCIP display changed';pos=at+len(display)
archive=manifest['predecessor_diagnostics_verbatim_archive'];assert sha(archive['text'].encode())==archive['sha256']
assert (W/archive['to']).read_text().count(archive['text'])==1 and archive['text'] not in (W/archive['from']).read_text()
portable=load(Q/'portable-evidence-map-v2.json');E=R/'data/discopt-binary-aliases/local/qualified-source-afc3234c';retained=load(E/'retained-input-map.json');assert len(portable)==len(retained)==80
assert load(E/'original-portable-input-map.json')==portable
for a,b in zip(portable,retained):
 assert {k:b[k] for k in a}==a
 path=(W/b['retained_report_path']).resolve();assert path.is_relative_to(E.resolve()) and sha(path.read_bytes())==a['sha256'],path
# Match already-existing OFF command/output custody only; do not execute or reclassify it.
raw=load(E/'external-off-receipt-v1.json');assert len(raw['commands'])==20
assert sha((E/'external-off-check-v1.py').read_bytes())==raw['script_sha256']==manifest['portable_OFF_roles']['raw_generator_sha256']
assert sha((E/'external-off-check.py').read_bytes())==manifest['portable_OFF_roles']['current_qualified_check_sha256']
assert sha((E/'external-off-receipt-v1.json').read_bytes())==manifest['portable_OFF_roles']['raw_receipt_sha256']
for command in raw['commands']:
 assert (E/Path(command['result_file']).name).is_file()
hand=load(E/'qualified-handoff.json');native=hand['exact_options_native_command']
assert sha((E/Path(native['path']).name).read_bytes())==native['sha256']==manifest['portable_OFF_roles']['native_command_script_sha256']
assert hand['candidate']=='afc3234cb8615c9b0d3f06a936f331dda359a23e' and hand['default_enabled'] is False
source=load(R/'data/campaign-execution/current-source-chapters.json');oldsource=json.loads(gb('report/data/campaign-execution/current-source-chapters.json'))
assert len(source['features'])==len(oldsource['features'])==43
bindings=[]
for f in source['features']:
 for k in ['chapter','implementation','theory','results','discussion','provenance']:
  if k in f and k+'_sha256' in f:
   assert sha((W/f[k]).read_bytes())==f[k+'_sha256'],f[k];bindings.append({'path':f[k],'sha256':f[k+'_sha256']})
assert len(bindings)==257
candidates=source['qualified_unmeasured_implementations'];assert len(candidates)==1
candidate=candidates[0];assert candidate['feature']=='discopt-binary-aliases' and candidate['source_qualified'] is True and candidate['measured'] is False and candidate['accepted_recommendation'] is None and candidate['default_enabled'] is False
assert candidate['candidate']==hand['candidate'] and candidate['comparison_run']==40957509506
candidate_bindings=[]
for k in ['chapter','implementation','theory','results','discussion','provenance']:
 assert sha((W/candidate[k]).read_bytes())==candidate[k+'_sha256'];candidate_bindings.append({'path':candidate[k],'sha256':candidate[k+'_sha256']})
assert source['qualified_solver_implementations_including_unmeasured']==43 and source['measured_solver_implementations']==42
assert source['mathematical_contracts_including_qualified_unmeasured']==66 and source['existing_mathematical_contracts_preserved']==65
assert source['current_qualified_HEAD_performance_pending'] and 'discopt-binary-aliases' in str(source['current_qualified_HEAD_performance_pending'])
assert source['remaining_executions']==source['remaining_performance_judgments']==1 and source['remaining_controls']==source['remaining_development_ports']==0
assert 'historical_pre_qualified_aliases_status' in source
# Existing 65 contracts:64 files literal plus the reviewed shared-theory expansion preserving every original display.
methods={f[k] for f in source['features'] if f.get('document')=='main' for k in ['implementation','theory']};assert len(methods)==65
for p in methods-{'report/topics/theory/binary-aliases.tex'}:assert (W/p).read_bytes()==gb(p),p
assert len(methods|{candidate['implementation']})==66
for p in (R/'baselines/repairs').glob('*.tex'):assert p.read_bytes()==gb(str(p.relative_to(W)))
for p in ['report/tools/analyze_run.py','report/tools/decision_impact_table.py','report/tools/check_topic_report.py']:assert (W/p).read_bytes()==gb(p)
assert len(load(R/'data/campaign-decisions/measured-decisions.json'))==60 and len(list(csv.DictReader(io.StringIO((R/'decisions.csv').read_text()))))==68
for p,h in app['coordinator_preexisting_dirty_bytes'].items():assert sha((W/p).read_bytes())==h
# No old frozen data was changed; metadata-only application paths and already-dirty declarations are declared exceptions.
changed=subprocess.check_output(['git','diff','--name-only','--diff-filter=MD',P,'--','report/data'],cwd=W).decode().splitlines();allowed=set(app['coordinator_preexisting_dirty_bytes'])|{'report/data/campaign-execution/current-source-chapters.json','report/data/campaign-execution/checkpoint-validation.json'}
assert set(changed)<=allowed,sorted(set(changed)-allowed)
counts={n:{'reachable_tex':len(g['visited']),'labels':len(g['labels']),'reference_targets':len(g['references'])} for n,g in new.items()}
result={'result':'PASS','scope':'One bounded graph/navigation, exact reviewed13target, frozen-content and qualified-unmeasured metadata conservation check. Existing source/math/test/OFF qualifications and peer reviews carried; no source, proof, test, numerical, raw classification, metrics, build or remote replay. No performance or readiness approval.','parent_commit':P,'manifest_sha256':sha((Q/'manifest-v2.json').read_bytes()),'owner_application_sha256':sha((Q/'owner-application.json').read_bytes()),'carried_peers':peers,'documents':counts,'all_original644_labels_and_all_inputs_retained':True,'new_labels':sorted(set(new['main']['labels'])-set(old['main']['labels'])),'only_three_new_include_routes_once':sorted(newpaths-oldpaths),'archive_graph_bytes_literal':True,'old_SCIP_implementation_metric_provenance_bytes_literal':scip_aliases,'old_shared_SCIP_display_blocks_exact_ordered_subsequence':len(displays),'existing_contracts_preserved':65,'literal_existing_contract_files':64,'reviewed_shared_theory_expansion':1,'additional_qualified_contract':1,'contracts_total':66,'main_qualified_implementations':43,'main_measured_implementations':42,'current_advice':{'on':14,'off':28},'master60_ledger68_topicmap_impact_literal_parent':True,'existing_source_content_bindings':bindings,'additional_candidate_content_bindings':candidate_bindings,'total_content_bindings_checked':263,'source_map_sha256':sha((R/'data/campaign-execution/current-source-chapters.json').read_bytes()),'qualification_portable_files_hash_checked':80,'OFF_raw_command_records_and_output_files_present':20,'OFF_raw_generator_current_checker_and_native_command_roles_distinct_and_hash_bound':True,'predecessor_diagnostics_verbatim_once_in_provenance':True,'candidate_qualified_unmeasured_no_advice_default_off':True,'current_metadata_one_pending_execution_and_judgment_history_preserved':True,'main_pdf_sha256':sha((R/'main.pdf').read_bytes()),'main_pdf_pages_reported_by_owner':831,'open_findings':[]}
(O/'review.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'result':'PASS','documents':counts,'review_sha256':sha((O/'review.json').read_bytes()),'new_labels':result['new_labels'],'qualification_files':80,'bindings':263,'main_pdf_sha256':result['main_pdf_sha256']}))
