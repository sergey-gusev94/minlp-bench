from pathlib import Path
import subprocess,json
b=Path('/home/sgusev/work/minlp-theory-speed-20261030');d=b/'correction-dc10-integration-20261031';o=b/'correction-dc10-actual-review-20261031';pages=json.loads((d/'affected-pages.json').read_text())['physical_pages_one_based'];r=o/'renders';r.mkdir(exist_ok=True)
with (o/'render.log').open('w') as log:
 for n in pages:
  cmd=['pdftoppm','-f',str(n),'-l',str(n),'-singlefile','-scale-to','1400','-png',str(d/'actual-report.pdf'),str(r/f'page-{n:04d}')]
  log.write(json.dumps(cmd)+'\n');log.flush();subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,check=True)
print('rendered',len(pages),'pages')
