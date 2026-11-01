import pathlib,subprocess,json
O=pathlib.Path.cwd();s=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report/report/chapters/bt11-probing-cutoff-source-audit-current-20261101.tex').read_text().splitlines()
print('\n'.join(f'{i}: {l}' for i,l in enumerate(s,1) if 621<=i<=826))
c=['pdftoppm','-f','1400','-l','1400','-r','200','-singlefile','-png','/home/sgusev/worktrees/minlp-campaign-report/report/main.pdf',str(O/'rasters/page-1400-high')];r=subprocess.run(c,capture_output=True);(O/'streams/render-1400-high.stdout').write_bytes(r.stdout);(O/'streams/render-1400-high.stderr').write_bytes(r.stderr);(O/'streams/render-1400-high.receipt.json').write_text(json.dumps({'argv':c,'returncode':r.returncode})+'\n')
