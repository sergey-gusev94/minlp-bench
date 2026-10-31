"""Read-only packet authentication, result replay and full text consistency."""
from pathlib import Path
import hashlib,json,re,unicodedata
A=Path(__file__).resolve().parents[1];P=A.parents[1]
h=hashlib.sha256((P/'core-manifest.json').read_bytes()).hexdigest()
assert h=='b454c8136be9385a957b7f48ebdc06321afd68e7d0cbb88b8b9a703fb6705983'
m=json.loads((P/'core-manifest.json').read_text())
for r in m['files']:
 f=P/r['path'];assert f.stat().st_size==r['bytes'] and hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
for name in ['inputs/origins.json','inputs/additional-origins.json']:
 for r in json.loads((P/name).read_text()):
  d=(P/r['copy']).read_bytes();assert len(d)==r['bytes'] and hashlib.sha256(d).hexdigest()==r['sha256']
  if 'git_blob' in r:assert hashlib.sha1(b'blob '+str(len(d)).encode()+b'\0'+d).hexdigest()==r['git_blob']
assert (P/'checks/results.json').read_bytes()==(A/'checks/results.json').read_bytes()
s=(P/'render/report-ready.txt').read_text();s=s[s.index('BT11: bounded laminar derivative screening'):];s=re.sub(r'(?m)^\s*\d+\s*$','',s)
e=(A/'expected-render-text.txt').read_text()
def norm1(t):return ''.join(c.lower() for c in unicodedata.normalize('NFKC',t) if c.isalnum())
x,y=norm1(e),norm1(s)
i=next(i for i,(a,b) in enumerate(zip(x,y)) if a!=b)
(A/'text-consistency-r1.json').write_text(json.dumps(dict(normalization='NFKC Unicode isalnum; rejected because PDF circumflex is a Unicode modifier letter',expected_characters=len(x),pdf_characters=len(y),all_text_equal=False,first_difference=i,expected_context=x[max(0,i-60):i+100],pdf_context=y[max(0,i-60):i+100]),indent=2)+'\n')
def norm(t):return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKC',t).lower())
x,y=norm(e),norm(s);assert x==y
(A/'text-consistency.json').write_text(json.dumps(dict(normalization='NFKC ASCII letters/digits; PDF prelude and standalone page numbers removed',expected_characters=len(x),pdf_characters=len(y),all_text_equal=True),indent=2)+'\n')
print(json.dumps(dict(core_manifest_sha256=h,all_core_files=len(m['files']),all_bytes_pass=True,copied_checker_results_identical=True,normalized_full_text_match=True),indent=2))
