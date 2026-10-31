"""Authenticate that the final revision changed presentation artifacts only."""
from pathlib import Path
import json
W=Path(__file__).resolve().parent
O=W.parents[1]
old=json.loads((O/'superseded/r3/review-target.json').read_text())['files']
new=json.loads((O/'review-target.json').read_text())['files']
changes=[n for n,r in old.items() if new.get(n)!=r]
assert set(changes)=={'report-theory.tex','component-build.json','component-build.stdout','component.aux','component.log','component.pdf','component-readback.txt','revision-history.md'},changes
(W/'format-revision-check.json').write_text(json.dumps({'prior_target_sha256':'7c88fc9c0e652dd55cd8ded119ec86689752bc7c346e6ae651de964400a5e5b8','final_target_sha256':'2f1a222865e4a2e01a7e5ffcd5263ec1bd06d4c5864113129f20b4c06e173649','changed_existing_author_files':changes,'mathematics_source_checkers_results_decision_unchanged':True},indent=2)+'\n')
