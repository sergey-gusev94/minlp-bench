"""Read only named local sources; write this task's source inventory/excerpts."""
from pathlib import Path
import hashlib, json, subprocess
HERE=Path(__file__).resolve().parent
NOTES=Path('/home/sgusev/repo/minlp-notes')
BASE=Path('/home/sgusev/work/minlp-theory-speed-20261030')
TOP=NOTES/'research-20261026-bound-tightening'
FAMILIES=['retained-coupled-floor-projection','retained-coupled-lower-image','floor-after-envelope-rebuild','coupled-component-floor-projection','component-floor-positive-lower-budget','floor-price-precision-transport']
paths={BASE/'next-launch-after-followup/root-release.json',BASE/'next-distinct-topic-triage/bt10-task.txt',BASE/'theory-first-gate.md',BASE/'next-distinct-topic-triage/source-identities.json',BASE/'next-distinct-topic-triage/README.md',BASE/'next-distinct-topic-triage/ranking.json',TOP/'reviews/ACCEPTED.md'}
for name in FAMILIES:
 paths.update(p for p in (TOP/'directions'/name).iterdir() if p.is_file())
 rev='r2' if name=='component-floor-positive-lower-budget' else 'r1'
 if rev=='r2':paths.update(p for p in (TOP/'directions'/name/'revision2').iterdir() if p.is_file())
 paths.update(p for p in (TOP/'reviews/inputs'/f'{name}-{rev}').iterdir() if p.is_file())
 paths.update(TOP/'reviews'/f'{name}-{side}-{r}.md' for side in 'ab' for r in (['r1','r2'] if rev=='r2' else [rev]))
paths.update(NOTES/p for p in ['research-20260922/pooling-multiattribute/code/spp_data/pooling_sppb0pq.osil','research-20261026-bound-tightening/reviews/inputs/retained-coupled-protection-r1/model.py','research-20261026-bound-tightening/reviews/inputs/retained-coupled-economic-data-r1/model.py','research-20261026-bound-tightening/reviews/inputs/retained-coupled-row-role-r1/model.py','research-20261026-bound-tightening/audit/native-structure-fit/check_structure.py','research-20261026-bound-tightening/reviews/inputs/retained-coupled-economic-data-r1/artifacts/primal-certificate.json','research-20261026-bound-tightening/reviews/inputs/retained-coupled-economic-data-r1/artifacts/lower-certificate.json','research-20261026-bound-tightening/reviews/inputs/retained-coupled-incumbent-r1/incumbent.json'])
records=[]
for p in sorted(paths):
 b=p.read_bytes();records.append(dict(path=str(p),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b)))
# Complete bytes are hashed; native semantic inspection is limited to the ranges below.
specs=[('discopt','8740242d1688072bd9b444cc106a5b2370ccad86','python/discopt/_relax/spatial_producer.py',[(1,32),(72,145),(385,443)]),('discopt','8740242d1688072bd9b444cc106a5b2370ccad86','python/discopt/_relax/uniform_relax.py',[(4890,4930),(5115,5195)]),('discopt','8740242d1688072bd9b444cc106a5b2370ccad86','python/discopt/_relax/obbt.py',[(631,675),(1071,1168),(1180,1225),(1276,1395)]),('discopt','8740242d1688072bd9b444cc106a5b2370ccad86','crates/discopt-core/src/bnb/obbt_sweep.rs',[(29,111)]),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','src/scip/prop_obbt.c',[(300,380),(540,690),(959,1065),(1292,1335),(2081,2190),(3230,3280)]),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','src/scip/prop_genvbounds.c',[(175,194),(366,389)])]
blobs=[];excerpts=[]
for solver,c,p,ranges in specs:
 repo='/home/sgusev/repo/'+solver+'-dev'
 b=subprocess.check_output(['git','-C',repo,'show',c+':'+p]);lines=b.decode().splitlines()
 oid=subprocess.check_output(['git','-C',repo,'rev-parse',c+':'+p],text=True).strip()
 blobs.append(dict(repository=repo,commit=c,path=p,blob_oid=oid,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),inspected_ranges=ranges,whole_source_review=False))
 excerpts.append(f'\nFILE {solver} {c}:{p}\n'+ '\n'.join(f'{i+1}: {lines[i]}' for a,z in ranges for i in range(a-1,min(z,len(lines)))))
(HERE/'native-excerpts.txt').write_text('\n'.join(excerpts)+'\n')
triage=json.loads((BASE/'next-distinct-topic-triage/source-identities.json').read_text())
expected={str(NOTES/x['path']):x['sha256'] for x in triage['notes_files']}
comparisons=[dict(path=r['path'],expected=expected[r['path']],observed=r['sha256'],matches=expected[r['path']]==r['sha256']) for r in records if r['path'] in expected]
assert all(x['matches'] for x in comparisons)
(HERE/'source-manifest.json').write_text(json.dumps(dict(schema=1,local_files=records,native_blobs=blobs,triage_comparisons=comparisons,scope='Named-source bounded scan; no native execution or exhaustive repository/event census.'),indent=2,sort_keys=True)+'\n')
# Read full retained reports, preserving all bytes by hashes, and extract acceptance and adverse-history summaries.
digest=[]
for name in FAMILIES:
 rev='r2' if name=='component-floor-positive-lower-budget' else 'r1'
 for side in 'ab':
  p=TOP/'reviews'/f'{name}-{side}-{rev}.md';t=p.read_text();ps=t.split('\n\n')
  digest.append('\nFILE '+p.name+'\n'+ '\n\n'.join(ps[:3])[:1800])
(HERE/'prior-review-digest.txt').write_text('\n'.join(digest)+'\n')
print(json.dumps(dict(files=len(records),native_blobs=len(blobs),triage_matches=len(comparisons),raw_sha=next(r['sha256'] for r in records if r['path'].endswith('pooling_sppb0pq.osil')))))
