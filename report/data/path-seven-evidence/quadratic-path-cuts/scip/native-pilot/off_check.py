from pathlib import Path
import subprocess,json,time,hashlib,re,concurrent.futures
P=Path(__file__).resolve().parent;B=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d/release/bin/scip');sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(B)=='b5cef6077b523e2267f1e41590571dba1ae358b08e6ea572699bfaf6fbbdb006'
opts=(P/'on.set').read_text().replace('separating/pathcuts/enabled = TRUE\n','')
(P/'baseline.set').write_text(opts);(P/'off.set').write_text(opts+'separating/pathcuts/enabled = FALSE\n')
def signature(out):
 def last(pattern):
  x=re.findall(pattern,out,re.M);assert x,pattern;return x[-1]
 lps={}
 for key in ['primal LP','dual LP','lex dual LP','barrier LP','diving/probing LP','strong branching']:
  # Iteration components including probing and strong branching, not just root LP.
  line=re.findall(r'^  '+re.escape(key)+r'\s*:\s*(.*)$',out,re.M)
  if line:
   cols=line[-1].split();lps[key]=cols[1:3]
 return {'status':last(r'^SCIP Status\s*:\s*(.*)$'),'primal':last(r'^  Primal Bound\s*:\s*(\S+)'),'dual':last(r'^  Dual Bound\s*:\s*(\S+)'),'nodes':last(r'^Solving Nodes\s*:\s*(.*)$'),'LP_calls_iterations':lps}
def run(item):
 name,arm,repeat=item;binary=B if arm=='baseline' else P/'release/scip';params=P/('off.set' if arm=='off' else 'baseline.set');cmd=[str(binary),'-s',str(params),'-c','read /home/sgusev/minlp-bench-data/minlplib/nl/'+name+'.nl','-c','optimize','-c','display statistics','-c','checksol','-c','quit'];start=time.monotonic()
 r=subprocess.run(cmd,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=120);file=P/f'off-{name}-{arm}-{repeat}.log';file.write_text(r.stdout);assert r.returncode==0;assert 'time limit reached' not in r.stdout;assert 'pathcuts: certified' not in r.stdout
 return {'name':name,'arm':arm,'repeat':repeat,'command':cmd,'binary_sha256':sha(binary),'log':file.name,'log_sha256':sha(file),'wall':time.monotonic()-start,'signature':signature(r.stdout)}
items=[(n,a,r) for n in ['nvs17','nvs19','nvs24','ex4_1_1'] for a in ['baseline','off','default'] for r in range(2)]
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:res=list(ex.map(run,items))
for name in {x['name'] for x in res}:
 sig=[r['signature'] for r in res if r['name']==name];assert all(s==sig[0] for s in sig),name
(P/'off-check.json').write_text(json.dumps({'PASS':True,'scope':'Two repeated pristine AB5, two explicit OFF and two branch-default solves per official model. Time nonbinding; identical status/primal/dual/nodes and every LP calls/iteration component. Local costs are not speed evidence.','results':res},indent=2)+'\n');print('PASS repeated OFF/default across four models, 24 solves')
