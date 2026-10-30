"""Saved coefficient sizes and finite-list comparisons, not timing."""
import json
from fractions import Fraction as F
from pathlib import Path
O=Path(__file__).resolve().parent
r=json.loads((O/'results.json').read_text());summ=[]
for s in r['states'][::2]:
 pm={tuple(a['ids']) for a in s['attempts'] if a['family']=='normalized_pm' and a['status']=='exported'}
 ra={tuple(a['ids']) for a in s['attempts'] if a['family']=='physical_rational' and a['status']=='exported'}
 for fam in ['physical_rational','physical_dyadic16','physical_unscaled_pivot']:
  z=[a for a in s['attempts'] if a['family']==fam and a['status']=='exported'];a=max(z,key=lambda a:F(a['efficacy2']))
  summ.append({'label':s['label'],'family':fam,'best_pair':a['ids'],'v':a['v'],'max_stored_fraction_bits':max(max(F(t).numerator.bit_length(),F(t).denominator.bit_length()) for a in z for key in ['coeff','exact_coeff'] for t in a[key].values()),'new_edges_vs_pm':sorted(ra-pm)})
(O/'cost-results.json').write_text(json.dumps(summ,indent=2)+'\n')
