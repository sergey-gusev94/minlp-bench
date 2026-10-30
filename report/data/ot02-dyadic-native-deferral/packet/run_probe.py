"""Build and run only the read-only feasibility probe, retaining every outcome."""
from pathlib import Path
import hashlib,json,subprocess,time,resource
P=Path(__file__).resolve().parent
D=P.parents[1]/'diagnostics/ot02-dyadic-dual-price'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def limits():
 resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
 resource.setrlimit(resource.RLIMIT_CPU,(60,60))
 resource.setrlimit(resource.RLIMIT_FSIZE,(32*1024**2,32*1024**2))
def main():
 assert not (P/'commands.json').exists(), 'Preserve attempts; use a new runner/output for any revision.'
 provenance=json.loads((D/'provenance.json').read_text())
 for group in ['build_inputs','libraries']:
  for p,h in provenance[group].items():assert sha(p)==h,p
 assert sha(provenance['executable']['path'])==provenance['executable']['sha256']
 recipe=json.loads((D/'commands.json').read_text())
 compile=next(x['argv'] for x in recipe if any(str(v).endswith('/source/capture.c') for v in x['argv']) and '-c' in x['argv'])
 link=next(x['argv'] for x in recipe if len(x['argv'])>100 and any(str(v).endswith('/capture.o') for v in x['argv']))
 compile=[str(P/'source/source_scan.c') if v==str(D/'source/capture.c') else str(P/'source_scan.o') if v==str(D/'capture.o') else v for v in compile]
 link=[str(P/'source_scan.o') if v==str(D/'capture.o') else str(P/'source_scan') if v==str(D/'capture') else v for v in link]
 commands=[]
 def run(argv,name,timeout):
  t=time.monotonic()
  try:
   p=subprocess.run(argv,cwd=P,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=timeout,preexec_fn=limits)
   data=p.stdout;status='COMPLETED';code=p.returncode
  except subprocess.TimeoutExpired as e:data=e.stdout or b'';status='TIMEOUT';code=None
  path=P/'raw'/name;path.write_bytes(data)
  commands.append(dict(argv=argv,status=status,exit_code=code,stdout=str(path.relative_to(P)),stdout_sha256=sha(path),wall_seconds=time.monotonic()-t,timeout_seconds=timeout,limits={'address_space_bytes':1024**3,'cpu_seconds':60,'file_bytes':32*1024**2}))
  (P/'commands.json').write_text(json.dumps(commands,indent=2)+'\n')
  print(name,status,code,commands[-1]['wall_seconds'],flush=True)
  return status=='COMPLETED' and code==0
 if not run(compile,'compile.log',60):return 1
 if not run(link,'link.log',60):return 1
 nl=D/'inputs/23-nuclearva.nl';assert sha(nl)=='9a0c434fd8e6310d3892c8b02a1b80019b54864606da9a5713012dd6a1e1db3f'
 if not run([str(P/'source_scan'),str(nl)],'native.log',60):return 1
 (P/'build-provenance.json').write_text(json.dumps({'origin':str(D/'provenance.json'),'origin_sha256':sha(D/'provenance.json'),'verified_groups':['build_inputs','libraries','executable'],'build_inputs':provenance['build_inputs'],'libraries':provenance['libraries'],'executable':provenance['executable'],'new_probe':{'source_sha256':sha(P/'source/source_scan.c'),'binary_sha256':sha(P/'source_scan')},'independent_SCIP_rebuild':False},indent=2)+'\n')
 return 0
if __name__=='__main__':raise SystemExit(main())
