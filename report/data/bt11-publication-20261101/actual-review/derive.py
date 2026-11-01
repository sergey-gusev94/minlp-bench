from reader import *
import re
B=P/'final-main-build-05'
for name in ['source-graph.json','source-bindings.json','original-form-and-navigation-proof.json','warning-comparison.json']:
 v=js(B/name);print('KEYS',name,list(v));print(str(v)[:1100])
print('PASS03', [str(x.relative_to(B/'pass-03')) for x in sorted((B/'pass-03').iterdir())])
for name in ['main.toc','main.out','chapters/bt11-current-endpoint-contract.aux']:
 p=B/'pass-03'/name
 d=read(p).decode();put('derived-'+name.replace('/','-')+'.txt',d)
 if name=='main.toc':print(d)
 if name.endswith('.aux'):print(d[:2200],d[-2800:])
for name in ['report/main.tex','report/chapters/bt11-current-endpoint-contract.tex']:
 print('SOURCE',name);print(read(R/name).decode())
for name in ['applied.json','prepared.json']:
 v=js(P/'bt11-report-application-01'/name);print('APPLICATION',name,list(v));print(str(v)[:2500])
for name in ['graph-after.json','bound-inputs.json']:
 v=js(P/'bt11-report-edit-01'/name);print('EDIT',name,str(v)[:1200])
run('fresh-pdfinfo',['pdfinfo',str(R/'report/main.pdf')])
run('fresh-qpdf-check',['qpdf','--check',str(R/'report/main.pdf')])
run('fresh-text',['pdftotext','-layout',str(R/'report/main.pdf'),str(O/'actual-main-layout.txt')])
run('fresh-pdf-json',['qpdf','--json',str(R/'report/main.pdf')])
