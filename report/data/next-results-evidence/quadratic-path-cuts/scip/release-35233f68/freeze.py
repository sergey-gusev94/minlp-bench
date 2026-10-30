"""Bind the final JC02 SCIP investigation. Does not modify solver sources."""
from pathlib import Path
import hashlib,json,subprocess,datetime
P=Path(__file__).resolve().parent
SCIP=Path('/home/sgusev/repo/scip-dev')
REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def git(*args): return subprocess.check_output(['git',*args],cwd=SCIP,text=True).strip()
assert git('rev-parse','HEAD')=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert not git('status','--porcelain=v1')
assert git('branch','--show-current')=='feat/quadratic-path-cuts'
files={str(f.relative_to(P)):{'sha256':sha(f),'bytes':f.stat().st_size} for f in sorted(P.rglob('*')) if f.is_file() and '__pycache__' not in str(f) and not f.name.startswith(('ready','whole-review','evidence-manifest','final-investigation-manifest'))}
baseline=['src/scip/'+f for f in ['cons_nonlinear.c','cons_nonlinear.h','expr_pow.c','expr_var.c','sepa_minor.c','lapack_calls.c','nlhdlr_quadratic.c','nlhdlr_default.c','sepa_rlt.c','sepa_interminor.c','scipdefplugins.c','nlpi_ipopt.cpp','solve.c','sepa.c']]
external=[Path('/home/sgusev/work/minlp-theory-speed-20261030/jc02-implementation-release.json'),REPORT/'report/topics/theory/quadratic-path-cuts.tex',REPORT/'report/data/theory-development/jc02-integration.json',REPORT/'report/data/theory-development/jc02-path-cuts/packet.json',REPORT/'report/data/theory-development/jc02-path-cuts/development.md',REPORT/'report/data/theory-development/jc02-path-cuts/improvements.csv',REPORT/'PROTOCOL.md',Path('/home/sgusev/work/minlp-theory-speed-20261030/protocol-preflight.md'),Path('/home/sgusev/work/minlp-theory-speed-20261030/cuts-preflight.md'),Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/scip/release-87540072/ready.json')]
obj=subprocess.check_output(['git','show','0e5eebf4ac45a7f34f8990eeb5590f3ec80df6f2:report/topics/theory/quadratic-path-cuts.tex'],cwd=REPORT)
assert hashlib.sha256(obj).hexdigest()==sha(REPORT/'report/topics/theory/quadratic-path-cuts.tex')
manifest={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Whole current diagnostic investigation, math/source/numerical/data/cost/improvements and deferral. No production or committed solver-test changes exist.','base':git('rev-parse','HEAD'),'head':git('rev-parse','HEAD'),'branch':git('branch','--show-current'),'source_clean':True,'changed_production_files':[],'changed_test_files':[],'files':files,'current_diagnostic_sources':[f for f in files if f.endswith(('.c','.py')) and 'before-cap-wording-' not in f],'primary_draft':'implementation-draft.md','qualification':'qualification.json','baseline_source_sha256':{f:sha(SCIP/f) for f in baseline},'external_bindings':{str(f):sha(f) for f in external},'later_report_head_component_verified':'0e5eebf4ac45a7f34f8990eeb5590f3ec80df6f2','review_requirement':'Two new independent whole-investigation reviewers, not diagnostic contributors; bind this exact manifest and all current sources.'}
(P/'final-investigation-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('manifest',sha(P/'final-investigation-manifest.json'),'files',len(files),'current code',len(manifest['current_diagnostic_sources']))
