"""Bounded read-only native root observer launcher; no feature activation."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,json,os,subprocess,sys,time
from census import P,CORP,parse,paths,sha

def one(name):
    log=P/'delayed2'/(name+'.log'); before=time.monotonic(); ret=None; timeout=False
    cmd=['prlimit','--as=4294967296','--fsize=16777216','--',str(P/'observer-delayed'),'native',str(CORP/(name+'.nl'))]
    with log.open('w') as out:
        try:
            ret=subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT,env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1'),timeout=20).returncode
        except subprocess.TimeoutExpired: timeout=True
    ps=list(parse(log)); examples=[{'point':q,'path':p} for q,vs,sq,ed in ps for p in paths(vs,sq,ed,True)]
    return {'name':name,'command':cmd,'returncode':ret,'timeout':timeout,'wall_seconds':time.monotonic()-before,'nl_sha256':sha(CORP/(name+'.nl')),'log_sha256':sha(log),'points':len(ps),'complete':'END\t' in log.read_text(errors='replace'),'structural_examples':examples}

if __name__=='__main__':
    names=(P/(sys.argv[1] if len(sys.argv)>1 else 'delayed2-prospective.txt')).read_text().split()
    (P/'delayed2').mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows=[]
        for r in pool.map(one,names):
            rows.append(r)
            if len(rows)%25==0: print('captured',len(rows),flush=True)
    (P/'delayed2-census.json').write_text(json.dumps({'observer_sha256':sha(P/'observer-delayed'),'build_receipt_sha256':sha(P/'build-observer-delayed.json'),'prospective_sha256':sha(P/(sys.argv[1] if len(sys.argv)>1 else 'delayed2-prospective.txt')),'limits':{'root_nodes':1,'solver_seconds':10,'process_seconds':20,'observations':64,'address_space_bytes':4294967296,'output_bytes':16777216,'workers':4,'lp_threads':1,'parallel_maxnthreads':1},'instances':rows},indent=2)+'\n')
    admitted=[r['name'] for r in rows if r['structural_examples']]
    (P/'delayed2-structural.txt').write_text(''.join(n+'\n' for n in admitted))
    print('done',len(rows),'structural',len(admitted),'points',sum(r['points']>0 for r in rows),'timeouts',sum(r['timeout'] for r in rows))
