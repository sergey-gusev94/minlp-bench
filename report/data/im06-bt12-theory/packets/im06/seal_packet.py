"""Create a new immutable payload manifest, excluding append-only review/seal receipts."""
from pathlib import Path
import argparse,hashlib,json
ap=argparse.ArgumentParser();ap.add_argument('--revision',required=True);args=ap.parse_args()
root=Path(__file__).resolve().parent
out=root/'seals'/('payload-'+args.revision+'.json');out.parent.mkdir(exist_ok=True)
if out.exists():raise SystemExit('refuse existing seal')
entries=[]
for p in sorted(root.rglob('*')):
    rel=p.relative_to(root)
    if not p.is_file() or rel.parts[0] in ('reviews','seals') or rel.as_posix()=='closure.json':continue
    data=p.read_bytes();entries.append(dict(path=rel.as_posix(),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
record=dict(schema=1,topic='IM06',scope='entire payload excluding seals/, reviews/, closure.json',ready_for_code=False,ready_for_implementation=False,files=entries)
out.write_text(json.dumps(record,indent=2)+'\n')
print(hashlib.sha256(out.read_bytes()).hexdigest(),str(out),len(entries))
