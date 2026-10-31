"""Independent file/Git authentication only, no native execution or author imports."""
import json,pathlib,hashlib,tarfile,subprocess
B=pathlib.Path(__file__).resolve().parents[2];O=pathlib.Path(__file__).resolve().parent
D=pathlib.Path('/home/sgusev/repo/discopt-dev');BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
def ref(p):
 b=pathlib.Path(p).read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def git(*a):return subprocess.check_output(['git','-C',str(D),*a])
entries={}
for row in git('ls-tree','-rz',BASE).split(b'\0'):
 if not row:continue
 meta,path=row.split(b'\t',1);mode,typ,oid=meta.split();entries[path.decode()]=(mode.decode(),typ.decode(),oid.decode())
verified=0
with tarfile.open(B/'baseline-source.tar') as t:
 for m in t.getmembers():
  if m.isdir():continue
  mode,typ,oid=entries.pop(m.name)
  b=m.linkname.encode() if m.issym() else t.extractfile(m).read()
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==oid,m.name
  verified+=1
assert not entries,entries
result={'baseline_archive_git_blobs':verified,'builds':{},'native_calls':0}
for name in ['reference','observer']:
 r=json.loads((B/(name+'-build-receipt.json')).read_text());
 for p,h in r['objects'].items():assert ref(B/('build-'+name)/p)==h,p
 if name=='reference':assert ref(B/'baseline-source.tar')==r['source']
 else:
  for p,h in r['source'].items():assert ref(B/'source'/p)==h,p
 core=[x for x in r['artifacts'] if 'discopt-core#' in x['package_id']];py=[x for x in r['artifacts'] if 'discopt-python#' in x['package_id']]
 assert len(core)==len(py)==1 and not core[0]['fresh'] and not py[0]['fresh']
 assert core[0]['profile']['opt_level']=='3' and py[0]['profile']['opt_level']=='3'
 assert core[0]['features']==py[0]['features']==['default','parallel']
 fingerprints=list((B/('build-'+name)/'release/.fingerprint').glob('discopt-core-*/lib-discopt_core.json'))
 assert len(fingerprints)==1
 fp=json.loads(fingerprints[0].read_text());assert fp['rustflags']==[]
 result['builds'][name]={'object_files':len(r['objects']),'rustflags':fp['rustflags'],'configuration':fp['config'],'core_and_extension_fresh':True}
assert result['builds']['reference']['configuration']==result['builds']['observer']['configuration']
c=json.loads((B/'custody-before.json').read_text());count=0;installed=0
for path,h in c['files'].items():
 if '/.cargo/registry/' in path or '/.cargo/git/checkouts/' in path:
  assert ref(path)==h,path;count+=1
 if '/discopt-baseline/venv/' in path and path.endswith('.py'):
  assert ref(path)==h,path
  relative=path.split('/site-packages/discopt/',1)[1]
  actual=git('show',BASE+':python/discopt/'+relative)
  assert hashlib.sha256(actual).hexdigest()==h['sha256'],path;installed+=1
result['unchanged_cached_dependency_source_and_archives']=count
result['baseline_exact_installed_python_sources']=installed
assert installed==377
(O/'provenance-results.json').write_text(json.dumps(result,indent=2)+'\n')
print('independent source/build authentication passes',result)
