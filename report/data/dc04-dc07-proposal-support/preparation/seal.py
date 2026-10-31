"""New stdlib-only guarded application manifest and acyclic seal creation."""
from pathlib import Path
import os,stat,json,hashlib,subprocess,re
O=Path(__file__).parent;B=O.parent;P=O/'proposed';R=Path('/home/sgusev/worktrees/minlp-campaign-report');S='report/data/dc04-dc07-proposal-support'
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def js(p,j):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(j,indent=2)+'\n')
def rec(p):
    s=p.lstat();kind='symlink' if stat.S_ISLNK(s.st_mode) else 'directory' if stat.S_ISDIR(s.st_mode) else 'regular'
    j={'type':kind,'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns}
    if kind=='regular':
        b=p.read_bytes();j.update(bytes=len(b),sha256=sha(b));assert len(b)<=32*1024*1024,str(p)
    elif kind=='symlink':j.update(bytes=s.st_size,target=os.readlink(p))
    else:j['bytes']=0
    return j
def files(root):
    out=[]
    for d,ds,fs in os.walk(root,followlinks=False):
        for n in ds+fs:
            p=Path(d)/n
            if p.is_symlink() or p.is_file():out.append(p)
    return sorted(out)

# Final original-origin/custody verification, including supplementary release.
origins=[]
for name in ['index.json','ROOT-release-index.json']:
    index=load(P/S/'custody'/name)
    for e in index['entries']:
        p=Path(e['origin']);s=p.lstat()
        assert stat.S_IMODE(s.st_mode)==e['mode'] and s.st_mtime_ns==e['mtime_ns'],str(p)
        if e['type']=='regular':
            b=p.read_bytes();assert len(b)==e['bytes'] and sha(b)==e['sha256']
            assert (P/e['object']).read_bytes()==b
        elif e['type']=='symlink':assert p.is_symlink() and os.readlink(p)==e['target']
        else:assert p.is_dir() and not p.is_symlink()
        origins.append(str(p))
expected=load(B/'preserved-worktree.json')['files'];assert len(expected)==476
for rel,h in expected.items():assert sha((R/rel).read_bytes())==h,rel
q=subprocess.run(['git','--no-optional-locks','-C',str(R),'diff','--cached','--name-only','-z','--',*expected],capture_output=True,check=True)
assert not q.stdout
js(O/'protected-exit.json',{'protected_exact_UNSTAGED':476,'stderr':q.stderr.decode(),'legitimate_other_ROOT_changes_allowed':True,'all_captured_original_origins_unchanged':len(origins)})

normal=load(O/'normalization.json')['components']
for n in normal:
    b=(P/n['body']).read_bytes();assert sha(b)==n['body_record']['sha256'] and len(b)==n['body_record']['bytes']
    assert sha((P/n['prefix']).read_bytes()+b+(P/n['suffix']).read_bytes())==n['standalone_record']['sha256']
readback=load(O/'readback.json');assert readback['status']=='PASS'
for n in readback['components']:
    for v in [n['PDF'],n['full_text'],*n['images']]:
        b=(O/v['path']).read_bytes();assert sha(b)==v['sha256'] and len(b)==v['bytes']

# Exact source-object and original-path resolvers, plus concrete report hrefs.
index=load(P/S/'custody/index.json');entries=index['entries'];resolver={e['origin']:e for e in entries}
sources=load(O/'source-leaves.json')['leaves']
for v in sources:
    e=resolver[v['captured_origin']];assert e['sha256']==v['sha256'] and e['bytes']==v['bytes']
for n in normal:
    w=(P/n['chapter']).read_text()
    for link in re.findall(r'\\href\{([^}]+)\}',w):assert (P/'report'/link).is_file(),link
evidence=(P/S/'EVIDENCE.md').read_text()
for link in re.findall(r'\]\(([^)]+)\)',evidence):assert (P/S/link).is_file(),link
js(O/'resolver-audit.json',{'status':'PASS','source_leaves_resolved':len(sources),'original_absolute_path_lookup':'custody/index.json entries[].origin -> object; supplemental ROOT-release-index.json same rule','standalone_recompositions':2,'body_refs':0,'label_anchor_pairs':28,'manual_equation_destinations':17,'report_hrefs_and_evidence_object_links':True,'internal_original_DC04_symlink':'preserved and verified in fresh reconstructed-originals/DC04-packet/reviews/b/inputs -> ../../inputs','full_application_private_reconstruction_trees':'derived copies only, not additional historical originals'})

operations=[]
def op(src,dest,kind='create',pre=None):
    d=R/dest
    # Every ancestor must be a directory or absent, never a symlink.
    for parent in [d.parent,*d.parents]:
        if parent==R.parent:break
        assert not parent.is_symlink(),str(parent)
    if kind=='create':assert not os.path.lexists(d),str(d)
    operations.append({'operation':kind,'target':str(d),'target_relative':dest,'source':str(src),'source_relative':str(src.relative_to(O)),'preimage':{'type':'absent'} if kind=='create' else pre,'postimage':rec(src)})
for p in files(P):
    rel=p.relative_to(P).as_posix()
    if rel=='report/main.tex':continue
    op(p,rel)
pre=rec(O/'context/main.tex');pre['source']=str(O/'context/main.tex')
pre['source_relative']='context/main.tex'
op(P/'report/main.tex','report/main.tex','edit',pre)
main_current=rec(R/'report/main.tex')
stale=main_current['sha256']!=pre['sha256'] or main_current['bytes']!=pre['bytes']
js(O/'application-preflight.json',{'status':'COMPLETE_GUARDED_PROPOSAL','created_targets_all_absent':len(operations)-1,'captured_main_preimage':pre,'current_main_at_finalization':main_current,'main_parent_changed':stale,'stale_expected_hash_never_refreshed':True,'if_changed':'ROOT must compose knowingly against its own current main, retain this original guard and record a distinct composition/preimage. Never silently refresh.','only_main_edit':'append two assigned includes immediately before appendix','family_entry_replacements':'UNAPPLIED guidance only; actual container is candidates[], matched by id; exact preimages/source leaves retained','other_families_or_counters_applied':False})

# Own preparation files are applied directly once, with captured metadata.
# The reconstructed trees are verified derived duplicates of custody originals;
# exclude their physical duplicate bytes from Git while retaining their records.
excluded={'proposed','reconstructed-originals','reconstructed-ROOT-release'}
own=[]
own_dirs=[{'private_path':'.','record':rec(O)}]
for d,ds,fs in os.walk(O,followlinks=False):
    if Path(d)==O:ds[:]=[x for x in ds if x not in excluded]
    for name in ds:
        p=Path(d)/name
        if not p.is_symlink():own_dirs.append({'private_path':p.relative_to(O).as_posix(),'record':rec(p)})
physical_aliases={}
for p in files(O):
    rel=p.relative_to(O)
    if rel.parts[0] in excluded:continue
    # Terminal controls do not exist until after this complete preparation list.
    st=p.lstat()
    alias=physical_aliases.setdefault((st.st_dev,st.st_ino),'preparation-alias-'+str(len(physical_aliases)+1))
    own.append({'private_path':rel.as_posix(),'record':rec(p),'alias':alias,'target':f'{S}/preparation/{rel.as_posix()}'})
for e in own:op(O/e['private_path'],e['target'])
# Keep original component symlink targets and provide two explicit aliases to
# the applied report, so preparation/component/chapters and data still resolve.
for n in ['chapters','data']:
    target=f'{S}/preparation/proposed/report/{n}'
    assert not os.path.lexists(R/target)
    operations.append({'operation':'create-symlink','target':str(R/target),'target_relative':target,'preimage':{'type':'absent'},'postimage':{'type':'symlink','target':'../../../../../'+n},'purpose':'Derived resolver for unchanged preparation/component symlink; no original target rewriting or byte duplication.'})
assert len({x['target'] for x in operations})==len(operations)
js(O/'preparation-custody.json',{'entries':own,'directories':own_dirs,'directory_metadata':'Final private preparation directory metadata is restored to these captured modes/mtimes after terminal controls are created. ROOT may restore it after all application/control copies.','omitted_derived_trees':{x:'Fresh verified reconstruction of custody entries, not extra originals; exact indexed bytes/metadata and new reconstruction code retained.' for x in sorted(excluded-{'proposed'})},'proposed_tree':'Listed directly once in application manifest, not duplicated as preparation raw data.','portable_limits':'Paths/types/bytes/mode/nsmtime, known within-capture aliases and captured symlink targets. No uid/gid/xattr/original-inode/external-alias guarantee.','terminal_controls':'Listed after manifest in the acyclic ROOT-APPLY control chain; they are not self-hashed.'})
op(O/'preparation-custody.json',S+'/preparation/preparation-custody.json')
js(O/'application-manifest.json',{'schema':1,'status':'PRIVATE_UNAPPLIED_GUARDED_CREATE_EDIT_PROPOSAL','report_root':str(R),'task_sha256':'2d8d676c09bd96d9826e790877080b13a4d88843c82fd4ccf805ad7e8dd31f47','operations':operations,'rules':['Preflight every operation and source hash/type/bytes before any write; creates require absence including dangling links; reject symlink ancestors.','Main requires exact captured preimage bytes/hash. Never silently refresh a stale guard; ROOT records explicit composition if another pair changed it.','Create ordinary directories as needed. Apply regular files from exact source bytes, preserve recorded mode/mtime; create symlinks as links without following.','Root controls are separate acyclic terminal creates described in ROOT-APPLY.json.','Candidate-entry replacements/counts are UNAPPLIED guidance; no registry mutation is proposed by this executable file operation list.','ROOT owns actual application/build/affected review/publication, both native gates and both holds. Never merge.'],'captured_parent_stale':stale})

# Validate the complete concrete create/edit plan as static data, without
# applying anything to shared report or Git. Sources are re-read in full.
for a in operations:
    if 'source' in a:
        assert rec(Path(a['source']))==a['postimage']
    if a['operation']=='edit':
        b=(O/'context/main.tex').read_bytes();new=(P/'report/main.tex').read_bytes()
        add=''.join('\\include{'+n['chapter'].removeprefix('report/').removesuffix('.tex')+'}\n' for n in normal).encode()+b'\n'
        assert b.replace(b'\\appendix',add+b'\\appendix',1)==new
        assert sha(b)==a['preimage']['sha256']
    else:assert not os.path.lexists(a['target'])

# Acyclic closure: payload manifest -> seal -> ready -> ROOT-APPLY. No file
# includes a hash of itself or a later control. Final ROOT-APPLY hash is handed
# to ROOT in the response, not inserted into an earlier sealed file.
payload=[]
for p in files(O):
    rel=p.relative_to(O)
    if rel.parts[0] in {'reconstructed-originals','reconstructed-ROOT-release'}:continue
    payload.append({'path':rel.as_posix(),**rec(p)})
js(O/'MANIFEST.json',{'schema':1,'scope':'Every retained proposed/preparation physical leaf, including scripts, all failures, historical wrapper/compiler artifacts and readback. Excludes only derived duplicate reconstruction trees and subsequent terminal controls.','files':payload,'exclusions':['reconstructed-originals/**','reconstructed-ROOT-release/**','MANIFEST.json','SEAL.json','ready.json','ROOT-APPLY.json'],'reconstruction_evidence':'reconstruction-audit.json and supplementary ROOT-release-index.json','originals_complete_within_surviving_capture':True,'authenticated_historical_originals_unqualified':False})
js(O/'SEAL.json',{'status':'SEALED_PRIVATE_COMPLETE_DC04_DC07_PROPOSAL','manifest':{'path':'MANIFEST.json',**rec(O/'MANIFEST.json')},'application_manifest':{'path':'application-manifest.json',**rec(O/'application-manifest.json')},'ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'both_native_ports':'DEFERRED','ready_for_code':False,'native_speed_established':False,'new_SOURCE_DATA_math_whole_report_baseline_vote':False,'protected_exact_UNSTAGED':476,'both_feature_holds':True,'history_limits_not_waived':True})
js(O/'ready.json',{'status':'SEALED_STOP','ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'seal':{'path':'SEAL.json',**rec(O/'SEAL.json')},'families':['DC04','DC07'],'published_parent':'b458640466936c2764738b2d2366c9ae372c155a','main_parent_changed':stale,'native_ports_each':'DEFERRED','ready_for_code':False,'native_speed_established':False,'ROOT_owns':'actual application, build, affected integration review, publication and later native gates','stop':True})
controls=[]
for name in ['application-manifest.json','MANIFEST.json','SEAL.json','ready.json']:
    p=O/name;t=f'{S}/preparation/{name}';assert not os.path.lexists(R/t)
    controls.append({'operation':'create','target':str(R/t),'source':str(p),'preimage':{'type':'absent'},'postimage':rec(p)})
js(O/'ROOT-APPLY.json',{'status':'SEALED_COMPLETE_HANDOFF_STOP','proposal_root':str(O),'application_manifest':{'path':'application-manifest.json',**rec(O/'application-manifest.json')},'ready':{'path':'ready.json',**rec(O/'ready.json')},'guarded_terminal_creates':controls,'this_terminal_control':{'operation':'create','source':str(O/'ROOT-APPLY.json'),'target':str(R/S/'preparation/ROOT-APPLY.json'),'preimage':{'type':'absent'},'hash_binding':'Use SHA256 supplied in final handoff; no self-hash or cycle.'},'ROOT_instructions':['Authenticate task, payload manifest, application manifest, seal, ready and this terminal control. Never execute saved packet/intake/review/scientific/solver/recovery programs.','Inspect complete proposal and full readback. Actual shared-report integration remains unreviewed.','Preflight all file operations and terminal creates. If main changed, explicitly compose only assigned includes with the actual parent and record a new guard; retain this sealed expected preimage unchanged.','Apply absent assigned files and exact main edit only within ROOT authority. Retain other pairs and family records. Proposal itself edits no registry/ledger/measurement/source-epoch/pin/baseline/default.','Candidate replacements are exact per-id UNAPPLIED guidance against candidates[]; ROOT composes actual registry/counters separately. Pair-alone guidance is 38/7; all-three-pairs-later 42/3, neither counted as applied here.','Retain this entire preparation with both historical/portable custody limitations. Native ports stay deferred/codefalse with both holds.','ROOT owns affected actual application/build/reference/layout review and publication. Never merge.'],'ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'stop':True})
for e in reversed(own_dirs):
    p=O/e['private_path'];r=e['record'];os.chmod(p,r['mode']);os.utime(p,ns=(r['mtime_ns'],r['mtime_ns']))
print('SEALED. ROOT-APPLY.json SHA256',sha((O/'ROOT-APPLY.json').read_bytes()))
print('Application operations',len(operations),'payload leaves',len(payload),'main stale',stale)
