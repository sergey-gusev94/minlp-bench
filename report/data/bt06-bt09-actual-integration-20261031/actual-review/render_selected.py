from pathlib import Path
import json,subprocess,hashlib
from PIL import Image,ImageDraw
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/bt06-bt09-actual-review-20261031');P=Path('/home/sgusev/work/minlp-theory-speed-20261030/bt06-bt09-actual-integration-20261031/build-r1/main.pdf');R=O/'rasters';S=O/'sheets';R.mkdir(exist_ok=True);S.mkdir(exist_ok=True)
ns=json.loads((O/'selected-pages.json').read_text());log=[]
for n in ns:
 prefix=R/f'page-{n:04}';cmd=['pdftoppm','-f',str(n),'-l',str(n),'-scale-to','1350','-png','-singlefile',str(P),str(prefix)];p=subprocess.run(cmd,capture_output=True);assert p.returncode==0,(cmd,p.stderr.decode());img=prefix.with_suffix('.png');log.append({'page':n,'command':cmd,'stdout':p.stdout.decode(),'stderr':p.stderr.decode(),'image':str(img.relative_to(O)),'sha256':hashlib.sha256(img.read_bytes()).hexdigest()})
for group in range(0,len(ns),2):
 items=ns[group:group+2];ims=[Image.open(R/f'page-{n:04}.png').convert('RGB') for n in items];w=sum(i.width for i in ims);height=max(i.height for i in ims)+28;canvas=Image.new('RGB',(w,height),'#e5e7eb');draw=ImageDraw.Draw(canvas);x=0
 for n,im in zip(items,ims):draw.text((x+10,5),f'Physical PDF page {n}',fill='black');canvas.paste(im,(x,28));x+=im.width
 canvas.save(S/f'sheet-{group//2+1:02}.png')
(O/'render-log.json').write_text(json.dumps(log,indent=2)+'\n');print(json.dumps({'pages':len(ns),'sheets':(len(ns)+1)//2}))
