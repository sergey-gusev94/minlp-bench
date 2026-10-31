"""Fresh stdlib packaging and recovery only; archived programs remain inert."""
import gzip
import hashlib
import io
import json
from pathlib import Path
import shutil
import tarfile
from prepare import O, digest, save

selected = json.loads((O / 'selected-originals.json').read_text())
for name in ['selected-originals.json', 'omitted-declared-originals.json', 'intake-scope.json', 'intake-authentication.json', 'evidence-readback.json', 'ROOT-later-comparison-wrapper.json']:
    p = O / name
    selected['proposal-controls/' + name] = {'original': str(p), 'bytes': p.stat().st_size, 'sha256': digest(p)}
save('portable-members.json', selected)
store = O / 'packaging'
store.mkdir()
archive = store / 'portable.tar.gz'
with archive.open('xb') as raw:
    with gzip.GzipFile(fileobj=raw, mode='wb', mtime=0) as zipped:
        with tarfile.open(fileobj=zipped, mode='w|', format=tarfile.PAX_FORMAT) as tar:
            for name, rec in sorted(selected.items()):
                p = Path(rec['original'])
                assert digest(p) == rec['sha256'], p
                info = tarfile.TarInfo(name)
                info.size = rec['bytes']
                info.mode = rec.get('mode', 0o644)
                if 'mtime_ns' in rec:
                    info.pax_headers['mtime'] = str(rec['mtime_ns'] // 10**9) + '.' + str(rec['mtime_ns'] % 10**9).zfill(9)
                with p.open('rb') as src:
                    tar.addfile(info, src)
parts = O / 'portable'
parts.mkdir()
records = []
with archive.open('rb') as src:
    while chunk := src.read(32 * 1024 * 1024):
        name = f'portable.tar.gz.part-{len(records):03d}'
        (parts / name).write_bytes(chunk)
        records.append({'path': name, 'bytes': len(chunk), 'sha256': hashlib.sha256(chunk).hexdigest()})
save('portable/PARTS.json', {'schema': 1, 'compression': 'gzip of POSIX pax tar; concatenate parts in listed order', 'parts': records, 'archive_sha256': digest(archive), 'archive_bytes': archive.stat().st_size, 'members': len(selected), 'original_file_bytes': sum(r['bytes'] for r in selected.values()), 'scope': 'Selected original bytes only, plus proposal controls. Complete omitted payload/index metadata included, not omitted physical payloads.', 'max_part_bytes': 32 * 1024 * 1024, 'archived_program_execution_authorized': False})

class PartsReader(io.RawIOBase):
    def __init__(self):
        self.index = 0
        self.current = None
        self.h = hashlib.sha256()
    def readable(self):
        return True
    def readinto(self, b):
        while True:
            if self.current is None:
                if self.index == len(records):
                    return 0
                rec = records[self.index]
                p = parts / rec['path']
                assert p.stat().st_size == rec['bytes'] and digest(p) == rec['sha256']
                self.current = p.open('rb')
                self.index += 1
            n = self.current.readinto(b)
            if n:
                self.h.update(memoryview(b)[:n])
                return n
            self.current.close()
            self.current = None

recovered = O / 'recovered'
recovered.mkdir()
stream = PartsReader()
observed = {}
with io.BufferedReader(stream) as raw:
    with tarfile.open(fileobj=raw, mode='r|gz') as tar:
        for member in tar:
            assert member.isfile() and member.name in selected and member.name not in observed
            name = Path(member.name)
            assert not name.is_absolute() and '..' not in name.parts
            p = recovered / name
            p.parent.mkdir(parents=True, exist_ok=True)
            with tar.extractfile(member) as src, p.open('xb') as dst:
                shutil.copyfileobj(src, dst, length=1024 * 1024)
            rec = selected[member.name]
            assert p.stat().st_size == rec['bytes'] and digest(p) == rec['sha256'], member.name
            observed[member.name] = rec['sha256']
    while raw.read(1024 * 1024):
        pass
assert stream.h.hexdigest() == digest(archive)
assert set(observed) == set(selected)
save('recovery-readback.json', {'status': 'PASS', 'method': 'Fresh stdlib concatenated-part stream -> gzip/tar data read -> private regular recovered files -> complete bytes/SHA256 comparison', 'members_recovered': len(observed), 'bytes_recovered': sum(r['bytes'] for r in selected.values()), 'parts': records, 'archive_sha256': digest(archive), 'observed': observed, 'no_archived_member_imported_or_executed': True, 'physical_metadata': 'Original indexed metadata is preserved as data. Recovered regular files are inert bytes; original uid/gid/hardlink layout is not recreated.', 'whole_source_packet_recoverability_claimed': False})
print(json.dumps({'status': 'PASS', 'members': len(observed), 'parts': len(records), 'compressed_bytes': archive.stat().st_size}))
