"""Independent bounded read-only check; no saved scientific module is imported."""
from pathlib import Path
from fractions import Fraction
from collections import Counter, defaultdict
import hashlib, json, math, re, difflib, subprocess

R = Path('/home/sgusev/worktrees/minlp-campaign-report')
B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'diagnostics/jc04-post-fixed-native-checkpoint'
N = R / 'report/data/ot02-jc04-side-count-correction-r2'
O = B / 'jc04-side-correction-targeted-readback-r2'
F = Fraction
def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda: f.read(1024*1024), b''): h.update(block)
    return h.hexdigest()
def j(p): return json.loads(p.read_text())
def dy(s): return F.from_float(float.fromhex(s))
def info(p): return {'path': str(p), 'bytes': p.stat().st_size, 'sha256': sha(p)}
def write(name, value): (O/'checks'/name).write_text(json.dumps(value, indent=2)+'\n')

assert sha(R/'report/main.pdf') == 'cf27018a940f95acf4ce1400e18b8635456e8b500b7665b988a8ef63e1e325ea'
assert sha(P/'seal.json') == 'f64bec657a52d1bb20d8f7ad205ef2fbd7dc1357a16bb77bc1530a5b8dd410b1'
manifest = {e['path']: e for e in j(P/'content-manifest.json')}
assert sha(P/'content-manifest.json') == j(P/'seal.json')['manifest_sha256']
chosen = ['source-map.json', 'fixed-controls.json', 'results.json', 'assessment.json', 'decision.json',
          'native/observer1/observer.txt', 'native/observer2/observer.txt', 'waterno2_06.nl', 'source8cb.tar']
for name in chosen:
    p = P/name
    assert p.stat().st_size == manifest[name]['bytes'] and sha(p) == manifest[name]['sha256'], name
write('immutable-input-hashes.json', [info(P/name) for name in chosen] + [info(P/'seal.json'), info(P/'content-manifest.json')])

roles = j(P/'source-map.json')
assert len(roles['triples']) == 78
controls = {x['root']: x for x in j(P/'fixed-controls.json')}
results = j(P/'results.json')
fixed = {(x['root'], x['side']): x for x in results if x['method'] == 'fixed'}
assert len(fixed) == 156
threshold = F.from_float(0.0001)
all_streams = []
expected_centers = {72,73,74,75,76,77,80,83,90,91,92,93,95}

