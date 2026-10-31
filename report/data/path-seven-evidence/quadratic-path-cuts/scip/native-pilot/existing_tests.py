from pathlib import Path
import json,subprocess,hashlib
P=Path(__file__).resolve().parent;m=json.loads((P/'test-build.json').read_text());compile=m['commands'][0];compile=[x.replace('/tests/src/sepa/pathcuts.c','/tests/src/sepa/minor.c').replace('/debug/test.o','/debug/test-minor.o') for x in compile];link=m['commands'][1];link=[x.replace('/debug/test.o','/debug/test-minor.o').replace('/debug/test-pathcuts','/debug/test-minor') for x in link if not x.endswith('/scip/sepa_minor.c.o')]
for i,cmd in enumerate([compile,link,[str(P/'debug/test-minor'),'--verbose','--jobs=1']]):
 r=subprocess.run(cmd,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(P/f'existing-minor-{i}.log').write_text(r.stdout);print(r.stdout);r.check_returncode()
(P/'existing-tests.json').write_text(json.dumps({'commands':[compile,link,[str(P/'debug/test-minor'),'--verbose','--jobs=1']],'PASS':True,'minor_source_sha256':hashlib.sha256(Path('/home/sgusev/repo/scip-dev/tests/src/sepa/minor.c').read_bytes()).hexdigest()},indent=2)+'\n')
