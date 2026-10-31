"""New custody-only reader. No native imports or mutable checkout inspection."""
from pathlib import Path
import hashlib, json, subprocess
D=Path(__file__).resolve().parent
R=D.parent.parent
COMMIT="8740242d1688072bd9b444cc106a5b2370ccad86"
def rec(p):
 b=p.read_bytes();return {"path":str(p),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
def save(p,v):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2,sort_keys=True)+"\n")
controls=R/"native-followup-next-tasks"
release=json.loads((controls/"ROOT-release.json").read_text())
for item in release["tasks"]+[release["dispositions"]]:
 assert rec(Path(item["path"]))["sha256"]==item["sha256"]
reused=[]
for name in ("discopt-affine-cancellation","discopt-affine-native-acquisition","discopt-affine-first-inference"):
 root=R/"diagnostics"/name
 seal=json.loads((root/"SEAL.json").read_text());man=json.loads((root/"MANIFEST.json").read_text())
 for item in [seal["manifest"],seal["subject"]]+man["files"]:
  got=rec(root/item["path"])
  assert all(got[k]==item[k] for k in ("bytes","sha256")),item
 reused.append({"root":str(root),"seal":rec(root/"SEAL.json"),"manifest":rec(root/"MANIFEST.json"),"subject":rec(root/"SUBJECT.json"),"members_authenticated":len(man["files"]),"scope":"Unchanged reviewed antecedent only; failures and DATA retained; not re-reviewed."})
# Copy only captured baseline snapshots and authenticate against immutable Git objects.
paths={}
for name in ("discopt-affine-native-acquisition","discopt-affine-first-inference"):
 for f in (R/"diagnostics"/name/"source").rglob("*"):
  if f.is_file():paths[str(f.relative_to(R/"diagnostics"/name/"source"))]=f
hitargs=["git","-C","/home/sgusev/repo/discopt-dev","grep","-n","-E",r"affine_of\(|_affine_scalar_terms\(|_affine_binary_terms\(|model_to_repr\(|readonly_model_repr\(|try_polynomial(_budgeted)?\(",COMMIT,"--","python/discopt","crates/discopt-core/src","crates/discopt-python/src"]
hits=subprocess.check_output(hitargs)
(D/"source-consumer-hits.txt").write_bytes(hits)
route_paths={line.split(":")[1] for line in hits.decode().splitlines()}
extra=["crates/discopt-core/Cargo.toml","python/discopt/_point_eval.py","python/discopt/_dual_recovery.py","python/discopt/_flat_index.py","python/discopt/solvers/direct.py","python/discopt/solvers/_root_presolve.py","python/discopt/_relax/_fallback.py"]
rows=[]
for name in sorted(set(paths)|set(extra)|route_paths):
 b=subprocess.check_output(["git","-C","/home/sgusev/repo/discopt-dev","show",COMMIT+":"+name])
 if name in paths:assert paths[name].read_bytes()==b,name
 out=D/"source"/name;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(b)
 rows.append({"source":name,"commit":COMMIT,"capture":str(paths.get(name,"immutable Git object only")),**rec(out)})
save(D/"inputs"/"source-manifest.json",rows)
for file in (controls/"AFFINE-THEORY.md",controls/"ROOT-release.json",R/"root-native-followup-dispositions-20261031"/"ROOT-dispositions.json"):
 (D/"inputs"/file.name).write_bytes(file.read_bytes())
protected=R/"diagnostics/discopt-affine-native-acquisition/inputs/protected-files.json"
(D/"inputs/protected-files.json").write_bytes(protected.read_bytes())
assert len(json.loads(protected.read_text())["files"])==476
save(D/"inputs/intake.json",{"controls":[rec(controls/"AFFINE-THEORY.md"),rec(controls/"ROOT-release.json"),rec(Path(release["dispositions"]["path"]))],"antecedents":reused,"sources":len(rows),"new_native_processes":0,"new_solves":0,"new_numerical_operations":0,"new_structural_native_accesses":0,"mutable_checkout_inspection":False,"protected_expected_count":476,"current_protected_hashes_and_index_verification":"Deferred to ROOT under explicit no mutable checkout inspection scope; no writes outside this packet."})
print("Authenticated all three antecedent manifests; captured",len(rows),"immutable sources; no checkout/runtime inspection.")
