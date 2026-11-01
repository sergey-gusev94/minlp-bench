from pathlib import Path
import json, hashlib, subprocess, os, datetime
F=Path("/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101")
O=F/"delegated/publish-tooling-ninth-and-two-evidence-reports/output"
D=O/"review-energy-final-01"
R=Path("/home/sgusev/worktrees/minlp-campaign-report")
H=Path("/home/sgusev/repo/minlp-bench")
P=F/"ROOT-final-source-and-two-accepted-reports-20261101/finite-energy-cover-accepted-private-report"
def sha(b): return hashlib.sha256(b).hexdigest()
def log(v):
 with (D/"reader-attempts.jsonl").open("a") as f: f.write(json.dumps(v,sort_keys=True)+"\n")
def read(p):
 p=Path(p)
 try: b=p.read_bytes(); log({"read":str(p),"bytes":len(b),"sha256":sha(b),"result":"success"}); return b
 except Exception as e: log({"read":str(p),"result":"failure","error":repr(e)}); raise
def js(p): return json.loads(read(p))
def save(name,v):
 p=D/name
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open("x") as f: f.write(json.dumps(v,indent=2,sort_keys=True)+"\n")
def command(name,args,cwd=R):
 env={k:v for k,v in os.environ.items() if not k.startswith("GIT_")}; env.update(GIT_OPTIONAL_LOCKS="0",PYTHONDONTWRITEBYTECODE="1")
 b=D/name; b.mkdir(exist_ok=False)
 with (b/"stdout").open("xb") as out,(b/"stderr").open("xb") as err:
  r=subprocess.run(args,cwd=cwd,env=env,stdout=out,stderr=err)
 meta={"argv":args,"cwd":str(cwd),"exit_code":r.returncode,"inherited_GIT_removed":True,"GIT_OPTIONAL_LOCKS":"0"}
 save(name+"/command.json",meta); log({"command":name,**meta})
 return (b/"stdout").read_bytes()
