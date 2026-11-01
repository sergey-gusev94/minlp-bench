from common_reader import *
import shutil
src=read(R/'report/main.tex').split(b'\\begin{document}')[0]+br'''
\begin{document}
\setcounter{tocdepth}{1}
\tableofcontents
\clearpage
\input{topics/finite-energy-cover}
\clearpage
\input{chapters/evidence/scip-finite-energy-cover-b4-accepted-report-v4-41283603771}
\clearpage
\input{features/generated/decision-impact}
\clearpage
\input{data/energy14-publication-20261101/current-conclusion-status}
\clearpage
\input{features/generated/decision-impact-final}
\end{document}
'''
p=D/'scoped-preview';p.mkdir();(p/'scope.tex').write_bytes(src)
for i in [1,2]:
 out=p/('pass-%02d'%i);out.mkdir();initial={}
 if i==2:
  for name in ['scope.aux','scope.out','scope.toc']:
   b=(p/'pass-01'/name).read_bytes();(out/name).write_bytes(b);initial[name]={'sha256':digest(b),'bytes':len(b)}
 save(str(out.relative_to(D)/'initial-state.json'),initial)
 rc,_=run('scoped-latex-%02d'%i,['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-output-directory='+str(out),p/'scope.tex'],cwd=R/'report');assert rc==0,i
from pypdf import PdfReader
pdf=PdfReader(p/'pass-02/scope.pdf');pageindex={}
for i,pg in enumerate(pdf.pages,1):
 text=pg.extract_text();pageindex[i]=text[:200]
 if any(x in text for x in ['Current status of the retained campaign conclusion','Finite-energy-cover accepted evidence.','Remaining serial gates at this checkpoint.','Canonical admission 14.','Measured isolated recommendations']):
  rc,_=run('scope-render-%02d'%i,['pdftoppm','-f',str(i),'-l',str(i),'-scale-to','1400','-singlefile','-png',p/'pass-02/scope.pdf',D/('scope-page-%02d'%i)]);assert rc==0
save('scoped-page-index.json',pageindex)
log=(p/'pass-02/scope.log').read_text();save('scoped-warnings.json',[line for line in log.splitlines()if any(x in line for x in ['Warning','Overfull','Underfull','Undefined control'])])
print('Scoped preview pages:',len(pdf.pages));print('Selected visible pages:',list(D.glob('scope-page-*.png')))
