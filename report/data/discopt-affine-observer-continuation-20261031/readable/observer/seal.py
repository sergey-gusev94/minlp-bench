"""Seal new diagnostic artifacts only. Excludes reviews and later completion receipt."""
import pathlib,hashlib,json,datetime
B=pathlib.Path(__file__).resolve().parent
def ref(p):
 b=p.read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
files={str(p.relative_to(B)):ref(p) for p in sorted(B.rglob('*')) if p.is_file() and p.parts[len(B.parts)] not in ('reviews','runtime-cache','tmp') and p.name not in ('review-target.json','receipt.json','completion.json')}
x={'schema':1,'scope':'NEW instrumentation, affected source/consumer contracts, successful source-bound builds, current tests and local ordinary observer/probe evidence only; no unchanged whole-report review','ready_for_code':False,'baseline':'8740242d1688072bd9b444cc106a5b2370ccad86','diagnostic_commit':(B/'diagnostic-commit.txt').read_text().strip(),'files':files}
(B/'review-target.json').write_text(json.dumps(x,indent=2)+'\n')
print('review_target',ref(B/'review-target.json'),'files',len(files))
