from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/affine-observer-next-intake-20261031');F=B/'root/build-r1';D=B/'report-review';O=D/'actual-pages';O.mkdir(exist_ok=True)
pdf=F/'main.pdf';assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='635dc812a6edf244c3df0b0d06cd6113255d809f1fc83fe85e4740b586fbc235'
pages=[2,7,9,10,67,68,69,77,78,79,449,450,451,819,820,821,822,823,1152,1153,1154,1155,1156,1157]
texts=(F/'full-text.txt').read_text().split('\f')
def one(n):
 out=O/f'page-{n:04d}';cmd=['pdftoppm','-f',str(n),'-l',str(n),'-singlefile','-r','110','-png',str(pdf),str(out)]
 p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE);assert p.returncode==0,p.stderr.decode();out.with_suffix('.txt').write_text(texts[n-1]);return {'physical_page':n,'text':str(out.with_suffix('.txt').relative_to(D)),'render':str(out.with_suffix('.png').relative_to(D)),'text_sha256':hashlib.sha256(out.with_suffix('.txt').read_bytes()).hexdigest(),'render_sha256':hashlib.sha256(out.with_suffix('.png').read_bytes()).hexdigest(),'render_returncode':p.returncode,'stderr':p.stderr.decode()}
with ThreadPoolExecutor(max_workers=4) as pool:records=list(pool.map(one,pages))
(D/'coverage-prepared.json').write_text(json.dumps({'PDF_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'pages':records,'not_yet_claimed_viewed':True},indent=2)+'\n');print('Rendered',len(records),'selected pages')
