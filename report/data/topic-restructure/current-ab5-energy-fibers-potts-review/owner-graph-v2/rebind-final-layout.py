from pathlib import Path
import hashlib,json,re,subprocess
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report'
P=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-current-ab5-energy-fibers-potts')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
old_path=P/'owner-graph/review.json';assert sha(old_path)=='cca7204f9389ccb87fb594369272a3795de6f6bf74baa888c54dcea4781481f6'
old=json.loads(old_path.read_text());assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=W).decode().strip()==old['parent_commit']
side=P/'owner-graph/metadata-prefix-sidecheck.json';assert sha(side)=='fa00a9fbc55566d0ff399b8b0898a78b9366778bd002affd23fe28998b417e14'
q=R/'data/topic-restructure/current-ab5-energy-fibers-potts-review';layout=q/'owner-layout-deltas.json';changes=json.loads(layout.read_text())['changes'];assert len(changes)==11
changed_paths=set(x['path'] for x in changes);assert len(changed_paths)==6
current={p:sha(W/p) for p in old['main_files_sha256']}
actual_changed={p for p in current if current[p]!=old['main_files_sha256'][p]};assert actual_changed==changed_paths
nav=lambda t:re.findall(r'\\(?:input|include|label|ref|pageref|eqref|autoref)\s*\{[^}]*\}|\\hyperref\s*\[[^]]*\]', '\n'.join(re.split(r'(?<!\\)%',l,maxsplit=1)[0] for l in t.splitlines()))
proof=[]
for p in sorted(changed_paths):
 after=(W/p).read_text();before=after
 for x in reversed(changes):
  if x['path']==p:
   assert before.count(x['after'])==1,(p,x['after'],before.count(x['after']))
   before=before.replace(x['after'],x['before'])
 assert hashlib.sha256(before.encode()).hexdigest()==old['main_files_sha256'][p],p
 assert nav(after)==nav(before),p
 proof.append({'path':p,'before_sha256':old['main_files_sha256'][p],'after_sha256':current[p],'exact_reversal':True,'navigation_tokens_unchanged':True})
assert sha(q/'implementation-metadata-deltas.json')==old['implementation_metadata_deltas_sha256']
assert sha(R/'data/campaign-execution/topic-map.json')==old['topic_map_sha256']
for p,h in old['unchanged_tools_sha256'].items():assert sha(W/p)==h
prefix=json.loads(side.read_text())
for rel,k in [('data/campaign-decisions/measured-decisions.json','master'),('decisions.csv','ledger')]:assert sha(R/rel)==prefix['inputs_sha256'][k]
assert sha(R/'main.pdf')=='5cfa94472041bb51f5a8869d32f2c866bc126d972faffd0b02c7d89719b64b31'
out={'result':'PASS','scope':'Exact-byte final layout and navigation-token rebind only; no graph traversal, source/math/raw/numerical/tests/build/remote replay. Initial graph and prefix receipts preserved.','parent_commit':old['parent_commit'],'prior_graph_receipt_sha256':sha(old_path),'prior_prefix_sidecheck_sha256':sha(side),'documents':old['documents'],'recorded_layout_changes':11,'changed_reachable_paths':6,'all460_reachable_paths_retained':True,'navigation_tokens_of_all_changed_files_unchanged':True,'unchanged_reachable_file_hashes':len(current)-6,'all65_method_contracts_preserved':'Inherited 62 literal + 3 reversible metadata checks; all six final layout changes are evidence files, no methods changed.','archive_graph_and_seven_baseline_fragments':'Prior exact graph/byte check retained; final changes are only the six recorded reachable evidence files.','calculator_selector_and_graph_checker_hashes_unchanged':True,'topic_map_unchanged':True,'master_and_ledger_prefix_sidecheck_inputs_unchanged':True,'layout_delta_sha256':sha(layout),'current_source_map_sha256':sha(R/'data/campaign-execution/current-source-chapters.json'),'main_pdf_sha256':sha(R/'main.pdf'),'main_pdf_pages':592,'changes':proof,'main_files_sha256':current}
f=P/'owner-graph-v2/review.json';f.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out['documents']));print('RECEIPT',sha(f))
