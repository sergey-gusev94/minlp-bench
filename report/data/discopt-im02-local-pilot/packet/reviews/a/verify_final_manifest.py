from pathlib import Path
import hashlib,json,subprocess
H=Path(__file__).resolve().parent;D=H.parents[1];R=Path('/home/sgusev/repo/discopt-dev')
expected='908e06cd04268f452c75792f68f970c3d92e75644759f5bb145945dca58b280b'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=D/'manifest.json';a=json.loads(p.read_text());bad=[]
for r in a['files']:
 b=(D/r['path']).read_bytes()
 if len(b)!=r['bytes'] or hashlib.sha256(b).hexdigest()!=r['sha256']:bad.append(r['path'])
actual={str(p.relative_to(D)) for p in D.rglob('*') if p.is_file() and 'reviews' not in p.relative_to(D).parts and p not in (D/'ready.json',D/'manifest.json')}
expected_paths={r['path'] for r in a['files']};freeze=json.loads((D/'freeze.json').read_text());head=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()
for r in freeze['feature_files']:
 b=(R/r['path']).read_bytes()
 if hashlib.sha256(b).hexdigest()!=r['sha256'] or b!=subprocess.check_output(['git','-C',str(R),'show',head+':'+r['path']]):bad.append('solver/Git:'+r['path'])
for name in ('baseline','off'):
 for case in ('continuous','nvs13'):
  for rep in ('1','2'):
   r=json.loads((D/'results'/f'nonbinding-{case}-{name}-{rep}.json').read_text())
   if not r['actual_internal_horizons'] or not all(x['future'] and x['actual_deadline']>x['perf_counter'] for x in r['actual_internal_horizons']):raise ValueError('internal deadline')
   if not r['actual_seed_completion'] or not all(x['nonbinding_deadline'] for x in r['actual_seed_completion']):raise ValueError('seed completion')
   if not all(x['max_wall_time'] is None or x['seconds']<x['max_wall_time'] for x in r['actual_nlp_calls']):raise ValueError('NLP clock')
   if r['feature_imported'] or not r['result']['algorithm_route'].startswith('native-spatial'):raise ValueError('OFF/native')
   if r['modules']['discopt._rust']['sha256']!='8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224':raise ValueError('native facility')
nested=[]
for p in D.glob('history/*/manifest.json'):
 z=[];n=json.loads(p.read_text())
 for r in n['files']:
  q=p.parent/r['path']
  if q.stat().st_size!=r['bytes'] or sha(q)!=r['sha256']:z.append(r['path'])
 nested.append({'path':str(p.relative_to(D)),'files':len(n['files']),'bad':z})
for r in json.loads((D/'build.json').read_text())['unchanged_rust_and_build_blobs']:
 p=r['path'];ref=subprocess.check_output(['git','-C',str(R),'rev-parse',head+':'+p],text=True).strip();base=subprocess.check_output(['git','-C',str(R),'rev-parse','8740242d1688072bd9b444cc106a5b2370ccad86:'+p],text=True).strip()
 if ref!=r['git_blob'] or base!=ref:raise ValueError('build source '+p)
out={'head':head,'manifest_sha256':sha(D/'manifest.json'),'files':len(a['files']),'bad':bad,'closure_extra':sorted(actual-expected_paths),'closure_missing':sorted(expected_paths-actual),'history_manifests':nested,'all_8_final_native_OFF_receipts_checked':True,'unchanged_build_Git_blobs':140,'status_clean':not subprocess.check_output(['git','-C',str(R),'status','--porcelain'],text=True).strip()}
(H/'packet-verification-final.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if bad or out['manifest_sha256']!=expected or head!=freeze['head'] or any(n['bad'] for n in nested) or out['closure_extra'] or out['closure_missing'] or not out['status_clean']:raise ValueError('final identity')
