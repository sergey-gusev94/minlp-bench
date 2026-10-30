from pathlib import Path
import json,hashlib,re
P=Path(__file__).resolve().parents[2];A=Path(__file__).resolve().parent
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert h(P/'candidate-manifest.json')=='6991a56c3ff7b28af95db22edaaed00de79f753f0a850f52e783d6612a82e0a5'
m=json.load(open(P/'candidate-manifest.json'))
for s,e in m['files'].items():
 p=P/s;assert h(p)==e['sha256'] and p.stat().st_size==e['bytes']
assert h(P/'standalone.pdf')=='11ff48d9f4cad6bebbfaa99fbb0cd79a78c815b7d039d65f3857b77ae568306b'
r=json.load(open(P/'readback/receipt.json'));assert r['visual_readback'][3]['physical_page']==22
assert 'including camcns/camshape rows' in r['visual_readback'][3]['finding']
assert 'unverified case is checked in complete extracted text' in r['visual_readback'][3]['finding']
ind=json.load(open(A/'independent-checks.json'));t=json.load(open(P/'derived/quality-threshold-differences.json'));assert t['raw_final_only_vs_CSV']==ind['raw_final_only'];assert t['CSV_final_only_vs_raw']==[]
table=(P/'tables/threshold-differences.tex').read_text();got=re.findall(r'raw\\_final\\_only\\_vs\\_CSV & \\path\{([^}]+)\}',table);assert sorted(got)==ind['raw_final_only']
text=(A/'final-pdf.txt').read_text();assert len(text.split('\f'))-1==45;assert re.search(r'unrelated\s+count-\s*frontier\s+CAND',text);assert h(A/'final-pdf.txt')==h(P/'standalone.txt')
print('PASS final150 core files,45-page PDF/text,38 precision-scope names and corrected visual-description boundary.')
