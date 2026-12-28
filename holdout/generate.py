"""Materialize a frozen numerical draw from the pinned MINLPLib data."""
import argparse
import csv
import hashlib
import io
import os
from pathlib import Path
import random
import re
import tempfile

from . import GENERATED_SETS, binary, facilities, geometry, objectives, products, quadratics, special, spins

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ('source', 'name', 'scenario', 'method', 'nl_change', 'objsense', 'source_sha256', 'nl_sha256', 'col_sha256')


def scenario(name):
    """Related encodings start at the same point in the random stream."""
    if name in ('gear', 'gear2', 'gear3', 'gear4'):
        return 'gear'
    if name in ('portfol_buyin', 'portfol_card', 'portfol_roundlot'):
        return 'portfol_variance'
    if name in ('arki0005', 'arki0006'):
        return 'arki0005'
    if name.startswith(('ann_', 'orth_', 'pedigree_ex485', 'gastrans582_', 'squfl', 'sssd')):
        return re.sub(r'(_exp|_tanh|_pl|_2|_95|persp)$', '', name)
    if name.startswith('kriging_'):
        return 'kriging_peaks-' + name[-3:]
    if name.startswith(('nuclear1', 'nuclear2', 'nuclear4')):
        return name[:9]
    if name.startswith('smallinvDAXr'):
        return 'smallinvDAXr'
    if name.startswith(('gasoil', 'du-opt')):
        return re.sub(r'\d+$', '', name)
    if name.startswith(('clay', 'syn', 'rsyn', 'slay', 'flay', 'faclay')):
        return re.sub(r'(?<=\d)(hfsg|m|h)$', '', name)
    if name.startswith('pooling_'):
        return re.sub(r'(pq|stp|tp)$', '', name)
    if name.startswith(('powerflow', 'transswitch')):
        return 'grid' + re.sub(r'^[a-z]+', '', name[:-1])
    if name.startswith('wastewater'):
        return re.sub(r'm[12]$', '', name)
    return name


def variant(name, data, rng, meta):
    if name.startswith(('squfl', 'sssd')):
        method = 'facility_prices' if name.startswith('squfl') else 'service_prices'
        return facilities.generate(name, data, rng), method
    if name.startswith(('autocorr_', 'sporttournament')):
        method = 'weighted_autocorrelation' if name.startswith('autocorr_') else 'weighted_tournament'
        return spins.generate(name, data, rng), method
    for prefix, method in (('sonet', 'network_tariffs'), ('kriging_', 'kernel_scales'),
                           ('pedigree_', 'merit_scores'), ('graphpart_', 'edge_weights')):
        if name.startswith(prefix):
            return quadratics.generate(name, data, rng), method
    if data.startswith(b'b'):
        return binary.generate(name, data, rng)
    if name.startswith(('kall_', 'pointpack', 'faclay', 'orth_', 'hadamard_')):
        return geometry.generate(name, data, rng)
    if name.startswith(('gastrans', 'smallinvDAXr', 'edgecross', 'nuclear')):
        return special.generate(name, data, rng)
    if name.startswith(('ann_fermentation_', 'st_glmp_fp')) or name in (
            'ex1224', 'ex8_3_7', 'hhfair', 'nvs21', 'primary', 'st_e09', 'st_e29', 'st_e32', 'st_glmp_kk92'):
        return products.generate(name, data, rng)
    return objectives.generate(name, data, rng, meta)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def _body_hash(data):
    # The first line carries the instance name. Renaming alone is not a variant.
    return digest(memoryview(data)[data.index(b'\n')+1:])


def _rename(data, suffix):
    line = data.index(b'\n')
    return data[:line] + suffix.encode() + data[line:]


def _prior_bodies(source, names, meta, set_name):
    """Include even sources and first-draw models later in the list."""
    if set_name == 'confirmation':
        seed = (ROOT / 'holdout/seed.txt').read_text().strip()
        with (ROOT / 'holdout/manifest.csv').open() as f:
            pins = {row['source']: row['nl_sha256'] for row in csv.DictReader(f)}
    used = set()
    for n in names:
        data = (source / 'nl' / f'{n}.nl').read_bytes()
        used.add(_body_hash(data))
        if set_name == 'confirmation':
            # The frozen manifest hashes whole files. Replay the first draw in
            # memory and check each file before discarding the name line.
            first, _ = variant(n, data, random.Random(seed + '/' + scenario(n)), meta[n])
            if digest(_rename(first, GENERATED_SETS['holdout'])) != pins[n]:
                raise ValueError(f'{n}: first draw differs from the frozen holdout manifest')
            used.add(_body_hash(first))
    return used


