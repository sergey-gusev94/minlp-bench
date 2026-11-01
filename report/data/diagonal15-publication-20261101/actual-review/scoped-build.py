from reviewlib import *
import shutil
for i in [1,2]:
 target=D/('scoped-pass-%02d'%i);target.mkdir();(target/'topics').mkdir()
 if i==2:
  previous=D/'scoped-pass-01'
  for p in previous.rglob('*'):
   if p.is_file() and p.suffix in ['.aux','.toc','.out']:
    dst=target/p.relative_to(previous);dst.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(p,dst)
 initial={str(p.relative_to(target)):{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in target.rglob('*') if p.is_file()};dump(('scoped-pass-%02d/initial-state.json'%i),initial)
 r=run('scoped-latex-%02d'%i,['pdflatex','-interaction=nonstopmode','-halt-on-error','-recorder','-output-directory='+str(target),str(D/'scoped.tex')],R/'report');assert r.returncode==0,r.stdout.decode()[-1500:]
 for line in read(target/'scoped.fls').splitlines():
  if line.startswith('OUTPUT '):
   p=Path(line[7:]);p=p if p.is_absolute() else R/'report'/p
   assert p.resolve().is_relative_to(D),str(p)
r=run('scoped-qpdf',['qpdf','--check',str(D/'scoped-pass-02/scoped.pdf')]);assert r.returncode==0
r=run('scoped-text',['pdftotext','-layout',str(D/'scoped-pass-02/scoped.pdf'),str(D/'scoped.txt')]);assert r.returncode==0
print('PASS scoped two-pass LaTeX and qpdf; all recorded OUTPUT paths inside assigned review')
