"""Independent arithmetic over retained raw records and CSV, with no owner imports."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
import csv
import json
import math
import hashlib

P=Path(__file__).resolve().parents[3]
D=P/'inputs/official-data/a/frozen'
raw=[json.loads(line) for line in (D/'results.jsonl').read_text().splitlines()]
pairs={(r['name'],r['arm']):r for r in raw}
rows=list(csv.DictReader((D/'instances.csv').open()))
def ck(value,message):
    if not value: raise ValueError(message)
ck(len(raw)==len(pairs)==3218 and len(rows)==1609,'all raw pairs and CSV rows')
ck({r['instance'] for r in rows}=={r['name'] for r in raw},'names agree')
finished={'solved','unverified'}
classes={arm:Counter(r[arm+'_class'] for r in rows) for arm in ('base','cand')}
gains=[r['instance'] for r in rows if r['base_class'] not in finished and r['cand_class'] in finished]
losses=[r['instance'] for r in rows if r['base_class'] in finished and r['cand_class'] not in finished]
sgm={arm:math.expm1(sum(math.log1p(float(Q(r[arm+'_time']))) if r[arm+'_class'] in finished else math.log(61) for r in rows)/1609) for arm in ('base','cand')}
ck(gains==[] and set(losses)=={'cvxnonsep_psig20','squfl020-150'},'gains and losses')
ck(abs(sgm['cand']/sgm['base']-1.0202233204092568)<1e-14,'CSV full SGM ratio')
ck(all(pairs[r['instance'],arm]['status']==(r[arm+'_status'] or None) for r in rows for arm in ('base','cand')),'all raw/CSV status cells')
ck(all(r['cpu'] is None for r in raw),'CPU missing')
ck(Counter(r['arm'] for r in raw if r['killed'])=={'base':4,'cand':4},'kills per arm')
ck(all(r['rc'] in (0,-9) and (r['rc']==-9)==r['killed'] for r in raw),'all returns')
target={arm:pairs['crossdock_15x7',arm] for arm in ('base','cand')}
ck(target['base']['objective']==target['cand']['objective']==14861,'target incumbent')
ck(target['base']['bound']==13019.91907183856 and target['cand']['bound']==13091.999999986907,'target bounds')
root_bytes=(P/'inputs/authorization/ROOT-judgment.json').read_bytes()
ck(hashlib.sha256(root_bytes).hexdigest()=='0548557f76381ba8f6878f91f6992398135f810d425958f90fbc7c966cb95bc4','ROOT judgment exact bytes')
root=json.loads(root_bytes)
ck(root['ROOT_performance_judgment']=='OFF' and root['override'] is False and root['registry_admission'] is False,'ROOT dispositions')
print(json.dumps({'status':'PASS','records':len(raw),'names':len(rows),'classes':classes,'gains':gains,'losses':losses,'csv_SGM':sgm,'csv_SGM_ratio':sgm['cand']/sgm['base'],'kills_per_arm':[4,4],'all_cpu_null':True,'target':target,'ROOT_OFF_no_override_registry_pending':True,'limits':'Class labels are read from authenticated CSV; this check independently recomputes pair inventory, status agreement and time aggregation, not the full reference-based classifier.'},indent=2))
