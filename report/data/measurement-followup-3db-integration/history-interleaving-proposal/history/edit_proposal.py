from pathlib import Path
B=Path(__file__).parent
p=B/'proposed/report/tools/measured_extension.py'
s=p.read_text().replace('def load_first_admissions(report, revision_count=0, frozen=None):','def load_first_admissions(report, revision_count=0, frozen=None, *, first_positions=None):')
s=s.replace("    if revision_count:\n        ledger = ledger[:-revision_count]\n", "    if revision_count:\n        ledger = ledger[:-revision_count]\n    if first_positions is not None:\n        require(not revision_count, 'mixed event projection')\n        # source_history owns the pinned complete physical ordering. v1 still\n        # owns all first-admission semantics after selecting those exact rows.\n        matrix = old_matrix + [matrix[m] for m, _ in first_positions]\n        ledger = old_ledger + [ledger[l] for _, l in first_positions]\n")
p.write_text(s)
p=B/'proposed/report/tools/source_history.py';s=p.read_text()
s=s.replace("HISTORY_SHA256 =", "INTERLEAVING_COMMIT = '3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'\nHISTORY_SHA256 =",1)
start=s.index('\ndef load_history(')
helper='''
def physical_positions(history, tranche, matrix_start, ledger_start):
    """Schema 2 keeps its suffix contract; schema 3 names every physical row."""
    if history['schema'] == 2:
        members = [{'kind': 'first', 'feature': a['feature']} for a in tranche['admissions']]
        members += [{'kind': 'successor', 'acceptance': e['acceptance']}
                    for c in history['chains'] for e in c['events']]
        return [dict(p, matrix_index=matrix_start + i, ledger_index=ledger_start + i)
                for i, p in enumerate(members)]
    return history['positions']


def interleaving_checkpoint(root, history, positions):
    """Schema 3 extends the exact published schema 2 history, never replaces it."""
    old = Snapshot(root, INTERLEAVING_COMMIT)
    for name, key, counts in ((v1.REGISTRIES[0], 'topics', ('topic_count', 'solver_feature_count', 'document_counts')),
                              (v1.REGISTRIES[1], 'features', ('topic_count', 'document_counts'))):
        v1.check_append(json.loads(v1.path_in(root, name).read_bytes()), old.json(name), key, counts)
    matrix = json.loads(v1.path_in(root, v1.REGISTRIES[2]).read_bytes())
    prefix = old.json(v1.REGISTRIES[2])
    v1.require(v1.object_hash(matrix[:len(prefix)]) == v1.object_hash(prefix), 'published performance prefix changed')
    v1.require(v1.path_in(root, v1.REGISTRIES[3]).read_bytes().startswith(old(v1.REGISTRIES[3])), 'published ledger byte prefix changed')
    tranche = json.loads(v1.path_in(root, v1.DESCRIPTOR).read_bytes())
    accepted_tranche = old.json(v1.DESCRIPTOR)
    v1.require(tranche['admissions'][:len(accepted_tranche['admissions'])] == accepted_tranche['admissions'], 'published first-admission authority changed')
    accepted = old.json(DESCRIPTOR)
    mstart = len(json.loads(v1.git_bytes(root, v1.REGISTRIES[2])))
    lstart = len(v1.ledger_bytes(v1.git_bytes(root, v1.REGISTRIES[3]))[1])
    old_positions = physical_positions(accepted, accepted_tranche, mstart, lstart)
    v1.require(positions[:len(old_positions)] == old_positions, 'published event positions changed')
    by_feature = {c['feature']: c for c in history['chains']}
    for chain in accepted['chains']:
        now = by_feature.get(chain['feature'])
        v1.require(now is not None and now['origin_commit'] == chain['origin_commit']
                   and len(now['events']) >= len(chain['events']), 'published chain truncated')
        for i, event in enumerate(chain['events']):
            actual = dict(now['events'][i])
            # A superseded live version gains an immutable snapshot, while all\n            # accepted event authority stays identical. Full prefixes are checked below.
            if event['snapshot_commit'] is None and len(now['events']) > len(chain['events']):
                actual['snapshot_commit'] = None
            v1.require(actual == event, 'published successor authority changed')
    protected = ['report/data/next-theory-im02-integration/' + name for name in (
        'root-integration.json', 'publication-inputs.json',
        'actual-reviews/a/receipt.json', 'actual-reviews/a/review.md',
        'actual-reviews/b/receipt.json', 'actual-reviews/b/review.md')]
    for name in protected:
        v1.require(v1.path_in(root, name).read_bytes() == old(name), 'immutable actual report gate: ' + name)


def validate_positions(history, tranche, positions, matrix_start, ledger_start, matrix, ledger):
    v1.require(len(positions) == len(matrix) - matrix_start == len(ledger) - ledger_start,
               'physical event membership')
    first, successors = [], []
    seen_first = set()
    for i, position in enumerate(positions):
        kind = position.get('kind')
        fields = {'kind', 'matrix_index', 'ledger_index', 'feature' if kind == 'first' else 'acceptance'}
        v1.require(kind in ('first', 'successor') and set(position) == fields, 'physical event fields')
        v1.require(type(position['matrix_index']) is int and type(position['ledger_index']) is int
                   and position['matrix_index'] == matrix_start + i
                   and position['ledger_index'] == ledger_start + i, 'physical event order')
        if kind == 'first':
            v1.require(position['feature'] not in seen_first, 'duplicate physical first admission')
            seen_first.add(position['feature'])
            first.append(position)
        else:
            successors.append(position)
    v1.require([p['feature'] for p in first] == [a['feature'] for a in tranche['admissions']], 'physical first membership/order')
    expected = {e['acceptance']['path']: (c['feature'], e['acceptance'])
                for c in history['chains'] for e in c['events']}
    v1.require(len(successors) == len(expected) and
               {p['acceptance']['path'] for p in successors} == set(expected), 'physical successor membership')
    found = {}
    for p in successors:
        fid, ref = expected[p['acceptance']['path']]
        v1.require(p['acceptance'] == ref, 'physical successor acceptance')
        found[ref['path']] = (p['matrix_index'], p['ledger_index'])
    initial = {p['feature']: (p['matrix_index'], p['ledger_index']) for p in first}
    for chain in history['chains']:
        v1.require(chain['feature'] in initial, 'successor requires a first-admitted extension feature')
        previous = initial[chain['feature']]
        for e in chain['events']:
            current = found[e['acceptance']['path']]
            v1.require(current[0] > previous[0] and current[1] > previous[1], 'forward or out-of-order predecessor')
            previous = current
    return [(p['matrix_index'], p['ledger_index']) for p in first], found

'''
s=s[:start]+ '\n'+helper+s[start:]
s=s.replace("    v1.require(set(history) == {'schema', 'chains'} and history['schema'] == 2, 'successor schema')", "    v1.require(type(history['schema']) is int and history['schema'] in (2, 3)\n               and set(history) == ({'schema', 'chains'} if history['schema'] == 2 else {'schema', 'chains', 'positions'}), 'successor schema')")
s=s.replace("    campaign = v1.load_first_admissions(report, len(entries), frozen)\n", "    tranche = json.loads(v1.path_in(root, v1.DESCRIPTOR).read_bytes())\n")
a=s.index("    v1.require(len(matrix) == len(campaign['matrix'])");b=s.index("    features =",a)
s=s[:a]+'''    matrix_start = len(json.loads(v1.git_bytes(root, v1.REGISTRIES[2])))
    ledger_start = len(v1.ledger_bytes(v1.git_bytes(root, v1.REGISTRIES[3]))[1])
    positions = physical_positions(history, tranche, matrix_start, ledger_start)
    first_positions, event_positions = validate_positions(history, tranche, positions, matrix_start, ledger_start, matrix, ledger)
    if history['schema'] == 3:
        interleaving_checkpoint(root, history, positions)
        campaign = v1.load_first_admissions(report, frozen=frozen, first_positions=first_positions)
    else:
        campaign = v1.load_first_admissions(report, len(entries), frozen)
''' +s[b:]
s=s.replace("    index = len(campaign['matrix'])\n    ledger_index = len(campaign['ledger'])\n",'')
s=s.replace("for r in matrix[:index] if r['feature'] in features", "for r in campaign['matrix'] if r['feature'] in features")
s=s.replace("        first_graphs[topic['id']] = graphs(origin)", "        if history['schema'] == 3:\n            origin_matrix = origin.json(v1.REGISTRIES[2])\n            v1.require(origin_matrix == matrix[:len(origin_matrix)]\n                       and old_ledger == ledger[:len(old_ledger)]\n                       and v1.path_in(root, v1.REGISTRIES[3]).read_bytes().startswith(origin(v1.REGISTRIES[3])), 'first snapshot physical prefix')\n        first_graphs[topic['id']] = graphs(origin)")
s=s.replace("            record, event = matrix[index], ledger[ledger_index]", "            index, ledger_index = event_positions[entry['acceptance']['path']]\n            record, event = matrix[index], ledger[ledger_index]")
s=s.replace("            index += 1\n            ledger_index += 1\n",'')
p.write_text(s)
