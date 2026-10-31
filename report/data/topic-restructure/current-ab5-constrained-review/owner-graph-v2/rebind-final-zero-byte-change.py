from pathlib import Path
import hashlib,json,subprocess
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';P=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-current-ab5-constrained')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
a=P/'owner-graph/review.json';assert sha(a)=='2ae1afe08bb0f24e6f94b10f803ec266e29336db95e7b43f3f85b0de2fc40e00';old=json.loads(a.read_text())
side=P/'owner-graph/metadata-prefix-sidecheck.json';assert sha(side)=='7fea80a175cd020f1b70543b4eb4dbce323d91be8efa3ef8248baa24aed7f2db';prefix=json.loads(side.read_text())
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=W).decode().strip()==old['parent_commit']
current={p:sha(W/p) for p in old['main_files_sha256']};assert current==old['main_files_sha256']
Q=R/'data/topic-restructure/current-ab5-constrained-review'
assert sha(Q/'implementation-documentation-delta.json')==old['implementation_metadata_deltas_sha256']
assert sha(R/'data/campaign-execution/topic-map.json')==old['topic_map_sha256']
for p,h in old['unchanged_tools_sha256'].items():assert sha(W/p)==h
for rel,k in [('data/campaign-decisions/measured-decisions.json','master'),('decisions.csv','ledger')]:assert sha(R/rel)==prefix['inputs_sha256'][k]
e=R/'data/scip-corrected-ab5d7f0d/scip-constrained-counts/local/decision-evidence';assert sha(e/'analysis.json')==prefix['inputs_sha256']['analysis']
preferred_tex=[p for p in current if Path(p).parent==e.relative_to(W)];assert len(preferred_tex)==13
assert sha(R/'main.pdf')=='113c620f4edf5ac798e2f6324b7da49fa28de26e5b1d5ed6a9000ff3b64c5cd6'
source=R/'data/campaign-execution/current-source-chapters.json';features=json.loads(source.read_text())['features']
out={'result':'PASS','scope':'Zero-changed-reachable-byte/PDF-hash/navigation addendum only. No graph traversal/source/math/raw/numerical/test/build/remote replay or new operations gate.','parent_commit':old['parent_commit'],'prior_graph_receipt_sha256':sha(a),'prior_metadata_prefix_sidecheck_sha256':sha(side),'documents':old['documents'],'changed_reachable_paths':[],'all520_reachable_hashes_identical':True,'navigation_and_all507_prior_inputs498_prior_labels_preserved_by_identical_bytes':True,'all14_preferred_outputs_literal':True,'preferred_output_basis':'13 included evidence TeX hashes plus unchanged saved analysis.json hash; no metric recomputation.','method_payload_resource_documentation_archive_baseline_scope':'Prior whole reviewed6929 document/resource416a binding,64literal methods,7repairs and archive checks retained; no reachable byte changed.','topic_map_protocol_calculator_selector_graph_checker_unchanged':True,'master_and_ledger_sidecheck_inputs_unchanged':True,'current_source_map_sha256':sha(source),'current_source_entries_canonical_sha256':hashlib.sha256(json.dumps(features,sort_keys=True,separators=(',',':')).encode()).hexdigest(),'source_map_scope':'Observed hash and canonical source-entry binding; later owner top-level PDF/review bookkeeping may change without changing source entries.','main_pdf_sha256':sha(R/'main.pdf'),'main_pdf_pages_reported_by_owner':675,'main_files_sha256':current}
f=P/'owner-graph-v2/review.json';f.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out['documents']));print('RECEIPT',sha(f))
