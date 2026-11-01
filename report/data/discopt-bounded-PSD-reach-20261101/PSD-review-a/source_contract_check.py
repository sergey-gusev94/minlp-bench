"""Fresh administrative source binding and AST inspection; never executes source."""
import ast, hashlib, json, os, subprocess
from pathlib import Path
OUT=Path(__file__).resolve().parent
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/live-next-wave-20261101')
C=B/'bounded-PSD-reach'
rows=json.loads((B/'DD-reach-review-a/input-manifest.json').read_text())['source_blobs']
checks=[]
for r in rows:
 data=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','show',r['git_commit']+':'+r['git_path']],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
 local=C/'inputs/DD/source-data'/Path(r['git_path']).name
 assert data==local.read_bytes() and len(data)==r['bytes'] and hashlib.sha256(data).hexdigest()==r['sha256']
 checks.append({'git_commit':r['git_commit'],'git_path':r['git_path'],'retained':str(local.relative_to(C)),'sha256':r['sha256'],'bytes':r['bytes'],'matches_git_blob':True})
tree=ast.parse((C/'inputs/DD/source-data/solver.py').read_text())
f=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='_convex_qp_node_lower_bound')
assert all(a.arg!='separable_curvature' for a in f.args.args+f.args.kwonlyargs)
assignment=next(n for n in f.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='D' for t in n.targets))
assert ast.unparse(assignment.value)=='np.maximum(0.0, diagP - (rowsum - np.abs(diagP)))'
recursive=[n for n in ast.walk(f) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id==f.name]
assert len(recursive)==1 and all(k.arg!='separable_curvature' for k in recursive[0].keywords)
controls=json.loads((C/'certificate-controls.json').read_text())['checks']
ind=json.loads((OUT/'independent-results.json').read_text())
for author,own in zip(controls[:5],ind['abstract_controls'][:5]):
 assert author['result']['status']==own['result']['status']
 if author['result']['status']=='PSD-certificate': assert author['result']['pivots']==own['result']['pivots']
assert controls[5]['name']=='unreduced-overflow-before-cancellation' and controls[5]['result']=='Arithmetic'
assert controls[6]['name']=='entry-reservation' and controls[6]['result']=='Budget'
assert controls[7]['clipped_D']==[0,2] and controls[7]['residual_quadratic']==-2
result={'status':'PASS','source_bindings':checks,'producer':{'path':'python/discopt/solver.py','function':f.name,'line':f.lineno,'D_line':assignment.lineno,'D_expression':ast.unparse(assignment.value),'has_owner_bound_remainder_argument':False,'recursive_call_line':recursive[0].lineno,'recursive_call_recomputes_clipped_D':True,'verified_LP_branch_present':any(isinstance(n,ast.Name) and n.id=='_highs_solve_lp' for n in ast.walk(f))},'published_abstract_controls_consistent':8,'entry_cap_static_check':'screen_psd.py::ldl reserves len(upper)+n before dict copy; any positive reservation at entries=262144 refuses; no historical checker executed','range_counter_note':'independent-results counters include the intentional unreduced overflow control; 127 bits is a refused cross-product, not an accepted source intermediate','no_source_execution_import':True,'no_native_call_or_build':True}
with (OUT/'source-contract-checks.json').open('x') as g: json.dump(result,g,indent=2); g.write('\n')
print(json.dumps({'status':'PASS','source_blobs':len(checks),'producer_line':f.lineno,'controls_consistent':8}))
