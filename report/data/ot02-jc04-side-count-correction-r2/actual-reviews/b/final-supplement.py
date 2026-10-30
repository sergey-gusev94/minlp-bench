from pathlib import Path
import json,re,hashlib,subprocess
B=Path(__file__).parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');I=R/'report/data/ot02-results-41097288193-b883/evidence/intake/intake';P=B/'recovered/post/P';load=lambda p:json.loads(p.read_bytes());sha=lambda b:hashlib.sha256(b).hexdigest()
raw=lambda p:[json.loads(x) for x in p.read_text().splitlines()]
a=[x for x in raw(I.parent/'canonical/results.jsonl') if x['arm']=='base'];o=[x for x in raw(I/'origin40779254550/results.jsonl') if x['arm']=='base'];assert a==o and len(a)==1609
pairs=load(I/'paired-all1609.json');qualities=load(I/'all-limit-quality.json')['rows'];assert qualities==[x['quality'] for x in pairs if x['quality']['any_limit']]
# Native summary controls: ignore timers/rates, retain every printed LP count including extras.
controls=[]
for run in ['retry1','ordinary2','observer1','observer2']:
 t=(P/'native'/run/'stdout.log').read_text();section=t.split('LP                 :',1)[1].split('NLP relaxation',1)[0];lp={}
 for line in section.splitlines():
  if ':'not in line:continue
  name,values=line.split(':',1);v=values.split()
  if len(v)<3:continue
  lp[name.strip()]=[v[1],v[2]]+([v[6]] if len(v)>6 else [])+v[7:]
 z={'status':re.findall(r'^SCIP Status\s*:(.*)',t,re.M)[-1].strip(),'primal':re.findall(r'^Primal Bound\s*:\s*(\S+)',t,re.M)[0],'dual':re.findall(r'^Dual Bound\s*:\s*(\S+)',t,re.M)[0],'LP':lp,'final_root_iterations':int(re.search(r'Final Root Iters\s*:\s*(\d+)',t)[1])}
 if controls:assert z==controls[0]['counts']
 assert len(lp)==9 and z['final_root_iterations']==18464
 controls.append({'run':run,'counts':z,'profile_sha256':sha((P/'native'/run/'profile.set').read_bytes())})
failed=(P/'native/ordinary1/stdout.log').read_text();assert 'SCIP Status' not in failed and 'command <parameters> not available' in failed
# Complete side/significance distribution, independently reconstructed in check-jc.
jc=load(B/'jc-results.json');fixed=[x for x in jc['exports'] if x['post'] and x['method']=='fixed' and x['violation'][0]!='-' and x['violation']!='0'];dist={s:{'negative_slacks':sum(x['side']==s for x in fixed),'significant':sum(x['side']==s and x['significant'] for x in fixed)} for s in ['A','B']};assert dist=={'A':{'negative_slacks':12,'significant':0},'B':{'negative_slacks':29,'significant':24}}
result={'BASE_original_raw_sequence_equal':1609,'all_limit_quality_rows_equal':len(qualities),'native_controls':controls,'failed_pre_model_shell_not_success':True,'corrected_side_distribution':dist}
(B/'final-supplement-results.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS full reusedBASE sequence,802quality records,4controls9LPcategories,side distribution')
