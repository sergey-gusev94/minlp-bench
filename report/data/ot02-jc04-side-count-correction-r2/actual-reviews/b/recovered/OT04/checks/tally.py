from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import json
O=Path(__file__).resolve().parents[1];data=json.loads((O/'checks/exact-results.json').read_text());stats=Counter()
for r in data:
 raw=json.loads((O/'evidence'/(r['id']+'.json')).read_text())
 for x in raw['perray']:
  if 'coef' in x:stats['recorded_coef_'+str((F(x['coef'])>0)-(F(x['coef'])<0))]+=1
 for x in r['rays']:
  stats['four_candidate_pass']+=bool(x.get('four_candidate_pass'))
  stats['switch_missing']+='switch_refusal' in x
  stats['recorded_finite_steps']+='recorded_t' in x and not x['sentinel']
  stats['recorded_sentinel_steps']+=bool(x.get('sentinel'))
  for i,s in enumerate(x.get('phi_signs_at_recorded_t',[])):stats[f'piece_{i}_phi_sign_{s}']+=1
  for b in x.get('pieces',[]):stats[b['disposition']]+=1
(O/'checks/numerical-tally.json').write_text(json.dumps(dict(stats),indent=2)+'\n')
assert stats['FINITE_exact_dump_piece']==336 and stats['NONEXIT_exact_dump_piece']==12 and stats['REFUSE_non_norm_or_noninterior_dump']==106
