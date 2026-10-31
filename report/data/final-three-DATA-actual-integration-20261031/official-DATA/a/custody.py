from pathlib import Path
import hashlib,json,os,struct,datetime
O=Path(__file__).parent
B=Path('/home/sgusev/work/minlp-theory-speed-20261030'); R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=R/'report/data/scip-allocation-correction-41167673425'; E=B/'four-family-correction-locator-delta-20261031'; D=B/'four-family-correction-integration-20261031'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def info(p):
 if p.is_symlink(): return {'link':os.readlink(p),'sha256':digest(p),'bytes':p.stat().st_size}
 return {'sha256':digest(p),'bytes':p.stat().st_size}
def write(name,v):
 with (O/name).open('x') as f: json.dump(v,f,indent=2);f.write('\n')
def collect():
 roots=[P,B/'benchmarks/scip-allocation-correction-41167673425',B/'scip-allocation-correction-DATA-intake-41167673425',E]
 files={str(p):info(p) for root in roots for p in root.rglob('*') if p.is_file()}
 for root in [R/'report/chapters/evidence/scip-correction-41167673425',R/'report/data/four-family-correction-actual-integration-20261031/actual-reviews/scip']:
  files.update({str(p):info(p) for p in root.rglob('*') if p.is_file()})
 for p in [B/'preserved-worktree.json',B/'scip-correction-official-DATA-tasks-41167673425/COMMON.md',B/'four-family-correction-publication-20261031/remote-publication.json',B/'four-family-correction-publication-20261031/final-inputs.json',R/'report/chapters/scip-correction-results-41167673425.tex']:
  files[str(p)]=info(p)
 # Root metadata is bound at entry but allowed legitimate later unrelated updates.
 bound=json.loads((E/'actual-input-binding.json').read_text()); changes=[]; exact=[]
 for rel,x in bound['source_inputs'].items():
  p=R/rel
  if p.exists() and digest(p)==x['sha256']: exact.append(rel)
  else: changes.append({'path':rel,'expected':x,'observed':info(p) if p.exists() else None})
 protected=json.loads((B/'preserved-worktree.json').read_text()); mismatches=[]
 for rel,h in protected['files'].items():
  if digest(R/rel)!=h: mismatches.append(rel)
 gd=Path((R/'.git').read_text().strip().split(': ',1)[1]); idx=gd/'index'; data=idx.read_bytes()
 version,count=struct.unpack('>II',data[4:12]); entries={}; pos=12
 assert data[:4]==b'DIRC' and version in (2,3),('index version',version)
 for i in range(count):
  start=pos; head=data[pos:pos+62]; sha=head[40:60].hex(); flags=struct.unpack('>H',head[60:62])[0];pos+=62
  if flags&0x4000:pos+=2
  end=data.index(b'\0',pos); path=data[pos:end].decode();pos=start+((end+1-start+7)//8)*8; entries[path]=sha
 # Protected originals differ from index: changes remain unstaged. Also establish immutable index bytes for exit.
 staged_same=[]
 for rel in protected['files']:
  d=(R/rel).read_bytes(); blob=hashlib.sha1(b'blob '+str(len(d)).encode()+b'\0'+d).hexdigest()
  if entries.get(rel)==blob: staged_same.append(rel)
 head=(gd/'HEAD').read_text().strip(); hp=(gd/'commondir').read_text().strip(); common=(gd/hp).resolve()
 head_sha=head if not head.startswith('ref: ') else (common/head[5:]).read_text().strip()
 return {'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'frozen_files':files,'protected_count':len(protected['files']),'protected_mismatches':mismatches,'protected_equal_to_index':staged_same,'index':info(idx),'index_path':str(idx),'index_version':version,'head_static':head_sha,'report_binding_matches':len(exact),'report_binding_changes':changes}
if __name__=='__main__':
 import sys
 state=collect();write(sys.argv[1],state)
 print(json.dumps({k:v for k,v in state.items() if k not in ('frozen_files',)},indent=2))
