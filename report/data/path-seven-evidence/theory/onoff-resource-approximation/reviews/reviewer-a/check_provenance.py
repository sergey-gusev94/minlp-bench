"""Independent read-only frozen-source and official-corpus identity checks."""
from pathlib import Path
import hashlib,subprocess,json,csv,zipfile
P=Path(__file__).resolve().parents[2]
def sha(b):return hashlib.sha256(b).hexdigest()
m=json.loads((P/'inputs/source-manifest.json').read_text());count=0
for x in m['records']:
 if 'full_blob_sha256' not in x:continue
 repo_commit,path=x['origin'].split(':',1);repo,commit=repo_commit.split('@')
 b=subprocess.check_output(['git','-C',repo,'show',commit+':'+path]);assert sha(b)==x['full_blob_sha256']
 blob=subprocess.check_output(['git','-C',repo,'rev-parse',commit+':'+path],text=True).strip();assert blob==x['git_blob']
 excerpt=''.join(f'{i}: {line}\n' for i,line in enumerate(b.decode().splitlines(),1) if x['line_start']<=i<=x['line_end']).encode()
 assert excerpt==(P/x['path']).read_bytes();count+=1
expected=dict((line.split()[1],line.split()[0]) for line in (P/'inputs/harness/data/minlplib.sha256').read_text().splitlines())
C=Path('/home/sgusev/minlp-bench-data/minlplib');archive=(C/'minlplib_nl.zip').read_bytes();assert sha(archive)==expected['minlplib_nl.zip']
metadata=(P/'inputs/corpus/instancedata.csv').read_bytes();assert sha(metadata)==expected['instancedata.csv']
rows={r['name']:r for r in csv.DictReader(metadata.decode().splitlines(),delimiter=';')};census=json.loads((P/'results/census.json').read_text());names=(P/'inputs/harness/sets/full.txt').read_text().split()
assert names==[r['name'] for r in census['files']]
with zipfile.ZipFile(C/'minlplib_nl.zip') as z:
 lookup={Path(n).stem:n for n in z.namelist() if n.endswith('.nl')}
 for rec in census['files']:
  name=rec['name'];b=z.read(lookup[name]);assert sha(b)==rec['sha256'];assert b==(C/'nl'/(name+'.nl')).read_bytes()
  r=rows[name];yes=int(r['ncontvars'])>0 and int(r['nbinvars'])>0 and r['objtype']=='quadratic' and int(r['ngennlcons'])==0 and int(r['nquadcons'])==0
  assert yes==rec['metadata_screen']
  selected=P/'inputs/corpus'/(name+'.nl')
  if selected.exists():assert selected.read_bytes()==b
selected=[x for x in census['files'] if x['metadata_screen']];ranked=sorted(selected,key=lambda x:(int(x['metadata']['nvars']),x['name']))
assert {x['name'] for x in ranked[:4]}=={'alan','gbd','st_e27','meanvarx'}
assert min((x for x in selected if 'facility' in x['metadata']['application'].lower()),key=lambda x:int(x['metadata']['nvars']))['name']=='fac3'
print(json.dumps({'status':'PASS','frozen_git_excerpts':count,'official_archive_and_metadata_pins':True,'official_NL_byte_identities':len(census['files']),'screen_count':len(selected),'four_smallest_plus_facility_cohort_verified':True,'native_execution':False},indent=2))
