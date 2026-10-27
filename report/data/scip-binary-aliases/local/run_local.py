from pathlib import Path
import subprocess, json, re, csv
ROOT=Path('/home/sgusev/work/minlp-campaign/binary-aliases')
BASE=Path('/home/sgusev/build-scip/fix-244-245/release/build/bin/scip')
CAND=Path('/home/sgusev/build-scip/minlp-campaign-20261027/binary-aliases/bin/scip')
NL=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
common='lp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 1\nlimits/time = 1000\n'
for label,opt in [('base',''),('off','presolving/binaryaliases/enabled = FALSE\n'),('on','presolving/binaryaliases/enabled = TRUE\n')]:
 (ROOT/f'{label}.set').write_text(common+opt)
def run(binary,settings,instance,tag):
 cmd=[str(binary),'-s',str(ROOT/f'{settings}.set'),'-c',f'read {NL/(instance+".nl")}','-c','optimize','-c','display statistics','-c','quit']
 cp=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=180)
 (ROOT/f'{tag}.log').write_text(cp.stdout)
 if cp.returncode or 'ERROR:' in cp.stdout:
  raise RuntimeError(tag+' failed')
 fields={}
 for key,pattern in [('status',r'^SCIP Status\s*:\s*(.*)$'),('objective',r'^Primal Bound\s*:\s*([^\s]+)'),('bound',r'^Dual Bound\s*:\s*([^\s]+)'),('nodes',r'^Solving Nodes\s*:\s*(.*)$')]:
  found=re.findall(pattern,cp.stdout,re.M)
  if not found:raise RuntimeError(f'{key} missing {tag}')
  fields[key]=found[0] if found else None
 # Sum of the printed LP iteration columns is timing-independent; include
 # both primal and dual/resolvediving LP sections in the raw evidence below.
 lp=[]
 inlp=False
 for line in cp.stdout.splitlines():
  if line.startswith('LP                 :'):inlp=True
  elif inlp and not line.startswith(' '):inlp=False
  if inlp:
   lp.append(line)
 fields['lp_statistics']=lp
 fields['lp_iterations']={}
 for line in lp[1:]:
  if ':' in line:
   label, values=line.split(':',1)
   pieces=values.split()
   if len(pieces)>=3 and pieces[2].isdigit():fields['lp_iterations'][label.strip()]=int(pieces[2])
 fields['command']=cmd
 return fields
out={'cand_opts':'presolving/binaryaliases/enabled=TRUE','offcheck':{},'activation':{}}
for name in ['nvs04','gear','autocorr_bern20-03','nvs09']:
 rows={}
 for label,binary,settings in [('base1',BASE,'base'),('base2',BASE,'base'),('cand1',CAND,'off'),('cand2',CAND,'off')]:
  rows[label]=run(binary,settings,name,f'offcheck-{name}-{label}')
 comparable=[{k:v for k,v in r.items() if k!='command'} for r in rows.values()]
 # Strip time-dependent LP table columns separately in the next revision;
 # preserve raw sections but compare actual iteration counts only.
 for r in comparable:
  r.pop('lp_statistics',None)
 if any(x!=comparable[0] for x in comparable):raise AssertionError((name,comparable))
 out['offcheck'][name]=rows
for name in ['chimera_k64ising-01','chimera_k64ising-02','ising2_5-300_5555']:
 r=run(CAND,'on',name,f'activation-{name}')
 text=(ROOT/f'activation-{name}.log').read_text()
 r['presolver_statistics']=re.findall(r'^  binaryaliases\s*:(.*)$',text,re.M)
 out['activation'][name]=r
(ROOT/'local-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
