from pathlib import Path
import json
O=Path("/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/delegated/publish-tooling-ninth-and-two-evidence-reports/output"); R=Path('/home/sgusev/worktrees/minlp-campaign-report')
for p in [O/'forest-report-edit-01/live-guards.json',O/'forest-report-edit-01/bound-inputs.json',O/'commands/forest-loader-after/command.json',O/'forest-application-01/prepared.json',O/'forest-application-01/applied.json']:
 j=json.loads(p.read_text())
 print('FILE',p)
 if p.name in ['prepared.json','applied.json']: print(json.dumps(j,indent=2)[:10000])
 else:print(p.read_text())
for p in [R/'report/chapters/evidence/scip-binary-count-forest-b4-accepted-report-41283635455.tex',R/'report/data/scip-binary-count-forest-b4/41283635455/accepted-private-report-v1/current-integration-advice.tex',R/'report/data/forest-publication-20261101/current-conclusion-status.tex',R/'report/data/forest-publication-20261101/status.json',R/'report/data/forest-publication-20261101/INDEX.md',O/'forest-report-preview-01/wrapper.tex']:
 print('FILE',p,'\n'+p.read_text())

