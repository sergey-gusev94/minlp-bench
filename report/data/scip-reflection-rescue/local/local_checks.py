from pathlib import Path
import json, os, re, shutil, subprocess
ROOT = Path('/home/sgusev/work/minlp-campaign/reflection-rescue/scip')
NL = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
BINARY = {'base': '/home/sgusev/build-scip/fix-244-245/release/build/bin/scip', 'cand': str(ROOT/'build/bin/scip')}
OPTIONS = 'presolving/reflectionrescue/enabled=TRUE'
ENV = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', BLIS_NUM_THREADS='1', LD_LIBRARY_PATH='/home/sgusev/minlp-bench-data/conda/scip-deps/lib')
shutil.copyfile('/home/sgusev/work/minlp-campaign/reflection-rescue/discopt/reflection-cycle-25.nl', ROOT/'reflection-cycle-25.nl')
def path(name): return ROOT/(name+'.nl') if name=='reflection-cycle-25' else NL/(name+'.nl')
def solve(arm, name, enabled, repeat):
    stem=f'881467871d.{name}.{arm}.{"on" if enabled else "off"}.{repeat}'
    settings={'lp/threads':'1','parallel/maxnthreads':'1','limits/nodes':'1','limits/time':'3600','display/verblevel':'5'}
    if arm=='cand': settings['presolving/reflectionrescue/enabled']='TRUE' if enabled else 'FALSE'
    file=ROOT/(stem+'.set'); file.write_text(''.join(f'{k} = {v}\n' for k,v in settings.items()))
    sol=ROOT/(stem+'.sol')
    command=[BINARY[arm],'-s',str(file),'-c',f'read {path(name)}','-c','optimize','-c','display statistics']
    if enabled: command+=['-c',f'write solution {sol}']
    command+=['-c','quit']
    p=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,env=ENV,timeout=120)
    log=p.stdout; logfile=ROOT/(stem+'.log');logfile.write_text(log)
    if p.returncode or 'unknown parameter' in log or 'Error <' in log: raise RuntimeError(stem+' process/configuration error')
    def match(pattern):
        m=re.search(pattern,log,re.M)
        if not m:raise RuntimeError(stem+' missing '+pattern)
        return m.group(1).strip()
    lp={}
    block=log.split('LP                 :',1)[1]
    for line in block.splitlines()[1:]:
        if not line.startswith('  '):break
        if ':' not in line:continue
        key,tokens=line.split(':',1); tokens=tokens.split()
        if len(tokens)>=3 and tokens[2].isdigit():lp[key.strip()]=int(tokens[2])
    result=dict(status=match(r'^SCIP Status\s*:\s*(.+)$'),objective=match(r'^Primal Bound\s*:\s*(\S+)'),bound=match(r'^Dual Bound\s*:\s*(\S+)'),nodes=int(match(r'^Solving Nodes\s*:\s*(\d+)')),lp_iterations=lp,activated='reflectionrescue: exact carrier' in log,command=command,log=str(logfile))
    if enabled:
        assert result['activated'] and 'optimal solution found' in result['status'],result
        result['solution_file']=str(sol)
    return result
results=dict(commit='881467871d671a92c080dd09b3836329cf4a0a43',cand_opts=OPTIONS,activation={},offcheck={},threads=1,node_limit=1,time_limit=3600,timing_claim=False)
for name,expected in [('reflection-cycle-25',-25),('autocorr_bern30-23',-30460),('autocorr_bern35-26',-55288)]:
    result=solve('cand',name,True,1)
    assert float(result['objective'])==expected and float(result['bound'])==expected
    results['activation'][name]=result
for name in ['reflection-cycle-25','nvs03','nvs06','autocorr_bern20-03']:
    rows=[solve(arm,name,False,repeat) for arm in ['base','cand'] for repeat in [1,2]]
    fields=['status','objective','bound','nodes','lp_iterations']
    comparable=[json.dumps({k:r[k] for k in fields},sort_keys=True) for r in rows]
    assert len(set(comparable))==1,(name,rows)
    assert not any(r['activated'] for r in rows)
    results['offcheck'][name]=rows
(ROOT/'local-results.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
