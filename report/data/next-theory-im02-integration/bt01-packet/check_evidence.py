#!/usr/bin/env python3
"""Authenticate captured bytes and archived native evidence without running sources."""
from pathlib import Path
from collections import Counter,defaultdict
import hashlib,json,math
P=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 inv=json.loads((P/'input-inventory.json').read_text())
 for e in inv['files']:
  p=P/e['path'];assert p.stat().st_size==e['bytes'] and sha(p)==e['sha256'],e['path']
 r=P/'inputs/notes/research-20261003-adaptive-obbt/experiments';a=r/'runs/campaign-01'
 hashes=json.loads((a/'artifact_hashes.json').read_text())
 for rel,h in hashes.items():assert sha(a/rel)==h,rel
 c=json.loads((a/'campaign.json').read_text());s=json.loads((a/'summary.json').read_text())
 assert sha(r/'frozen/manifest.json')==c['manifest_sha256']=='efd5727e9a427a1a8238ff0ff0a34809a7c9ca64ab65476d96539cb421591b73'
 assert sha(a/'campaign.json')==s['campaign_sha256']
 for rel,h in c['source_sha256'].items():assert sha(a/'source'/rel)==h
 assert c['source_sha256']==s['source_sha256']
 tasks={t['key']:t for t in c['tasks']};assert len(tasks)==120
 totals=defaultdict(lambda:defaultdict(float));seen=set();strata=Counter();eventn=Counter()
 for p in sorted((a/'raw').glob('*.json')):
  v=json.loads(p.read_text());t=v['task'];key=t['key'];assert key not in seen;seen.add(key)
  # Raw task can include additional original-source metadata; bind every scheduled field.
  assert all(t.get(k)==x for k,x in tasks[key].items())
  assert sha(r/'frozen'/t['model'])==t['model_sha256']
  assert v['process_complete'] and v['process_exitcode']==0
  out=v['outcome'];assert out['name']==t['name'] and out['policy']==t['arm'] and out['seed']==t['seed']
  ob=out['obbt'];arm=t['arm'];strata[(arm,t['kind'])]+=1
  for k in ['lp_calls','screened','time','calls','unsupported']:totals[arm][k]+=ob[k]
  totals[arm]['stored_errors']+=len(ob['errors'])
  for ev in ob['events']:
   eventn[(arm,ev['reason'])]+=1
  # The event log is capped; its sum need not equal full counters.
 assert seen==set(tasks)
 for arm,values in totals.items():
  ss=s['strata']['all'][arm]
  assert values['lp_calls']==ss['total_obbt_calls']
  assert values['calls']==ss['total_obbt_callbacks']
  assert math.isclose(values['time'],ss['total_obbt_seconds'],rel_tol=1e-14)
 assert totals['fixed']['lp_calls']==2172 and totals['adaptive']['lp_calls']==1719
 assert totals['adaptive']['screened']==2
 return dict(status='PASS',input_snapshots=len(inv['files']),archive_hashes=len(hashes),native_raw_records=len(seen),totals=dict(totals),strata={str(k):v for k,v in strata.items()},event_reasons={str(k):v for k,v in eventn.items()},authority='stored October3 sidecar campaign, not frozen-native BT01 qualification')
if __name__=='__main__':print(json.dumps(main(),indent=2))
