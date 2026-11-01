from pathlib import Path
import subprocess,json,hashlib,datetime
A=Path(__file__).parent;O=A.parent;I=O/'attempt-008-custody';P=O/'attempt-011-report-proposal';assert not (A/'chapter.tex').exists()
(A/'preamble').mkdir();(A/'preamble/ot05-calibration.tex').write_bytes((I/'frozen-report/preamble/ot05-calibration.tex').read_bytes());(A/'current-preamble.tex').write_bytes((I/'current-preamble.tex').read_bytes());(A/'report-ready.tex').write_bytes((P/'report-ready.tex').read_bytes())
source=(I/'current-preamble.tex').read_bytes()+b'\\begin{document}\n\\pagestyle{plain}\n\\noindent\\textbf{PRELIMINARY\\_UNACCEPTED --- private source-specific proposal}\\par\n\\input{report-ready}\n\\end{document}\n';(A/'chapter.tex').write_bytes(source)
commands=[['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','chapter.tex'],['pdftotext','-layout','chapter.pdf','chapter.txt'],['pdfinfo','chapter.pdf'],['pdftoppm','-scale-to','1400','-png','chapter.pdf','page']];receipts=[]
for k,cmd in enumerate(commands,1):
 t=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with (A/f'command-{k:02d}.stdout').open('xb') as out,(A/f'command-{k:02d}.stderr').open('xb') as err:r=subprocess.run(cmd,cwd=A,stdout=out,stderr=err)
 record={'command':cmd,'start_UTC':t,'end_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'returncode':r.returncode};receipts.append(record)
 (A/f'command-{k:02d}.json').write_text(json.dumps(record,indent=2)+'\n')
 if r.returncode:break
(A/'build-receipt.json').write_text(json.dumps({'commands':receipts,'preamble_sha256':hashlib.sha256((A/'current-preamble.tex').read_bytes()).hexdigest(),'exact_current_preamble':(A/'current-preamble.tex').read_bytes()==(I/'current-preamble.tex').read_bytes(),'all_success':all(x['returncode']==0 for x in receipts)},indent=2)+'\n')
print(json.dumps(receipts,indent=2))
