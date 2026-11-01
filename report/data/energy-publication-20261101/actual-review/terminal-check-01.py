from reader import *
import re
# Recheck original instruction bindings, serial predecessor and local subject state.
expected={F/'delegated/publish-tooling-ninth-and-two-evidence-reports/TASK.md':'dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2',F/'ROOT-next-publication-and-intake-20261101/COMMON.md':'6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0',F/'ROOT-next-native-owner-and-completed-data-20261101/ROOT-forest-energy-report-application-adoption.json':'6aea1838a878ee2bb633ce5d92d901d6f62f6b6bcba992eda472e664528b2c1d'}
for p,h in expected.items():assert sha(read(p))==h
prot=js(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))['files']
for n,h in prot.items():assert sha(read(R/n))==h
assert command('exit-head',['git','rev-parse','HEAD'])==read(D/'entry-head/stdout')
assert command('exit-status',['git','status','--porcelain=v1','--untracked-files=all'])==read(D/'entry-status/stdout')
assert command('exit-staged',['git','diff','--cached','--name-only','-z'])==b''
assert command('exit-H-head',['git','rev-parse','HEAD'],H).decode().strip()=='255831890a6a446257916e8f9e2df039976a9456'
assert command('exit-H-status',['git','status','--porcelain=v1','--untracked-files=all'],H)==b''
# Recheck every external byte actually read, not the same-host scientific graph reused by prior reviews.
logged=[json.loads(x) for x in (D/'reader-attempts.jsonl').read_text().splitlines()];bindings={};inconsistent=[]
for x in logged:
 if x.get('result')=='success' and 'read' in x:
  p=Path(x['read'])
  if p.is_relative_to(D):continue
  sp={'sha256':x['sha256'],'bytes':x['bytes']}
  if str(p) in bindings and bindings[str(p)]!=sp:inconsistent.append(str(p))
  bindings[str(p)]=sp
assert not inconsistent,inconsistent
for p,sp in bindings.items():
 b=Path(p).read_bytes();assert sha(b)==sp['sha256'] and len(b)==sp['bytes'],p
# Check top-level and native schema seal hashes without replacing prior full votes.
for root in [P]+[O/n for n in ['review-aggregate-final-01','review-eleventh-final-01','review-twelfth-01','review-forest-01']]:
 s=json.loads((root/'SEAL.json').read_bytes())
 for key,n in [('manifest_sha256','MANIFEST.json'),('review_sha256','review.md'),('receipt_sha256','receipt.json'),('checksums_sha256','SHA256SUMS')]:
  if key in s:assert sha((root/n).read_bytes())==s[key]
artifact=js(O/'final-main-build-04/artifact.json');assert read(R/'report/main.pdf')==read(artifact['path']) and sha(read(R/'report/main.pdf'))==artifact['sha256']
save('INPUT-MANIFEST.json',{'schema':1,'role':'Inputs actually read; reused full scientific graph remains at original exact scopes. No global shared-ref claim.','files':bindings,'count':len(bindings),'all_rehashed_terminal':True})
save('terminal-check.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'protected_originals_exact_unstaged':len(prot),'H_clean_pinned':'255831890a6a446257916e8f9e2df039976a9456','R_HEAD_status_index_same_as_entry':True,'R_HEAD':'933d7ad794390e0adf1d736c38316c72e14c8076','external_inputs_rehashed':len(bindings),'subject_artifact':artifact,'writes_only_review_directory':True,'cleanup_freed_bytes':0,'deletions':0,'no_global_shared_ref_claim':True})
print('PASS terminal',len(bindings),'external files,476originals,Hclean,pinnedR/artifact/status/index')
