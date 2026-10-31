from pathlib import Path
from collections import Counter
import json,hashlib
R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=Path(__file__).parent
j=json.loads((R/'report/data/measurement-followup-3db-integration/work-remaining.json').read_bytes());tranche=json.loads((R/'report/data/measured-topic-extension/tranche.json').read_bytes());expected=[x['feature'] for x in tranche['admissions']]
bad=[]
for f in j['families']:
 if 'report_leaf' in f:
  q=f['report_leaf'];assert hashlib.sha256((R/q['path']).read_bytes()).hexdigest()==q['sha256']
cats={s:dict(Counter(f['ports'][s] for f in j['families'])) for s in ['discopt','scip']}
out={'families':len(j['families']),'full_packets':sum(f['full_report_theory_packet'] for f in j['families']),'per_solver_derived':cats,'all_25_leaf_hashes_match':True,'actual_admissions':j['accepted_first_admissions'],'expected_admissions':expected,'missing':sorted(set(expected)-set(j['accepted_first_admissions'])),'remaining_derived':90-len(expected),'current_text':j['not_a_PR_commitment'],'verdict':'FAIL'}
(A/'planning-check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
