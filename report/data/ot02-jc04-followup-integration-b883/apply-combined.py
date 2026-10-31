"""ROOT combined document application. Source and DATA gates remain separate."""
from pathlib import Path,PurePosixPath
import hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent;N=R/'report/data/ot02-jc04-followup-integration-b883'
O=B/'report-ot02-results-proposal-41097288193-b883';J=B/'report-jc04-post-fixed-proposal-b883'
def j(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
def git(*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*a])
def checked(p,v):assert p.stat().st_size==v['bytes'] and sha(p)==v['sha256'],str(p)
def safe(p):q=PurePosixPath(p);return not q.is_absolute() and '..' not in q.parts
assert not N.exists();assert git('rev-parse','HEAD').decode().strip()=='b88359fc660a6f595e92334c5240b6a87ca0bff8'
assert sha(O/'ready.json')=='1ee71205f1c1aef2ca9dddf25fe3d8b5fc13db7769df4fb1ebcff0ebd94da026' and sha(O/'seal.json')=='8492a752cee3a798e865c8afa0a0d9c5f6fa24f30bc94a1a4bc2c109529c7a69'
assert sha(J/'seal.json')=='2c1af8a2cdf791bf8a9352cd15c12283098fabff96e9d571892bd4413c254fd0'
assert sha(O/'application-manifest.json')=='fd1c9a05689de25dbfb254cc5bebdc1f10ead3cbc6b6ff33496aed65b8791d25' and sha(J/'application-manifest.json')=='3136c03dcac1339b62bf0ea9667ebb916d7a1a47f8cca7fe140f9b5f563ce7c3'
for packet in [O,J]:
 seal=j(packet/'seal.json');items=seal['files'];items=[{'path':k,**v} for k,v in items.items()] if isinstance(items,dict) else items
 extra={'seal.json','ready.json'} if packet==O else {'seal.json','SEAL.sha256'}
 assert {p.relative_to(packet).as_posix() for p in packet.rglob('*') if p.is_file()}=={x['path'] for x in items}|extra
 for x in items:assert safe(x['path']);checked(packet/x['path'],x)
# Both independent preparation checks must finish before any shared write.
for name in ['ot02-results-private-independent-preflight','jc04-report-private-independent-preflight']:
 a=B/name;v=j(a/'receipt.json');assert v['verdict']=='PASS' and not v.get('blocking_findings',[]) and not v.get('unresolved_findings',[]) and not v.get('conditions',[]),name
 for key in ['report','output_manifest']:
  if key in v:
   ref=v[key];p=a/ref['path'];assert sha(p)==ref['sha256']
   if 'bytes' in ref:assert p.stat().st_size==ref['bytes']
# Revalidate all frozen shared source snapshots together before the first write.
for rel,v in j(O/'support/report-source-snapshot.json').items():checked(R/rel,v)
for rel,v in j(J/'support/shared-before.json').items():checked(R/rel,v)
checkpoint=R/'report/data/three-component-integration-b883/ROOT-draft-checkpoint.json';assert sha(checkpoint)=='5cf41add67c5fbc29912438e358937d217922c334133157b299dc80c9a195670'
for rel,v in j(checkpoint)['owned_files_except_this_control'].items():checked(R/rel,v)
protected=j(B/'preserved-worktree.json')['files'];assert len(protected)==476 and all(sha(R/p)==h for p,h in protected.items())
index=Path(git('rev-parse','--path-format=absolute','--git-path','index').decode().strip());before=j(O/'support/git-custody-before.json');assert sha(index)==before['index_hash']['sha256']
old=dict(l.split() for l in before['for-each-ref --format=%(refname) %(objectname)'].splitlines());now=dict(l.split() for l in git('for-each-ref','--format=%(refname) %(objectname)').decode().splitlines());diff={k:{'before':old.get(k),'after':now.get(k)} for k in sorted(old.keys()|now.keys()) if old.get(k)!=now.get(k)}
for ref,change in diff.items():
 assert change['before'] is None and change['after'] is not None
 assert ref.startswith('refs/t3/orchestration-v2/checkpoints/') or (ref=='refs/heads/t3/jc04-report-proposal' and change['after']=='255831890a6a446257916e8f9e2df039976a9456'),(ref,change)
 assert git('cat-file','-t',change['after']).decode().strip()=='commit'
staged=set(git('diff','--cached','--name-only','-z').decode().strip('\0').split('\0'));assert not staged&set(protected)
# Normalize only the two proposal application schemas; this creates no registry layer.
o=j(O/'application-manifest.json');z=j(J/'application-manifest.json');new=[];owners=[]
for x in o['new_files']:new.append({'source':O/x['source'],'destination':x['destination'],'bytes':x['bytes'],'sha256':x['sha256'],'packet':'OT02'})
p=o['owner'];owners.append({'path':p['path'],'preimage':p['preimage'],'append':(O/p['append_copy']).read_bytes(),'postimage':p['postimage'],'packet':'OT02'})
for x in z['files']:
 if x['action']=='new_file':new.append({'source':J/'proposed'/x['path'],'destination':x['path'],'bytes':x['bytes'],'sha256':x['sha256'],'packet':'JC04'})
 else:
  assert x['action']=='append_existing_owner_at_eof';owners.append({'path':x['path'],'preimage':x['preimage'],'append':(J/x['append_path']).read_bytes(),'postimage':{'bytes':x['bytes'],'sha256':x['sha256']},'packet':'JC04'})
paths=[x['destination'] for x in new]+[x['path'] for x in owners];assert len(paths)==len(set(paths))==5520 and not set(paths)&set(protected)
for x in new:
 assert safe(x['destination']);dest=R/x['destination'];assert dest.resolve().is_relative_to(R.resolve()) and not dest.exists() and not dest.is_symlink();checked(x['source'],x)
