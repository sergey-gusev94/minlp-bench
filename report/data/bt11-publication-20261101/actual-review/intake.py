from reader import *
for p,h in [(P.parent/'TASK.md','dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2'),(F/'ROOT-next-publication-and-intake-20261101/COMMON.md','6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0'),(F/'ROOT-BT11-report-application-adoption-20261101/ROOT-BT11-report-application-adoption.json','2e6a3ec7ef2a2d237b772c3c5930f7086eb508599849bbea452a29d6680d6eff')]:
 d=read(p,'authority authentication');assert hashlib.sha256(d).hexdigest()==h
s=js(P/'bt11-actual-review-subject-01.json');owned=js(P/'bt11-owned-with-build.json')
r=[]
for rel,expected in s['files'].items():
 d=read(R/rel,'frozen actual subject');r.append({'path':rel,'match':len(d)==expected['bytes'] and hashlib.sha256(d).hexdigest()==expected['sha256']})
assert all(x['match'] for x in r)
put('subject-authentication.json',{'subject_files':r,'owned_equal':set(owned)==set(s['files']),'HEAD':s['HEAD']})
for root,tag in [(R,'R'),(H,'H')]:
 for name,args in [('head',['rev-parse','HEAD']),('status',['status','--porcelain=v1','--untracked-files=all']),('index',['diff','--cached','--name-status']),('diff',['diff','--stat']),('tracked',['ls-files','-z'])]:
  run('before-'+tag+'-'+name,['git','-C',str(root),*args])
for p in [P,F/'ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-private-report']:
 print('DIRECTORY',p)
 print('\n'.join(str(q.relative_to(p)) for q in sorted(p.iterdir())))
for p in [F/'ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-private-report/MANIFEST.json',F/'ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-private-report/APPLICATION.json',Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')]:
 v=js(p);print('STRUCTURE',p, type(v).__name__,list(v)[:24] if isinstance(v,dict) else len(v));print(str(v)[:2200])
print('TOOLS')
for args in [['which','pdftoppm','pdftotext','qpdf','pdfinfo'],['python','-c','import fitz;print(fitz.__doc__)']]:
 x=run('tool-'+str(len(args)),args);print(x.stdout.decode(),x.stderr.decode())
