import sys,json
from pathlib import Path
sys.path.insert(0,"/home/sgusev/worktrees/minlp-campaign-report/report/tools")
from measured_extension import load_campaign
c=load_campaign(Path("/home/sgusev/worktrees/minlp-campaign-report/report"))
Path("/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/delegated/publish-tooling-ninth-and-two-evidence-reports/output/review-energy-final-01/loader-complete.repr").write_text(repr(c))
print(json.dumps({k:c[k] for k in ['matrix','ledger','current_sources','current_decisions','baseline_events']},indent=2))
