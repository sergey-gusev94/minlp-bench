"""Reviewer A: read-only independent payload/facility/source/certificate audit.

Only this review directory is written. No solver, frozen checker, capture,
compiler, observer, or current feature tree is executed or read.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import ast
import hashlib
import json
import math
import os
import re
import runpy
import subprocess
import time

HERE = Path(__file__).resolve().parent
R = HERE.parent.parent
P = R.parent.parent / 'theory/shared-scalar-graphs'
EXPECTED = '602f04060abf6a9a21bfc404d07a5168a03146fcf2f3b071b73cbb1716efae11'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def load(path):
    return json.loads(path.read_text())

def git(repo, *args):
    return subprocess.check_output(['git', '-C', '/home/sgusev/repo/' + repo + '-dev', *args])

def blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()

def exact(text):
    return Q(float.fromhex(text))

def parse_state(index):
    original, active, rows, metadata = {}, {}, [], None
    for line in (R / f'scip-checkpoint-{index}.txt').read_text().splitlines():
        kind, _, rest = line.partition(' ')
        if kind == 'META':
            metadata = dict(x.split('=', 1) for x in rest.split())
            continue
        if kind == 'ROW':
            name, _, body = rest.partition(' lhs=')
            tokens = ('lhs=' + body).split()
        else:
            name, _, body = rest.partition(' ')
            tokens = body.split()
        attributes = dict(x.split('=', 1) for x in tokens if '=' in x)
        attributes['terms'] = {x.rsplit(':', 1)[0]: exact(x.rsplit(':', 1)[1])
                               for x in tokens if ':' in x and '=' not in x}
        if kind == 'ROW':
            assert len(attributes['terms']) == int(attributes['n'])
            attributes['name'] = name
            rows.append(attributes)
        else:
            target = original if kind == 'ORIG' else active
            assert name not in target
            target[name] = attributes
    assert metadata and len(rows) == int(metadata['rows'])
    assert len(original) == 996 and len(active) == int(metadata['cols']) == 1468
    assert all(a['col'] == '1' for a in active.values())
    return metadata, original, active, rows

def polynomial(side, endpoint, u, w):
    # Closed coefficients independently derived from the factored identity.
    if side == 'A':
        return [-endpoint*u*u, u*u-2*endpoint*u*w, 2*u*w-endpoint*w*w, w*w]
    return [endpoint*u*u, 2*endpoint*u*w-u*u, endpoint*w*w-2*u*w, -w*w]

def strip_times(value):
    if isinstance(value, dict):
        return {k: strip_times(v) for k, v in value.items()
                if not (k == 'seconds' or k.endswith('_seconds'))}
    if isinstance(value, list):
        return [strip_times(v) for v in value]
    return value

def main():
    started = time.perf_counter()
    assert sha(R / 'content-manifest.json') == EXPECTED
    manifest = load(R / 'content-manifest.json')
    assert len(manifest['files']) == 65 and manifest['ready_for_code'] is False
    for path, record in manifest['files'].items():
        p = R / path
        assert p.stat().st_size == record['bytes'] and sha(p) == record['sha256'], path
    actual = {str(p.relative_to(R)) for p in R.rglob('*') if p.is_file()
              and 'reviews' not in p.relative_to(R).parts
              and '__pycache__' not in p.parts and p.name not in ['content-manifest.json', 'seal.json']}
    assert actual == set(manifest['files'])
    old = load(R / 'original-packet-hashes.json')
    assert set(old) == {str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}
    for path, digest in old.items():
        assert sha(P / path) == digest, path
    seal = load(P / 'seal.json')
    for path, digest in seal['sealed_files_excluding_this_seal'].items():
        assert sha(P / path) == digest
    for record in load(P / 'source-manifest.json'):
        p = P / record['path']
        assert p.stat().st_size == record['bytes'] and sha(p) == record['sha256']
    for path, digest in load(P / 'content-manifest.json')['files'].items():
        assert sha(P / path) == digest
    for record in load(R / 'packet-read-inventory.json'):
        p = Path(record['path'])
        assert p.stat().st_size == record['bytes'] and sha(p) == record['sha256']
    # Independently authenticate original frozen Git objects, source copies,
    # installed Python, all snapshot source blobs and release build receipts.
    auth = load(R / 'authentication.json')
    for source in auth['sources']:
        assert git(source['solver'], 'rev-parse', source['commit'] + '^{commit}').decode().strip() == source['commit']
        assert git(source['solver'], 'rev-parse', source['commit'] + '^{tree}').decode().strip() == source['tree']
    for source in load(R / 'source-manifest.json'):
        owner, path = source['origin'].split(':', 1)
        solver, revision = owner.split('@')
        data = git(solver, 'show', revision + ':' + path)
        assert data == (R / source['path']).read_bytes()
        assert len(data) == source['bytes'] and hashlib.sha256(data).hexdigest() == source['sha256']
    python_root = Path(auth['discopt_python_files'][0]['path']).parents
    python_root = next(p for p in python_root if p.name == 'discopt')
    pycount = 0
    for line in git('discopt', 'ls-tree', '-r', auth['sources'][0]['commit'], 'python/discopt').decode().splitlines():
        info, path = line.split('\t')
        if path.endswith('.py'):
            data = (python_root / path.removeprefix('python/discopt/')).read_bytes()
            assert blob(data) == info.split()[2]
            pycount += 1
    assert pycount == 377
    receipt_info = auth['scip_snapshot_receipt']
    assert sha(Path(receipt_info['path'])) == receipt_info['sha256']
    snapshot = Path(receipt_info['path']).parent
    scount = 0
    for line in git('scip', 'ls-tree', '-r', auth['sources'][1]['commit']).decode().splitlines():
        info, path = line.split('\t')
        mode, kind, digest = info.split()
        if kind == 'blob':
            p = snapshot / 'source' / path
            data = os.readlink(p).encode() if mode == '120000' else p.read_bytes()
            assert blob(data) == digest, path
            scount += 1
    assert scount == 2928
    facility_receipt = load(Path(receipt_info['path']))
    release = [x for x in facility_receipt['files'] if x.get('mode') == 'release']
    for record in release:
        assert sha(Path(record['snapshot'])) == record['sha256']
    assert len(release) == 439
    for category in ['discopt_extensions', 'external_libraries']:
        for record in auth[category]:
            assert sha(Path(record['path'])) == record['sha256']
    assert sha(Path(auth['nl']['path'])) == auth['nl']['sha256']
    assert Path(auth['nl']['path']).read_bytes() == (P / 'inputs/nl/waterno2_06.nl').read_bytes()
    header = load(R / 'generated-header.json')
    assert sha(Path(header['origin'])) == header['sha256'] == sha(Path(header['path']))
    build = load(R / 'scip-build.json')
    assert build['returncode'] == 0 and sha(R / 'observe_scip') == build['observer_sha256']
    assert sha(R / 'observe_scip.c') == build['source_sha256']
    objects = [p for p in build['commands'][1] if p.endswith('.o')]
    assert len(objects) == 435 and objects[0] == str(R / 'observe_scip.o')
    assert not any(p.endswith('/main.c.o') for p in objects)
    known_objects = {x['snapshot'] for x in release if x['snapshot'].endswith('.o')}
    assert set(objects[1:]) == known_objects - {next(p for p in known_objects if p.endswith('/main.c.o'))}
    # Pure replay is permitted only for the new checker; avoid its __main__ writer.
    ns = runpy.run_path(str(R / 'check_offline.py'), run_name='review_a_read_only')
    replay = ns['run']()
    saved = load(R / 'offline-results.json')
    assert strip_times(replay) == strip_times(saved)
    # Full source pair reconstruction from canonical source plus raw NL records.
    model = load(R / 'discopt-loaded-source.json')
    assert model == load(P / 'evidence/waterno2_06-source.json')
    triples = {}
    for row in model['rows']:
        key = ast.literal_eval(row['body'])
        if row['sense'] != '==' or key[0] != 'sum' or key[2] != 0 or len(key[1]) != 2:
            continue
        for coefficient, expression in key[1]:
            if expression[0] == 'pow' and expression[1][0] == 'var' and expression[2] in [2., 3.]:
                other = [z for z in key[1] if z[1] != expression][0]
                if other[1][0] == 'var':
                    assert coefficient == 1 and other[0] == -1
                    triples.setdefault(str(expression[1][1]), {})[str(int(expression[2]))] = {'row': row['source'], 'carrier': other[1][1]}
    triples = {k:v for k,v in triples.items() if set(v) == {'2', '3'}}
    frozen = next(z for z in load(P / 'evidence/original-carriers.json') if z['name'] == 'waterno2_06')['explicit_equality_pairs']
    assert triples == frozen and len(triples) == 78
    nl = (P / 'inputs/nl/waterno2_06.nl').read_text().splitlines()
    rpos = nl.index('r')
    cpos = {int(line[1:]): index for index, line in enumerate(nl) if re.fullmatch('C[0-9]+', line)}
    jpos = {int(line.split()[0][1:]): index for index, line in enumerate(nl) if re.fullmatch('J[0-9]+ [0-9]+', line)}
    expression_lines = {line.split()[1]: line for line in (R / 'scip-loaded-expressions.txt').read_text().splitlines()}
    original_cip = (R / 'scip-original.cip').read_text().splitlines()
    original_rows = {re.search('<([^>]+)>:', line)[1]: line for line in original_cip if re.search('<[^>]+>:', line)}
    for root, pair in triples.items():
        for degree, info in pair.items():
            row, carrier = info['row'], info['carrier']
            assert nl[cpos[row]+1:cpos[row]+4] == ['o5', 'v'+root, 'n'+degree]
            assert nl[rpos+1+row] == '4 0'
            assert nl[jpos[row]].endswith(' 2')
            assert nl[jpos[row]+1:jpos[row]+3] == [root+' 0', str(carrier)+' -1']
            expected = rf'EXPR nlc{row} lhs=(\S+) rhs=(\S+) \(sum constant=(\S+) coefs=([^ ]+) \(pow (\S+) \(var x{root}\)\) \(var x{carrier}\)\)'
            match = re.fullmatch(expected, expression_lines['nlc'+str(row)])
            assert match and [exact(match[x]) for x in [1,2,3]] == [0,0,0]
            assert [exact(x) for x in match[4].strip(',').split(',')] == [1,-1]
            assert exact(match[5]) == int(degree)
            assert original_rows['nlc'+str(row)].strip() == f'[nonlinear] <nlc{row}>: (<x{root}>)^{degree}-<x{carrier}> == 0;'
    # Full original objective sense and all 54 loaded linear terms.
    objective = ast.literal_eval(model['objective'])
    assert model['sense'] == 'ObjectiveSense.MINIMIZE' and objective[0] == 'sum' and objective[2] == 0
    objective_terms = {node[1]: Q(coefficient) for coefficient, node in objective[1] if node[0] == 'var'}
    assert len(objective_terms) == len(objective[1]) == 54 and set(objective_terms.values()) == {1}
    gp = next(i for i, line in enumerate(nl) if line == 'G0 54')
    assert {int(line.split()[0]): Q(line.split()[1]) for line in nl[gp+1:gp+55]} == objective_terms
    assert nl[nl.index('O0 0')+1] == 'n0'
    cip_obj = {int(m[1]): Q(m[2]) for line in original_cip
               if (m := re.search(r'<[xi]([0-9]+)>: obj=([^, ]+)', line)) and Q(m[2]) != 0}
    assert cip_obj == objective_terms
    records = {(z['checkpoint'], z['root'], z['side']): z for z in saved['records']}
    assert len(records) == 312
    summaries = []
    all_certificates = 0
    vertices = 0
    epigraph_witnesses = 0
    for index in [0,1]:
        metadata, original, active, rows = parse_state(index)
        ciprows = {re.search('<([^>]+)>:', line)[1]: line for line in (R/f'scip-transformed-{index}.cip').read_text().splitlines() if re.search('<[^>]+>:', line)}
        errors = []
        for row in rows:
            value = exact(row['constant']) + sum(coefficient*exact(active[name]['value']) for name, coefficient in row['terms'].items())
            errors.append(max(Q(0), exact(row['lhs'])-value, value-exact(row['rhs'])))
        bound_error = max(max(Q(0), exact(v['lblocal'])-exact(v['value']), exact(v['value'])-exact(v['ublocal'])) for v in active.values())
        assert max(errors) == Q(saved['points'][index]['max_exact_stored_row_violation'])
        assert bound_error == Q(saved['points'][index]['max_exact_stored_bound_violation'])
        counts, significant, general, fixed = Counter(), 0, 0, 0
        refusals, strongest = 0, None
        for root, pair in triples.items():
            names = ['x'+root, 'x'+str(pair['2']['carrier']), 'x'+str(pair['3']['carrier'])]
            maps = [original[name] for name in names]
            aliases = []
            for name, m in zip(names, maps):
                assert m['mapret'] == '1' and m['n'] == m['required'] == '1'
                assert exact(m['constant']) == 0 and len(m['terms']) == 1
                alias, coefficient = next(iter(m['terms'].items()))
                assert coefficient == 1 and alias in active and exact(m['value']) == exact(active[alias]['value'])
                aliases.append(alias)
                domain = model['domains'][int(name[1:])]
                assert (exact(m['lb']),exact(m['ub'])) == (Q(domain['lb']),Q(domain['ub']))
            for degree in [2,3]:
                line = ciprows['nlc'+str(pair[str(degree)]['row'])].strip()
                x, carrier = aliases[0], aliases[degree-1]
                assert line in [f'[nonlinear] <nlc{pair[str(degree)]["row"]}>: (<{x}>)^{degree}-<{carrier}> == 0;',
                                f'[nonlinear] <nlc{pair[str(degree)]["row"]}>: -<{carrier}>+(<{x}>)^{degree} == 0;']
            a,b = exact(maps[0]['lb']),exact(maps[0]['ub'])
            m,v,t = [exact(z['value']) for z in maps]
            matrices = {'A':(m-a,v-a*m,t-a*v), 'B':(b-m,b*m-v,b*v-t)}
            for side, (h,k,l) in matrices.items():
                record = records[index,root,side]
                assert list(map(Q,record['matrix'])) == [h,k,l]
                assert Q(record['determinant']) == h*l-k*k
                psd = h >= 0 and l >= 0 and h*l >= k*k
                if psd:
                    assert record['status'] == 'PSD_nonviolated'
                    counts[record['status']] += 1
                    continue
                u,w = map(Q,record['direction'])
                assert h*u*u+2*k*u*w+l*w*w < 0
                c = polynomial(side, a if side == 'A' else b, u,w)
                assert c == list(map(Q,record['polynomial']))
                assert c[0]+c[1]*m+c[2]*v+c[3]*t == Q(record['exact_slack']) < 0
                assert record['upward_square_epigraph_safe'] == (c[2]>=0)
                assert record['upward_cube_epigraph_safe'] == (c[3]>=0)
                # Factor identity proves global graph validity, independently
                # of finite samples or a cubic-minimum program.
                assert (side == 'A' and c[3] >= 0) or (side == 'B' and c[3] <= 0)
                if c[2] < 0:
                    refusals += 1
                    # Explicit arbitrary upward-square-slack counterexample.
                    x = (a+b)/2
                    graph_slack = sum(c[j]*x**j for j in range(4))
                    extra = graph_slack/(-c[2])+1
                    assert graph_slack+c[2]*extra < 0
                    epigraph_witnesses += 1
                coefficients = {}
                for alias, coefficient in zip(aliases, c[1:]):
                    coefficients[alias] = coefficients.get(alias,Q(0))-coefficient
                coefficients = {name:coefficient for name,coefficient in coefficients.items() if coefficient}
                scale = max(abs(x) for x in coefficients.values())
                coefficients = {name:value/scale for name,value in coefficients.items()}
                rhs = c[0]/scale
                final = {name:exact(value) for name,value in record['final_coefficients_hex'].items()}
                assert set(final) == set(coefficients)
                assert all(final[name] == Q(float(value)) for name,value in coefficients.items())
                boxes = {}
                for alias, source in zip(aliases,maps):
                    lo,hi=exact(source['lb']),exact(source['ub'])
                    boxes[alias] = (min(boxes[alias][0],lo),max(boxes[alias][1],hi)) if alias in boxes else (lo,hi)
                E = sum(max((final[name]-value)*boxes[name][0],(final[name]-value)*boxes[name][1]) for name,value in coefficients.items())
                B = exact(record['final_rhs_hex'])
                assert E == Q(record['exact_compensation']) and B >= rhs+E
                assert B == Q(float(rhs+E)) or B == Q(math.nextafter(float(rhs+E),math.inf))
                for vertex in product(*(boxes[name] for name in coefficients)):
                    assert sum((final[name]-coefficients[name])*value for name,value in zip(coefficients,vertex)) <= B-rhs
                    vertices += 1
                violation = sum(value*exact(active[name]['value']) for name,value in final.items())-B
                assert violation == Q(record['final_exact_violation'])
                norm2 = sum(value*value for value in final.values())
                assert max(abs(x) for x in final.values()) == 1 and norm2 >= 1
                lower,upper = map(Q,record['native_efficacy_exact_enclosure'])
                if violation > 0:
                    assert 0 <= lower <= upper and lower*lower*norm2 <= violation*violation <= upper*upper*norm2
                elif violation < 0:
                    assert lower <= upper <= 0 and upper*upper*norm2 <= violation*violation <= lower*lower*norm2
                else:
                    assert lower == upper == 0
                eff = float(violation)/math.sqrt(float(norm2))
                assert eff == record['native_efficacy']
                # Native threshold is itself stored binary64; exact comparison.
                exceeds = violation > 0 and violation*violation > Q(0.0001)**2*norm2
                assert exceeds == (lower > Q(0.0001))
                significant += exceeds
                if exceeds:
                    if u == 0 or w == 0: fixed += 1
                    else: general += 1
                expected_status = 'violated_certified_original_graph' if violation > 0 else 'nonviolated_after_allowance'
                assert record['status'] == expected_status
                counts[expected_status] += 1
                all_certificates += 1
                if strongest is None or eff > strongest['efficacy']:
                    strongest = {'root':root,'side':side,'efficacy':eff,'violation':str(violation),'row':record['final_coefficients_hex'],'rhs':record['final_rhs_hex']}
        assert dict(counts) == saved['points'][index]['localizer_counts']
        assert refusals == saved['points'][index]['negative_square_epigraph_substitution_refusals']
        summaries.append({'checkpoint':index,'counts':dict(counts),'significant_exact_threshold':significant,
                          'significant_coordinate_directions':fixed,'significant_general_directions':general,
                          'negative_square_refusals':refusals,'strongest':strongest,
                          'maximum_exact_row_error':str(max(errors)),'maximum_exact_bound_error':str(bound_error)})
    # Exhaustive new helper boundary probes, no frozen programs executed.
    matrix_tests = 0
    for h,k,l in product(range(-5,6), repeat=3):
        q = ns['negative'](Q(h),Q(k),Q(l))
        psd = h >= 0 and l >= 0 and h*l >= k*k
        assert (q is None) == psd
        if q is not None:
            u,w=q
            assert h*u*u+2*k*u*w+l*w*w<0
        matrix_tests += 1
    polynomial_tests = 0
    for a,b in [(Q(-3,2),Q(7,4)),(Q(0),Q(0.8)),(Q(2),Q(3))]:
        for u,w in product([Q(-2,3),Q(0),Q(5,7)], repeat=2):
            for side in ['A','B']:
                endpoint=a if side=='A' else b
                assert ns['polynomial'](side,endpoint,u,w)==polynomial(side,endpoint,u,w)
                polynomial_tests += 1
    discopt = load(R / 'discopt-observation.json')
    assert discopt['status'] == 'returned' and discopt['entries'] == discopt['captures'] == []
    assert discopt['result']['algorithm_route'] == 'native-spatial: discopt Rust spatial branch-and-bound kernel'
    assert discopt['result']['status'] == 'time_limit'
    # Verify manifest still identical after replay and all pure probes.
    assert sha(R / 'content-manifest.json') == EXPECTED
    for path, record in manifest['files'].items():
        assert sha(R / path) == record['sha256']
    return {'status':'PASS','manifest_sha256':EXPECTED,'payload_files':65,'original_packet_files_unchanged':len(old),
            'original_packet_seal_sha256':sha(P/'seal.json'),'installed_discopt_python_blobs':pycount,
            'scip_snapshot_source_blobs':scount,'release_receipt_entries':len(release),
            'linked_baseline_objects':len(objects)-1,'new_checker_pure_replay':'identical except timings',
            'raw_nl_and_loaded_pairs':len(triples),'objective_terms_checked':len(objective_terms),
            'full_state_tests':len(records),'exported_certificates_independently_checked':all_certificates,
            'export_error_vertices_checked':vertices,'upward_square_counterexamples':epigraph_witnesses,
            'exhaustive_matrix_cases':matrix_tests,'factor_polynomial_cases':polynomial_tests,
            'points':summaries,'elapsed_seconds':time.perf_counter()-started,
            'limits':'No solver, observer, frozen checker/writer, compiler, native row insertion, modified solver, benchmark or report build executed. No fresh Rust rebuild attestation or speed/final-root persistence claim.'}

if __name__ == '__main__':
    out=main()
    (HERE/'probe-results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
