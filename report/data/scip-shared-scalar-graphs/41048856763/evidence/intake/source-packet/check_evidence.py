"""Read-only validation of final payload and native qualification evidence."""
from pathlib import Path
import hashlib,json,re,subprocess
R=Path(__file__).resolve().parent
C=Path('/home/sgusev/repo/scip-dev')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run():
 head=subprocess.check_output(['git','-C',str(C),'rev-parse','HEAD'],text=True).strip()
 assert not subprocess.check_output(['git','-C',str(C),'status','--porcelain'])
 build=json.loads((R/'build.json').read_text());assert head==build['head']
 assert sha(R/'scip')==build['binary_sha256']
 for p,h in build['source_sha256'].items():assert sha(Path(p))==h,p
 tb=json.loads((R/'test-build.json').read_text());assert head==tb['head'] and sha(R/'native-test')==tb['binary_sha256']
 for p,h in tb['source_sha256'].items():assert sha(Path(p))==h,p
 obs=json.loads((R/'controls.json').read_text());assert len(obs)==12
 for model in ['waterno2_06','nuclearva']:
  group=[x for x in obs if x['model']==model];assert len(group)==6
  assert all(x['fields']==group[0]['fields'] for x in group)
  assert all(x['returncode']==0 and x['wall_seconds']<180 for x in group)
  for x in group:
   assert x['binary_sha256']==(build['binary_sha256'] if x['label']=='off' else json.loads((R/'authentication.json').read_text())['baseline_binary_sha256'])
   assert 'time limit reached' not in (R/x['log']).read_text().lower()
 log=(R/'activation-controls.log').read_text();rows=[x for x in log.splitlines() if x.startswith('READBACK')]
 assert len(rows)==2
 for row in rows:
  assert 'rhs=0x0p+0 constant=0x0p+0 local=0 n=2' in row
  assert 't_x96:-0x1.999999999999ap-1 t_x942:0x1p+0' in row
 assert 'accepted=1 applied=1 source_triples=78 renamed=54 points=1 nonviolated=49 weak=5 rows=1' in log
 assert 'PASS ordinary-route' in log
 ordinary=(R/'activation-ordinary.log').read_text();line=next(x for x in ordinary.splitlines() if x.strip().startswith('sharedscalar'));assert line.split(':',1)[1].split()[6]=='1' and line.split(':',1)[1].split()[11]=='1',line
 assert 'PASS source grammar' in (R/'native-tests.log').read_text()
 nonmatch=json.loads((R/'nonmatch.json').read_text());assert nonmatch['fields']==[x for x in obs if x['model']=='nuclearva'][0]['fields']
 assert nonmatch['returncode']==0 and nonmatch['applied_rows']==0 and nonmatch['binary_sha256']==build['binary_sha256']
 before=json.loads((R/'upstream-before.json').read_text())
 for p,h in before.items():assert sha(Path(p))==h,p
 corpus=json.loads((R/'full1609-identities.json').read_text());assert len(corpus)==1609
 assert not re.search(r'Overfull|! LaTeX Error', (R/'latex-build-second.log').read_text())
 text=(R/'report-readback.txt').read_text();compact=re.sub(r'\s','',text)
 for token in ['bounded fixed cubic graph pilot','round 47','0.49','49 nonviolations','five','not a speed result','default']:
  assert token.lower().replace(' ','') in compact.lower(),token
 if (R/'content-manifest.json').exists():
  manifest=json.loads((R/'content-manifest.json').read_text());assert manifest['head']==head
  for p,h in manifest['files'].items():assert sha(R/p)==h,p
 return {'status':'PASS','head':head,'repeated_baseline_OFF_observations':12,'preserved_prior_files':len(before),'native_accepted_rows':1,'native_applied_rows':1,'speed_judgment':'NOT STARTED'}
if __name__=='__main__':print(json.dumps(run(),indent=2))
