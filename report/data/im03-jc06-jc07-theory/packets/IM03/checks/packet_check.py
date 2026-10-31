"""Read-only validation of this IM03 packet; output must be a fresh path."""
from pathlib import Path
import hashlib,json,sys,subprocess,re
BASE=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    records=json.loads((BASE/'source-map.json').read_text());validated=0;failures=[]
    for r in records:
        if 'capture_failure' in r:failures.append(r);continue
        assert sha(BASE/r['packet'])==r['sha256'],r['packet'];validated+=1
    gates=json.loads((BASE/'source-cost-gates.json').read_text())
    assert gates['ready_for_code'] is False and gates['inventory_families']==45
    assert gates['native_baseline_runs']==gates['feature_runs']==gates['report_or_solver_mutations']==0
    for s in gates['solvers'].values():
        assert s['source_gate']==s['cost_gate']==s['native_bridge_gate']=='closed'
        assert s['release'] is False and s['qualified_official_sources']==0
    scan=json.loads((BASE/'evidence/source-screen-r1.json').read_text())
    assert len(scan['records'])==sum(scan['counts'].values())==1609
    assert not any(r['disposition']=='qualified offline grammar' for r in scan['records'])
    check=json.loads((BASE/'evidence/source-check-r3.json').read_text());assert check['status']=='PASS'
    assert check['positive_qualification_JSON_roundtrip']=='PASS'
    for r in check['official_parsed_snapshots']:assert sha(BASE/'sources/official'/r['file'])==r['sha256']
    assert len(check['official_parsed_snapshots'])==19
    math=json.loads((BASE/'evidence/projection-r1.json').read_text());assert math['status']=='PASS'
    assert math['vertex_comparisons']==546 and math['guard_comparisons']==5049
    assert math['tightened_coordinate']['outer_hull']==['0','1/256']
    assert sha(BASE/'sources/history/root-integration.json')=='150e11025295f50b9a27a859ee39d4fa9f7384e25a00f6e9bcff8efe8940660f'
    receipt=json.loads((BASE/'evidence/author-validation-r3.json').read_text())
    info=subprocess.check_output(['pdfinfo',str(BASE/receipt['local_pdf'])],text=True)
    assert int(re.search(r'^Pages:\s+(\d+)',info,re.M).group(1))==receipt['local_pdf_pages']==5
    assert sha(BASE/receipt['local_pdf'])==receipt['local_pdf_sha256']
    assert sha(BASE/receipt['supersedes'])==receipt['superseded_record_sha256']
    manifest=BASE/'payload-manifest.json';manifest_sha=None;payload_files=0
    if manifest.exists():
        md=json.loads(manifest.read_text())
        for r in md['files']:
            assert sha(BASE/r['path'])==r['sha256'],r['path'];payload_files+=1
        manifest_sha=sha(manifest)
    result={'status':'PASS','source_identities_checked':validated,'preserved_capture_failures':failures,'official_full_parses':19,'qualified_official_sources':0,'payload_manifest_sha256':manifest_sha,'payload_files_checked':payload_files,'ready_for_code':False,'root_actual_IM03_report_integration':'pending','local_only':True}
    out=Path(sys.argv[1]);assert not out.exists(),'fresh output required';out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
