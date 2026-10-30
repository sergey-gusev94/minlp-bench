"""Run report-only commands and preserve their complete outputs and exit codes."""
from pathlib import Path
import sys,subprocess,json,datetime,time
p=Path(__file__).resolve().parent
args=sys.argv[1:];i=sum(1 for _ in (p/'commands.jsonl').open())+1 if (p/'commands.jsonl').exists() else 1
r=subprocess.run(args,cwd=p,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
s=f'logs/{time.time_ns()}.log';(p/'logs').mkdir(exist_ok=True);(p/s).write_text(r.stdout)
with (p/'commands.jsonl').open('a') as f:f.write(json.dumps({'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'argv':args,'exit_code':r.returncode,'log':s})+'\n')
print(r.stdout[-14000:]);sys.exit(r.returncode)