for run in ['observer1', 'observer2']:
    var, active, cons = {}, {}, {}
    for line in (P/'native'/run/'observer.txt').read_text().splitlines():
        if line.startswith(('VAR ', 'ACTIVE ')):
            q = dict(token.split('=',1) for token in line.split()[1:] if '=' in token)
            idx = int(q['id'])
            if line.startswith('VAR '):
                assert idx not in var or var[idx] == q
                var[idx] = q
            else:
                value = dy(q['value'])
                assert idx not in active or active[idx] == value
                active[idx] = value
        elif line.startswith('CONS '):
            idx = int(re.match(r'CONS index=(\d+) ', line)[1])
            assert idx not in cons
            cons[idx] = line
    assert len(active) == 1468 and len(cons) == 1234
    all_sides, negative, satisfied = [], [], {}
    for root_string, g in sorted(roles['triples'].items(), key=lambda x: int(x[0])):
        root = int(root_string)
        assert g['roles'][0] == root
        # Recover square/cube semantics from the original raw native constraint
        # expressions; names are not used to establish roles.
        for row, power, result_role in [(g['square_row'],2,g['roles'][1]), (g['cube_row'],3,g['roles'][2])]:
            line = cons[row]
            pattern = (r'lhs=([^ ]+) rhs=([^ ]+) \(sum constant=([^ ]+) coefs=([^,]+),([^,]+), '
                       r'\(pow exponent=([^ ]+) \(var id=(\d+)\)\) \(var id=(\d+)\)\)$')
            m = re.search(pattern, line)
            assert m, (run, row, line)
            lo,hi,c,c1,c2,ex,src,dst = m.groups()
            assert [dy(t) for t in [lo,hi,c,c1,c2,ex]] == [0,0,0,1,-1,power]
            assert (int(src),int(dst)) == (root,result_role)
        for role_id, col, owner in zip(g['roles'],g['columns'],g['owners']):
            assert roles['original_maps'][str(role_id)]['exact_owner'] == owner
            assert owner['original'] == role_id and owner['column'] == col
            assert int(var[owner['direct_original']]['trans']) == col
            graph = defaultdict(set)
            for row in owner['unit_rows']:
                line = cons[row]
                assert 'hdlr=linear ' in line and 'lhs=0x0p+0 rhs=0x0p+0 n=2 ' in line
                terms = re.search(r' n=2 (\d+):([^ ]+) (\d+):([^ ]+)$',line)
                assert terms
                u,cu,v,cv = terms.groups()
                assert {dy(cu),dy(cv)} == {-1,1}
                graph[int(u)].add(int(v)); graph[int(v)].add(int(u))
            reached, stack = {role_id}, [role_id]
            while stack:
                node = stack.pop()
                for other in graph[node]:
                    if other not in reached: reached.add(other); stack.append(other)
            assert owner['direct_original'] in reached
        a,b = dy(var[root]['lborig']),dy(var[root]['uborig'])
        assert [a,b] == list(map(F,g['scalar_box']))
        mean,square,cube = [active[c] for c in g['columns']]
        assert [mean,square,cube] == list(map(F,g['query']))
        slacks = {'A':cube-a*square, 'B':b*square-cube}
        assert list(slacks.values()) == list(map(F,controls[root]['slacks']))
        satisfied[root] = all(v>=0 for v in slacks.values())
        assert satisfied[root] == controls[root]['both_satisfied']
        for side, slack in slacks.items():
            record = fixed[root,side]
            assert F(record['ideal_slack']) == slack
            expected_C = {g['columns'][1]: a if side=='A' else -b,
                          g['columns'][2]: F(-1) if side=='A' else F(1)}
            expected_C = {k:v for k,v in expected_C.items() if v}
            C = {int(k):dy(v) for k,v in record['C'].items()}
            assert C == expected_C and dy(record['B']) == 0 and dy(record['constant']) == 0
            violation = sum(c*active[k] for k,c in C.items())
            norm2 = sum(c*c for c in C.values())
            assert violation == -slack == F(record['violation']) and norm2 == F(record['norm2'])
            # The exact squared comparison is independent of a square-root
            # implementation. Validate the published rational enclosure too.
            exact_significant = violation > 0 and violation*violation > threshold*threshold*norm2
            lower,upper = map(F,record['efficacy'])
            assert lower <= upper
            if violation >= 0:
                assert lower >= 0 and lower*lower*norm2 <= violation*violation <= upper*upper*norm2
            else:
                assert upper < 0 and upper*upper*norm2 <= violation*violation <= lower*lower*norm2
            status = 'SIGNIFICANT' if lower>threshold else 'WEAK' if violation>0 else 'NONVIOLATING'
            assert exact_significant == (status=='SIGNIFICANT') and status == record['status']
            out = {'root':root,'side':side,'original_roles':g['roles'],'columns':g['columns'],
                   'original_endpoints':[str(a),str(b)], 'current_primal':[str(mean),str(square),str(cube)],
                   'slack':str(slack),'represented_violation':str(violation),'norm2':str(norm2),'status':status}
            all_sides.append(out)
            if slack<0: negative.append(out)
    assert len(all_sides) == 156
    counts = dict(Counter(x['side'] for x in negative))
    statuses = {side:dict(Counter(x['status'] for x in negative if x['side']==side)) for side in ['A','B']}
    assert counts == {'B':29,'A':12}
    assert statuses == {'A':{'WEAK':12},'B':{'SIGNIFICANT':24,'WEAK':5}}
    assert len({x['root'] for x in negative}) == 41
    assert all(F(x['original_endpoints'][0])==0 and 0 < -F(x['slack']) < threshold for x in negative if x['side']=='A')
    # Read every represented export against this stream's current primal and
    # independently check significance. This does not re-prove the exporters.
    centered_sets = defaultdict(set)
    export_count = 0
    for record in results:
        assert record['general_combination_implication'] == 'UNKNOWN_NOT_SOLVED'
        assert record['same_triple_fixed_satisfied'] == satisfied[record['root']]
        if 'C' not in record: continue
        export_count += 1
        C = {int(k):dy(v) for k,v in record['C'].items()}
        violation = sum(c*active[k] for k,c in C.items()) - dy(record['B'])
        norm2 = sum(c*c for c in C.values())
        assert violation == F(record['violation']) and norm2 == F(record['norm2'])
        significant = violation > 0 and violation*violation > threshold*threshold*norm2
        assert significant == (record['status']=='SIGNIFICANT')
        if record['method']!='fixed' and satisfied[record['root']] and significant:
            centered_sets[record['method']].add((record['root'],record['side']))
    assert export_count == 668
    assert set(centered_sets) == {'old','midpoint','mean','finite'}
    for method, identities in centered_sets.items(): assert identities == {(r,'A') for r in expected_centers}
    witness = next(x for x in negative if x['root']==48)
    assert witness['side']=='A' and witness['columns'][2]==1968
    assert F(witness['slack']) == F(-8094373632686489,4835703278458516698824704)
    stream_summary = {'run':run,'raw_sha256':sha(P/'native'/run/'observer.txt'),
                      'raw_original_polynomial_roles_checked':156,'owner_maps_checked':234,
                      'fixed_sides_checked':156,'negative_counts':counts,'negative_statuses':statuses,
                      'distinct_negative_roots':41,'represented_exports_rechecked':export_count,
                      'centered_significant_same_triple':{k:sorted([list(t) for t in v]) for k,v in centered_sets.items()},
                      'witness_root48_lower_A':witness,'negative_slacks':negative}
    all_streams.append(stream_summary)
    write(run+'-all-156-fixed-sides.json',all_sides)
