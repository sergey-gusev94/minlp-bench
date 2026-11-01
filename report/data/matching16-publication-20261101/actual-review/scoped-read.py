from readlib import *
from pypdf import PdfReader
import re
pdf=D/'scoped-pass-02/scoped.pdf';r=PdfReader(pdf)
for i in [1,14,15,26,27,28,29,30,31,32]:
 q=run(f'scoped-render-{i:02}',['pdftoppm','-f',str(i),'-l',str(i),'-r','110','-singlefile','-png',pdf,D/f'scoped-page-{i:02}'],R/'report');assert q.returncode==0
# Bind actual preview source and every TeX input of its accepted second pass.
fls=read(O/'matching16-report-preview-01/pass-02/wrapper.fls').decode();inputs={}
for ln in fls.splitlines():
 if not ln.startswith('INPUT '):continue
 p=Path(ln[6:]);p=p if p.is_absolute() else R/'report'/p
 if p.is_file():b=read(p);inputs[str(p.resolve())]={'sha256':sha(b),'bytes':len(b)}
for p in [O/'matching16-report-preview-01/pass-01/wrapper.log',O/'matching16-report-preview-01/pass-02/wrapper.log',O/'matching16-report-preview-01/pass-02/wrapper.aux',O/'matching16-report-preview-01/pass-02/wrapper.out']:
 t=read(p).decode();write('actual-build-'+p.parent.name+'-'+p.name,t)
 if p.suffix=='.log':assert not any(v in t for v in ['LaTeX Warning:','Overfull','Underfull','Undefined control sequence','destination with the same identifier'])
checks=js(D/'scoped-pass-02/build-checks.json');save('scoped-warnings.json',checks['warnings'])
# Every undefined scoped reference must still have one real full-graph label.
labels=js(D/'source-graph.json')['labels'];undefined=[]
for line in checks['warnings']:
 m=re.search(r"Reference [`']([^']+)'",line)
 if m:assert len(labels[m[1]])==1,(m[1],labels.get(m[1]));undefined.append(m[1])
assert not any('Overfull' in l or 'Underfull' in l or 'Undefined control sequence' in l for l in checks['warnings'])
nav=js(D/'pdf-navigation.json');assert nav['named_destinations']['sec:mc41284523701-original']['page']==1 and nav['named_destinations']['section*.1']['page']==10
actual=r # scoped page destinations are separate and explicitly recorded below.
from pypdf.generic import ContentStream
original=PdfReader(R/'report/data/accepted-matching-certificate-41284523701/original-component-v4.pdf')
for i in range(9):
 p=r.pages[14+i];ops=ContentStream(p.get_contents(),r).operations;draw=[v for v,op in ops if op==b'Do'];assert len(draw)==1
 f=p['/Resources']['/XObject'][draw[0][0]].get_object();assert f.get_data()==original.pages[i].get_contents().get_data()
 assert all(op in (b'q',b'Q',b'cm',b'Do',b'g',b'G') for _,op in ops)
# Stable published historical main is not a current whole-main build.
p=R/'report/main.pdf';b=read(p);assert sha(b)=='3ce3c2a861b2b8a51d9981cccf2b0a570059aad367cca8c5ed1e520d86bcf909'
q=run('historical-main-head',['git','-C',R,'show','HEAD:report/main.pdf']);assert q.returncode==0 and q.stdout==b
q=run('historical-main-info',['pdfinfo',p]);assert q.returncode==0 and re.search(rb'Pages:\s+2204\b',q.stdout)
save('render-input-and-navigation-checks.json',{'actual_preview_inputs':inputs,'actual_preview_no_warnings':True,'all9_scoped_forms_exact':True,'scoped_undefined_references_in_full_source':sorted(set(undefined)),'historical_main_pages':2204,'historical_main_sha256':sha(b),'full_main_certification':False})
print('scoped and actual source/render checks complete',len(inputs),'actual inputs')
