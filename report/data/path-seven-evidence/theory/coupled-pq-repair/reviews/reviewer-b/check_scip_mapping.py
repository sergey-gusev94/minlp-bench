from pathlib import Path
from fractions import Fraction as F
import re,json,hashlib
O=Path(__file__).resolve().parents[2]
text=(O/'source-gate/scip-transformed.cip').read_text()
bounds={int(i):(F(lo),F(hi)) for i,lo,hi in re.findall(r'\[continuous\] <t_x(\d+)>:.*?global bounds=\[([^,]+),([^\]]+)\]',text)}
a=json.loads((O/'checks/reconstructed-acquisition.json').read_text())
p=list(map(F,a['pb_proposals'][0]['point']))
assert set(bounds)==set(range(33))
assert p[0]==0 and p[1]==1
assert 'aggregated: 1 -1<t_x1>' in text
assert p[0]==1-p[1]
violations={str(j):[str(p[j]),*map(str,b)] for j,b in bounds.items() if not b[0]<=p[j]<=b[1]}
assert not violations
print(json.dumps({'status':'PASS','mapping':'reader fallback x%d uses zero-based i; t_x1 is original index1, not index0','P_q0':str(p[0]),'P_q1':str(p[1]),'SCIP_q0_bounds':list(map(str,bounds[0])),'SCIP_q1_bounds':list(map(str,bounds[1])),'all_33_retained_P_original_coordinate_bounds_pass':not violations,'scope':'CIP original-coordinate bounds and the q0=1-q1 aggregation only. Does not validate Q graph identities, dynamic LP rows or certify a SCIP relaxed witness.'},indent=2))
