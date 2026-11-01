from reviewlib import *
original_run=run
def run(n,cmd,cwd=R):return original_run('phase03-'+n,cmd,cwd)
import difflib,re
checks=[]
def verify(p,ref):
 if ref.get('type')=='symlink':
  assert p.is_symlink() and os.readlink(p)==ref['target'];return b''
 b=record(p);assert hashlib.sha256(b).hexdigest()==ref['sha256'],str(p)
 if 'bytes' in ref:assert len(b)==ref['bytes'],str(p)
 return b
def packet(base):
 m=load(base/'MANIFEST.json');fs=m['files'];assert isinstance(fs,dict)
 for n,v in fs.items():verify(base/n,v)
 seal=base/('SEAL.json' if (base/'SEAL.json').exists() else 'SEAL.sha256')
 s=read(seal);assert hashlib.sha256(record(base/'MANIFEST.json')).hexdigest() in s,str(seal)
 checks.append({'packet':str(base),'members':len(fs),'manifest_sha256':hashlib.sha256(record(base/'MANIFEST.json')).hexdigest(),'seal_sha256':hashlib.sha256(record(seal)).hexdigest()})
packet(P)
assert len(load(P/'MANIFEST.json')['files'])==152
for n in ['review-forest13-01','review-forest13-gates-closure-01','review-energy14-01','review-energy14-R1-R2-closure-01']:
 packet(O/n)
 # Read the entire narratives and receipts as recorded evidence, preserve them privately.
 for z in ['review.md','receipt.json']:(D/(n+'-'+z)).write_bytes(record(O/n/z))
admin=F/'ROOT-four-admissions-and-two-reports-intake-20261101/four-admissions-admin-review';packet(admin)
for k,v in load(P/'audit-004/dependencies-complete.json')['files'].items():verify(Path(k),v)
for v in load(P/'payload/report/data/scip-diagonal-b4-accepted-41282132154/recovery.json')['references']:
 if v.get('type')=='file':verify(Path(v['path']),v)
ad=load(F/'ROOT-four-admissions-adoption-20261101/ROOT-15-scip-diagonal-attainment-adoption.json')
assert hashlib.sha256(record(F/'ROOT-four-admissions-adoption-20261101/ROOT-ADOPTIONS.json')).hexdigest()=='e7e0ec87ae2ee1c2e54536391825935235993f443c2d51ee31345e02e4a82e73'
for name in ['exact_application','canonical','scientific_ROOT_decision','SOURCE_before','SOURCE_after','review_integrity_and_retention_disposition']:
 verify(Path(ad[name]['path']),ad[name])
app=load(Path(ad['exact_application']['path']));can=load(Path(ad['canonical']['path']))
dump('canonical-map-structure-03.json',{'application_keys':list(app),'canonical_keys':list(can)})
owned=load(O/'diagonal15-owned.json');assert len(owned)==len(set(owned))
for n in owned:
 p=R/n;assert p.is_file()
 for a in [p,*p.parents]:
  if a==R.parent:break
  assert not a.is_symlink(),str(a)
 record(p)
protected=load(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))['files']
assert len(protected)==476
for n,h in protected.items():assert hashlib.sha256(record(R/n)).hexdigest()==h,n
changed=run('owned-diff',['git','diff','--name-only']).stdout.decode().splitlines()
untracked=run('owned-untracked',['git','ls-files','--others','--exclude-standard']).stdout.decode().splitlines()
assert set(changed+untracked)<=set(owned)|set(protected),(set(changed+untracked)-set(owned)-set(protected))
assert not (D/'commands/entry-R-index/stdout').read_bytes()
# Read entire HEAD tree at once, includes symlinks and broken-symlink entries.
r=run('head-tree',['git','ls-tree','-rz','--name-only','HEAD']);head=set(r.stdout.decode().strip('\x00').split('\x00'))
for j in ['diagonal-application-01','diagonal15-application-01']:
 prep=load(O/j/'prepared.json');applied=load(O/j/'applied.json')
 create=replace=0
 for n,v in prep.items():
  after=verify(Path(v['after']['path']),v['after']);assert record(O/j/'postimages'/n)==after
  assert applied[n]==hashlib.sha256(after).hexdigest()
  if v['before'] is None:
   assert n not in head,n;create+=1
  else:
   replace+=1;before=verify(Path(v['before']['path']),v['before']);assert record(O/j/'preimages'/n)==before
   b=run('head-preimage-'+Path(n).name,['git','show','HEAD:'+n]);assert b.returncode==0 and b.stdout==before
  if n not in ['report/chapters/evidence/scip-diagonal-b4-accepted-41282132154.tex']:assert record(R/n)==after,n
 checks.append({'journal':j,'create':create,'replace':replace})
assert create==51 and replace==5
mp=load(P/'application-map.json')
for v in mp['create_only_records']:
 n=v['target_relative_to_R'];verify(Path(v['source']),{'sha256':v['source_sha256'],'bytes':v['source_bytes']})
 assert record(O/'diagonal-application-01/postimages'/n)==record(Path(v['source']))
 assert n not in head
print('GUARDS',str(mp['immutable_guards'])[:1000])
# Exact source pin delta, with all other bytes unchanged.
before=record(Path(ad['SOURCE_before']['path']));after=record(R/'report/tools/source_history.py')
norm=lambda b:re.sub(rb"(?m)^(HISTORY_SHA256 = )'[^']+'",rb"\1'PIN'",re.sub(rb"('sha256': )'[0-9a-f]{64}'",rb"\1'PIN'",b))
# Additionally inspect exact diff: only two literal value lines, no normalization of other bytes.
diff=list(difflib.unified_diff(before.decode().splitlines(True),after.decode().splitlines(True),fromfile='published14',tofile='actual15'))
(D/'source-pin-03.diff').write_text(''.join(diff))
minus=[s for s in diff if s.startswith('-') and not s.startswith('---')];plus=[s for s in diff if s.startswith('+') and not s.startswith('+++')]
assert len(minus)==len(plus)==2 and norm(before)==norm(after)
for n in ['report/tools/measured_extension.py','report/tools/test_legacy_admission.py','report/tools/check_topic_report.py','report/tools/decision_impact_table.py','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-execution/topic-map.json','report/data/measured-topic-extension/tranche.json']:
 b=record(R/n);r=run('stable-'+Path(n).name,['git','show','HEAD:'+n]);assert r.returncode==0 and r.stdout==b,n
# Read parent local merge evidence without network.
read(O/'energy14-merged-owned-readback.json')
for n in ['energy14-readback','forest13-readback']:
 p=O/'commands'/n/'stdout'
 if p.exists():read(p)
dump('integrity.json',{'checks':checks,'proposal_dependencies':len(load(P/'audit-004/dependencies-complete.json')['files']),'owned':len(owned),'protected_exact_unstaged':476,'changed':len(changed),'untracked':len(untracked),'pin_delta_only':True,'H_head':(D/'commands/entry-H-head/stdout').read_text().strip(),'H_clean':not (D/'commands/entry-H-status/stdout').read_bytes()})
print('PASS integrity',len(owned),'owned')
