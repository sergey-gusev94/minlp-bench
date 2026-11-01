import pathlib,json,subprocess
O=pathlib.Path.cwd();delta=json.loads((O/'navigation-final-classification.json').read_text())['complete_page_delta'];needed=[]
for z in delta:
 p=z['new'];existing=list((O/'rasters').glob(f'page-{p:04d}*.png'))
 if existing:continue
 needed.append(p)
(O/'remaining-delta-pages.json').write_text(json.dumps(needed)+'\n')
for p in needed:
 c=['pdftoppm','-f',str(p),'-l',str(p),'-scale-to','1700','-singlefile','-png','/home/sgusev/worktrees/minlp-campaign-report/report/main.pdf',str(O/'rasters'/f'page-{p:04d}-delta')];r=subprocess.run(c,capture_output=True);(O/'streams'/f'render-delta-{p}.stdout').write_bytes(r.stdout);(O/'streams'/f'render-delta-{p}.stderr').write_bytes(r.stderr);(O/'streams'/f'render-delta-{p}.receipt.json').write_text(json.dumps({'argv':c,'returncode':r.returncode})+'\n');assert r.returncode==0
print('ALL DELTA RENDERED',len(needed))
