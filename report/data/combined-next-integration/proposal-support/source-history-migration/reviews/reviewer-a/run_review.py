import hashlib,json,os,subprocess
from pathlib import Path
base=Path('/home/sgusev/work/minlp-theory-speed-20261030/source-history-migration')
out=base/'reviews/reviewer-a'
inputs=json.loads((base/'review-inputs.json').read_bytes())
for name,sha in inputs['files'].items():
 assert hashlib.sha256((base/name).read_bytes()).hexdigest()==sha,name
assert hashlib.sha256(json.dumps(inputs['files'],sort_keys=True,separators=(',',':')).encode()).hexdigest()==inputs['aggregate_sha256']
gitdir=subprocess.check_output(['git','-C','/home/sgusev/worktrees/minlp-campaign-report','rev-parse','--absolute-git-dir'],text=True).strip()
env=dict(os.environ,GIT_DIR=gitdir,PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(out/'temporary'))
checks=[]
for pattern in ('test_source_history.py','test_measured_extension.py','test_decision_impact_table.py'):
 args=['python3','-m','unittest','discover','-s',str(base/'fixture/report/tools'),'-p',pattern,'-v']
 result=subprocess.run(args,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 (out/(pattern+'.log')).write_bytes(result.stdout)
 checks.append({'command':args,'returncode':result.returncode,'output':pattern+'.log'})
 print(pattern,result.returncode,flush=True)
result=subprocess.run(['python3',str(base/'fixture/report/tools/check_topic_report.py'),'--out',str(out/'actual-check.json')],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
(out/'actual-check.log').write_bytes(result.stdout)
checks.append({'check':'actual a023455 archive and R1 checker','returncode':result.returncode})
(out/'commands.json').write_text(json.dumps({'review_aggregate':inputs['aggregate_sha256'],'verified_input_hashes':inputs['files'],'checks':checks},indent=2)+'\n')
