"""Verify the final assessment candidate and two independent complete reviews."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=ROOT/'candidate-manifest.json';m=json.loads(p.read_text())
 for name,value in m['files'].items():assert digest(ROOT/name)==value,name
 for name,value in m['external_inputs'].items():assert digest(name)==value,name
 seal_path=ROOT/'seal.json'
 if not seal_path.exists():
  print('PASS:',len(m['files']),'candidate files; review seal pending');return
 seal=json.loads(seal_path.read_text());assert seal['candidate_manifest_sha256']==digest(p)
 reviews=seal['reviews'];assert len(reviews)==2
 identities=set()
 for row in reviews:
  f=ROOT/row['path'];assert digest(f)==row['sha256']
  r=json.loads(f.read_text());assert r['candidate_manifest_sha256']==digest(p)
  assert r['accepted'] is True
  assert r['head']==m['head']
  identities.add(r['reviewer'])
  for name,value in r['review_artifacts'].items():assert digest(ROOT/name)==value,name
 assert len(identities)==2
 assert seal['book_ready_for_root_source_revision_comparison'] is True
 assert seal['path_source_changed'] is False
 assert seal['dispatch_authority'] is False
 print('PASS:',len(m['files']),'candidate files, external bindings and two current independent whole-source reviews')
if __name__=='__main__':main()
