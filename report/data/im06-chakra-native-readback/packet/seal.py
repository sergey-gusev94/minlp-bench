"""Create/verify the disjoint packet payload; review receipts remain append-only."""
from pathlib import Path
import argparse,hashlib,json
R=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def entries():
    return [dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(R.rglob('*')) if p.is_file() and p.relative_to(R).parts[0] not in ('reviews','unused-cache') and p.name not in ('payload-manifest.json','ready.json')]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');a=ap.parse_args();p=R/'payload-manifest.json'
    if a.verify:
        m=json.loads(p.read_text());assert m['files']==entries(),'payload changed';print(sha(p));return
    assert not p.exists(),'seal already exists'
    p.write_text(json.dumps(dict(schema=1,topic='IM06 Chakra frozen native readback',scope='All files except payload-manifest.json, reviews/, ready.json and unused-cache/',ready_for_code=False,files=entries()),indent=2)+'\n');print(sha(p))
if __name__=='__main__':main()
