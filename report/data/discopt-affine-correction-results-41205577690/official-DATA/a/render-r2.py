from pathlib import Path
import hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');D=B/'official-data-reviews/discopt-affine-correction-41205577690-a/final-subject';O=B/'official-data-reviews/discopt-affine-correction-41205577690-a'
pages=json.loads((D/'affected-pages.json').read_text())['physical_pages_one_based'];out=O/'rendered-r2';out.mkdir();sheets=O/'contact-r2';sheets.mkdir()
for number in pages:
 subprocess.run(['pdftoppm','-f',str(number),'-l',str(number),'-scale-to','1350','-png','-singlefile',str(D/'actual-report.pdf'),str(out/f'page-{number:04d}')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
groups=[]
for offset in range(0,len(pages),9):
 group=pages[offset:offset+9];path=sheets/f'sheet-{offset//9+1:02d}.png';args=['montage','-font','DejaVu-Sans','-pointsize','16']
 for number in group:args+=['-label',str(number),str(out/f'page-{number:04d}.png')]
 args+=['-tile','3x3','-geometry','400x566+6+8','-background','#d1d5db',str(path)];subprocess.run(args,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);groups.append({'sheet':str(path.relative_to(O)),'pages':group,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
(O/'rendered-pages-r2.json').write_text(json.dumps({'PDF_sha256':hashlib.sha256((D/'actual-report.pdf').read_bytes()).hexdigest(),'pages':pages,'contact_groups':groups,'page_hashes':{str(n):hashlib.sha256((out/f'page-{n:04d}.png').read_bytes()).hexdigest() for n in pages}},indent=2)+'\n')
print(json.dumps({'rendered':len(pages),'contact_sheets':len(groups)}))