assert all_streams[0]['negative_slacks'] == all_streams[1]['negative_slacks']
assert j(P/'decision.json')['fixed_row8cb'] == 'OFF_NO_OVERRIDE_UNCHANGED'
assert j(P/'seal.json')['fixed_row8cb'] == 'OFF_NO_OVERRIDE_UNCHANGED'
assert j(P/'decision.json')['full_fixed_family_nonredundancy'] == 'UNKNOWN_NOT_SOLVED'
assert j(P/'decision.json')['native_centered_acceptance'] == 'UNESTABLISHED'
root_recount = j(N/'side-slack-recount.json')
for key,value in [('fixed_controls_checked_per_stream',156),('lower_A_negative',12),('upper_B_negative',29),
                  ('total_negative',41),('upper_significant',24),('upper_weak',5),
                  ('same_triple_centered_significant_directions_unchanged',13)]: assert root_recount[key]==value
for theirs,ours in zip(root_recount['native_runs'],all_streams):
    assert theirs['run']==ours['run'] and theirs['raw_sha256']==ours['raw_sha256']
    assert theirs['counts']==ours['negative_counts'] and theirs['statuses']==ours['negative_statuses']
    assert [(r['root'],r['side'],r['slack'],r['represented_status']) for r in theirs['negative_slacks']] == [
           (r['root'],r['side'],r['slack'],r['status']) for r in ours['negative_slacks']]
write('independent-recount-results.json',{'status':'PASS','threshold_exact':str(threshold),
    'derivation':{'A':'t - a*v','B':'b*v - t','original_endpoints':'raw VAR lborig/uborig for original scalar root',
                  'current_primal':'raw ACTIVE values at authenticated owner columns',
                  'significance':'represented C*z-B divided by sqrt(sum(C_i^2)); strictly above actual binary64(0.0001)'},
    'streams':all_streams,'ROOT_recount_exact_agreement':True,
    'limits':['This is the saved floating LP query, not an exact feasible point.',
              '41 negative ideal slacks are 24 significant and 17 weak represented rows, not 41 significant cuts.',
              'No general full-family nonredundancy claim follows; all 780 records remain UNKNOWN_NOT_SOLVED.',
              'Export validity proofs and source qualification are existing sealed evidence, not rerun here.']})

