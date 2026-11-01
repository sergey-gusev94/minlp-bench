import pathlib,json
O=pathlib.Path.cwd();print((O/'receipt-start.json').read_text());print('streams initial',[x.name for x in (O/'streams').iterdir() if 'initial' in x.name]);print('first reuse',json.dumps(json.loads((O/'exact-prior-review-reuse-map.json').read_text())[0],indent=2)[:1800]);print('Rstatus first',(O/'streams/initial-R-status.stdout').read_bytes()[:400]);print('bootstrap limits',(O/'bootstrap-limits.md').read_text());print('own failing statuses')
for a in sorted(O.glob('attempt-*')):
 p=a/'return.json'
 if p.exists() and json.loads(p.read_text())['returncode']:
  print(a.name,p.read_text().strip(),(a/'stderr.txt').read_text().splitlines()[-1:])
