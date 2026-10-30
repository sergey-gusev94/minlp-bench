from pathlib import Path
from fractions import Fraction as Q
import hashlib,json,re,subprocess
R=Path(__file__).resolve().parents[2];A=R/'reviews/a';C=Path('/home/sgusev/repo/scip-dev')
F=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
MH='d25abf5d233e559ac12a1e0bf08b4f465bb401fea3121905fcf20b0be19badb8';HEAD='8cb2898625bb82136e9276f7037ace461912f7fb'
assert sha(R/'content-manifest.json')==MH
m=json.loads((R/'content-manifest.json').read_text());assert m['head']==HEAD and len(m['files'])==174
for p,h in m['files'].items():assert sha(R/p)==h,p
state=json.loads((R/'solver-state.json').read_text())
assert subprocess.check_output(['git','-C',str(C),'rev-parse','HEAD'],text=True).strip()==HEAD
assert not subprocess.check_output(['git','-C',str(C),'status','--porcelain'])
for f in state['changed_files']:
 source=subprocess.check_output(['git','-C',str(C),'show',HEAD+':'+f]);assert source==(C/f).read_bytes()==(R/'source'/f).read_bytes(),f
base_records=json.loads((R/'baseline-source-manifest.json').read_text());assert len(base_records)==2928
# One immutable Git batch independently authenticates all frozen source blobs.
batch=subprocess.run(['git','-C',str(C),'cat-file','--batch'],input=''.join(e['blob']+'\n' for e in base_records).encode(),capture_output=True,check=True).stdout
pos=0
for e in base_records:
 end=batch.index(b'\n',pos);oid,kind,size=batch[pos:end].split();pos=end+1;size=int(size);data=batch[pos:pos+size];pos+=size+1
 assert oid.decode()==e['blob'] and kind==b'blob' and hashlib.sha256(data).hexdigest()==e['sha256']
 p=F/'source'/e['path'];physical=p.readlink().as_posix().encode() if p.is_symlink() else p.read_bytes();assert physical==data,e['path']
receipt=json.loads((F/'snapshot-receipt.json').read_text());release=[e for e in receipt['files'] if e.get('mode')=='release']
for e in release:assert sha(Path(e['snapshot']))==e['sha256']
build=json.loads((R/'build.json').read_text());testbuild=json.loads((R/'test-build.json').read_text())
assert build['head']==testbuild['head']==HEAD
assert sha(R/'scip')==build['binary_sha256'] and sha(R/'native-test')==testbuild['binary_sha256']
for p,h in build['direct_libraries'].items():assert sha(Path(p))==h
# Independent parse of the raw control logs, not controls.json's derived fields.
models=['waterno2_06','nuclearva'];raw={};times=[]
for model in models:
 for kind in ['baseline','off']:
  records=[]
  for i in range(1,4):
   text=(R/f'{model}-{kind}-{i}.log').read_text()
   status=re.findall(r'^SCIP Status\s*:\s*(.+)$',text,re.M)[0];assert 'node limit reached' in status
   assert 'time limit reached' not in text.lower()
   p=re.findall(r'^Primal Bound\s*:\s*(.+)$',text,re.M)[0]
   d=re.findall(r'^Dual Bound\s*:\s*(.+)$',text,re.M)[0]
   lp={}
   for match in re.finditer(r'^\s*(primal LP|dual LP|lex dual LP|barrier LP|resolve instable|diving/probing LP)\s*:\s*(.+)$',text,re.M):
    values=match[2].split();lp[match[1]]=values[1:3]
   assert len(lp)==6
   records.append({'status':status,'primal':p,'dual':d,'LP':lp})
  raw[model+'-'+kind]=records
 for i in raw[model+'-baseline']+raw[model+'-off']:assert i==raw[model+'-baseline'][0]
# Baseline bytes and observations are reused unchanged; final OFF runs bind new binary.
old=R/'attempts/pre-off-status-fix'
for p in R.glob('*-baseline-*.log'):assert p.read_bytes()==(old/p.name).read_bytes()
for obs in json.loads((R/'controls.json').read_text()):
 assert obs['returncode']==0 and obs['wall_seconds']<180
 assert obs['binary_sha256']==(build['binary_sha256'] if obs['label']=='off' else json.loads((R/'authentication.json').read_text())['baseline_binary_sha256'])
 times.append(obs['wall_seconds'])
# Reconfirm exact signed factorization and the rejected compressed-history witness.
count=0
for a,b in [(Q(-3),Q(-1)),(Q(-2),Q(3)),(Q(0),Q.from_float(.8)),(Q(1),Q(4))]:
 for j in range(17):
  x=a+(b-a)*Q(j,16);v=x*x;t=x*v;assert t-a*v==(x-a)*x*x>=0 and b*v-t==(b-x)*x*x>=0;count+=1
p=3*Q.from_float(1/3);assert p!=1 and float(1/3)*3==1
source=(C/'src/scip/sepa_sharedscalar.c').read_text()
assert 'SCIPvarGetAggrScalar' not in source and 'SCIPvarGetAggrConstant' not in source
assert source.index('if( !data->enabled )',source.index('static SCIP_DECL_SEPAINIT'))<source.index('SCIPallocBufferArray')
# Generated-code check: no large OFF stack frame; source buffer acquisition is after guard.
dis=subprocess.check_output(['objdump','-dr','sepa_sharedscalar.o'],cwd=R,text=True)
start=dis.index('<sepaInitSharedscalar>:');chunk=dis[start:dis.index('\n\n',start)]
assert '$0x8038,%rsp' not in chunk and '$0x58,%rsp' in chunk
(A/'final-off-callback-disassembly.txt').write_text(chunk+'\n')
# The unchanged exact unit-source proofs established independently in the first review remain bound.
proofs=json.loads((A/'independent-results.json').read_text())['unit_source_proofs']
assert all(p['coordinates']==234 and p['renamed']==54 and p['max_source_unit_steps']==1 for p in proofs)
result={'status':'PASS','head':HEAD,'content_manifest_sha256':MH,'payload_files':174,'immutable_baseline_git_blobs':len(base_records),'release_inputs':len(release),'direct_libraries':len(build['direct_libraries']),'source_files':len(state['changed_files']),'baseline_OFF_raw_log_observations':12,'maximum_control_wall_seconds':max(times),'signed_graph_factorization_checks':count,'all_observed_original_unit_source_aliases_proved':True,'OFF_large_work_buffer_removed':True,'native_aggregated_link_authority_removed':True,'speed_judgment':'NOT STARTED'}
(A/'final-independent-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
