"""Portable custody and matching layout only; no numerical calculator."""
from pathlib import Path
import hashlib,json,shutil
B=Path('/home/sgusev/work/minlp-campaign/scip-baseline-transition/report-preparation')
D=B/'scip-count-frontier-corrected-40909287519'
P=Path(str(D)+'-portable-inputs');(P/'objects').mkdir(parents=True,exist_ok=True)
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
j=json.loads((D/'checklist.json').read_text());assert not j['pending_output_files']
rows=[]
for s,h in j['input_hash_manifest'].items():
 p=Path(s);assert p.suffix!='.jsonl' and sha(p)==h,s
 target=P/'objects'/h
 if not target.exists():shutil.copyfile(p,target)
 role='Accepted saved DATA, metrics, context or declaration receipt'
 if '/worktrees/' in s:role='Frozen official report snapshot or original TEN declaration'
 if p.name=='root-paired-limit-quality-v1.json':role='all_quality: all 800 canonical paired-limit rows, directions, senses and finite/missing values'
 if s.endswith('/author-audit/data-audit-receipt-v1.json'):role='full_raw_DATA: final current author recorded DATA; nested original raw paths custody only'
 if p.name.startswith('decision-delegated-final-'):role='Accepted final delegated recommendation and own bounded source assessment'
 if p.suffix=='.py':role='External saved-to-printed writer, no calculator replay'
 rows.append({'original_path':s,'basename':p.name,'sha256':h,'portable_path':'objects/'+h,'bytes':p.stat().st_size,'role':role})
expected={x['sha256'] for x in rows}
for old in (P/'objects').iterdir():
 if old.name not in expected:
  history=Path(str(D)+'-preparation-history')/'unused-portable-objects';history.mkdir(parents=True,exist_ok=True);shutil.move(str(old),str(history/old.name))
assert {x.name for x in (P/'objects').iterdir()}==expected
m={'kind':'Safe portable direct-input custody for current AB5 count-frontier report','status':'PASS','preferred_packet':str(D),'inputs':rows,'input_count':len(rows),'input_hash_manifest':j['input_hash_manifest'],'preferred_output_hash_manifest':j['output_hash_manifest'],'worktree_frozen_count':sum('/worktrees/' in x['original_path'] for x in rows),'direct_input_differences':[],'mutated_direct_declarations':[],'direct_live_ready_or_production_source_inputs':[],'nested_original_custody':'Nested original source, proof, raw and mutable history paths are hash anchors only; they are neither reopened nor copied.','scope':'All current saved results, TEN and two completed descriptive controls, availability loss and individual process stages; no new calculation, source qualification or noise event.'}
(P/'manifest.json').write_text(json.dumps(m,indent=2,allow_nan=False)+'\n')
j['portable_inputs']={'status':'PASS','path':str(P/'manifest.json'),'sha256':sha(P/'manifest.json'),'input_count':len(rows),'worktree_frozen_count':m['worktree_frozen_count'],'mutated_direct_declarations':[],'nested_raw_source_paths':'Original custody only, not reopened'}
(D/'checklist.json').write_text(json.dumps(j,indent=2,allow_nan=False)+'\n')
V=D/'preview';V.mkdir(exist_ok=True)
preamble=(B/'scip-control2-corrected-40876751066/preview/source-report-preamble.tex').read_text()
(V/'source-report-preamble.tex').write_text(preamble)
(V/'main.tex').write_text(preamble+'\n\\begin{document}\n\\chapter{Corrected SCIP count-frontier}\n\\section{Current measured results}\n\\input{results-content.tex}\n\\end{document}\n')
(V/'results-content.tex').write_text((D/'results.tex').read_text().replace(j['integration_include_prefix'],str(D)+'/'))
print(json.dumps({'inputs':len(rows),'worktree_frozen_count':m['worktree_frozen_count'],'portable':sha(P/'manifest.json'),'checklist':sha(D/'checklist.json')},indent=2))
