"""Independent read/hash/archive application audit; no scientific/native replay."""
from pathlib import Path, PurePosixPath
from collections import Counter
import bisect,gzip,hashlib,io,json,re,subprocess,tarfile,datetime

P=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-ot02-ot04-jc04-proposal-b883')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
O=Path(__file__).parent
DATA=P/'proposed/report/data/three-component-ot02-ot04-jc04-b883'
BASE='b88359fc660a6f595e92334c5240b6a87ca0bff8'
def digest(raw):return hashlib.sha256(raw).hexdigest()
def sha(path):return digest(path.read_bytes())
def read(path):return json.loads(path.read_bytes())
def valid(path):
    p=PurePosixPath(path)
    return bool(path) and not p.is_absolute() and '..' not in p.parts and p.as_posix()==path
def git(repo,*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(repo),*args])
checks=[]
def ok(test,label):
    if not test:raise ValueError(label)
    checks.append(label)

seal=read(P/'seal.json');seal_hash=sha(P/'seal.json')
ok((P/'SEAL.sha256').read_text()==seal_hash+'  seal.json\n','seal control')
ok(seal['ready_for_root_inspection'] is True and seal['actual_report_integration_reviewed'] is False,'proposal boundary')
sealed={x['path']:x for x in seal['files']}
ok(len(sealed)==len(seal['files'])==286,'unique 286 seal members')
actual={p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file()}
ok(actual==set(sealed)|set(seal['self_exclusions']),'exact proposal physical membership')
for name,row in sealed.items():
    ok(valid(name),'safe proposal path '+name)
    ok((P/name).stat().st_size==row['bytes'] and sha(P/name)==row['sha256'],'proposal bytes '+name)

physical=read(DATA/'physical-files.json');objects=read(DATA/'objects.json');bundle=read(DATA/'bundle.json')
ok(len(physical['files'])==19527,'19527 physical originals')
ok(len(objects)==16986,'16986 unique recoverable objects')
members={x['path']:x for x in bundle['members']}
ok(len(members)==len(bundle['members'])==16953,'16953 unique bundled members')
by_member={x['member']:x for x in objects.values() if x['storage']=='bundle'}
ok(set(members)==set(by_member),'all bundled objects represented exactly')
ok(len(bundle['parts'])==20 and bundle['part_bytes']==32*1024*1024,'20 fixed32MiB parts')
part_paths=[];boundaries=[0];whole=hashlib.sha256()
for index,row in enumerate(bundle['parts'],1):
    ok(row['path']==f'objects.tar.part{index:03}','contiguous part name')
    raw=(DATA/row['path']).read_bytes()
    ok(len(raw)==row['bytes'] and digest(raw)==row['sha256'],'part bytes '+str(index))
    ok(len(raw)<=32*1024*1024 and (index==20 or len(raw)==32*1024*1024),'part size '+str(index))
    whole.update(raw);part_paths.append(DATA/row['path']);boundaries.append(boundaries[-1]+len(raw))
ok(boundaries[-1]==bundle['tar_bytes']==655493120,'whole TAR size')
ok(whole.hexdigest()==bundle['concatenated_tar_sha256'],'whole TAR hash')

# Independent seekable concatenation, rather than the proposal's sequential reader.
class Parts(io.RawIOBase):
    def __init__(self):self.offset=0
    def readable(self):return True
    def seekable(self):return True
    def tell(self):return self.offset
    def seek(self,where,whence=0):
        where=where if whence==0 else self.offset+where if whence==1 else boundaries[-1]+where
        if where<0:raise ValueError('negative seek')
        self.offset=where;return where
    def read(self,size=-1):
        size=max(0,boundaries[-1]-self.offset) if size<0 else min(size,max(0,boundaries[-1]-self.offset))
        chunks=[]
        while size:
            k=bisect.bisect_right(boundaries,self.offset)-1
            take=min(size,boundaries[k+1]-self.offset)
            with part_paths[k].open('rb') as f:
                f.seek(self.offset-boundaries[k]);chunk=f.read(take)
            if len(chunk)!=take:raise ValueError('short part read')
            chunks.append(chunk);size-=take;self.offset+=take
        return b''.join(chunks)

