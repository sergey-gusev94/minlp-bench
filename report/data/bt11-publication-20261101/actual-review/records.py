from reader import *
proposal=F/'ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-private-report'
for name in ['HANDOFF.md','EXECUTION-AND-LIMITS.md','RECOVERY.json']:
 d=read(proposal/name);print('DOCUMENT',proposal/name);print(d.decode() if name.endswith('.md') else str(json.loads(d))[:4000])
for name in ['bt11-report-application-01','bt11-report-edit-01','final-main-build-05','review-forest13-01','review-forest13-gates-closure-01','review-energy14-01','review-energy14-R1-R2-closure-01','review-diagonal15-01','review-matching16-01']:
 p=P/name;print('DIRECTORY',p);print('\n'.join(str(q.relative_to(p)) for q in sorted(p.iterdir())))
for name in ['bt11-actual-review-brief-01.txt','ROOT-BT11-extension-receipt.json','ROOT-13-16-extension-receipt.json','RECOVERY-current.json']:
 print('DOCUMENT',P/name);print(read(P/name).decode()[:12000])
for name in ['before-R-head.stdout','before-H-head.stdout','before-R-index.stdout','before-H-status.stdout']:
 print(name,(O/name).read_text())
for exe in ['/usr/bin/python3', '/usr/local/bin/python']:
 if Path(exe).exists():
  x=run('pdf-modules-'+exe.replace('/','_'),[exe,'-c','import importlib.util;print({m:bool(importlib.util.find_spec(m)) for m in ["fitz","pypdf","PIL"]})']);print(exe,x.stdout.decode(),x.stderr.decode())
