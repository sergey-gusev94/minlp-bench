from pathlib import Path
import hashlib,json,re,subprocess
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';P=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-current-ab5-concave')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
a=P/'owner-graph/review.json';assert sha(a)=='3ff7eed512a5aee345d7fc4e185a20a8a42a0951746ca628f6646c6c388f5e4a';old=json.loads(a.read_text())
side=P/'owner-graph/metadata-prefix-sidecheck.json';assert sha(side)=='adf6687c4d2bc062a66b7cff89890ac1023936f48d6c04087cc695b8005df677';prefix=json.loads(side.read_text())
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=W).decode().strip()==old['parent_commit']
Q=R/'data/topic-restructure/current-ab5-concave-review';delta_paths=[Q/'result-caption-delta.json',Q/'owner-scope-delta.json'];deltas=[json.loads(p.read_text()) for p in delta_paths]
current={p:sha(W/p) for p in old['main_files_sha256']};actual={p for p in current if current[p]!=old['main_files_sha256'][p]};assert actual=={d['path'] for d in deltas}
nav=lambda t:re.findall(r'\\(?:input|include|label|ref|pageref|eqref|autoref)\s*\{[^}]*\}|\\hyperref\s*\[[^]]*\]', '\n'.join(re.split(r'(?<!\\)%',l,maxsplit=1)[0] for l in t.splitlines()))
changes=[]
for d in deltas:
 after=(W/d['path']).read_text();before=after;assert hashlib.sha256(after.encode()).hexdigest()==d['after_sha256']
 for x in reversed(d['replacements']):
  assert before.count(x['after'])==1;before=before.replace(x['after'],x['before'])
 assert hashlib.sha256(before.encode()).hexdigest()==d['before_sha256']==old['main_files_sha256'][d['path']]
 assert nav(after)==nav(before)
 changes.append({'path':d['path'],'before_sha256':d['before_sha256'],'after_sha256':d['after_sha256'],'exact_reversal':True,'navigation_tokens_unchanged':True})
assert sha(Q/'implementation-metadata-delta.json')==old['implementation_metadata_deltas_sha256']
assert sha(R/'data/campaign-execution/topic-map.json')==old['topic_map_sha256']
for p,h in old['unchanged_tools_sha256'].items():assert sha(W/p)==h
for rel,k in [('data/campaign-decisions/measured-decisions.json','master'),('decisions.csv','ledger')]:assert sha(R/rel)==prefix['inputs_sha256'][k]
assert sha(R/'main.pdf')=='8a831519c77586fcf930a240b083274668953dd71857ca77d244bb0ab4961127'
out={'result':'PASS','scope':'Final exact-byte/navigation-token rebind only. No graph traversal/source/math/raw/numerical/test/build/remote replay or new operations gate. Initial graph and metadata sidecheck preserved.','parent_commit':old['parent_commit'],'prior_graph_receipt_sha256':sha(a),'prior_metadata_prefix_sidecheck_sha256':sha(side),'documents':old['documents'],'changes':changes,'changed_reachable_paths':2,'unchanged_reachable_hashes':len(current)-2,'all507_input_paths_and498_labels_preserved':True,'method_archive_baseline_scope':'Inherited 64 literal+one exact metadata reversal, seven repair fragments and unchanged archive checks; neither final changed path is a method or evidence output.','topic_map_protocol_calculator_selector_graph_checker_unchanged':True,'master_and_ledger_sidecheck_inputs_unchanged':True,'caption_finding_resolved':True,'current_source_map_sha256':sha(R/'data/campaign-execution/current-source-chapters.json'),'delta_sha256':{str(p.relative_to(W)):sha(p) for p in delta_paths},'main_pdf_sha256':sha(R/'main.pdf'),'main_pdf_pages_reported_by_owner':664,'main_files_sha256':current}
f=P/'owner-graph-v2/review.json';f.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out['documents']));print('RECEIPT',sha(f))
