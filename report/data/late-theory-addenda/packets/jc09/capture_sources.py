"""Read-only source capture; no solver calls. Run with the pinned Discopt Python."""
from pathlib import Path
import csv
import hashlib
import json
import subprocess
import zipfile
from fractions import Fraction as Q

OUT = Path(__file__).resolve().parent
NOTES = Path('/home/sgusev/repo/minlp-notes')
CAM = Path('/home/sgusev/work/minlp-theory-speed-20261030')
BENCH = Path('/home/sgusev/repo/minlp-bench')
DATA = Path('/home/sgusev/minlp-bench-data/minlplib')
DISC = Path('/home/sgusev/repo/discopt-dev')
SCIP = Path('/home/sgusev/repo/scip-dev')
DSHA = '8740242d1688072bd9b444cc106a5b2370ccad86'
SSHA = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def write(p, d):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, indent=2, sort_keys=True) + '\n')

def enc(x):
    if isinstance(x, float):
        return {'binary64_hex': x.hex()}
    if isinstance(x, (list, tuple)):
        return [enc(v) for v in x]
    if isinstance(x, dict):
        return {k: enc(v) for k, v in x.items()}
    return x

def main():
    from discopt._rust import parse_nl_file
    import discopt._rust as rust
    manifest = []
    def capture(path, dest, blob=None, revision=None):
        b = path.read_bytes() if blob is None else blob
        target = OUT / 'inputs' / dest
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(b)
        manifest.append(dict(source=str(path), copy=str(target.relative_to(OUT)),
                             sha256=sha(b), bytes=len(b), revision=revision))
    joint = 'research-20261026-joint-convexification/'
    for leaf in ['theorem.md', 'family.py', 'FINAL-SEAL.json', 'source-pins.json',
                 'history.md', 'metadata-correction-history.json', 'pricing-extension-history.json']:
        rel = joint+'directions/pool-scaled-middle-band-cuts/'+leaf
        capture(NOTES/rel, 'notes/'+rel)
    for rel in ['parent-checks/pool-scaled-native-cut-pricing-acceptance/acceptance.json',
                'parent-checks/rational-prototype-representation-clarification/clarification.json',
                'parent-checks/rational-prototype-representation-clarification/definition.txt',
                'directions/pool-middle-band-native-projection/history.md',
                'directions/pool-middle-band-native-projection/failed-two-atom-route.md',
                'directions/pool-middle-band-native-projection/failed-projected-trace-route.md',
                'directions/pool-middle-band-native-projection/failed-R4-extension-route.md']:
        capture(NOTES/(joint+rel), 'notes/'+joint+rel)
    for name in ['root-authorization.json','theory-first-gate.md','protocol-preflight.md',
                 'handoffs/next-topic-common-a023455.md']:
        capture(CAM/name, 'authorization/'+name)
    spec = json.loads((CAM/'handoffs/next-topic-specs-a023455.json').read_text())['JC09']
    write(OUT/'inputs/authorization/JC09-original.json', spec)
    report = Path('/home/sgusev/worktrees/minlp-campaign-report')
    for rel in ['PROTOCOL.md','report/data/campaign-execution/topic-map.json',
                'report/chapters/theory-roadmap.tex','report/data/theory-roadmap/solvers-audit.md']:
        capture(report/rel, 'report-context/'+rel)
    paths = {
      DISC: (DSHA, ['python/discopt/modeling/core.py', 'crates/discopt-core/src/nl_parser.rs',
                    'crates/discopt-python/src/expr_bindings.rs', 'crates/discopt-python/src/nl_bindings.rs',
                    'python/discopt/_relax/spatial_producer.py','python/discopt/_relax/psd_cuts.py',
                    'python/discopt/_relax/rlt_cuts.py']),
      SCIP: (SSHA, ['src/scip/reader_nl.cpp','src/scip/nlhdlr_bilinear.c',
                    'src/scip/sepa_rlt.c','src/scip/scip_lp.c','src/scip/scip_var.c'])}
    for repo, (rev, files) in paths.items():
        for rel in files:
            b = subprocess.check_output(['git','-C',str(repo),'show',rev+':'+rel])
            capture(repo/rel, 'baseline/'+repo.name+'/'+rel, b, rev)
    for rel in ['solvers/discopt_worker.py','bench.py','sets/full.txt','data/minlplib.sha256']:
        capture(BENCH/rel, 'harness/'+rel)
    capture(DATA/'instancedata.csv','corpus/instancedata.csv')
    pinned = dict(line.split()[::-1] for line in (BENCH/'data/minlplib.sha256').read_text().splitlines())
    for name, expected in pinned.items():
        with open(DATA/name, 'rb') as f:
            actual = hashlib.file_digest(f, 'sha256').hexdigest()
        assert actual == expected, (name, actual, expected)
    names = (BENCH/'sets/full.txt').read_text().splitlines()
    assert len(names) == len(set(names)) == 1609
    meta = {r['name']:r for r in csv.DictReader(open(DATA/'instancedata.csv'), delimiter=';')}
    selected = sorted(n for n in names if 'pool' in n.lower() or 'pool' in meta[n]['application'].lower())
    archive = zipfile.ZipFile(DATA/'minlplib_nl.zip')
    members = {Path(n).name:n for n in archive.namelist() if n.endswith('.nl')}
    census = []
    for name in selected:
        p = DATA/'nl'/(name+'.nl')
        b = p.read_bytes()
        assert b == archive.read(members[p.name])
        item = dict(name=name, sha256=sha(b), bytes=len(b), archive_byte_match=True,
                    application=meta[name]['application'], header=b.decode().splitlines()[:10])
        if len(b) > 1_000_000:
            item.update(status='limited_by_predeclared_1MB_parse_cap', literal_map='NOT_ESTABLISHED')
            census.append(item)
            continue
        capture(p, 'corpus/nl/'+p.name)
        try:
            r = parse_nl_file(str(p))
            bounds = [(r.var_lb(i),r.var_ub(i)) for i in range(r.n_var_blocks)]
            rows = []
            slack_pairs = []
            cap_pairs = []
            for i in range(r.n_constraints):
                form = r.constraint_quadratic_form(i, max_terms=500000)
                info = r.constraint_info(i)
                rows.append(dict(index=i, info=enc(info), quadratic_form=enc(form)))
                if form is None or form[0]:
                    continue
                ci, cd, const = form[3:]
                terms = [(j,Q(v)) for j,v in zip(ci,cd) if v != 0]
                if len(terms) == 2 and terms[0][1] == terms[1][1]:
                    a = terms[0][1]
                    rhs = (Q(info[2])-Q(const))/a
                    if rhs > 0:
                        sense = info[1]
                        if a < 0 and sense != '==':
                            sense = '>=' if sense == '<=' else '<='
                        hit = dict(row=i,columns=[j for j,v in terms],positive_total=str(rhs),
                                   source_coefficient=str(a),sense=sense)
                        (slack_pairs if info[1]=='==' else cap_pairs).append(hit)
            full = dict(n_vars=r.n_vars,n_constraints=r.n_constraints,n_nodes=r.n_nodes,
                        variable_names=r.var_names(), variable_types=r.var_types(), bounds=enc(bounds),
                        objective=dict(sense=r.objective_sense,root=r.objective_id(),
                                       quadratic_form=enc(r.objective_quadratic_form(max_terms=500000))),
                        rows=rows,nodes=[enc(r.get_node(i)) for i in range(r.n_nodes)])
            write(OUT/'inputs/parsed'/(name+'.json'), full)
            item.update(status='parsed_all_original_rows_domains_objective_nodes',
                        n_vars=r.n_vars,n_constraints=r.n_constraints,
                        positive_fixed_physical_pair_candidates=slack_pairs,
                        positive_equal_coefficient_pair_rows=cap_pairs,
                        literal_map='NOT_ESTABLISHED')
        except Exception as e:
            item.update(status='reader_failure',error=repr(e),literal_map='NOT_ESTABLISHED')
        census.append(item)
    write(OUT/'source-census.json',dict(
        selection='full1609 intersect (name contains pool OR metadata application contains pool), case insensitive',
        parse_cap_bytes=1000000, corpus_count=1609, selected_count=len(selected),
        census=census, official_literal_matches_authenticated=0,
        limit='Pair rows are leads only. No exhaustive affine-combination, presolve or reparameterization recognition. Large sources header/identity only. No global absence claim.'))
    write(OUT/'source-manifest.json',dict(files=manifest, notes_head=subprocess.check_output(
        ['git','-C',str(NOTES),'rev-parse','HEAD'],text=True).strip(),
        reader=dict(path=rust.__file__,sha256=sha(Path(rust.__file__).read_bytes()),
                    source=DSHA, operation='parse_nl_file only; no solve/presolve/model mutation'),
        archive_pins=pinned))
    print(json.dumps(dict(selected=len(selected), statuses={s:sum(x['status']==s for x in census)
        for s in sorted({x['status'] for x in census})},
        positive_slack_pair_leads=[(x['name'],len(x.get('positive_fixed_physical_pair_candidates',[]))) for x in census
                                  if x.get('positive_fixed_physical_pair_candidates')]), indent=2))

if __name__ == '__main__':
    main()
