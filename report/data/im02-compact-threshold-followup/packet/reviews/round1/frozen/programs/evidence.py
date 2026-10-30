"""Check captured evidence identities and selected raw DATA; standard library only."""
from pathlib import Path
import hashlib,json,subprocess,re
P=Path(__file__).resolve().parents[1]
def ck(v,msg):
 if not v:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
entries=json.loads((P/'source-manifest.json').read_text())
for e in entries:
 data=(P/e['path']).read_bytes();ck(len(data)==e['bytes'] and sha(data)==e['sha256'],'capture '+e['path'])
 original=subprocess.check_output(['git','-C',e['origin'],'show',e['commit']+':'+e['git_path']]) if 'commit' in e else Path(e['origin']).read_bytes()
 ck(data==original,'origin changed '+e['path'])
old=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge')
for e in json.loads((old/'content-manifest.json').read_text())['files']:
 b=(old/e['path']).read_bytes();ck(sha(b)==e['sha256'] and len(b)==e['bytes'],'old sealed payload '+e['path'])
j=json.loads((P/'inputs/authorization/ROOT-judgment.json').read_text());ck(sha((P/'inputs/authorization/ROOT-judgment.json').read_bytes())=='0548557f76381ba8f6878f91f6992398135f810d425958f90fbc7c966cb95bc4','ROOT binding')
for r in j['two_fresh_official_DATA_reviews']:
 for k in ['receipt','review','output_manifest']:
  e=r[k];ck(sha(Path(e['path']).read_bytes())==e['sha256'],'official review')
ck(j['ROOT_performance_judgment']=='OFF' and j['override'] is False,'OFF retained')
raw=[]
for side in ['a','b']:
 p=P/('inputs/official-data/'+side+'/frozen');records=[json.loads(s) for s in (p/'results.jsonl').read_text().splitlines()]
 ck(len(records)==3218 and len({(r['name'],r['arm']) for r in records})==3218,'all raw records')
 ck(len({r['name'] for r in records})==1609,'names');raw.append(records)
ck(raw[0]==raw[1],'both independent frozen original data')
selected=[r for r in raw[0] if r['name'] in ['crossdock_15x7','cvxnonsep_psig20','squfl020-150']]
# Strict fixture-specific SCIP original CIP serialization, no general CIP claim.
src=json.loads((P/'inputs/antecedent/inputs/corpus/crossdock_15x7/source.json').read_text())
cip=(P/'inputs/antecedent/results/crossdock_15x7-original.cip').read_text().splitlines()
vars=[s.strip() for s in cip if 'original bounds=' in s];ck(vars[:-1]==[f'[integer] <i{i}>: obj=0, original bounds=[0,1]' for i in range(210)],'CIP original domains');ck(vars[-1]=='[continuous] <nlobjvar>: obj=1, original bounds=[-inf,+inf]','CIP carrier')
lines=[s.strip() for s in cip if s.lstrip().startswith('[nonlinear]')];ck(len(lines)==1,'sole nonlinear use');s=lines[0];prefix='[nonlinear] <objcons>: ';suffix='-<nlobjvar> <= 0;';ck(s.startswith(prefix) and s.endswith(suffix),'CIP epigraph');body=s[len(prefix):-len(suffix)]
terms=re.findall(r'\((\d+)\*<i(\d+)>\)\*<i(\d+)>',body);ck('+'.join(f'({c}*<i{i}>)*<i{j}>' for c,i,j in terms)==body,'whole CIP objective consumed');actual={tuple(sorted((int(i),int(j)))):int(c) for c,i,j in terms};ck(len(actual)==2793 and actual=={tuple(k):int(v) for k,v in src['objective']},'all CIP objective coefficients')
linear=[s.strip() for s in cip if s.lstrip().startswith('[linear]')];ck(len(linear)==44,'CIP all original rows')
for r,s in zip(src['rows'],linear):
 m=re.fullmatch(r'\[linear\] <lc(\d+)>: (.*) (==|<=) (\d+);',s);ck(m is not None,'row syntax');body=m[2];ts=re.findall(r'([+-]?\d*)<i(\d+)>\[I\]',body)
 ck(''.join((c+'<i'+i+'>[I]') for c,i in ts)==body.replace(' ',''),'consume affine CIP row')
 d={(int(i),):int(c) if c not in ['','+','-'] else (-1 if c=='-' else 1) for c,i in ts};d[()]=-int(m[4]);ck(m[3]==r['sense'] and d=={tuple(k):int(v) for k,v in r['polynomial']},'CIP full row')
print(json.dumps({'status':'PASS','capture_count':len(entries),'capture_bytes':sum(e['bytes'] for e in entries),'all_origins_stable':True,'official_OFF_intact':True,'raw_records':3218,'selected_original_raw_records':selected,'SCIP_original_CIP_full_equality':True},indent=2))
