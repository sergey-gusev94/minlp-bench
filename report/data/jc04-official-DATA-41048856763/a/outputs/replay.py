#!/usr/bin/env python3
"""Run only existing analysis/report producers on privately copied saved data."""
from pathlib import Path
import subprocess, json, hashlib, importlib.util, contextlib, os, sys
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent;B=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04/benchmark-41048856763');I=B/'intake';H='255831890a6a446257916e8f9e2df039976a9456'
commands=[];checks={}
dest=O/'harness-replay';dest.mkdir()
for f in ['run.json','results.jsonl']:(dest/f).write_bytes((B/'download/bench-41048856763'/f).read_bytes())
spec=importlib.util.spec_from_file_location('saved_measured_harness',I/'harness'/H/'bench.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.DATA=I/'reference'
with (O/'harness-replay.log').open('w') as s,contextlib.redirect_stdout(s):m.report(dest)
commands.append({'operation':'pinned bench.report(private copy)','module':str(I/'harness'/H/'bench.py'),'DATA':str(m.DATA),'out':str(dest),'solve_build_fetch_called':False})
for f in ['instances.csv','summary.json','report.md']:checks['harness_byte_replay_'+f]=(dest/f).read_bytes()==(B/'download/bench-41048856763'/f).read_bytes()
calc=O/'published/report/tools/analyze_run.py';checks['calculator_same_pinned_bytes']=calc.read_bytes()==(I/'calculator/analyze_run.py').read_bytes()
for name,affected,summarize in [('full1609',I/'harness'/H/'sets/full.txt',False),('prospective9',I/'prospective9.txt',True),('target-waterno2-06',I/'target-waterno2_06.txt',False)]:
 out=O/'calculator'/name
 argv=[sys.executable,'-B',str(calc),str(B/'download/bench-41048856763'),'--affected',str(affected),'--self-comparison',str(I/'origin40779254550'),'--label','official-data-review-a-'+name,'--out',str(out)]
 if summarize:argv.append('--summarize-affected')
 p=subprocess.run(argv,capture_output=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'});(O/('calculator-'+name+'.stdout')).write_bytes(p.stdout);(O/('calculator-'+name+'.stderr')).write_bytes(p.stderr);commands.append({'argv':argv,'exit':p.returncode});checks['calculator_'+name]=p.returncode==0
 if p.returncode==0:
  d=json.loads((out/'analysis.json').read_text());checks['profile_no_override_'+name]='historical_noise_reference' not in d
(O/'replay-commands.json').write_text(json.dumps(commands,indent=2)+'\n');(O/'replay-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2));assert all(checks.values())
