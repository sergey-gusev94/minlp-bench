from pathlib import Path
import ast,hashlib,json,subprocess
OUT=Path(__file__).resolve().parents[2]; REPO=Path('/home/sgusev/repo/discopt-dev')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((OUT/'review-inputs.json').read_text())
assert sha(OUT/'review-inputs.json')=='ff5637e498210b5e3aa9f960bcb13dbf8cb45131129c638f1891a8513d036fdf'
for rel,v in manifest['files'].items():
 p=OUT/rel;assert sha(p)==v['sha256'] and p.stat().st_size==v['bytes'],rel
inputs=json.loads((OUT/'inputs.json').read_text())
assert inputs['source']==json.loads((OUT/'source.json').read_text())
for v in list(inputs['external_antecedents'].values())+list(inputs['published_protocol_and_readme'].values()):
 p=Path(v['path']);assert sha(p)==v['sha256'] and p.stat().st_size==v['bytes']
old=OUT.parent/'discopt-seed-deadline';ready=json.loads((old/'ready.json').read_text())
assert sha(old/'payload-manifest.json')==ready['payload_manifest']['sha256']
# Confirm exactly which historical code the negative controls substituted.
legacyroot=json.loads((OUT/'checks/legacy-root-stage-final/identity.json').read_text())
oldsrc=subprocess.check_output(['git','show','fd23b5645440da93167f5a6f8bbbabe432548ac6:python/discopt/solver.py'],cwd=REPO)
assert hashlib.sha256(oldsrc).hexdigest()==legacyroot['legacy_root_stage_source_sha256']
legacyseed=json.loads((OUT/'checks/legacy-seed-final/identity.json').read_text())
frozen=subprocess.check_output(['git','show','8740242d1688072bd9b444cc106a5b2370ccad86:python/discopt/solver.py'],cwd=REPO).decode()
n=next(n for n in ast.parse(frozen).body if isinstance(n,ast.FunctionDef) and n.name=='_native_kernel_seed')
assert hashlib.sha256(ast.get_source_segment(frozen,n).encode()).hexdigest()==legacyseed['legacy_seed_sha256']
r={'status':'PASS','review_inputs_sha256':sha(OUT/'review-inputs.json'),'review_input_files':len(manifest['files']),'external_antecedents':len(inputs['external_antecedents']),'original_seed_payload_manifest_bound':True,'legacy_root_stage_exact_fd23_source':True,'legacy_seed_exact_frozen_function':True}
(OUT/'reviews/b/audit-inputs.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r))
