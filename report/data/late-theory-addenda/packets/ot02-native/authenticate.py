"""Read-only authentication. Does not execute sealed packet programs."""
from pathlib import Path
import hashlib,json,subprocess
P=Path(__file__).resolve().parent
ROOT=P.parent.parent
THEORY=ROOT/'theory/nuclear-root-bounds'
SCIP=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
DISC=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline')
SHAS={'discopt':'8740242d1688072bd9b444cc106a5b2370ccad86','scip':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args])
def tree(repo,commit):
 return [(a.split()[2].decode(),b.decode()) for x in git(repo,'ls-tree','-r','-z',commit).split(b'\0') if x for a,b in [x.split(b'\t',1)]]
def main():
 target=json.loads((THEORY/'review-target.json').read_text())
 payload={f:sha(THEORY/f) for f in target['files']}
 assert payload==target['files']
 seal=json.loads((THEORY/'seal.json').read_text())
 for r in ['a','b']:
  receipt=json.loads((THEORY/f'reviews/review-{r}.json').read_text())
  assert sha(THEORY/'review-target.json') in json.dumps(receipt)
 assert seal['ready_for_code'] is False
 out={'sealed_target_sha256':sha(THEORY/'review-target.json'),'sealed_payload':payload,'sealed_before':{str(x.relative_to(THEORY)):sha(x) for x in THEORY.rglob('*') if x.is_file()},'solvers':{}}
 installed=DISC/'venv/lib/python3.12/site-packages'
 for name,commit in SHAS.items():
  repo=Path('/home/sgusev/repo')/(name+'-dev')
  records={}
  for oid,f in tree(repo,commit):
   if name=='discopt':
    if f.startswith('python/discopt/') and f.endswith('.py'):actual=installed/f[len('python/'):]
    elif f in ['crates/discopt-core/src/nl_parser.rs','crates/discopt-core/src/presolve/orchestrator.rs','crates/discopt-python/src/expr_bindings.rs']:actual=DISC/'src'/f
    else:continue
   else:
    if not f.startswith('src/'):continue
    actual=SCIP/'source'/f
   b=actual.read_bytes()
   assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==oid,(name,f)
   records[f]={'git_blob':oid,'sha256':hashlib.sha256(b).hexdigest()}
   if name=='discopt' or f in ['src/scip/reader_nl.cpp','src/scip/cons_nonlinear.c','src/scip/expr_sum.c','src/scip/expr_product.c','src/scip/scip_var.c','src/scip/scip_prob.c']:
    dest=P/'source'/name/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(git(repo,'show',commit+':'+f))
  out['solvers'][name]={'commit':commit,'tree':git(repo,'rev-parse',commit+'^{tree}').decode().strip(),'authenticated_source':records}
 rust=installed/'discopt/_rust.abi3.so'
 expected=json.loads((THEORY/'discopt-reader.json').read_text())['receipt']['rust_sha256']
 assert sha(rust)==expected
 out['solvers']['discopt']['extension']={'path':str(rust),'sha256':sha(rust),'authority':'matching existing baseline facility; not independently rebuilt'}
 snap=json.loads((SCIP/'snapshot-receipt.json').read_text())
 assert snap['core_source']==SHAS['scip']
 objs={}
 for row in snap['files']:
  if row['mode']!='release':continue
  file=Path(row['snapshot']);assert sha(file)==row['sha256'];objs[str(file)]=sha(file)
 binary=SCIP/'release/bin/scip'
 assert sha(binary)==snap['modes']['release']['baseline_binary_sha256']
 out['solvers']['scip'].update(binary={'path':str(binary),'sha256':sha(binary)},objects=objs)
 for f in ['snapshot-receipt.json','approved-build-receipt.json','approved-core-handoff.json','release/scip/config.h','release/src/CMakeFiles/scip.dir/flags.make','release/src/CMakeFiles/scip.dir/link.txt']:
  dest=P/'source/scip-build'/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((SCIP/f).read_bytes())
 for f in ['root-authorization.json','theory-first-gate.md','protocol-preflight.md','handoffs/source-diagnostics-a023455.md','expanded-theory-root-audit/readiness-matrix.json','expanded-theory-root-audit/review.md']:
  dest=P/'source/authority'/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((ROOT/f).read_bytes())
 (P/'authentication.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS',len(payload),'sealed payload files;',[(n,len(x['authenticated_source'])) for n,x in out['solvers'].items()],len(objs),'SCIP object/config inputs')
if __name__=='__main__':main()
