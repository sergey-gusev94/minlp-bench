from pathlib import Path
import hashlib,json,gzip,subprocess,sys,datetime
P=Path(__file__).resolve().parents[2];A=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
sha=lambda b:hashlib.sha256(b).hexdigest()
inv=json.loads((P/'copy-omission-inventory.json').read_text());checks=[]
for x in inv['files']:
 a=x['action']
 if a=='reference':b=subprocess.check_output(['git','-C',str(R),'show',x['commit']+':'+x['path']])
 elif a=='copy':b=(P/x['path']).read_bytes()
 else:b=Path(x['source']).read_bytes()
 if a!='omit':
  assert sha(b)==x['stored_sha256'];b=gzip.decompress(b) if x['encoding']=='gzip' else b
 assert sha(b)==x['sha256'] and len(b)==x['bytes']
 checks.append({'source':x['source'],'sha256':x['sha256'],'action':a,'path':x.get('path')})
cc=json.loads((P/'concurrent-context.json').read_text());six={}
for s,h in cc['old_book_six_layers_unchanged'].items():
 b=(R/s).read_bytes();assert sha(b)==h;six[s]=h
assert b'HISTORY_SHA256 = None' in (R/'report/tools/source_history.py').read_bytes();assert not (R/'report/data/source-history/revisions.json').exists()
# Derive independent cost and quality aggregate contract from independently checked raw scalar data.
D=P.parent/'download/bench-41010901828';raw=[json.loads(x) for x in (D/'results.jsonl').read_text().splitlines()];author=json.loads((P/'derived/analysis.json').read_text());cost={}
for a in ['base','cand']:
 rs=sorted([x for x in raw if x['arm']==a],key=lambda x:x['name']);c={}
 for k in ['wall','load_time','solver_time']:
  xs=[x[k] for x in rs if x.get(k) is not None];r={'n':len(xs),'sum':sum(xs),'max':max(xs),'over60':sum(x>60 for x in xs),'over120':sum(x>120 for x in xs)};assert r==author['cost'][a][k];c[k]=r
 cost[a]=c
out={'scope':'Review A immutable reference/cost/preservation check only','input_dispositions_verified':len(checks),'input_hashes':checks,'R1_six_layers':six,'source_history_none':True,'revisions_absent':True,'cost_verified':cost,'versions':{'python':sys.version},'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(A/'bindings.json').write_text(json.dumps(out,indent=2)+'\n');print('Verified',len(checks),'input dispositions, current six R1 layers, source-history absence and exact cost aggregates.')
