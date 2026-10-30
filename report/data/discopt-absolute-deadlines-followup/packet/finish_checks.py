from pathlib import Path
import hashlib,json,subprocess,sys
OUT=Path(__file__).resolve().parent
REPO=Path('/home/sgusev/repo/discopt-dev')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
src=json.loads((OUT/'source.json').read_text())
for rel,h in src['package_python'].items():
 b=(REPO/rel).read_bytes(); assert hashlib.sha256(b).hexdigest()==h; compile(b,rel,'exec')
(OUT/'syntax.json').write_text(json.dumps({'status':'PASS','files':len(src['package_python']),'python':sys.executable,'version':sys.version,'source_json_sha256':sha(OUT/'source.json'),'method':'compile bytes in memory, no pyc writes'},indent=2)+'\n')
