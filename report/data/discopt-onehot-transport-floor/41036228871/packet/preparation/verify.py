#!/usr/bin/env python3
"""Read-only seal verification. Writes no files and executes no solver."""
import json
import re
from pathlib import Path
from intake import ROOT, binding, read_json

def main():
    receipt=read_json(ROOT/'preparation/receipt.json')
    manifest_path=ROOT/'preparation/preparation-manifest.json'
    assert binding(manifest_path)==receipt['manifest']
    manifest=read_json(manifest_path)
    assert len(manifest['files'])==receipt['payload_files']==manifest['payload_files']
    seen=set()
    for e in manifest['files']:
        rel=Path(e['relative_path'])
        assert not rel.is_absolute() and '..' not in rel.parts
        assert rel.parts[0] in ('intake','analysis','preparation')
        assert str(rel) not in seen
        seen.add(str(rel))
        assert binding(ROOT/rel)=={k:e[k] for k in ('path','sha256','bytes')},e['relative_path']
    for e in manifest['original_artifacts_unchanged'].values():
        assert binding(Path(e['path']))==e,e['path']
    authority=receipt['authority']
    assert all(v is False for v in authority.values())
    missing=[]
    for f in ('intake-report.md','all-source-leadcases.md','fresh-data-review-brief.md'):
        p=ROOT/'preparation'/f
        for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if not target.startswith(('http://','https://','#')) and not (p.parent/target.split('#',1)[0]).exists():
                missing.append([f,target])
    assert not missing,missing
    print(json.dumps({'status':'VERIFIED_PREPARATION_ONLY_NOT_DATA_ACCEPTED','manifest_sha256':binding(manifest_path)['sha256'],
                      'receipt_sha256':binding(ROOT/'preparation/receipt.json')['sha256'],'payload_files_verified':len(seen),
                      'original_artifacts_verified':5,'local_report_links_missing':missing,'official_DATA_vote':False},indent=2))

if __name__=='__main__':
    main()
