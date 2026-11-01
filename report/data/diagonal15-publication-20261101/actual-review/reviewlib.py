from pathlib import Path
import os,json,hashlib,subprocess,datetime
F=Path("/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101")
O=F/"delegated/publish-tooling-ninth-and-two-evidence-reports/output"
D=O/"review-diagonal15-01"
R=Path("/home/sgusev/worktrees/minlp-campaign-report")
P=F/"ROOT-next-native-owner-and-completed-data-20261101/diagonal-attainment-accepted-private-report"
def record(p):
 p=Path(p);b=p.read_bytes();v={"path":str(p),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
 with (D/"input-reads.jsonl").open("a") as f:f.write(json.dumps(v)+"\n")
 return b
def read(p):return record(p).decode()
def load(p):return json.loads(record(p))
def dump(n,v):
 p=D/n;p.parent.mkdir(exist_ok=True,parents=True)
 with p.open("x") as f:json.dump(v,f,indent=2,ensure_ascii=False);f.write("\n")
def run(n,cmd,cwd=R):
 q=D/"commands"/n;q.mkdir(parents=True,exist_ok=False)
 env={k:v for k,v in os.environ.items() if not k.startswith("GIT_")};env.update(GIT_OPTIONAL_LOCKS="0",PYTHONDONTWRITEBYTECODE="1",TMPDIR=str(D))
 t=datetime.datetime.now(datetime.timezone.utc).isoformat()
 r=subprocess.run(cmd,cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 (q/"stdout").write_bytes(r.stdout);(q/"stderr").write_bytes(r.stderr)
 (q/"receipt.json").write_text(json.dumps({"argv":cmd,"cwd":str(cwd),"returncode":r.returncode,"started_UTC":t,"ended_UTC":datetime.datetime.now(datetime.timezone.utc).isoformat(),"git_overrides_removed":True,"GIT_OPTIONAL_LOCKS":"0"},indent=2)+"\n")
 return r