for x in owners:
 pre=(R/x['path']).read_bytes();checked(R/x['path'],x['preimage']);assert pre.endswith(b'\n') and len(pre+x['append'])==x['postimage']['bytes'] and hashlib.sha256(pre+x['append']).hexdigest()==x['postimage']['sha256']
# All guards above passed against one unchanged shared subject.
N.mkdir(parents=True);owned=set(j(B/'three-component-root-integration-b883/publication-paths.json'))
for x in new:
 dest=R/x['destination'];dest.parent.mkdir(parents=True,exist_ok=True)
 with dest.open('xb') as f:f.write(x['source'].read_bytes())
 owned.add(x['destination'])
for x in owners:
 dest=R/x['path'];checked(dest,x['preimage'])
 with dest.open('ab') as f:f.write(x['append'])
 checked(dest,x['postimage']);owned.add(x['path'])
# Preserve every private original through installed bytes or exact extra custody.
transport=[]
for packet,role in [(O,'ot02'),(J,'jc04')]:
 mapped={}
 if packet==O:mapped={x['source']:x['destination'] for x in o['new_files']}
 else:mapped={'proposed/'+x['path']:x['path'] for x in z['files'] if x['action']=='new_file'}
 for p in sorted(packet.rglob('*')):
  if not p.is_file():continue
  rel=p.relative_to(packet).as_posix();destrel=mapped.get(rel)
  if destrel is None:
   dest=N/(role+'-private-controls')/rel;dest.parent.mkdir(parents=True,exist_ok=True);assert not dest.exists();shutil.copyfile(p,dest);destrel=dest.relative_to(R).as_posix();owned.add(destrel)
  assert (R/destrel).read_bytes()==p.read_bytes();transport.append({'packet':role,'original':rel,'destination':destrel,'bytes':p.stat().st_size,'sha256':sha(p)})
# Complete independent preflights and ROOT custody controls are separate authority.
for dirname in ['ot02-results-private-independent-preflight','jc04-report-private-independent-preflight','ot02-results-root-inspection','jc04-post-fixed-root-intake']:
 src=B/dirname
 for p in sorted(src.rglob('*')):
  if not p.is_file():continue
  dest=N/'ROOT-antecedents'/dirname/p.relative_to(src);dest.parent.mkdir(parents=True,exist_ok=True);assert not dest.exists();shutil.copyfile(p,dest);owned.add(dest.relative_to(R).as_posix())
# Derive a new current plan; old frozen plan/checkpoint remain exact.
plan=j(R/'report/data/three-component-integration-b883/work-remaining.json')
for family,leaf in [('OT02','ot02-results-41097288193-b883.tex'),('JC04','jc04-authentic-post-fixed-checkpoint.tex')]:
 f=next(x for x in plan['families'] if x['family']==family);ref={'path':'report/chapters/evidence/'+leaf,'sha256':sha(R/'report/chapters/evidence'/leaf)};assert ref not in f.get('report_followups',[]);f.setdefault('report_followups',[]).append(ref)
plan['scope']='Combined ROOT actual-report draft: full unaccepted OT02 results and authentic post-fixed JC04 acquisition/conditional selection, after private custody checks. Counts unchanged; fresh final actual-report and official DATA/ROOT decision gates pending.'
plan['JC04_centered_followup']='Authentic repeated first post-one-row LP acquired. Thirteen same-triple centered significant directions and41otherfixedgaps remain. Native centered acceptance, full-family implication and speed unknown. Conditional bounded existing fixed-row selection proposed after actual-report publication and separate code release.'
dump(N/'work-remaining.json',plan);owned.add((N/'work-remaining.json').relative_to(R).as_posix())
dump(N/'private-originals-transport.json',{'scope':'Every physical private-proposal original preserved exactly through an installed source/destination or immutable extra custody path. Archival private-preimage verifiers are not post-application validators.','original_files':len(transport),'files':transport});owned.add((N/'private-originals-transport.json').relative_to(R).as_posix())
bridge=B/'ot02-results-root-inspection/ROOT-worktree-ref-bridge.json'
dump(N/'ROOT-application.json',{'status':'COMBINED_DOCUMENTS_APPLIED_PENDING_ACTUAL_REPORT_AND_DATA_GATES','application_manifests':{'OT02':sha(O/'application-manifest.json'),'JC04':sha(J/'application-manifest.json')},'proposal_seals':{'OT02':sha(O/'seal.json'),'JC04':sha(J/'seal.json')},'independent_preflights':'Both complete PASS; not official DATA or whole-actual reviews.','new_paths':len(new),'exact_owner_appends':[{'path':x['path'],'preimage':x['preimage'],'postimage':x['postimage']} for x in owners],'private_originals_preserved':len(transport),'old_report_checkpoint_unchanged':True,'protected476_unchanged_unstaged':True,'actual_report_integration_reviewed':False,'official_DATA_vote':False,'ROOT_performance_judgment':False,'new_measurement_admission':False,'ready_for_code':False,'exact_ref_bridge_sha256':sha(bridge),'actual_preapplication_ref_differences':diff});owned.add((N/'ROOT-application.json').relative_to(R).as_posix())
p=N/'apply-combined.py';shutil.copyfile(Path(__file__),p);owned.add(p.relative_to(R).as_posix())
assert not owned&set(protected) and all(sha(R/p)==h for p,h in protected.items())
dump(D/'publication-paths.json',sorted(owned));print(json.dumps({'status':'COMBINED_DOCUMENTS_APPLIED','new_paths':len(new),'owner_appends':2,'all_private_originals_preserved':len(transport),'owned_paths':len(owned),'no_measurement_or_advice_admission':True,'actual_report_gate':False},indent=2))
