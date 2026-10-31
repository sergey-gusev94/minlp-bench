"""Refresh only the new JC04 layer/receipt hashes after a ROOT prose fix."""
from pathlib import Path
import hashlib,json,re,shutil
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-jc01-integration-636ec01')
N=R/'report/data/jc01-certificate-integration-636ec01'
def j(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def oh(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def dump(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
sp=R/'report/data/campaign-execution/current-source-chapters.json';sources=j(sp)
s=next(x for x in sources['features'] if x['solver']=='scip' and x['feature']=='shared-scalar-cubic-cuts')
for layer in ['chapter','theory','discussion','implementation','results','provenance']:s[layer+'_sha256']=sha(R/s[layer])
dump(sp,sources)
rp=R/'report/data/measured-topic-extension/jc04-r1/acceptance.json';receipt=j(rp);receipt['source_sha256']=oh(s);dump(rp,receipt)
mp=R/'report/data/campaign-decisions/measured-decisions.json';matrix=j(mp);record=matrix[-1];assert record['feature']=='scip-shared-scalar-cubic-cuts'
assert receipt['record_sha256']==oh({k:v for k,v in record.items() if k not in ('root_receipt','root_receipt_sha256')})
record['root_receipt_sha256']=sha(rp);dump(mp,matrix)
tp=R/'report/data/measured-topic-extension/tranche.json';t=j(tp);assert t['admissions'][-1]['feature']==record['feature'];t['admissions'][-1]['acceptance']['sha256']=sha(rp);dump(tp,t)
p=R/'report/tools/measured_extension.py';s=p.read_text();s,n=re.subn(r"(?m)^TRANCHE_SHA256 = '[0-9a-f]{64}'$","TRANCHE_SHA256 = '"+sha(tp)+"'",s);assert n==1;p.write_text(s)
p=N/'ROOT-jc04-normalization.json';a=j(p);a['accepted_receipt']['sha256']=sha(rp);dump(p,a)
paths=set(j(D/'publication-paths.json'));dst=N/'refresh-jc04-bindings.py';shutil.copyfile(Path(__file__),dst);paths.add(dst.relative_to(R).as_posix());dump(D/'publication-paths.json',sorted(paths))
print(json.dumps({'status':'NEW_JC04_BINDINGS_REFRESHED','acceptance_sha256':sha(rp),'tranche_sha256':sha(tp)}))
