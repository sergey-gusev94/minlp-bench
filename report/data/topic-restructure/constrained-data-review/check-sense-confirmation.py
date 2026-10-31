#!/usr/bin/env python3
"""Direct saved sense-field confirmation. No inference, raw data or formulas."""
from pathlib import Path
import json,hashlib,re,datetime
W=Path('/home/sgusev/worktrees/minlp-campaign-report');E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-constrained');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
qpath=W/'report/data/discopt-constrained-counts/local/decision-evidence/authority/root-quality.json';tpath=W/'report/features/generated/discopt-constrained-counts/quality.tex';oldpath=E/'quality-table-review.json';aggregate=E/'printed-prefix-review.json'
assert sha(qpath)=='48a31c05c99b7b3b29440a5b7bca88962a5286d811a8323511c06c963b20485b'
assert sha(oldpath)=='74c0f4959a51ecca4a6e274dfbba7ce2e05a56ab8df5d193f7582a3d15d5b3bb'
assert sha(aggregate)=='cd953c79d9623a35a6fc4e64de5706d393d47824ba888122f687da716ff4c19b'
assert sha(tpath)=='778b258743ca767ccf221598325d4bb88ff32df6ae0d06ae7e6cb6af1df184c9'
q=json.loads(qpath.read_text());old=json.loads(oldpath.read_text());full=q['all_rows'] if isinstance(q['all_rows'],dict) else {r['instance']:r for r in q['all_rows']};expected={}
for key,kind in [('all_worse_incumbents','Inc.'),('all_weaker_bounds','Bound')]:
 for r in q[key]:
  assert r['sense'] in ['min','max'] and r['sense']==full[r['instance']]['sense']
  expected[r['instance'],kind]=r
priorcells={(r['instance'],r['trusted_kind']):r['printed_cells'] for r in old['entry_checks']}
seen=set();checks=[]
for number,line in enumerate(tpath.read_text().splitlines(),1):
 if not line.startswith('\\path{'):continue
 assert line.endswith('\\\\')
 cells=[s.strip() for s in line[:-2].strip().split('&')];assert len(cells)==8
 name=re.fullmatch(r'\\path\{([^}]+)\}',cells[0]).group(1);cells[0]=name;key=(name,cells[2])
 assert key not in seen and key in expected;seen.add(key)
 sense=expected[key]['sense']
 assert cells[1]==sense and cells==priorcells[key],key
 checks.append({'line':number,'instance':name,'kind':cells[2],'printed_sense':cells[1],'canonical_saved_sense':sense,'direct_row_sense_matches':True,'all_eight_cells_unchanged_from_prior_receipt':True})
assert seen==set(expected) and len(checks)==48
mpbp=[r for r in checks if r['instance']=='mpbp_33'];assert len(mpbp)==1 and mpbp[0]['kind']=='Bound' and mpbp[0]['printed_sense']=='max'
assert full['mpbp_33']['reference_primal']==full['mpbp_33']['reference_dual']==''
record={'status':'PASS','reviewer':'/root/local_environment/decision16_check','reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Direct confirmation of all48 printed Sense cells against canonical saved root-quality row[sense], followed by unchanged whole-table bytes and prior-cell equality. No reference-based inference, helper/checklist lookup, raw classification, source, gap/metric formula, test or solver work.','root_quality':{'path':str(qpath),'sha256':sha(qpath)},'table':{'path':str(tpath),'sha256':sha(tpath),'byte_identical_to_old_review':True},'preserved_quality_review':{'path':str(oldpath),'sha256':sha(oldpath),'unchanged':True},'preserved_aggregate_review':{'path':str(aggregate),'sha256':sha(aggregate),'unchanged':True},'sense_cells_checked':48,'all_table_cells_unchanged':384,'entry_checks':checks,'mpbp_33':{'canonical_sense':'max','printed_sense':'max','reference_primal_missing':True,'reference_dual_missing':True,'sense_source':'Canonical all_rows and all_weaker_bounds sense fields; no default is used.','old_receipt_already_recorded_max':True,'upper_bounds_retained':[12876.671200015497,12879.572800015476]},'withdrawn_finding':'The owner retracted its preview-based min observation. Its attempted min-to-max correction asserted min and failed before any write. The old table hash and receipt already contain max. The earlier message that the quality PASS missed a real inconsistency was therefore incorrect and is withdrawn.','diagnosis':'There was no original join mismatch to miss. The prior receipt records saved_sense=max and printed/expected=max; the direct48-cell join and whole-table hash confirm it. No fallback bug or data correction is established.','changes_made':'Only this external confirmation and checker; no table, shared report, root, data, decision, prior receipt or build change.','findings':[]}
(E/'quality-sense-confirmation.json').write_text(json.dumps(record,indent=2)+'\n')
print('PASS:all48directSensefields;mpbp_33alreadymax;all384cellsandtablehashunchanged;oldreviewsremainvalid.')
