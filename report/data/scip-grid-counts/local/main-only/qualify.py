from pathlib import Path
import json, os, re, subprocess
ROOT = Path('/home/sgusev/work/minlp-campaign/scip-grid-counts/main-only/qualification')
BASE = '/home/sgusev/build-scip/fix-244-245/release/build/bin/scip'
CAND = '/home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts/bin/scip'
NL = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', BLIS_NUM_THREADS='1', LC_ALL='C')
(ROOT/'on.set').write_text('presolving/gridcounts/enabled = TRUE\nlp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 100\nlimits/time = 1000\n')

def run(binary, name, settings, label):
    p = subprocess.run([binary, '-s', str(ROOT/settings), '-c', f'read {NL/name}.nl optimize display statistics quit'], text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120, env=env)
    (ROOT/f'{name}.{label}.log').write_text(p.stdout)
    assert p.returncode == 0, (name, label, p.returncode)
    if binary == CAND:
        assert '[GitHash: 39fdb21f20]' in p.stdout, (name, label, 'wrong candidate binary')
    assert 'ERROR:' not in p.stdout and 'not available' not in p.stdout and 'not found' not in p.stdout, (name,label)
    def number(label):
        m = re.search(rf'^{label}\s*:\s*([-+]?\S+)', p.stdout, re.M)
        assert m, (name,label)
        return m.group(1)
    result = {'status': re.search(r'^SCIP Status\s*:\s*.*\[(.*)\]',p.stdout,re.M)[1], 'objective': number('Primal Bound'), 'bound': number('Dual Bound'), 'nodes': number('Solving Nodes')}
    result['lp_iterations'] = dict(re.findall(r'^\s*(primal LP|dual LP|lex dual LP|barrier LP|resolve instable|diving/probing LP|strong branching|conflict analysis)\s*:\s+\S+\s+\d+\s+(\d+)', p.stdout, re.M))
    section = re.search(r'^LP\s+:.*?(?=^\S)', p.stdout, re.M | re.S)
    assert section, (name, label, 'missing LP table')
    result['lp_table'] = []
    for row in section[0].splitlines()[1:]:
        if ':' in row:
            heading, cells = row.split(':', 1)
            cells = cells.split()
            if len(cells) >= 3:
                result['lp_table'].append(dict(name=heading.strip(), calls=cells[1], iterations=cells[2]))
    assert len(result['lp_table']) == 9 and all(row['calls'].isdigit() and row['iterations'].isdigit() for row in result['lp_table']), (name, label, result['lp_table'])
    result['activated'] = 'gridcounts: certified epigraph optimum' in p.stdout
    return result

activation = {}
for n in (20,30,40,50,60,70):
    name = f'graphpart_clique-{n}'
    result = run(CAND, name, 'on.set', 'on')
    expected = sum((k**3-k)//6 for k in (n//3,n//3,(n+2)//3)) if n%3!=2 else None
    # The three count costs are identical; balanced counts minimize their sum.
    counts = [n//3+(g<n%3) for g in range(3)]
    expected = sum((k**3-k)//6 for k in counts)
    assert result['activated'] and result['status']=='optimal solution found' and float(result['objective'])==expected and float(result['bound'])==expected, (name,result,expected)
    activation[name] = result
    print(name, result, flush=True)

(ROOT/'off.set').write_text('lp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 1\nlimits/time = 1000\n')
off = {}
for name in ('nvs01','nvs02','nvs03','nvs04','graphpart_clique-20'):
    records = [run(binary, name, 'off.set', f'{label}{rep}') for label,binary in (('base',BASE),('cand',CAND)) for rep in range(2)]
    assert all(r == records[0] for r in records), (name,records)
    off[name] = records
    print('off',name,records[0],flush=True)
(ROOT/'local-results.json').write_text(json.dumps({'activation':activation,'off_check':off},indent=2)+'\n')
