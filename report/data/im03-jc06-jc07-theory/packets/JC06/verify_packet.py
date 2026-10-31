"""Read-only integrity and source-map verification; optional output path is explicit."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import argparse
import hashlib
import json
import subprocess

HERE=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dec(p):return {tuple(k):F(v) for k,v in p}
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out');args=parser.parse_args()
    inputs=json.loads((HERE/'inputs-manifest.json').read_text())
    for r in inputs['files']:assert sha(HERE/r['path'])==r['sha256'],r['path']
    source_files=0
    for solver,repo,commit in [('discopt','/home/sgusev/repo/discopt-dev',inputs['discopt']),('scip','/home/sgusev/repo/scip-dev',inputs['scip'])]:
        base=HERE/'inputs/solvers'/solver
        for p in base.rglob('*'):
            if p.is_file():
                blob=subprocess.check_output(['git','-C',repo,'show',commit+':'+str(p.relative_to(base))])
                assert hashlib.sha256(blob).hexdigest()==sha(p);source_files+=1
    models={d['name']:d for d in json.loads((HERE/'source-models.json').read_text())}
    screen=json.loads((HERE/'source-screen.json').read_text());assert len(models)==155
    counters=Counter()
    for r in screen['rows']:
        m=models[r['name']];assert m['rows'][r['row']]==r['resource_row']
        p=dec(r['resource_row']['polynomial']);s=sorted(k[0] for k in p if len(k)==1)
        assert s==r['support'] and 2<=len(s)<=12 and not any(len(k)>1 for k in p)
        co=[p[(i,)] for i in s];assert all(v>0 for v in co) or all(v<0 for v in co)
        obj=dec(m['objective_min']);block=dec(r['block_objective_min']);rest=dec(r['residual_objective_min'])
        assert not set(block)&set(rest) and obj==block|rest
        assert block=={k:v for k,v in obj.items() if k and set(k)<=set(s)}
        edges=[k for k in block if len(k)==2 and k[0]!=k[1]];assert set(edges)=={tuple(e) for e in r['edges']}
        if edges:
            a,b,c=r['triangle'];assert all(t in edges for t in [(a,b),(a,c),(b,c)])
            assert 'induced graph is not a forest' in r['reasons']
        else:assert 'no induced objective product' in r['reasons']
        counters['rows']+=1;counters['product_rows' if edges else 'zero_product_rows']+=1
    # Independently enumerate eligible rows from the complete captured source maps.
    expected=set()
    for n,m in models.items():
        for i,r in enumerate(m['rows']):
            if r['sense']!='==' or 'polynomial' not in r:continue
            p=dec(r['polynomial']);co=[v for k,v in p.items() if len(k)==1]
            if not any(len(k)>1 for k in p) and 2<=len(co)<=12 and (all(v>0 for v in co) or all(v<0 for v in co)):expected.add((n,i))
    assert expected=={(r['name'],r['row']) for r in screen['rows']}
    assert dict(counters)==screen['counts']
    from check_exact import oracle
    best,_=oracle([-4,-9,-2,-10,9,-1],0,[-89,-218,-164,0,0,-70],{(0,1):382,(1,2):715,(2,3):1000,(3,4):-1000,(4,5):134})
    assert best[0]==-F(27138359,566280)
    gates=json.loads((HERE/'source-cost-gates.json').read_text());assert gates['ready_for_code'] is False
    for g in gates['solvers'].values():
        assert all(g[k].startswith('CLOSED') for k in ['source_gate','native_query_gate','comparator_gate','cost_gate','publication_gate'])
        for r in g['source_refs']:
            p=HERE/r['path'];assert sha(p)==r['sha256'];lines=p.read_text().splitlines()
            assert all(r['needle'] in lines[i-1] for i in r['lines'])
    bound=0
    manifest=HERE/'content-manifest.json'
    if manifest.exists():
        for r in json.loads(manifest.read_text())['files']:
            assert sha(HERE/r['path'])==r['sha256'],r['path'];bound+=1
    result={'status':'PASS','input_files':len(inputs['files']),'immutable_solver_sources':source_files,'source_rows':dict(counters),'reviewed_content_files':bound,'content_manifest_sha256':sha(manifest) if manifest.exists() else None,'native_solves':0,'frozen_checkers_executed':False,'ready_for_code':False}
    if args.out:
        dest=Path(args.out).resolve();assert dest.is_relative_to(HERE) and dest!=manifest;dest.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
