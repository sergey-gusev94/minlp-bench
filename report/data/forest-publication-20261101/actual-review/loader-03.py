import sys,json
from pathlib import Path
sys.path.insert(0,"/home/sgusev/worktrees/minlp-campaign-report/report/tools")
from measured_extension import load_campaign
c=load_campaign(Path("/home/sgusev/worktrees/minlp-campaign-report/report"))
def serial(x):
 if isinstance(x,dict):return {str(k):serial(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [serial(v) for v in x]
 if isinstance(x,Path):return str(x)
 return x
p=Path("loader-complete-result.json")
assert not p.exists()
p.write_text(json.dumps(serial(c),indent=2)+"\n")
print(json.dumps({k:c[k] for k in ["matrix","ledger","current_sources","current_decisions","baseline_events"]},indent=2))

