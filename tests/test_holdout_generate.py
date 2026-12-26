import csv
import random
from pathlib import Path

import pytest

from holdout import generate, objectives


def test_manifest_covers_each_model_once():
    root = Path(__file__).resolve().parents[1]
    full = (root / 'sets/full.txt').read_text().split()
    cases = (root / 'sets/holdout.txt').read_text().split()
    with (root / 'holdout/manifest.csv').open() as f:
        rows = list(csv.DictReader(f))
    assert len(set(full)) == len(full) == len(set(r['nl_sha256'] for r in rows)) == 1609
    assert [r['source'] for r in rows] == full
    assert [r['name'] for r in rows] == cases == [n + '_h' for n in full]
    assert set(full).isdisjoint(cases)
    assert all(r['scenario'] == generate.scenario(r['source']) for r in rows)


def test_paired_costs_do_not_depend_on_column_order():
    meta = {'objtype': 'linear'}
    def costs(data):
        result, _ = objectives.generate('x', b'\nG0 4\n' + data, random.Random(3), meta)
        return [float(line.split()[1]) for line in result.splitlines()[2:]]
    a, b, c, zero = costs(b'0 -2\n1 5\n2 -2\n3 0\n')
    assert a == c and a < 0 < b and zero == 0
    assert (a / -2 - 1) * (b / 5 - 1) < 0
    assert costs(b'0 5\n1 -2\n2 -2\n3 0\n') == [b, a, c, zero]


def test_weight_entire_terms_without_changing_powers_or_denominators():
    data = b'\nO0 0\no0\no5\no0\nn-2\nv0\nn2\no3\nn7\no0\nn.01\nv1\nk1\n0\nG0 2\n0 0\n1 0\n'
    result, _ = objectives.generate('x', data, random.Random(11), {'objtype': 'nonlinear'})
    assert result.startswith(b'\nO0 0\no0\no5\no0\nn-2\nv0\nn2\no3\nn')
    price = result.split(b'\no3\nn')[1]
    assert float(price.splitlines()[0]) != 7
    assert price.endswith(b'\no0\nn.01\nv1\nk1\n0\nG0 2\n0 0\n1 0\n')


def test_materialization_rejects_drift_and_keeps_unknown_bounds(tmp_path, monkeypatch):
    root = tmp_path / 'repo'
    here = root / 'holdout'
    source = tmp_path / 'source'
    dest = tmp_path / 'run/holdout'
    for d in (root / 'sets', root / 'data', here, source / 'col', source / 'nl'):
        d.mkdir(parents=True)
    monkeypatch.setattr(generate, 'ROOT', root)
    monkeypatch.setattr(generate, 'HERE', here)
    (root / 'sets/full.txt').write_text('x\n')
    (root / 'sets/holdout.txt').write_text('x_h\n')
    (here / 'seed.txt').write_text('trial\n')
    (source / 'col/x.col').write_text('a\nb\n')
    model = source / 'nl/x.nl'
    model.write_bytes(b'g3 0 1 0\t# problem x\n' + 9*b'0\n' + b'O0 1\nn0\nG0 2\n0 1\n1 1\n')
    meta = b'name;objtype;objsense;primalbound;dualbound\nx;linear;max;4;4\n'
    (source / 'instancedata.csv').write_bytes(meta)
    (root / 'data/minlplib.sha256').write_text(generate.digest(meta) + '  instancedata.csv\n')
    probe = tmp_path / 'probe'
    probe.mkdir()
    manifest, _ = generate._build(source, probe)
    (here / 'manifest.csv').write_bytes(manifest)
    generate.prepare(source, dest)
    generate.prepare(source, dest, verify=True)
    assert (dest / 'instancedata.csv').read_text() == 'name;objsense;primalbound;dualbound\nx_h;max;;\n'
    assert (dest / 'col/x_h.col').samefile(source / 'col/x.col')
    (dest / 'nl/x_h.nl').write_bytes(model.read_bytes())
    with pytest.raises(ValueError, match='stored model'):
        generate.prepare(source, dest)
    (here / 'seed.txt').write_text('other seed\n')
    with pytest.raises(ValueError, match='frozen manifest'):
        generate.prepare(source, tmp_path / 'new')
    assert not (tmp_path / 'new').exists()


def test_forest_changes_relative_costs_on_free_columns():
    # The positive contributions are constant on the feasible set.
    data = b'\nG0 6\n156 -1\n157 -1\n158 -1\n160 -1\n161 1\n162 1\n'
    result, _ = objectives.generate('forest', data, random.Random(3), {'objtype': 'linear'})
    costs = dict(row.split() for row in result.splitlines()[2:])
    assert len({costs[i] for i in (b'156', b'158', b'160')}) == 3
