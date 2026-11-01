import pathlib,subprocess,json
O=pathlib.Path.cwd(); pdf=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report/report/main.pdf'); assert pdf.is_file()
for p in [1439,1490,1500,1747,1757,1806]:
 out=O/'rasters'/f'page-{p}-clarify.png'
 cmd=['/usr/bin/mutool','draw','-q','-r','200','-o',str(out),str(pdf),str(p)]
 r=subprocess.run(cmd,capture_output=True); (O/f'clarify-{p}-stdout.txt').write_bytes(r.stdout); (O/f'clarify-{p}-stderr.txt').write_bytes(r.stderr)
 assert r.returncode==0
print('Six complete alternate-renderer page images retained for close clarification.')
