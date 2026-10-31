from pathlib import Path
import concurrent.futures,hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');O=B/'discopt-affine-actual-affected-review-20261031';D=B/'discopt-affine-report-integration-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
frames=O/'pages-r2';frames.mkdir();pages=json.loads((D/'affected-pages.json').read_text())['physical_pages_one_based']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def one(n):
 dest=frames/('page-%04d'%n)
 r=subprocess.run(['pdftoppm','-f',str(n),'-l',str(n),'-r','110','-png','-singlefile',str(R/'report/main.pdf'),str(dest)],capture_output=True,text=True)
 (frames/('page-%04d.stderr'%n)).write_text(r.stderr)
 assert r.returncode==0,(n,r.stderr)
 image=Path(str(dest)+'.png')
 return {'page':n,'image':str(image),'sha256':sha(image),'same_pixels_as_r1':sha(image)==sha(O/'pages'/image.name)}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(one,pages))
(O/'rendered-pages-r2.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps({'count':len(results),'changed':[x['page'] for x in results if not x['same_pixels_as_r1']]}))
