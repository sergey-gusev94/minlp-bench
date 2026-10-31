from pathlib import Path
import hashlib,subprocess,json
P=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
pdf=P/'report-ready.pdf'
text=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'])
assert text==(P/'readback/report-ready.txt').read_bytes()
rows=[]
for n in range(1,11):
 png=subprocess.check_output(['pdftoppm','-f',str(n),'-l',str(n),'-scale-to','1100','-singlefile','-png',str(pdf)])
 orig=P/f'readback/page-{n:02}.png'
 assert png==orig.read_bytes(),n
 rows.append(dict(page=n,retained_exact_original=str(orig.relative_to(P)),sha256=hashlib.sha256(png).hexdigest()))
(D/'render-authentication.json').write_text(json.dumps(dict(status='PASS',pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),full_text_identical=True,all_ten_png_bytes_identical=True,pages=rows),indent=2)+'\n')
print(json.dumps(dict(status='PASS',pages=10,full_text_identical=True,pngs_identical=True)))
