import csv
import random
from pathlib import Path

import pytest

from holdout import generate, objectives


def test_manifests_cover_the_same_models_and_recipes():
    root = Path(__file__).resolve().parents[1]
    full = (root / 'sets/full.txt').read_text().split()
    assert len(set(full)) == len(full) == 1609
    assert (root / 'holdout/seed.txt').read_text().strip() != (root / 'confirmation/seed.txt').read_text().strip()
    seen = set(full)
    recipes = []
    for draw, suffix in [('holdout', '_h'), ('confirmation', '_c')]:
        cases = (root / 'sets' / f'{draw}.txt').read_text().split()
        with (root / draw / 'manifest.csv').open() as f:
            rows = list(csv.DictReader(f))
        assert len(set(r['nl_sha256'] for r in rows)) == 1609
        assert [r['source'] for r in rows] == full
        assert [r['name'] for r in rows] == cases == [n + suffix for n in full]
        assert seen.isdisjoint(cases)
        seen.update(cases)
        assert all(r['scenario'] == generate.scenario(r['source']) for r in rows)
        fields = ('method', 'nl_change', 'objsense', 'source_sha256', 'col_sha256')
        recipes.append([tuple(r[k] for k in fields) for r in rows])
    assert recipes[0] == recipes[1]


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


def test_confirmation_retries_whole_scenarios_against_all_three_sets(tmp_path, monkeypatch):
    monkeypatch.setattr(generate, 'ROOT', tmp_path)
    source = tmp_path / 'source'
    for d in (tmp_path / 'sets', tmp_path / 'data', source / 'col', source / 'nl'):
        d.mkdir(parents=True)
    # Same body apart from the last number. The gear pair shares a stream.
    originals = {'gear': 100, 'x': 6, 'gear2': 4, 'y': 9}
    (tmp_path / 'sets/full.txt').write_text(''.join(f'{n}\n' for n in originals))
    meta = 'name;objsense\n' + ''.join(f'{n};min\n' for n in originals)
    (source / 'instancedata.csv').write_text(meta)
    (tmp_path / 'data/minlplib.sha256').write_text(generate.digest(meta.encode()) + '  instancedata.csv\n')
    for n, value in originals.items():
        (source / 'col' / f'{n}.col').write_text('a\n')
        (source / 'nl' / f'{n}.nl').write_text(f'g # problem {n}\n' + '0\n' * 9 + f'n{value}\n')

    def variant(name, data, rng, meta):
        value = rng.randrange(10) + (100 if name == 'gear' else 0)
        return data.rsplit(b'n', 1)[0] + f'n{value}\n'.encode(), 'digit'

    monkeypatch.setattr(generate, 'variant', variant)
    for draw, seed, suffix in [('holdout', 'first', '_h'), ('confirmation', 'second', '_c')]:
        (tmp_path / draw).mkdir()
        (tmp_path / draw / 'seed.txt').write_text(seed)
        (tmp_path / 'sets' / f'{draw}.txt').write_text(''.join(f'{n}{suffix}\n' for n in originals))
        dest = tmp_path / draw / 'generated'
        dest.mkdir()
        manifest, _ = generate._build(source, dest, set_name=draw)
        (tmp_path / draw / 'manifest.csv').write_bytes(manifest)

    # gear2 first repeats y_h (1), so both gear models redraw. x then
    # repeats y (9), y_h (1) and the accepted gear2_c (8), in that order.
    out = tmp_path / 'run'
    generate.prepare(source, out, set_name='confirmation')
    with (out / 'manifest.csv').open() as f:
        assert [(r['name'], r['retry']) for r in csv.DictReader(f)] == [
            ('gear_c', '1'), ('x_c', '3'), ('gear2_c', '1'), ('y_c', '0')]
    assert [(out / 'nl' / f'{n}_c.nl').read_text().splitlines()[-1] for n in originals] == [
        'n108', 'n5', 'n8', 'n0']
    (tmp_path / 'holdout/seed.txt').write_text('different')
    with pytest.raises(ValueError, match='frozen holdout manifest'):
        generate.prepare(source, out, set_name='confirmation', verify=True)


def test_identical_bodies_in_one_scenario_cannot_be_fixed_by_renaming():
    # Two copies of the same formulation get the same target on every retry.
    models = {n: f'g # problem {n}\n'.encode() + 9*b'0\n' + b'n.14427932477276\n'
              for n in ('gear', 'gear2')}
    with pytest.raises(ValueError, match='duplicate variant after 3 attempts'):
        generate._draw(models, dict.fromkeys(models), 'trial/gear', set(), attempts=3)


def test_forest_changes_relative_costs_on_free_columns():
    # The positive contributions are constant on the feasible set.
    data = b'\nG0 6\n156 -1\n157 -1\n158 -1\n160 -1\n161 1\n162 1\n'
    result, _ = objectives.generate('forest', data, random.Random(3), {'objtype': 'linear'})
    costs = dict(row.split() for row in result.splitlines()[2:])
    assert len({costs[i] for i in (b'156', b'158', b'160')}) == 3
