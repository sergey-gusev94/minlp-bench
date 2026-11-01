import pathlib,subprocess,json,datetime
O=pathlib.Path(__file__).parent;pdf=O.parent.parent/'DATA-intake-quadratic-path-cuts/attempt-013-report-build/chapter.pdf'
commands=[['pdfinfo',str(pdf)],['pdftotext','-layout',str(pdf),str(O/'chapter.txt')],['pdftoppm','-png','-scale-to','1400',str(pdf),str(O/'page')],['pdftohtml','-xml','-hidden','-stdout',str(pdf)]]
receipt=[]
for i,c in enumerate(commands,1):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat();r=subprocess.run(c,capture_output=True)
 with (O/f'command-{i}.stdout').open('xb') as f:f.write(r.stdout)
 with (O/f'command-{i}.stderr').open('xb') as f:f.write(r.stderr)
 receipt.append({'argv':c,'started_UTC':start,'finished_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'returncode':r.returncode});assert r.returncode==0
with (O/'commands.json').open('x') as f:json.dump(receipt,f,indent=2)
print((O/'command-1.stdout').read_text());print('Fresh text equals subject readback:',(O/'chapter.txt').read_bytes()==(pdf.parent/'chapter.txt').read_bytes())
