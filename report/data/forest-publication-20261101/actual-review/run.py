import sys,os,subprocess,json,time
from pathlib import Path
D=Path(__file__).resolve().parent
label=sys.argv[1]; args=sys.argv[2:]
assert label and "/" not in label
p=D/"commands"/label
p.mkdir(parents=True,exist_ok=False)
env={k:v for k,v in os.environ.items() if not k.startswith("GIT_")}
env.update(GIT_OPTIONAL_LOCKS="0",PYTHONDONTWRITEBYTECODE="1")
meta={"argv":args,"cwd":str(D),"start_ns":time.time_ns(),"removed_inherited_git_keys":sorted(k for k in os.environ if k.startswith("GIT_")),"environment_overrides":{"GIT_OPTIONAL_LOCKS":"0","PYTHONDONTWRITEBYTECODE":"1"}}
(p/"command.json").write_text(json.dumps(meta,indent=2)+"\n")
with (p/"stdout").open("wb") as out,(p/"stderr").open("wb") as err:
 try:r=subprocess.run(args,cwd=D,env=env,stdout=out,stderr=err);code=r.returncode
 except Exception as e:err.write(repr(e).encode());code=127
meta.update(exit_code=code,end_ns=time.time_ns());(p/"receipt.json").write_text(json.dumps(meta,indent=2)+"\n")
print(json.dumps({"label":label,"exit_code":code}));print((p/"stdout").read_text(errors="replace"));print((p/"stderr").read_text(errors="replace"),file=sys.stderr)
sys.exit(code)
