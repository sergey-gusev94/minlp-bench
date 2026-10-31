import json,re,subprocess,os
from pathlib import Path
out=Path(__file__).parent
baseline=Path('/home/sgusev/build-scip/fix-244-245/release/build/bin/scip')
candidate=out/'build/bin/scip'
(out/'off.set').write_text('lp/threads = 1\nparallel/maxnthreads = 1\nlimits/time = 600\nlimits/nodes = 1000\n')
results=[]
for name in ['graphpart_2pm-0044-0044','graphpart_2g-0044-1601','nvs01','st_e40']:
 values=[]
 for arm,binary in [('base',baseline),('base-2',baseline),('candidate-1',candidate),('candidate-2',candidate)]:
  path=Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(name+'.nl')
  r=subprocess.run([str(binary),'-s',str(out/'off.set'),'-c','read '+str(path),'-c','optimize','-c','display statistics','-c','quit'],capture_output=True,text=True,timeout=90,env={**os.environ,**{key:"1" for key in ["OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","BLIS_NUM_THREADS"]}})
  (out/(name+'.'+arm+'.log')).write_text(r.stdout+r.stderr)
  get=lambda key: re.search(r'^\s*'+key+r'\s*:\s*([^\n]+)',r.stdout,re.M).group(1)
  lpsection=r.stdout.split("LP                 :",1)[1].split("NLP relaxation",1)[0]
  row={'status':get('SCIP Status'),'objective':float(get('Primal Bound').split()[0]),'bound':float(get('Dual Bound').split()[0]),'nodes':get('Solving Nodes'),'lp':[(a,int(v.split()[1]),int(v.split()[2])) for a,v in re.findall(r'^\s*(primal LP|dual LP|lex dual LP|barrier LP|resolve instable|diving/probing LP|strong branching|conflict analysis)\s*:\s*([^\n]+)',lpsection,re.M)]}
  values.append(row)
 assert values[0]==values[1]==values[2]==values[3],(name,values)
 results.append({'name':name,'identical':True,'repetitions':{'baseline':2,'candidate':2},**values[0]})
 print(name,values[0])
(out/'offcheck-results.json').write_text(json.dumps(results,indent=2))
