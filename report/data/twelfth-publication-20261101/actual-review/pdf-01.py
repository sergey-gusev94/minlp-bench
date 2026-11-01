from reader import *
try:
 files={'preview':P/'twelfth-report-preview-01/wrapper.pdf','advice':R/'report/data/private-integer-aggregate-row-accepted-41281883653-20261101/current-twelfth-advice.pdf','original':R/'report/data/private-integer-aggregate-row-accepted-41281883653-20261101/build-attempt-03/component.pdf','historical-main':R/'report/main.pdf'}
 for k,p in files.items():
  read(p);q=run('pdfinfo-'+k,['pdfinfo',str(p)]);assert q.returncode==0
  if k!='historical-main':
   q=run('qpdf-check-'+k,['qpdf','--check',str(p)]);assert q.returncode==0
   q=run('qpdf-json-'+k,['qpdf','--json','--json-stream-data=inline',str(p)]);assert q.returncode==0
   q=run('text-'+k,['pdftotext','-layout',str(p),'-']);assert q.returncode==0
 assert sha(read(files['original']))=='16ce425da282f9fd9ac4a59f081baa9efb3257363836e38dade040c372561251'
 assert sha(read(files['historical-main']))=='77ece969ec4205751a36fa8052d52794deaa13a65a73a81ed3fd31463ad702e2'
 for page in [13,14]:
  q=run('render-advice-'+str(page),['pdftoppm','-f',str(page),'-l',str(page),'-scale-to','1700','-png','-singlefile',str(files['preview']),str(O/('advice-page-'+str(page)))]);assert q.returncode==0
 put('pdf-bindings.json',{k:inputs[str(p)] for k,p in files.items()})
except Exception as e:put('pdf-01-failure.json',{'error':str(e),'traceback':traceback.format_exc()});raise
finally:finish('pdf-01')
