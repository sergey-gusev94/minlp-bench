from pathlib import Path
import subprocess,json,concurrent.futures
A=Path('/home/sgusev/work/minlp-theory-speed-20261030/four-family-actual-review-20261031');D=Path('/home/sgusev/work/minlp-theory-speed-20261030/four-family-correction-integration-20261031');pages=json.loads((A/'selection.json').read_text())['selected_physical_pages'];O=A/'images';O.mkdir();P=A/'plates';P.mkdir()
def render(i):
 p=O/f'page-{i:04d}';z=subprocess.run(['pdftoppm','-f',str(i),'-singlefile','-scale-to','1400','-png',str(D/'actual-report.pdf'),str(p)],capture_output=True);(O/f'{i:04d}.stdout').write_bytes(z.stdout);(O/f'{i:04d}.stderr').write_bytes(z.stderr);assert z.returncode==0;return i
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:list(pool.map(render,pages))
plates=[]
for k in range(0,len(pages),4):
 ids=pages[k:k+4];dest=P/f'plate-{k//4+1:02d}.png';z=subprocess.run(['montage',*[str(O/f'page-{i:04d}.png') for i in ids],'-tile','2x2','-geometry','+4+4','-background','white',str(dest)],capture_output=True);(P/f'plate-{k//4+1:02d}.stdout').write_bytes(z.stdout);(P/f'plate-{k//4+1:02d}.stderr').write_bytes(z.stderr);assert z.returncode==0;plates.append({'plate':dest.name,'physical_pages':ids})
(A/'plates.json').write_text(json.dumps(plates,indent=2)+'\n');print('Rendered',len(pages),'pages,',len(plates),'plates')
