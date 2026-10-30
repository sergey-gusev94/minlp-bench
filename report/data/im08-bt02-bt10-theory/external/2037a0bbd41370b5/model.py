"""Full, uncut sppb0pq LP: restore T in one pinned frozen RCR model."""
import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOPIC = next(p for p in HERE.parents if (p/'PROGRAM.md').is_file())
FROZEN = TOPIC/'reviews/inputs/retained-coupled-row-role-r1/model.py'
FROZEN_SHA = '2983e1bf5a49d950e00b66ac93b12a68c47ef9550acf0cd45bb1367310b9b884'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build():
    assert sha(FROZEN) == FROZEN_SHA
    spec = importlib.util.spec_from_file_location('frozen_rcr_model', FROZEN)
    rcr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rcr)
    m = rcr.build()
    assert len(m['rows']) == 5704
    assert m['target']['id'] == 'rlt:0:114'
    assert m['target']['id'] not in {r['id'] for r in m['rows']}
    # This is a new in-memory list. No frozen/live RCR file is changed.
    m['rows'] = m['rows'] + [m['target']]
    assert len(m['rows']) == 5705
    assert len({r['id'] for r in m['rows']}) == 5705
    assert len(m['raw']['bounds']) == 1537
    assert len(m['products']) == 1153 and len(m['columns']) == 115
    assert sum(r['id'].startswith('rlt:') for r in m['rows']) == 174
    return m


def fingerprint(m):
    inventory = {'bounds': [[str(lo),str(hi)] for lo,hi in m['raw']['bounds']],
        'objective': [[j,str(a)] for j,a in sorted(m['raw']['obj'].items())],
        'rows': [{'id':r['id'],'eq':r['eq'],'b':str(r['b']),
                  'a':[[j,str(a)] for j,a in sorted(r['a'].items())]} for r in m['rows']]}
    return hashlib.sha256(json.dumps(inventory,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def activity(row, point):
    return sum(a*point[j] for j,a in row['a'].items())


def violations(m, point):
    assert len(point) == len(m['raw']['bounds'])
    ans = []
    for j,(lo,hi) in enumerate(m['raw']['bounds']):
        if not lo <= point[j] <= hi:
            ans.append((f'box:{j}',str(point[j])))
    for r in m['rows']:
        residual=activity(r,point)-r['b']
        if (r['eq'] and residual != 0) or (not r['eq'] and residual > 0):
            ans.append((r['id'],str(residual)))
    return ans
