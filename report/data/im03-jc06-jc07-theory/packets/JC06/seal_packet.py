"""Local JC06 manifest/seal administration; no release authority."""
from pathlib import Path
import argparse
import hashlib
import json

HERE=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def entry(p):return {'path':str(p.relative_to(HERE)),'sha256':digest(p),'bytes':p.stat().st_size}
def save(name,data):(HERE/name).write_text(json.dumps(data,indent=2)+'\n')
def main():
    parser=argparse.ArgumentParser();parser.add_argument('action',choices=['freeze','seal']);args=parser.parse_args()
    manifest=HERE/'content-manifest.json'
    if args.action=='freeze':
        assert not manifest.exists(),'Never overwrite an existing reviewed manifest; preserve it before a revision.'
        exclude={'standalone.aux','standalone.log','standalone.out','content-manifest.json','FINAL-SEAL.json','readiness.json','final-artifacts-manifest.json','seal-check.log'}
        files=[p for p in HERE.rglob('*') if p.is_file() and 'reviews' not in p.relative_to(HERE).parts and '__pycache__' not in p.parts and p.name not in exclude]
        save(manifest.name,{'topic':'JC06','scope':'entire scientific payload; reviews and administrative seals excluded to avoid recursion','ready_for_code':False,'files':[entry(p) for p in sorted(files)]})
        print(digest(manifest));return
    content=json.loads(manifest.read_text())
    for r in content['files']:assert digest(HERE/r['path'])==r['sha256'],r['path']
    reviews=[]
    for name in ['a','b']:
        receipt=HERE/'reviews'/name/'receipt.json';r=json.loads(receipt.read_text())
        assert r['status']=='PASS' and r['independent'] is True
        assert r['content_manifest_sha256']==digest(manifest)
        assert set(r['coverage'])>=set(['proof','checker','source','numerical','improvements','cost','report'])
        report=HERE/'reviews'/name/'review.md';assert r['review_sha256']==digest(report)
        reviews.append({'reviewer':name,'receipt':entry(receipt),'report':entry(report),'content_manifest_sha256':r['content_manifest_sha256']})
    readiness={'topic':'JC06','mathematical_packet':'two fresh independent entire-packet PASS reviews','decision':'source/cost deferral in both solvers','ready_for_code':False,'ready_for_implementation':False,'production_implementation':'NOT STARTED','measurements':'NOT STARTED','root_actual_report_integration':False,'root_actual_build_readback_two_reviews':False,'separate_explicit_implementation_release':False,'native_points_acquired':0,'counts_unchanged':True,'content_manifest_sha256':digest(manifest)}
    save('readiness.json',readiness)
    save('FINAL-SEAL.json',{'topic':'JC06','status':'SEALED: source/cost deferral','ready_for_code':False,'content_manifest':entry(manifest),'reviews':reviews,'readiness':entry(HERE/'readiness.json'),'release_authority':'NONE; ROOT actual report integration/build/readback/two reviews and separate explicit release remain required'})
    files=[p for p in HERE.rglob('*') if p.is_file() and p.name!='final-artifacts-manifest.json' and '__pycache__' not in p.parts]
    save('final-artifacts-manifest.json',{'topic':'JC06','ready_for_code':False,'files':[entry(p) for p in sorted(files)]})
    print(json.dumps({'status':'SEALED','manifest':digest(manifest),'seal':digest(HERE/'FINAL-SEAL.json'),'reviews':2,'ready_for_code':False},indent=2))
if __name__=='__main__':main()
