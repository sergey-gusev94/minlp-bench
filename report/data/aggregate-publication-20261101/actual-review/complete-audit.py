from common import *
c=J(A/'CUSTODY.json')
for key in ['external_dependency_map','captured_input_map']:
 e=c[key];checkbound(e['path'],e)
 x=J(e['path']);assert len(x)==e['entries']
 symlinks=[]
 for v in x:
  q=Path(v['path']) if key=='external_dependency_map' else Path(e['path']).parent/v['copy']
  if q.is_symlink():symlinks.append({'path':str(q),'target':os.readlink(q),'resolved':str(q.resolve())})
  checkbound(q,v)
 W(key+'-verification.json',{'verified':len(x),'symlinks':symlinks,'moving_original_context':'Captured historical copies bound; no assertion of unchanged moving source paths'})
passes=[]
for num in [1,2,3]:
 d=P/f'final-main-build-02/pass-{num:02d}';state=J(d/'retained-input-state.json')
 assert num!=1 or not state
 for name,h in state.items():
  # A pass consumes its retained input then overwrites generated aux files.
  assert digest(read(d.parent/f'pass-{num-1:02d}'/name))==h,(num,name)
 logs=read(d/'main.log').decode(errors='replace')
 assert re.search(r'Output written on .*main.pdf \(2175 pages',logs)
 passes.append({'pass':num,'input_files':len(state),'pdf_sha256':digest(read(d/'main.pdf')),'log_sha256':digest(logs.encode())})
W('build-state-proof.json',{'passes':passes,'retention':'All original pass input manifests and generated outputs retained; incoming state equals preceding pass output','diagnostic_correction':'audit-01 compared consumed incoming aux hashes with same-pass regenerated output and failed. The corrected check compares the retained incoming hashes with the preceding pass; no build/input changed.'})
g=J(P/'final-main-build-02/final-graph.json');app=J(A/'APPLICATION.json')
constructs=[]
for n in g['paths']:
 for line in read(R/n).decode().splitlines():
  s=re.sub(r'(?<!\\)%[^\n]*','',line)
  if re.search(r'\\(?:includeonly|if[a-zA-Z@]*|else|fi|newcommand|renewcommand|def|let)\b',s):constructs.append({'path':n,'text':s})
W('source-guard-proof.json',{'prior_reader':'audit.py passed all authority/manifests/payload/preimage/include/preamble/label/source assertions before its final incoming-aux diagnostic failure','aggregate_manifest_members':205,'seven_original_manifests':[e['members_verified'] for e in c['verified_manifests']],'payloads_exact_in_private_postimages_and_R':14,'source_paths':len(g['paths']),'unique_source_paths':len(set(g['paths'])),'new_aggregate_labels':app['labels']['new_named_labels'],'duplicates_actual_FAIL':g['duplicates'],'macro_condition_constructs':constructs,'source_bindings':len(J(P/'final-main-build-02/source-bindings.json')),'original_final_narrative_exact':True,'main_narrow_edits_exact':True})
# Fresh current validator and real current loader only; retained programs remain data.
z=cmd('current-real-loader',[sys.executable,'-B','-c',"import sys,json;from pathlib import Path;sys.path.insert(0,'report/tools');from measured_extension import load_campaign;c=load_campaign(Path('report').resolve());print(json.dumps({k:c[k] for k in ['matrix','ledger','current_sources','current_decisions','baseline_events']},indent=2))"])
assert z.returncode==0
loaded=json.loads(z.stdout);assert loaded==J(P/'commands/final-real-loader/stdout')==J(P/'commands/ninth-real-loader/stdout')
assert [len(loaded['matrix']),len(loaded['ledger']),len(loaded['current_sources']),loaded['baseline_events']]==[78,91,51,2]
z=cmd('fresh-table',[sys.executable,'-B','report/tools/decision_impact_table.py','report/data/campaign-decisions/measured-decisions.json','--topic-map','report/data/campaign-execution/topic-map.json','--document','main','--out',str(O/'fresh-table.tex')]);assert z.returncode==0
fresh=read(O/'fresh-table.tex');overview=read(R/'report/features/generated/decision-impact.tex');final=read(R/'report/features/generated/decision-impact-final.tex')
assert fresh==overview
assert final==fresh.replace(b'tab:decision-impact-measured',b'tab:decision-impact-measured-final')
mapdata=J(R/'report/data/campaign-execution/topic-map.json');mainids={x['id'] for t in mapdata['topics'] if t['document']=='main' for x in t['features']}
selected=[x for k,x in loaded['current_decisions'].items() if k in mainids]
counts=collections.Counter((x['solver'],x['accepted_recommendation']) for x in selected)
assert len(selected)==47 and sum(x['accepted_recommendation']=='on' for x in selected)==10
W('loader-table-proof.json',{'counts':[78,91,51,2],'equals_ninth_projection':True,'table_equals_real_generation':True,'final_table_only_label_diff':True,'selected':len(selected),'main_counts':{str(k):v for k,v in counts.items()}})
print('complete custody/build/loader/table checks',len(selected),dict(counts))
