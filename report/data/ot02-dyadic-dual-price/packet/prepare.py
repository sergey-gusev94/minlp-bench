from pathlib import Path
import json,hashlib,subprocess,resource,time
P=Path(__file__).resolve().parent
W=P.parents[1]; B=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(n,d): (P/n).write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
def run(argv,label,stdin=None,timeout=60):
 original_label=label;sequence=1
 while (P/f'raw/{label}.log').exists():
  sequence+=1;label=original_label+'-'+str(sequence)
 start=time.monotonic()
 def limits():
  resource.setrlimit(resource.RLIMIT_AS,(2**30,2**30));resource.setrlimit(resource.RLIMIT_FSIZE,(32*2**20,32*2**20))
  resource.setrlimit(resource.RLIMIT_CPU,(60,60))
 try:
  r=subprocess.run(list(map(str,argv)),cwd=P,input=stdin,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=timeout,preexec_fn=limits)
  data=r.stdout;code=r.returncode;status='COMPLETED'
 except subprocess.TimeoutExpired as e: data=e.output or b'';code=None;status='TIMEOUT_PARTIAL_PRESERVED'
 path=P/f'raw/{label}.log';path.write_bytes(data)
 receipts=json.loads((P/'commands.json').read_text()) if (P/'commands.json').exists() else []
 receipts.append(dict(argv=list(map(str,argv)),cwd=str(P),stdin_sha256=hashlib.sha256(stdin).hexdigest() if stdin is not None else None,timeout_s=timeout,limits=dict(address_space=2**30,file_bytes=32*2**20,cpu_seconds=60),exit_code=code,status=status,wall_s=time.monotonic()-start,stdout=str(path.relative_to(P)),sha256=sha(path)))
 save('commands.json',receipts)
 assert code==0,(label,status,code)
 return data

def authenticate():
 auth=json.loads((W/'diagnostics/ot02-root-cap/authentication.json').read_text())['solvers']['scip']
 assert auth['commit']==BASE
 source={}
 # Fixed Git objects only: no mutable checkout file or HEAD is consulted.
 for name,info in auth['authenticated_source'].items():
  b=subprocess.check_output(['git','--git-dir=/home/sgusev/repo/scip-dev/.git','show',BASE+':'+name])
  assert hashlib.sha256(b).hexdigest()==info['sha256']
  assert sha(B/'source'/name)==info['sha256']
  source[name]=info
 # All directly named immutable build inputs, linked objects, configuration and executable.
 objects=auth['objects']
 for p,h in objects.items(): assert sha(p)==h,p
 assert sha(auth['binary']['path'])==auth['binary']['sha256']
 old=json.loads((W/'diagnostics/ot02-root-cap/raw/link-receipt.json').read_text())
 libraries={p:sha(p) for p in old[1]['argv'] if Path(p).is_file() and (p.endswith('.so') or p.endswith('.a'))}
 compiler=Path(old[0]['argv'][0]).resolve()
 save('provenance.json',dict(baseline=BASE,tree=auth['tree'],source=source,build_inputs=objects,libraries=libraries,compiler=dict(path=str(compiler),sha256=sha(compiler)),executable=auth['binary'],limitations='Fixed Git src blobs and directly named immutable build/config/objects/libraries authenticated; no independent rebuild or full transitive environment attestation. Live checkout and HEAD unused.'))
 return old

def build(name,old,scip=True):
 cc=old[0]['argv']; flags=cc[:cc.index('-c')]
 cmd=flags+['-frounding-math','-ffp-contract=off','-fno-fast-math','-c',str(P/'source'/f'{name}.c'),'-o',str(P/f'{name}.o')]
 run(cmd,name+'-compile')
 if scip:
  link=old[1]['argv'];k=link.index('-o');cmd=[link[0],str(P/f'{name}.o')]+link[2:k]+['-o',str(P/name)]
 else:cmd=[cc[0],str(P/f'{name}.o'),'-lm','-o',str(P/name)]
 run(cmd,name+'-link')

if __name__=='__main__':
 old=authenticate()
 for name in ['capture','dyadic','directed']: build(name,old,name!='dyadic')
 nl=P/'inputs/23-nuclearva.nl';assert sha(nl)=='9a0c434fd8e6310d3892c8b02a1b80019b54864606da9a5713012dd6a1e1db3f'
 # Exactly one official original-read invocation; no transform, presolve, solve or candidate.
 run([P/'capture',nl,P/'raw/original.json'],'original-read')
