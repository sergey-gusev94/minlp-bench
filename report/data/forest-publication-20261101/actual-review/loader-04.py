import sys,json
from pathlib import Path
sys.path.insert(0,"/home/sgusev/worktrees/minlp-campaign-report/report/tools")
from measured_extension import load_campaign
c=load_campaign(Path("/home/sgusev/worktrees/minlp-campaign-report/report"))
p=Path("loader-complete-result.repr");assert not p.exists();p.write_text(repr(c)+"\n")
print(json.dumps({k:c[k] for k in ["matrix","ledger","current_sources","current_decisions","baseline_events"]},indent=2))

