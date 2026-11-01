from readlib import *
pins={B/'delegated/publish-tooling-ninth-and-two-evidence-reports/TASK.md':'dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2',B/'ROOT-next-publication-and-intake-20261101/COMMON.md':'6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0',B/'ROOT-four-admissions-and-two-reports-intake-20261101/ROOT-diagonal-matching-report-application-adoption.json':'f0493eeb0d5216b69033626a4d318c07721fa99f69b50ed1689a1072c4932199',B/'ROOT-four-admissions-adoption-20261101/ROOT-ADOPTIONS.json':'e7e0ec87ae2ee1c2e54536391825935235993f443c2d51ee31345e02e4a82e73',B/'ROOT-four-admissions-adoption-20261101/ROOT-16-scip-matching-certificate-adoption.json':'542370dbf45e19f284aecd27d5f4d18dc497ab3f6e29234a644b158e1d75f300'}
for p,s in pins.items(): assert sha(read(p))==s
s=js(O/'matching16-subject-01.json'); own=js(O/'matching16-owned.json')
save('subject-freeze.json',s);save('owned-freeze.json',own)
assert set(own)==set(s['files'])
for rel,ident in s['files'].items():
 p=R/rel; assert p.resolve()==p and not p.is_symlink(); data=read(p); assert sha(data)==ident['sha256'] and len(data)==ident['bytes'],rel
save('initial-subject-guards.json',{'exact_files':len(own),'subject_sha256':sha(read(O/'matching16-subject-01.json')),'owned_sha256':sha(read(O/'matching16-owned.json'))})
for tree in [R,H]:
 for name,args in [('head',['rev-parse','HEAD']),('status',['status','--porcelain=v1','-z']),('index',['diff','--cached','--name-only','-z'])]:
  q=run('initial-'+tree.name+'-'+name,['git','-C',tree,*args]); assert q.returncode==0
  if name=='head': assert q.stdout.strip().decode()==('f55f89498ced00543a18a14d003f2bc0f87df3c6' if tree==R else '255831890a6a446257916e8f9e2df039976a9456')
  if tree==H or name=='index': assert not q.stdout if name!='head' else True
p=B/'ROOT-next-native-owner-and-completed-data-20261101/matching-certificate-accepted-private-report'
texts=[]
for f in ['HANDOFF.md','ROOT-APPLICATION.md','ready.json','application-map.json','recovery-map.json','custody-entry.json','custody-terminal.json','receipt.json','dependency-map.json']:
 texts.append('\nFILE '+str(p/f)+'\n'+read(p/f).decode())
for f in ['ROOT-diagonal-matching-report-application-adoption.json']:
 q=B/'ROOT-four-admissions-and-two-reports-intake-20261101'/f;texts.append('\nFILE '+str(q)+'\n'+read(q).decode())
for f in ['ROOT-ADOPTIONS.json','ROOT-16-scip-matching-certificate-adoption.json','ROOT-review-integrity-and-retention-disposition.json']:
 q=B/'ROOT-four-admissions-adoption-20261101'/f;texts.append('\nFILE '+str(q)+'\n'+read(q).decode())
write('authority-and-proposal.txt','\n'.join(texts))
for f in ['matching-application-01/prepared.json','matching-application-01/applied.json','matching16-application-01/prepared.json','matching16-application-01/applied.json','matching-report-edit-01/live-guards.json','matching-report-edit-01/bound-inputs.json']:
 x=js(O/f);save(f.replace('/','--'),x);print(f, str(x)[:1800])
print('authority/proposal characters',sum(map(len,texts)))
