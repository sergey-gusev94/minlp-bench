"""Static archival inventory only: no scientific classification or timing analysis."""
from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parent
R=P/'inputs/notes/research-20261009-broad/bench/runs'
rows=[]; errors=[]; groups={}
for f in sorted(R.glob('al*/*.json')):
    raw=f.read_bytes()
    try:
        d=json.loads(raw)
        rows.append(dict(arm=f.parent.name,name=d.get('name'),file_stem=f.stem,sha256=hashlib.sha256(raw).hexdigest(),retained=str(f.relative_to(P)),original='/home/sgusev/repo/minlp-notes/research-20261009-broad/bench/runs/'+f.parent.name+'/'+f.name,discopt_file=d.get('discopt_file'),solve_opts=d.get('solve_opts'),env=d.get('env')))
        groups.setdefault(f.parent.name,[]).append(d.get('name'))
    except Exception as e:errors.append(dict(path=str(f),error=repr(e)))
pairs={}
for off,names in groups.items():
    if off.endswith('-off'):
        on=off[:-3]+'on'
        pairs[off]=dict(off_count=len(names),on_count=len(groups.get(on,[])),identical_names=sorted(names)==sorted(groups.get(on,[])))
output=dict(records=rows,parse_errors=errors,pair_maps=pairs,scope='All JSON records of the five named historical AL comparisons. Identity inventory only. Original nonlinear models were not read and their mathematical authenticity is not inferred from these identifiers. Tight-tolerance table is narrative evidence; no tight raw files in this bounded AL run-directory set.')
(P/'history-map.json').write_text(json.dumps(output,indent=2)+'\n')
assert not errors and len(rows)==3848 and all(v['identical_names'] for v in pairs.values())
print('PASS: 3848 complete archival records, 5 paired identity maps; no rescore or solver execution')
