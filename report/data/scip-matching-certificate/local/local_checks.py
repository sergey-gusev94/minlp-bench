"""Native matching exact-option activation and deterministic 2+2 off-check."""
from pathlib import Path
import json,os,re,subprocess
HERE=Path(__file__).resolve().parent
BASE='/home/sgusev/build-scip/fix-244-245/release/build/bin/scip'
CAND='/home/sgusev/build-scip/minlp-campaign-20261027/scip-matching-certificate/bin/scip'
ENV=dict(os.environ,**{k:'1' for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS')})
COMMON='lp/threads = 1\nparallel/maxnthreads = 1\nlimits/time = 300\nlimits/nodes = 20\n'
(HERE/'off.set').write_text(COMMON)
(HERE/'feature.set').write_text(COMMON+'presolving/matchingcert/enabled = TRUE\n')
def solve(exe,path,setting,label):
    out=subprocess.run([exe,'-s',str(HERE/setting),'-c',f'read {path} optimize display statistics quit'],env=ENV,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=120,check=True).stdout
    (HERE/(label+'.log')).write_text(out)
    def field(s):
        found=re.findall(r'^'+s+r'\s*:\s*(.*)$',out,re.M)
        return found[0] if found else None
    lp=out.split('\nLP                 :',1)[1].split('\nNLP relaxation',1)[0]
    iterations={}
    for line in lp.splitlines():
        match=re.match(r'\s{2}([^:]+):\s+\S+\s+\d+\s+(\d+)',line)
        if match:iterations[match[1].strip()]=int(match[2])
    return dict(status=field('SCIP Status'),objective=field('Primal Bound').split(' (')[0],bound=field('Dual Bound'),nodes=int(field('Solving Nodes').split()[0]),lp_iterations=iterations,activation=re.findall(r'^matchingcert: .*',out,re.M))
targets=[]
for case in json.loads((HERE/'local-models.json').read_text()):
    record=solve(CAND,HERE/(case['name']+'.nl'),'feature.set',case['name']+'.on')
    assert record['activation'],(case,record)
    assert abs(float(record['objective'])-case['expected'])<1e-7,(case,record)
    targets.append(dict(**case,**record))
for path in sorted((HERE.parent/'fixtures').glob('*.nl')):
    record=solve(CAND,path,'feature.set','shared-'+path.stem+'.on')
    assert record['activation'],(path,record)
    targets.append(dict(name='shared-'+path.stem,**record))
(HERE/'targets.json').write_text(json.dumps(targets,indent=2)+'\n')
print('Activation:',len(targets),'constructed native NL targets',flush=True)
off=[]
for name in ('nvs03','nvs10','gear','hadamard_4'):
    records=[solve(exe,Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(name+'.nl'),'off.set',f'{name}.{arm}-off-{repeat}') for arm,exe in (('baseline',BASE),('candidate',CAND)) for repeat in (1,2)]
    assert all(r==records[0] for r in records),(name,records)
    off.append(dict(name=name,identical_four_runs=True,**records[0]))
    print('Off-check:',name,'all4 identical',flush=True)
(HERE/'offcheck.json').write_text(json.dumps(off,indent=2)+'\n')
