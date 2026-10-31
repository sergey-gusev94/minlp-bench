from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,subprocess
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/bt11-dc02-actual-review-20261031');D=O.parent/'bt11-dc02-integration-20261031'
pages=json.loads((D/'affected-pages.json').read_text())['physical_pages_one_based'];(O/'images').mkdir(exist_ok=True)
def render(n):
    p=subprocess.run(['pdftoppm','-f',str(n),'-l',str(n),'-scale-to','1450','-singlefile','-png',str(D/'actual-report.pdf'),str(O/'images'/f'page-{n:04d}')],capture_output=True,text=True)
    (O/'images'/f'page-{n:04d}.stderr').write_text(p.stderr);assert p.returncode==0,(n,p.stderr)
    return n
with ThreadPoolExecutor(max_workers=4) as pool:done=list(pool.map(render,pages))
(O/'rendered.json').write_text(json.dumps({'pages':done,'count':len(done),'personal_visual_review_yet':False},indent=2)+'\n');print('RENDERED',len(done))
