from pathlib import Path
from collections import Counter
import hashlib
import json
import subprocess

root = Path('/home/sgusev/work/minlp-campaign/finite-energy-cover/scip')
worktree = Path('/home/sgusev/worktrees/minlp-scip-low-energy-network')
commit = 'a86d6f2cfb2c7c43e7fa7e4d97c818c8d4337e37'
source_hash = '6e0d88a94b443b0294d7883711627ae4006e920fd8495fb3660db6df7c519832'
manifest = json.loads((root/'manifest.json').read_text())
assert manifest['commit'] == commit and manifest['source_sha256'] == source_hash
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=worktree,text=True).strip() == commit
assert subprocess.check_output(['git','status','--porcelain'],cwd=worktree,text=True) == ''
assert hashlib.sha256((worktree/'src/scip/presol_finiteenergycover.cpp').read_bytes()).hexdigest() == source_hash
records = json.loads((root/'local-evidence.json').read_text())
assert records['cand_opts'] == 'presolving/finiteenergycover/enabled=TRUE'
assert len(records['targets']) == 11
for name, rec in records['targets'].items():
    result=rec['result']
    assert 'optimal solution found' in result['status'], (name,result)
    assert result['objective'] == result['bound'] and result['nodes'] == 0
    assert rec['activated'] and rec['fixed'] > 0
    assert all(value == '0' for value in result['lp_iterations'].values())
    assert 'GitHash: a86d6f2cfb' in (root/f'{name}.on.log').read_text()
assert len(records['off_check']) == 5
for name, recs in records['off_check'].items():
    assert len(recs) == 4
    assert all(rec['result'] == recs[0]['result'] for rec in recs)
    assert all(not rec['activated'] for rec in recs)
    for repeat in (1,2):
        assert 'GitHash: a86d6f2cfb' in (root/f'{name}.off{repeat}.log').read_text()
rows=[line.rstrip('\n').split('\t') for line in (root/'census.tsv').open()]
assert len(rows) == 749
counts=dict(Counter(row[1] for row in rows))
assert counts == {'declined':744,'not-called':3,'admitted':2}, counts
assert sorted(row[0] for row in rows if row[1]=='admitted') == ['ball_mk2_10','ball_mk2_30']
assert (root/'affected.txt').read_text().splitlines() == ['ball_mk2_10','ball_mk2_30']
assert len(manifest['affected_subset']['reader_errors_before_sampler']) == 3
assert manifest['affected_subset']['dimension_rejected'] == 860
for name in manifest['affected_subset']['reader_errors_before_sampler']:
    assert 'unsupported: tanh' in (root/f'{name}.baseline-read.log').read_text()
out={'commit':commit,'source_sha256':source_hash,'clean':True,'activations':11,'identical_off_solves':20,'census':{'attempted':749,**counts,'dimension_rejected':860},'verdict':'local packet consistent; independent whole-review receipts and operational qualification remain separate'}
(root/'controller-packet-check.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
