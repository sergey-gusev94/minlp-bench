import pathlib,subprocess,json
O=pathlib.Path(__file__).parent;D=O/'pdf-renders';D.mkdir(exist_ok=True)
pages=[12,72,73,406,407,408,409,438,439,440,579,686,820,821,822,823,824,825,826,827,828,829,830,831]
for n in pages:
 subprocess.run(['pdftoppm','-f',str(n),'-l',str(n),'-r','115','-png','-singlefile','/home/sgusev/worktrees/minlp-campaign-report/report/main.pdf',str(D/f'p{n}')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
for k in range(0,len(pages),4):
 names=[str(D/f'p{n}.png') for n in pages[k:k+4]]
 subprocess.run(['montage',*names,'-tile','2x2','-geometry','950x1345+8+8',str(D/f'sheet{k//4+1}.png')],check=True,stderr=subprocess.PIPE)
(O/'rendered-pages.json').write_text(json.dumps({'actual_pdf_physical_pages':pages,'contact_sheets':6},indent=2)+'\n')
print('Rendered',len(pages),'actual PDF pages and 6 contact sheets')