old = R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex'
new = R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint-corrected.tex'
assert sha(old)=='d8a8df4ec744c8634075089c3d0e68eb7640e930e1e5a1f2e786cdc931a82f64'
assert sha(new)=='844a4126465ce51728191f6d6415166deefa4945ce3f5223ad819eca2dcbad95'
old_lines,new_lines=old.read_text().splitlines(),new.read_text().splitlines()
changes=[op for op in difflib.SequenceMatcher(a=old_lines,b=new_lines).get_opcodes() if op[0]!='equal']
assert len(changes)==1 and changes[0][0]=='replace'
_,a,b,c,d=changes[0]
assert b-a==d-c==1
assert 'Forty-one upper fixed slacks remain negative' in old_lines[a]
assert '12 in the lower A family and 29 in the upper B family' in new_lines[c]
assert 'do not establish an exact feasible-point violation or 41 significant cuts' in new_lines[c]
before=j(R/'report/data/ot02-jc04-followup-integration-b883/work-remaining.json')
after=j(N/'work-remaining.json')
assert before['counts']==after['counts'] and before['accepted_first_admissions']==after['accepted_first_admissions']
assert before['JC04_first_admission']==after['JC04_first_admission']
assert before['OT02_source_R2']==after['OT02_source_R2']
plan_changes=[]
def compare(a,b,path=''):
    if type(a)!=type(b): plan_changes.append({'path':path,'before':a,'after':b}); return
    if isinstance(a,dict):
        for k in sorted(a.keys()|b.keys()):
            if k not in a or k not in b: plan_changes.append({'path':path+'/'+k,'before':a.get(k),'after':b.get(k)})
            else: compare(a[k],b[k],path+'/'+k)
    elif isinstance(a,list):
        if len(a)!=len(b):
            plan_changes.append({'path':path,'before':a,'after':b})
            return
        for i,(x,y) in enumerate(zip(a,b)):compare(x,y,path+'/'+str(i))
    elif a!=b:plan_changes.append({'path':path,'before':a,'after':b})
compare(before,after)
assert all(x['path']=='/JC04_side_count_correction' or x['path'].endswith('/report_followups') for x in plan_changes)
for change in plan_changes:
    if change['path'].endswith('/report_followups'):
        assert change['after'][:-1] == change['before']
        assert change['after'][-1]['path'] == 'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint-corrected.tex'
        assert change['after'][-1]['sha256'] == sha(new)
correction=j(N/'ROOT-correction.json')
assert all(not correction[k] for k in ['source_native_canonical_data_changed','new_theory_topic_port_or_measurement',
 'official_DATA_acceptance','ROOT_performance_judgment','code_release','publication','merge','baseline_tag_default_change'])
for e in correction['preimages']:
    p=R/e['path'];assert sha(p)==e['sha256'] and p.stat().st_size==e['bytes']
owner=(R/'report/chapters/shared-scalar-graphs.tex').read_text()
assert '\\input{chapters/evidence/jc04-authentic-post-fixed-checkpoint-corrected}' in owner
assert '\\paragraph{ROOT correction of side counts (A-01).}' in owner
assert 'actual combined-report integration, reviews and publication remain ROOT' in owner
readme=(R/'report/README.md').read_text()
assert 'two new full-scope reviews' in readme and 'Earlier capture-time' in readme
write('history-scope-checks.json',{'status':'PASS','original_author_leaf':info(old),'active_corrected_leaf':info(new),
 'author_leaf_changed_line_count':1,'author_change_scope':'False upper-only attribution and direct limitations of its signs.',
 'plan_changes':plan_changes,'counts_unchanged':after['counts'],'accepted_first_admissions_unchanged':after['accepted_first_admissions'],
 '8cb_OFF_unchanged':True,'explicit_erratum':True,'rejected_preimages_hashes_verified':True,
 'no_source_native_canonical_or_admission_change_in_correction':True,
 'limit':'Selected immutable source/native packet files and correction/preimage changes were checked; this is not a new entire-repository custody audit.'})

source_paths=[R/'report/main.pdf',old,new,R/'report/chapters/shared-scalar-graphs.tex',
              R/'report/chapters/evidence/current-work-remaining.tex',R/'report/README.md',
              N/'ROOT-correction.json',N/'work-remaining.json',N/'README.md',N/'recount.py',N/'side-slack-recount.json']
write('current-subject-hashes.json',[info(p) for p in source_paths])
print(json.dumps({'status':'PASS','fixed_sides_per_stream':156,'streams':2,'lower_A_weak':12,'upper_B_significant':24,
 'upper_B_weak':5,'total_negative':41,'centered_same_triple_significant':13,'full_family':'UNKNOWN_NOT_SOLVED',
 '8cb':'OFF_NO_OVERRIDE_UNCHANGED','original_author_sha256':sha(old),'PDF_sha256':sha(R/'report/main.pdf')},indent=2))
