import pathlib,subprocess,json
O=pathlib.Path.cwd()
for p in [5,6,7,8,9,10,11,12,13,14,15,16,17,18]:
 c=['pdftoppm','-f',str(p),'-l',str(p),'-r','170','-singlefile','-png','/home/sgusev/worktrees/minlp-campaign-report/report/main.pdf',str(O/'rasters'/f'page-{p:04d}-high')];r=subprocess.run(c,capture_output=True);(O/'streams'/f'render-high-{p}.stdout').write_bytes(r.stdout);(O/'streams'/f'render-high-{p}.stderr').write_bytes(r.stderr);(O/'streams'/f'render-high-{p}.receipt.json').write_text(json.dumps({'argv':c,'returncode':r.returncode})+'\n');assert r.returncode==0
print('14 extra individual readable ToC rasters retained')
