"""Materialize the frozen numerical holdout from the pinned MINLPLib data."""
import argparse
import csv
import hashlib
import io
import os
from pathlib import Path
import random
import re
import tempfile

from . import binary, facilities, geometry, objectives, products, quadratics, special, spins

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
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


def _build(source, dest, *, verify=False):
    seed = (HERE / 'seed.txt').read_text().strip()
    metadata = (source / 'instancedata.csv').read_bytes()
    pinned = dict(line.split()[::-1] for line in (ROOT / 'data/minlplib.sha256').read_text().splitlines())
    if digest(metadata) != pinned['instancedata.csv']:
        raise ValueError('expected the pinned MINLPLib metadata')
    meta = {r['name']: r for r in csv.DictReader(io.StringIO(metadata.decode()), delimiter=';')}
    names = (ROOT / 'sets/full.txt').read_text().split()
    if [n + '_h' for n in names] != (ROOT / 'sets/holdout.txt').read_text().split():
        raise ValueError('holdout list must map one-to-one to the full set')
    manifest = io.StringIO()
    writer = csv.writer(manifest, lineterminator='\n')
    writer.writerow(FIELDS)
    references = ['name;objsense;primalbound;dualbound\n']
    original, generated = set(), set()
    if not verify:
        (dest / 'nl').mkdir()
        (dest / 'col').mkdir()
    for n in names:
        name = n + '_h'
        data = (source / 'nl' / f'{n}.nl').read_bytes()
        col = (source / 'col' / f'{n}.col').resolve()
        key = scenario(n)
        result, method = variant(n, data, random.Random(seed + '/' + key), meta[n])
        if data[:1024].split(b'\n', 10)[:10] != result[:1024].split(b'\n', 10)[:10]:
            raise ValueError(f'{n}: changed NL header')
        original.add(_body_hash(data))
        fingerprint = _body_hash(result)
        if fingerprint in generated or result == data:
            raise ValueError(f'{n}: unchanged or duplicate variant')
        generated.add(fingerprint)
        change = 'numbers'
        if n.startswith('graphpart_') and 'pm-' in n:
            change = 'edge_signs'
        elif data.startswith(b'g') and result.count(b'\n') != data.count(b'\n'):
            change = 'explicit_weights'
        line = result.index(b'\n')
        result = result[:line] + b'_h' + result[line:]
        model, mapping = dest / 'nl' / f'{name}.nl', dest / 'col' / f'{name}.col'
        if verify:
            if model.read_bytes() != result or not mapping.samefile(col):
                raise ValueError(f'{name}: stored model or column map differs')
        else:
            model.write_bytes(result)
            mapping.symlink_to(col)
        sense = meta[n]['objsense']
        references.append(f'{name};{sense};;\n')
        writer.writerow([n, name, key, method, change, sense, digest(data), digest(result), digest(col.read_bytes())])
    if generated & original:
        raise ValueError('a variant duplicates a source model')
    return manifest.getvalue().encode(), ''.join(references).encode()


def prepare(source, dest, *, verify=False):
    """Publish a complete set atomically. Regenerate in memory to check a resumed run."""
    expected = (HERE / 'manifest.csv').read_bytes()
    if verify or dest.exists():
        manifest, refs = _build(source, dest, verify=True)
        if manifest != expected or (dest / 'manifest.csv').read_bytes() != expected:
            raise ValueError('holdout manifest mismatch')
        if (dest / 'instancedata.csv').read_bytes() != refs:
            raise ValueError('unexpected holdout reference data')
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        path = Path(tmp)
        manifest, refs = _build(source, path)
        if manifest != expected:
            raise ValueError('regeneration differs from the frozen manifest')
        (path / 'manifest.csv').write_bytes(manifest)
        (path / 'instancedata.csv').write_bytes(refs)
        path.rename(dest)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='directory for the generated inputs')
    parser.add_argument('--verify', action='store_true', help='check an existing set without writing')
    args = parser.parse_args()
    home = Path(os.environ.get('BENCH_HOME', Path.home() / 'minlp-bench-data'))
    prepare(home / 'minlplib', args.output, verify=args.verify)
    print(f'Holdout matches the frozen manifest in {args.output}')
