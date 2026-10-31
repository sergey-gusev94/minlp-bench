from pathlib import Path
import tarfile,hashlib,json
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/discopt-certified-affine');O=Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-affine-continuation-20261031/scope')
paths=['crates/discopt-core/src/presolve/'+x+'.rs' for x in ['pass','passes','orchestrator','polynomial']]+['crates/discopt-core/src/expr.rs','crates/discopt-python/src/expr_bindings.rs']+['python/discopt/'+x+'.py' for x in ['solver','_repr_cache','_arena_tape','_nl_expr_compiler','_affine_evaluator','_tape_nlp_evaluator','_point_eval']]+['python/discopt/_relax/problem_classifier.py','python/discopt/solvers/_root_presolve.py','python/discopt/solvers/_convex_kernel.py','python/discopt/validation/feasibility.py','python/discopt/modeling/core.py']
subject=json.loads((P/'SOURCE-SUBJECT.json').read_text());a=P/'builds/corrected-attempt-2/source.tar.gz';records=[]
with tarfile.open(a,'r:gz') as t:
 for n,v in subject['files'].items():
  data=t.extractfile(n).read();assert len(data)==v['bytes'] and hashlib.sha256(data).hexdigest()==v['sha256'],n
 for n in paths:
  data=t.extractfile(n).read();q=O/'inputs'/n;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data);records.append({'path':str(q.relative_to(O)),'source_member':n,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
(O/'frozen-source-inputs.json').write_text(json.dumps({'archive':str(a),'archive_sha256':hashlib.sha256(a.read_bytes()).hexdigest(),'source_subject_sha256':hashlib.sha256((P/'SOURCE-SUBJECT.json').read_bytes()).hexdigest(),'all_three_source_subject_files_match_archive':True,'method':'Fresh stdlib tar member byte reads only; no member imported or executed.','files':records},indent=2)+'\n')
print('captured',len(records),'frozen relevant files; all3 source subject files match final-build archive')
