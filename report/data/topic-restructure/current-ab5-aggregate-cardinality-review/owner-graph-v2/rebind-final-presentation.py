from pathlib import Path
import hashlib,json,re,subprocess
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';P=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-current-ab5-aggregate-cardinality')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
a=P/'owner-graph/review.json';assert sha(a)=='45066d5182e4cc0892b4de94a7d671ac5cd2667a5ef798f16061106118b5196f';old=json.loads(a.read_text())
side=P/'owner-graph/metadata-prefix-sidecheck.json';assert sha(side)=='cad02054536fc6419bebfc5f1a490f8e5c8ec7e95f8d62a2173569390e1f7fca';prefix=json.loads(side.read_text())
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=W).decode().strip()==old['parent_commit']
Q=R/'data/topic-restructure/current-ab5-aggregate-cardinality-review';scope_path=Q/'owner-scope-delta.json';scope=json.loads(scope_path.read_text());layout_path=Q/'owner-layout-deltas.json';layout=json.loads(layout_path.read_text())
current={p:sha(W/p) for p in old['main_files_sha256']};changed={p for p in current if current[p]!=old['main_files_sha256'][p]};assert changed=={scope['path']}
after=(W/scope['path']).read_text();before=after;assert hashlib.sha256(after.encode()).hexdigest()==scope['after_sha256']
for x in reversed(scope['replacements']):
 assert before.count(x['after'])==1;before=before.replace(x['after'],x['before'])
assert hashlib.sha256(before.encode()).hexdigest()==scope['before_sha256']==old['main_files_sha256'][scope['path']]
nav=lambda t:re.findall(r'\\(?:input|include|label|ref|pageref|eqref|autoref)\s*\{[^}]*\}|\\hyperref\s*\[[^]]*\]', '\n'.join(re.split(r'(?<!\\)%',l,maxsplit=1)[0] for l in t.splitlines()))
assert nav(after)==nav(before)
assert len(layout['changes'])==1
for x in layout['changes']:
 assert current[x['path']]==old['main_files_sha256'][x['path']];assert (W/x['path']).read_text().count(x['after'])==1
assert sha(Q/'implementation-deltas.json')==old['implementation_metadata_deltas_sha256']
assert sha(R/'data/campaign-execution/topic-map.json')==old['topic_map_sha256']
for p,h in old['unchanged_tools_sha256'].items():assert sha(W/p)==h
for rel,k in [('data/campaign-decisions/measured-decisions.json','master'),('decisions.csv','ledger')]:assert sha(R/rel)==prefix['inputs_sha256'][k]
assert sha(R/'main.pdf')=='055926d8faed4f1a71f0ede9f8f77e94ef378f0d8fd1a676b726deb6df6663bb'
out={'result':'PASS','scope':'Final exact-byte/navigation-token rebind only; no graph traversal or mathematical/source/raw/numerical/test/build/remote replay. No new operations gate.','parent_commit':old['parent_commit'],'prior_graph_receipt_sha256':sha(a),'prior_metadata_prefix_sidecheck_sha256':sha(side),'documents':old['documents'],'changed_reachable_paths':[scope['path']],'unchanged_reachable_hashes':len(current)-1,'scope_delta_reverses_exactly_to_prior_graph_bytes':True,'navigation_tokens_unchanged':True,'aggregate_raggedright_layout_already_captured_by_prior_graph_snapshot':True,'aggregate_provenance_already_captured_by_prior_graph_snapshot':True,'all490_input_paths_and482_labels_preserved':True,'method_and_archive_checks':'Original 63 literal+2 exact reversal bindings, two report-approved aggregate insertion hashes, seven repair fragments and archive checks inherited unchanged; only final changed path is discussion prose.','protocol_calculator_selector_graph_checker_topic_map_unchanged':True,'master_and_ledger_sidecheck_inputs_unchanged':True,'scope_delta_sha256':sha(scope_path),'layout_delta_sha256':sha(layout_path),'current_source_map_sha256':sha(R/'data/campaign-execution/current-source-chapters.json'),'main_pdf_sha256':sha(R/'main.pdf'),'main_pdf_pages_reported_by_owner':629,'main_files_sha256':current}
f=P/'owner-graph-v2/review.json';f.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out['documents']));print('RECEIPT',sha(f))
