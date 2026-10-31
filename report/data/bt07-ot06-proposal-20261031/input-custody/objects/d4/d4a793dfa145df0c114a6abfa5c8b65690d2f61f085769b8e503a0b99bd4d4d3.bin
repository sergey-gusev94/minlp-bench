from pathlib import Path
import subprocess, hashlib, json
P=Path(__file__).resolve().parent
records=[]
def save(rel,data,origin,**kw):
    q=P/'inputs'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data)
    records.append(dict(path=str(q.relative_to(P)),origin=origin,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data),**kw))
def physical(path,rel): save(rel,Path(path).read_bytes(),path)
physical('/home/sgusev/work/minlp-theory-speed-20261030/parallel-theory-next-20261031/BT06-TASK.md','BT06-TASK.md')
notes=Path('/home/sgusev/repo/minlp-notes')
for path in ['AGENTS.md','research-20261026-bound-tightening/AGENTS.md']:
    physical(str(notes/path),'notes/'+path)
for name in ['fast-forest-bulk','forest-certificates','fast-forest-messages','forest-cutoff']:
    for file in ['RESULTS.md','LOCAL-AUDIT.md','VERIFICATION.md']:
        path=notes/'research-20261026-bound-tightening/directions'/name/file
        if path.is_file(): physical(str(path),'notes/'+str(path.relative_to(notes)))
repos={
'discopt':('/home/sgusev/repo/discopt-dev/.git','8740242d1688072bd9b444cc106a5b2370ccad86',[
 'crates/discopt-core/src/lp/mod.rs','crates/discopt-core/src/lp/simplex/mod.rs','crates/discopt-core/src/lp/simplex/presolve.rs','crates/discopt-core/src/presolve/aggregate.rs','crates/discopt-core/src/presolve/eliminate.rs','crates/discopt-core/src/presolve/obbt.rs','crates/discopt-core/src/bnb/obbt_sweep.rs','python/discopt/_relax/obbt.py','python/discopt/decomposition/_linear.py']),
'scip':('/home/sgusev/repo/scip-dev/.git','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',[
 'src/scip/cons_linear.c','src/scip/cons_components.c','src/scip/presol_dualagg.c','src/scip/presol_dualinfer.c','src/scip/prop_obbt.c','src/scip/lp.c','src/scip/scip_lp.h'])}
for label,(gd,rev,paths) in repos.items():
    def git(*args):return subprocess.check_output(['git','--git-dir='+gd,*args])
    save(label+'/commit.txt',git('cat-file','-p',rev),gd+' '+rev)
    tree=git('ls-tree','-r','--full-tree',rev);save(label+'/tree.txt',tree,gd+' '+rev+' recursive tree')
    for path in paths:
        data=git('show',rev+':'+path);oid=git('rev-parse',rev+':'+path).decode().strip()
        actual=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        assert actual==oid
        save(label+'/'+path,data,gd+' '+rev+':'+path,git_blob=oid,git_blob_verified=True)
report='/home/sgusev/worktrees/minlp-campaign-report';rev='f3be14920181387a7ec71b1fa7ee6c6d3438bb25'
for path in ['report/chapters/development-status.tex','report/chapters/coverage-appendix.tex','report/decisions.csv']:
    data=subprocess.check_output(['git','-C',report,'show',rev+':'+path]);save('report/'+Path(path).name,data,report+' '+rev+':'+path)
(P/'inputs/index.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps({'frozen_files':len(records),'bytes':sum(x['bytes'] for x in records),'source_blobs_authenticated':sum(x.get('git_blob_verified',False) for x in records)},indent=2))
