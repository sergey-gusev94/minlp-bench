from pathlib import Path
import subprocess, hashlib, json, ast
root=Path('/home/sgusev/worktrees/minlp-variable-layout-epoch');out=Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/discopt-miqp-result-authority-20261031')
def git(*args): return subprocess.check_output(['git','-C',str(root),*args])
base='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'; head=git('rev-parse','HEAD').decode().strip()
changed=git('diff','--name-only',base,head).decode().splitlines()
more=['python/discopt/_source_capture.py','python/discopt/_certified_solve.py','python/discopt/_certified_views.py','python/discopt/solvers/_root_presolve.py','python/discopt/solvers/qp_pounce.py','python/discopt/solver_tuning.py','crates/discopt-core/src/bnb/branching.rs']
base_files=set(git('ls-tree','-r','--name-only',base).decode().splitlines())
records={}
for f in changed+more:
    before=git('show',base+':'+f) if f in base_files else None
    after=git('show',head+':'+f)
    assert after==(root/f).read_bytes()
    for label,data in [('base',before),('head',after)]:
        if data is None: continue
        p=out/('source-'+label)/f;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    records[f]={'base_sha256':None if before is None else hashlib.sha256(before).hexdigest(),'head_sha256':hashlib.sha256(after).hexdigest(),'changed':f in changed}
before=ast.parse((out/'source-base/python/discopt/solver.py').read_text());after=ast.parse((out/'source-head/python/discopt/solver.py').read_text());guards={}
for name in ['_solve_miqp_bb','_solve_nlp_bb','_withhold_stale_certificate','_matrix_solution_feasible']:
    def dump(tree): return ast.dump(next(n for n in ast.walk(tree) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name==name),include_attributes=False)
    x,y=dump(before),dump(after);assert x==y,name;guards[name]={'unchanged_AST_sha256':hashlib.sha256(x.encode()).hexdigest()}
(out/'source-map.json').write_text(json.dumps({'base':base,'head':head,'files':records,'unchanged_guards':guards},indent=2)+'\n')
(out/'commits.txt').write_bytes(git('log','--format=fuller',base+'..'+head))
(out/'source.patch').write_bytes(git('diff','--binary',base,head));(out/'commits.patch').write_bytes(git('format-patch','--stdout',base+'..'+head))
print('Bound',len(records),'files and',len(guards),'unchanged consequential guards')
