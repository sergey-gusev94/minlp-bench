"""Private document-only TeX compilation and text/raster readback."""
from pathlib import Path
import subprocess,json,hashlib
O=Path(__file__).resolve().parent;P=O/'preview';results=[]
for c in ['OT02','OT04','JC04']:
 for n in [1,2]:
  r=subprocess.run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','-recorder','-output-directory='+str(P),str(P/(c+'.tex'))],cwd=O/'proposed/report',stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(P/f'{c}.final-pass{n}.stdout').write_bytes(r.stdout);(P/f'{c}.final-pass{n}.log').write_bytes((P/(c+'.log')).read_bytes());assert r.returncode==0,r.stdout[-1000:]
 log=(P/(c+'.log')).read_text();bad=[x for x in log.splitlines()if any(s in x.lower()for s in ['overfull','undefined','multiply defined','missing character','duplicate destination'])];assert not bad,bad
 subprocess.run(['pdftotext','-layout',str(P/(c+'.pdf')),str(P/(c+'.txt'))],check=True)
 t=(P/(c+'.txt')).read_text();pages=t.split('\f');assert not pages[-1].strip();pages=pages[:-1]
 for i,page in enumerate(pages,1):(P/f'{c}.page{i:02}.txt').write_text(page)
 subprocess.run(['pdftoppm','-png','-r','85',str(P/(c+'.pdf')),str(P/c)],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 results.append({'component':c,'pages':len(pages),'text_bytes':len(t.encode()),'pdf_sha256':hashlib.sha256((P/(c+'.pdf')).read_bytes()).hexdigest(),'text_sha256':hashlib.sha256(t.encode()).hexdigest(),'page_texts':[{'page':i,'sha256':hashlib.sha256(x.encode()).hexdigest(),'characters':len(x)}for i,x in enumerate(pages,1)],'warnings':bad,'actual_full_report':False})
(P/'final-build.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps([{k:v for k,v in x.items()if k!='page_texts'}for x in results],indent=2))
