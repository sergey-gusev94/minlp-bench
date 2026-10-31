"""Read-only packet verification; no native execution and no output mutation."""
from pathlib import Path
from fractions import Fraction as F
import hashlib, json, math, subprocess, sys
P=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def check(target_only=False):
    manifest=json.loads((P/'final-manifest.json').read_text())
    for path,h in manifest['files'].items(): assert sha(P/path)==h,path
    for path,h in json.loads((P/'upstream-before.json').read_text()).items(): assert sha(path)==h,path
    source=json.loads((P/'source-audit.json').read_text())
    cap=F(source['selected_automatic_only_cap']);up=float.fromhex(source['outward_binary64'])
    assert F(up)>=cap and F(math.nextafter(up,-math.inf))<cap
    assert F(float.fromhex(source['objective_floor']))<=-cap
    assert F(source['K_stored'])!=F(6,5)
    facility=json.loads((P/'facility.json').read_text())
    assert facility['status']=='REUSE_CANDIDATE_REJECTED'
    assert facility['observation']['SCIP_WITH_BOOST']==0
    assert float.fromhex(facility['observation']['rational_get_real'])==0
    assert facility['observation']['rounding_mode_restored']
    controls=json.loads((P/'baseline-controls.json').read_text())
    assert not controls['candidate_OFF_qualified'] and not controls['speed_evidence']
    assert len(controls['runs'])==3
    assert controls['status']=='PARTIAL_BASELINE_ONLY'
    assert controls['incomplete'][0]['outcome']=='EXTERNAL_TIMEOUT'
    for name in ['nuclearva']:
        rows=[r for r in controls['runs'] if r['input']==name]
        assert len(rows)==3
        assert all((r['observable'],r['lp_calls_iterations'])==(rows[0]['observable'],rows[0]['lp_calls_iterations']) for r in rows)
    repo=Path('/home/sgusev/repo/scip-dev')
    assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip()==manifest['solver_head']
    assert not subprocess.check_output(['git','status','--porcelain'],cwd=repo)
    if not target_only:
        ready=json.loads((P/'ready.json').read_text())
        assert ready['status']=='DEFERRED_NO_PR' and ready['qualified_for_experiment'] is False
        assert ready['final_manifest_sha256']==sha(P/'final-manifest.json')
        for r in ready['reviews']:
            assert sha(P/r['receipt'])==r['receipt_sha256']
            receipt=json.loads((P/r['receipt']).read_text())
            assert receipt['verdict']=='PASS' and receipt['manifest_sha256']==sha(P/'final-manifest.json')
            assert receipt['solver_head']==manifest['solver_head']
            assert sha(P/receipt['review_file'])==receipt['review_sha256']
    return {'status':'PASS','target_files':len(manifest['files']),'upstream_files':len(json.loads((P/'upstream-before.json').read_text())),
      'manifest_sha256':sha(P/'final-manifest.json'),'target_only':target_only,'scope':'evidence integrity and bounded deferral only; no native qualification or speed result'}
if __name__=='__main__': print(json.dumps(check('--target-only' in sys.argv),indent=2))
