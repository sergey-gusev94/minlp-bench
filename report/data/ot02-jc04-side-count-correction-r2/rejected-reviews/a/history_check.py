from pathlib import Path
import subprocess,json,hashlib
R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent;H='b88359fc660a6f595e92334c5240b6a87ca0bff8'
def git(*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*args])
def sha(b):return hashlib.sha256(b).hexdigest()
j=json.loads((R/'report/data/ot02-jc04-followup-integration-b883/publication-inputs.json').read_text());tree={}
for row in git('ls-tree','-rz',H).split(b'\0'):
 if row:
  head,p=row.split(b'\t',1);tree[p.decode()]=head.split()[2].decode()
proc=subprocess.Popen(['git','--no-optional-locks','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
def old(name):
 proc.stdin.write((tree[name]+'\n').encode());proc.stdin.flush();head=proc.stdout.readline().split();size=int(head[2]);b=proc.stdout.read(size);assert proc.stdout.read(1)==b'\n';return b
unchanged=[];modified=[];added=[]
for name in j['actual_main_graph']:
 if name not in tree:added.append(name);continue
 b=old(name);current=(R/name).read_bytes()
 if b==current:unchanged.append(name)
 else:modified.append({'path':name,'old_sha256':sha(b),'current_sha256':sha(current),'old_exact_prefix':current.startswith(b)})
canonical=[]
for name,expected in j['canonical_artifacts'].items():
 b=old(name) if name in tree else None;canonical.append({'path':name,'unchanged_from_b883':b is not None and sha(b)==expected})
protected_names=['report/decisions.csv','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-decisions/measured-decisions.json','report/data/jc01-certificate-integration-636ec01/root-integration.json','report/data/jc01-certificate-integration-636ec01/publication-inputs.json','report/data/measured-topic-extension/jc04-r1/acceptance.json']
old_authority=[]
for name in protected_names:
 b=old(name);old_authority.append({'path':name,'sha256':sha(b),'working_matches_historical':b==(R/name).read_bytes()})
proc.stdin.close();proc.wait()
result={'old_commit':H,'old_graph_sources_unchanged':len(unchanged),'old_graph_unchanged_paths':unchanged,'modified_graph_sources':modified,'added_graph_sources':added,'canonical':canonical,'unchanged_authority':old_authority,'limits':'Historical identity authentication is evidence, not a transferred vote or a complete new semantic audit of every unchanged source.'}
(O/'history-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='old_graph_unchanged_paths'},indent=2))
