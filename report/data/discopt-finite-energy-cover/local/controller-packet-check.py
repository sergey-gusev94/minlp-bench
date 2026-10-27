from pathlib import Path
import hashlib
import json
import subprocess

root=Path('/home/sgusev/work/minlp-campaign/finite-energy-cover/discopt')
worktree=Path('/home/sgusev/worktrees/minlp-discopt-low-energy-network')
commit='a6a7e1078063bbf381527bbad86020be07c19d14'
source_hash='e26677be07b754e7465277a78cf9ac87b6a8537aff1e7d9b2d42e655ea304d6b'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=worktree,text=True).strip()==commit
assert subprocess.check_output(['git','status','--porcelain'],cwd=worktree,text=True)==''
assert hashlib.sha256((worktree/'python/discopt/_relax/finite_energy_cover.py').read_bytes()).hexdigest()==source_hash
manifest=json.loads((root/'manifest.json').read_text())
assert manifest['commit']==commit and manifest['tests']['passed']==90
records=json.loads((root/'local-checks.json').read_text())
assert len(records['activation'])==7
for name,rec in records['activation'].items():
    assert rec['status']=='optimal' and rec['objective']==rec['bound'] and rec['node_count']==0, (name,rec)
    assert rec['gap_certified'] and rec['bound_source']=='exact_search'
    assert rec['algorithm_route'].startswith('exact finite energy cover: ')
    if name.startswith('midpoint-'):
        assert rec['algorithm_route'].endswith('midpoint-unique-energy-minimum')
assert len(records['off'])==3
for name,recs in records['off'].items():
    assert len(recs)==4
    fields=('status','objective','bound','node_count')
    expected=tuple(recs[0][key] for key in fields)
    assert all(tuple(rec[key] for key in fields)==expected for rec in recs), name
census=json.loads((root/'source-census.json').read_text())
assert census['feature_commit']==commit and census['checked']==749 and census['header_skips']==860
assert census['errors']=={} and sorted(census['matches'])==['ball_mk2_10','ball_mk2_30']
assert (root/'affected.txt').read_text().splitlines()==['ball_mk2_10','ball_mk2_30']
out={'commit':commit,'source_sha256':source_hash,'clean':True,'targeted_tests':90,'activations':7,'identical_off_solves':12,'census_checked':749,'dimension_skips':860,'reader_errors':0,'affected':['ball_mk2_10','ball_mk2_30'],'verdict':'local packet consistent; independent reviews and operational qualification remain separate'}
(root/'controller-packet-check.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
