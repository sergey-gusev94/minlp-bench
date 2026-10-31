from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,hashlib,os,sys,resource
P=Path(__file__).resolve().parent
CORP=Path('/home/sgusev/minlp-bench-data/minlplib/nl'); full=Path('/home/sgusev/repo/minlp-bench/sets/full.txt')
MODE=sys.argv[1]; names=full.read_text().split() if len(sys.argv)<3 else Path(sys.argv[2]).read_text().split()
(P/'strict-native').mkdir(exist_ok=True)
def limits():
 resource.setrlimit(resource.RLIMIT_AS,(4*1024**3,4*1024**3));resource.setrlimit(resource.RLIMIT_FSIZE,(16*1024**2,16*1024**2))
def parse(s):
 vs={};sq={};edges={};points=[];point=None
 def finish():
  if point is None:return
  centers=[]
  for c in vs:
   good=lambda v:abs(vs[v]['lo'])<1e20 and abs(vs[v]['hi'])<1e20 and vs[v]['lo']<vs[v]['hi']
   diag=lambda v:vs[v]['type']==0 or v in sq and (MODE=='raw' or sq[v]['aux']>=0 and sq[v]['pos']>0)
   if not good(c) or not diag(c):continue
   leaves=[]
   for e,t in edges.items():
    if c not in e:continue
    l=e[1] if e[0]==c else e[0]
    if l!=c and good(l) and diag(l):leaves.append({'id':l,'bothlocks':t['pos']>0 and t['neg']>0,'aux':t['aux']})
   # Four distinct leaves is the useful target; repeated-only gaps are not counted as higher-order increment.
   if len(leaves)>=4 and not(vs[c]['type']==0 and all(vs[x['id']]['type']==0 for x in leaves)):
    centers.append({'id':c,'name':vs[c]['name'],'leaves':leaves,'vars':{str(v):vs[v] for v in [c]+[x['id'] for x in leaves]},'squares':{str(v):sq.get(v) for v in [c]+[x['id'] for x in leaves]}})
  points.append({'point':point,'centers':centers,'vars':len(vs),'squares':len(sq),'products':len(edges),'missing_square_aux':sum(t['aux']<0 for t in sq.values())})
 for line in s.splitlines():
  t=line.split('\t')
  try:
   if t[0]=='POINT':
    finish();point=list(map(int,t[1:]));vs={};sq={};edges={}
   elif t[0]=='VAR':vs[int(t[1])]={'name':t[2],'type':int(t[3]),'lo':float.fromhex(t[4]),'hi':float.fromhex(t[5]),'value':float.fromhex(t[6])}
   elif t[0] in ('SQUARE','PRODUCT'):
    a,b,q,pos,neg=map(int,t[1:6]);r={'aux':q,'pos':pos,'neg':neg,'value':float.fromhex(t[6])}
    if t[0]=='SQUARE':sq[a]=r
    elif MODE=='raw' or q>=0:edges[tuple(sorted([a,b]))]=r
  except (ValueError,IndexError):pass
 finish();return points
def one(name):
 f=CORP/(name+'.nl');log=P/'strict-native'/(name+'.log');ret=None;timeout=False
 try:
  with log.open('w') as out:r=subprocess.run([str(P/'carriers-strict'),MODE,str(f)],stdout=out,stderr=subprocess.STDOUT,env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1'),timeout=12,preexec_fn=limits);ret=r.returncode
 except subprocess.TimeoutExpired:timeout=True
 data=log.read_text(errors='replace');points=parse(data)
 return {'name':name,'input_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'returncode':ret,'timeout':timeout,'complete':'END\t' in data,'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),'points':points}
with ThreadPoolExecutor(max_workers=4) as pool:
 result=[]
 for r in pool.map(one,names):
  result.append(r)
  if len(result)%100==0:print(MODE,len(result),flush=True)
(P/('strict-native-census.json')).write_text(json.dumps({'mode':MODE,'binary_sha256':hashlib.sha256((P/'carriers-strict').read_bytes()).hexdigest(),'full_list_sha256':hashlib.sha256(full.read_bytes()).hexdigest(),'limits':{'process_wall_s':12,'solver_time_s':3,'nodes':1,'observer_points':12,'AS_GiB':4,'output_MiB':16,'workers':4},'instances':result},indent=2)+'\n')
admitted=[r['name'] for r in result if any(p['centers'] for p in r['points'])]
(P/('strict-native-structural.txt')).write_text(''.join(x+'\n' for x in admitted));print('done',len(result),'structural',len(admitted),admitted,flush=True)