def _draw(models, meta, stream, used, attempts):
    """Retry the entire scenario together so paired encodings stay in sync."""
    for retry in range(attempts):
        key = f'{stream}/{retry}' if retry else stream
        batch = {}
        for n, data in models.items():
            result, method = variant(n, data, random.Random(key), meta[n])
            if data[:1024].split(b'\n', 10)[:10] != result[:1024].split(b'\n', 10)[:10]:
                raise ValueError(f'{n}: changed NL header')
            fingerprint = _body_hash(result)
            if fingerprint in used or fingerprint in batch:
                break
            batch[fingerprint] = (n, result, method)
        else:
            used.update(batch)
            return retry, batch.values()
    raise ValueError(f'{n}: unchanged or duplicate variant after {attempts} attempts')


def _build(source, dest, *, set_name='holdout', verify=False):
    suffix = GENERATED_SETS[set_name]
    seed = (ROOT / set_name / 'seed.txt').read_text().strip()
    metadata = (source / 'instancedata.csv').read_bytes()
    pinned = dict(line.split()[::-1] for line in (ROOT / 'data/minlplib.sha256').read_text().splitlines())
    if digest(metadata) != pinned['instancedata.csv']:
        raise ValueError('expected the pinned MINLPLib metadata')
    meta = {r['name']: r for r in csv.DictReader(io.StringIO(metadata.decode()), delimiter=';')}
    names = (ROOT / 'sets/full.txt').read_text().split()
    if [n + suffix for n in names] != (ROOT / 'sets' / f'{set_name}.txt').read_text().split():
        raise ValueError(f'{set_name} list must map one-to-one to the full set')
    used = _prior_bodies(source, names, meta, set_name)
    groups = {}
    for n in names:
        groups.setdefault(scenario(n), []).append(n)
    rows = {}
    attempts = 64 if set_name == 'confirmation' else 1
    if not verify:
        (dest / 'nl').mkdir()
        (dest / 'col').mkdir()
    for key, group in groups.items():
        models = {n: (source / 'nl' / f'{n}.nl').read_bytes() for n in group}
        retry, batch = _draw(models, meta, seed + '/' + key, used, attempts)
        for n, result, method in batch:
            name = n + suffix
            data = models[n]
            col = (source / 'col' / f'{n}.col').resolve()
            change = 'numbers'
            if n.startswith('graphpart_') and 'pm-' in n:
                change = 'edge_signs'
            elif data.startswith(b'g') and result.count(b'\n') != data.count(b'\n'):
                change = 'explicit_weights'
            result = _rename(result, suffix)
            model, mapping = dest / 'nl' / f'{name}.nl', dest / 'col' / f'{name}.col'
            if verify:
                if model.read_bytes() != result or not mapping.samefile(col):
                    raise ValueError(f'{name}: stored model or column map differs')
            else:
                model.write_bytes(result)
                mapping.symlink_to(col)
            rows[n] = [n, name, key, method, change, meta[n]['objsense'],
                       digest(data), digest(result), digest(col.read_bytes())]
            if set_name == 'confirmation':
                rows[n].append(retry)

    # Scenario groups can be non-contiguous. Publish in full.txt order.
    manifest = io.StringIO()
    writer = csv.writer(manifest, lineterminator='\n')
    writer.writerow(FIELDS + (('retry',) if set_name == 'confirmation' else ()))
    references = ['name;objsense;primalbound;dualbound\n']
    for n in names:
        writer.writerow(rows[n])
        sense = meta[n]['objsense']
        references.append(f'{n}{suffix};{sense};;\n')
    return manifest.getvalue().encode(), ''.join(references).encode()


def prepare(source, dest, *, set_name='holdout', verify=False):
    """Publish a complete set atomically. Regenerate in memory to check a resumed run."""
    expected = (ROOT / set_name / 'manifest.csv').read_bytes()
    if verify or dest.exists():
        manifest, refs = _build(source, dest, set_name=set_name, verify=True)
        if manifest != expected or (dest / 'manifest.csv').read_bytes() != expected:
            raise ValueError(f'{set_name} manifest mismatch')
        if (dest / 'instancedata.csv').read_bytes() != refs:
            raise ValueError(f'unexpected {set_name} reference data')
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        path = Path(tmp)
        manifest, refs = _build(source, path, set_name=set_name)
        if manifest != expected:
            raise ValueError('regeneration differs from the frozen manifest')
        (path / 'manifest.csv').write_bytes(manifest)
        (path / 'instancedata.csv').write_bytes(refs)
        path.rename(dest)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='directory for the generated inputs')
    parser.add_argument('--set', choices=GENERATED_SETS, default='holdout', help='numerical draw (default: holdout)')
    parser.add_argument('--verify', action='store_true', help='check an existing set without writing')
    args = parser.parse_args()
    home = Path(os.environ.get('BENCH_HOME', Path.home() / 'minlp-bench-data'))
    prepare(home / 'minlplib', args.output, set_name=args.set, verify=args.verify)
    print(f'{args.set.capitalize()} matches the frozen manifest in {args.output}')
