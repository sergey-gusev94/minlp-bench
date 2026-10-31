from pathlib import Path
import subprocess,json,hashlib
R=Path(__file__).resolve().parent;C=Path('/home/sgusev/repo/scip-dev')
x=json.loads((R/'build.json').read_text());cc=x['commands'][1][:];cc[cc.index('-c')+1]=str(C/'tests/src/sepa/sharedscalar.c');cc[-1]=str(R/'native-test.o')
q=subprocess.run(cc,capture_output=True,text=True);(R/'test-compile.log').write_text(q.stdout+q.stderr);assert q.returncode==0,q.stderr
link=x['commands'][-1][:];link=[s for s in link if not s.endswith(('/main.c.o','/sepa_sharedscalar.o'))];link.insert(1,str(R/'native-test.o'));link[-1]=str(R/'native-test')
q=subprocess.run(link,capture_output=True,text=True);(R/'test-link.log').write_text(q.stdout+q.stderr);assert q.returncode==0,q.stderr
(R/'test-build.json').write_text(json.dumps({'commands':[cc,link], 'head':subprocess.check_output(['git','-C',str(C),'rev-parse','HEAD'],text=True).strip(),'source_sha256':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [C/'tests/src/sepa/sharedscalar.c',C/'src/scip/sepa_sharedscalar.c',C/'src/scip/sepa_sharedscalar.h']},'binary_sha256':hashlib.sha256((R/'native-test').read_bytes()).hexdigest()},indent=2)+'\n');print('PASS test build')
