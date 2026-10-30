from pathlib import Path
import subprocess,json,shlex,hashlib,time
R=Path(__file__).resolve().parent;S=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d');T=Path('/home/sgusev/minlp-bench-data/conda/scip-deps');receipt=json.loads((S/'snapshot-receipt.json').read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert all(sha(Path(e['snapshot']))==e['sha256'] for e in receipt['files'] if e.get('mode')=='release')
cc=[str(T/'bin/cc'),'-O3','-DNDEBUG','-DSCIP_STATIC_DEFINE','-std=c99','-ffp-contract=off','-I'+str(R/'include'),'-I'+str(S/'release'),'-I'+str(S/'source/src'),'-c',str(R/'observe_scip.c'),'-o',str(R/'observe_scip.o')]
q=subprocess.run(cc,capture_output=True,text=True);(R/'scip-compile.log').write_text(q.stdout+q.stderr)
commands=[cc];rc=q.returncode
if rc==0:
 link=shlex.split((S/'release/src/CMakeFiles/scip.dir/link.txt').read_text());objects=[str(S/'release/src'/s) for s in link if s.endswith('.o') and not s.endswith('/main.c.o')];libs=[s for s in link if s.endswith(('.so','.a'))]
 cmd=[str(T/'bin/c++'),str(R/'observe_scip.o'),*objects,*libs,'-Wl,-rpath,'+str(T/'lib'),'-o',str(R/'observe_scip')];commands.append(cmd);q=subprocess.run(cmd,capture_output=True,text=True);(R/'scip-link.log').write_text(q.stdout+q.stderr);rc=q.returncode
(R/'scip-build.json').write_text(json.dumps({'commands':commands,'returncode':rc,'observer_sha256':sha(R/'observe_scip') if rc==0 else None,'source_sha256':sha(R/'observe_scip.c'),'scope':'main replaced by output-only observer; all 434 remaining immutable baseline objects unchanged; no baseline rebuild'},indent=2)+'\n');print('build',rc)
