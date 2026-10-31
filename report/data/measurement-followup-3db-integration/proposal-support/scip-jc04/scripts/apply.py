"""Explicit per-file ROOT application; --check is read-only. No Git staging."""
from common import *
import argparse
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('destination',type=Path);parser.add_argument('--check',action='store_true');parser.add_argument('--apply',action='store_true');a=parser.parse_args()
if a.check==a.apply:parser.error('choose exactly one of --check and --apply')
dest=a.destination.resolve();manifest=read(P/'application-manifest.json');assert dest.is_dir()
for entry in manifest['files']:
 rel=Path(entry['destination']);assert not rel.is_absolute() and '..' not in rel.parts
 f=dest/rel;assert f.resolve().is_relative_to(dest);source=P/entry['source'];assert sha(source.read_bytes())==entry['sha256']
 if entry['action']=='add-new-file':assert not f.exists(),str(f)
 else:assert entry['action']=='append-exact-owner' and f.read_bytes()==git(PUB,OWNER) and sha(f.read_bytes())==entry['preimage_sha256']
for e in manifest['unchanged_context_preimages']:
 f=dest/e['path'];assert sha(f.read_bytes())==e['sha256'],str(f)
# All preimages and source identities are checked before the first write.
if a.apply:
 for e in manifest['files']:
  f=dest/e['destination'];f.parent.mkdir(parents=True,exist_ok=True)
  if e['action']=='add-new-file':
   with f.open('xb') as stream:stream.write((P/e['source']).read_bytes())
  else:
   # Recheck the exact owner immediately before this sole existing-file mutation.
   assert f.read_bytes()==git(PUB,OWNER)
   with f.open('ab') as stream:stream.write((P/'owner-append.tex').read_bytes())
print(json.dumps({'mode':'APPLIED_EXPLICIT_FILES' if a.apply else 'CHECKED_READ_ONLY','destination':str(dest),'files':len(manifest['files']),'no_staging_or_other_actions':True}))
