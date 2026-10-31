import datetime,hashlib,json,pathlib,sys
p=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/face-first-protected-box')
m=p/'content-manifest.json';files=json.loads(m.read_text())['files'];entries=[]
sha=lambda b:hashlib.sha256(b).hexdigest()
for e in files:
 b=(p/e['path']).read_bytes();entries.append({'path':e['path'],'sha256':sha(b),'bytes':len(b),'ok':sha(b)==e['sha256'] and len(b)==e['bytes']})
r={'timestamp':datetime.datetime.now(datetime.timezone.utc).isoformat(),'manifest_sha256':sha(m.read_bytes()),'report_sha256':sha((p/'report.tex').read_bytes()),'entries':entries,'entry_count':len(entries),'mismatches':[e['path'] for e in entries if not e['ok']]}
assert r['manifest_sha256']=='3daf0935ed61f359da940652682c12940bb856bf5d4443170855277b8102087d'
assert r['report_sha256']=='8b16acfc141956d12bffe0bfaa5ca369fd77f6c75f9efbfe0eef231aabd23e19'
assert len(entries)==124 and not r['mismatches']
(p/'reviews/a-r2/final-verification.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps({k:v for k,v in r.items() if k!='entries'},indent=2))