seen=set();encodings=Counter();decoded_bytes=stored_bytes=0;end=0
with Parts() as stream:
    with tarfile.open(fileobj=stream,mode='r:') as tar:
        for member in tar:
            ok(member.isfile() and valid(member.name) and bool(re.fullmatch(r'objects/[0-9a-f]{64}\.(raw|gz)',member.name)),'strict regular TAR path '+member.name)
            ok(member.name not in seen,'no TAR duplicate '+member.name);seen.add(member.name)
            row=members[member.name];obj=by_member[member.name]
            ok(member.size==row['bytes']<100_000_000,'TAR member size '+member.name)
            stored=tar.extractfile(member).read()
            ok(digest(stored)==row['sha256']==obj['stored_sha256'] and len(stored)==obj['stored_bytes'],'stored member '+member.name)
            ok(obj['encoding'] in ('identity','gzip'),'declared codec '+member.name)
            raw=gzip.decompress(stored) if obj['encoding']=='gzip' else stored
            ok(digest(raw)==obj['sha256'] and len(raw)==obj['bytes'],'decoded member '+member.name)
            encodings[obj['encoding']]+=1;decoded_bytes+=len(raw);stored_bytes+=len(stored)
            end=member.offset_data+((member.size+511)//512)*512
    stream.seek(end);padding=stream.read()
    ok(len(padding)>=1024 and not any(padding),'two zero terminators and no nonzero trailing TAR bytes')
ok(seen==set(members),'exact TAR member membership')
git_objects=[]
for key,obj in objects.items():
    ok(key==obj['sha256'],'object address '+key)
    if obj['storage']=='immutable_git':
        g=obj['git'];raw=git(g['repository'],'show',g['commit']+':'+g['path'])
        ok(digest(raw)==key and len(raw)==obj['bytes'],'immutable Git bytes '+key)
        ok(git(g['repository'],'rev-parse',g['commit']+':'+g['path']).decode().strip()==g['blob'],'immutable Git object '+key)
        git_objects.append(g)
    else:ok(obj['storage']=='bundle','supported storage '+key)
ok(len(git_objects)==33,'33 immutable Git objects')

# The scope deliberately avoids --originals' global mutable Git/index assertions.
# Every original physical file itself is still checked, including allowed omissions.
catalog={};root_counts=Counter();omissions=[];original_bytes=0
for row in physical['files']:
    key=(row['root'],row['path']);ok(key not in catalog and valid(row['path']),'physical identity '+str(key));catalog[key]=row
    root_counts[row['root']]+=1
    src=Path(physical['roots'][row['root']])/row['path']
    ok(src.is_file() and src.stat().st_size==row['bytes'] and sha(src)==row['sha256'],'original physical '+str(key))
    original_bytes+=row['bytes']
    if row['storage']=='object':
        ok(row['object']==row['sha256'] and objects[row['object']]['bytes']==row['bytes'],'physical recovery '+str(key))
    else:
        ok(row['root']=='OT02' and row['path'].startswith('cmake-build/') and bool(row.get('reason')),'explicit CMake omission '+str(key));omissions.append(row)
for root,origin in physical['roots'].items():
    expected={path for rr,path in catalog if rr==root}
    current={x.relative_to(origin).as_posix() for x in Path(origin).rglob('*') if x.is_file()}
    ok(current==expected,'complete original root membership '+root)
ok(len(omissions)==1844,'exact1844 bulk omissions')
ot02=Path(physical['roots']['OT02'])
target=read(ot02/'review-target.json');ready=read(ot02/'ready.json')
required=set(target['payload'])|set(ready['final_files'])|{'ready.json','review-target.json'}
ok(len(required)==1009,'1009 bound OT02 members and controls')
for name in required:ok(catalog[('OT02',name)]['storage']=='object','no bound OT02 omission '+name)
ot04=Path(physical['roots']['OT04']);old=read(ot04/'seal.json')
ok({x['path'] for x in old['files']}|set(old['seal_excludes'])=={path for root,path in catalog if root=='OT04'},'complete OT04 physical seal closure')
for name in {x['path'] for x in old['files']}|set(old['seal_excludes']):ok(catalog[('OT04',name)]['storage']=='object','OT04 control recovery '+name)
for root in ['JC04','dispatch','preflight','release']:
    ok(all(x['storage']=='object' for x in physical['files'] if x['root']==root),'all '+root+' originals recoverable')
ok(root_counts['preflight']==30 and root_counts['dispatch']==24 and root_counts['OT04']==136,'nested/self control counts')
for role in ['a','b']:
    name='proof-gate/report/data/next-theory-im02-integration/actual-reviews/'+role+'/receipt.json'
    ok(catalog[('preflight',name)]['storage']=='object','nested historical receipt retained '+role)

app=read(P/'application-manifest.json');guards=read(P/'append-guards.json');leaves=read(P/'support/leaf-identity.json')
ok(sha(P/'application-manifest.json')==seal['application_manifest_sha256'],'application seal')
appmap={row['path']:row for row in app['files']};ok(len(appmap)==len(app['files'])==97,'unique97 application files')
ok(set(appmap)=={p.relative_to(P/'proposed').as_posix() for p in (P/'proposed').rglob('*') if p.is_file()},'complete application coverage')
actions=Counter();owner_prefixes={};current_new_files_present=0
for name,row in appmap.items():
    ok(valid(name) and name.startswith('report/'),'safe application '+name)
    raw=(P/'proposed'/name).read_bytes();ok(len(raw)==row['bytes'] and digest(raw)==row['sha256'],'application bytes '+name);actions[row['action']]+=1
    if row['action']=='append_existing_owner_at_eof':
        old=(P/'support/preimages'/name).read_bytes();suffix=(P/row['append_path']).read_bytes();g=guards[name]
        ok(old==git(R,'show',BASE+':'+name),'immutable owner preimage '+name)
        ok(digest(old)==row['preimage_sha256']==g['preimage_sha256'] and len(old)==row['preimage_bytes']==g['preimage_bytes'],'owner preimage bound '+name)
        ok(digest(suffix)==g['append_sha256'] and len(suffix)==g['append_bytes'],'exact suffix '+name)
        ok(raw==old+suffix and digest(raw)==g['postimage_sha256'] and len(raw)==g['postimage_bytes'],'exact whole-prefix append '+name)
        ok((R/name).read_bytes().startswith(old),'current original owner prefix retained '+name)
        owner_prefixes[name]=digest(old)
    else:
        ok(row['action']=='new_file' and row['preimage']=='ABSENT','new file action '+name)
        ok(not name.startswith(('report/tools/','report/data/campaign-','report/data/measured-topic-extension/','report/data/source-history/')) and name not in ['report/main.tex','report/decisions.csv'],'no implicit active registry/main/tool write '+name)
        if (R/name).exists():current_new_files_present+=1
ok(actions=={'new_file':95,'append_existing_owner_at_eof':2},'95new/twoappend actions')
for name,leaf in leaves.items():
    original=Path(leaf['source']).read_bytes();proposed=(P/'proposed'/leaf['destination']).read_bytes()
    ok(proposed==original and len(proposed)==leaf['bytes'] and digest(proposed)==leaf['sha256'],'exact scientific leaf '+name)
    if (R/leaf['destination']).exists():ok((R/leaf['destination']).read_bytes()==proposed,'applied exact scientific leaf '+name)

protected=read(B/'preserved-worktree.json');saved=read(P/'support/protected-before.json')
ok(protected['files']==saved['files'] and len(protected['files'])==476,'same476 protected identities')
ok(sha(B/'preserved-worktree.json')=='3e41cc6798fb5f9970b4dccfaea487fcbafc6f8645e7f2211e57d137f75cd9c4','original protected inventory authority')
for name,h in protected['files'].items():ok(sha(R/name)==h,'protected unchanged '+name)
staged={p for p in git(R,'diff','--cached','--name-only','-z').decode().split('\0') if p}
ok(not staged&set(protected['files']),'protected files unstaged')

result={'status':'PASS_TARGETED_STORAGE_APPLICATION_PREFLIGHT','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'checks':len(checks),'proposal_seal_sha256':seal_hash,'application_manifest_sha256':sha(P/'application-manifest.json'),
    'sealed_proposal_files':len(actual),'fixed32MiB_parts':20,'tar_bytes':bundle['tar_bytes'],'tar_sha256':bundle['concatenated_tar_sha256'],
    'TAR_members':len(seen),'strict_regular_members':True,'nonzero_trailing_tar_data':False,'stored_member_bytes':stored_bytes,'decoded_object_bytes':decoded_bytes,'encodings':dict(encodings),
    'immutable_Git_objects':len(git_objects),'physical_original_files':len(catalog),'physical_original_bytes_hashed':original_bytes,'root_counts':dict(root_counts),
    'recoverable_unique_objects':len(objects),'allowed_unbound_CMake_omissions':len(omissions),'all1009_OT02_bound_members_recoverable':True,
    'all_OT04_JC04_dispatch_preflight_release_files_recoverable':True,'nested_historical_receipts_retained':True,
    'application_actions':dict(actions),'old_owner_prefixes':owner_prefixes,'all_three_scientific_leaves_byte_exact':True,
    'current_new_files_present_at_check':current_new_files_present,'protected_unchanged_unstaged':476,
    'scope':'Independent storage, original bytes, source-control and captured application-prefix checks only. ROOT current writes do not invalidate captured preimages; no global mutable Git/index snapshot equality is asserted.',
    'not_an_actual_report_review':True,'not_a_mathematical_or_DATA_vote':True,'scientific_native_producer_build_solver_execution':False,'shared_or_remote_mutations':False,'children':0}
(O/'audit-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
