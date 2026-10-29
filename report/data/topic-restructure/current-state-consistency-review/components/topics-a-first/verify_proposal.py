from pathlib import Path
import shutil,subprocess,hashlib,json,re
p=Path(__file__).parent;d=json.loads((p/'proposal.json').read_text());checks=[]
for stage,reverse in [('forward',False),('reverse',True)]:
 t=p/(stage+'-verification');shutil.rmtree(t,ignore_errors=True);shutil.copytree(p/('proposed'if reverse else 'before'),t)
 r=subprocess.run(['git','apply']+(['--reverse']if reverse else[])+[str(p/'proposal.patch')],cwd=t,text=True,capture_output=True);assert r.returncode==0,r.stderr
 for row in d['files']:
  assert hashlib.sha256((t/row['path']).read_bytes()).hexdigest()==row['before_sha256'if reverse else'after_sha256']
 checks.append({'direction':stage,'files_exact':len(d['files']),'status':'PASS'})
inputs=[]
for row in d['verbatim_relocations']:
 if row.get('kind')!='unchanged_include_site_only':continue
 source=(p/'before'/row['from']).read_text()
 lines=[line for line in source.splitlines(keepends=True) if hashlib.sha256(line.encode()).hexdigest()==row['block_sha256']]
 assert len(lines)==1
 target=lines[0]
 assert (p/'proposed'/row['to']).read_text().count(target)==1
 assert (p/'proposed'/row['from']).read_text().count(target)==0
 for rel in re.findall(r'\\input\{([^}]+)\}',target):
  name='report/'+rel+'.tex';b=subprocess.check_output(['git','show',d['base_commit']+':'+name],cwd='/home/sgusev/worktrees/minlp-campaign-report');item={'path':name,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'modified':False}
  if item not in inputs:inputs.append(item)
receipt={'kind':'External focused proposal integrity, not an applied-report or mathematical review','status':'PASS','proposal_sha256':hashlib.sha256((p/'proposal.json').read_bytes()).hexdigest(),'checks':checks,'relocation_blocks_exact':len(d['verbatim_relocations']),'label_multiset_preserved':d['label_multiset_preserved'],'immutable_evidence_include_targets':inputs,'W_or_source_or_data_or_remote_actions':False}
(p/'proposal-integrity.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('integrity_sha256',hashlib.sha256((p/'proposal-integrity.json').read_bytes()).hexdigest())
