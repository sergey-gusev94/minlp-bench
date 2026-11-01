import sys,json,pathlib,hashlib,datetime
out=pathlib.Path.cwd(); log=out/'reader-004'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}))
a=json.loads((out.parent/'ROOT-BT11-contract-adoption.json').read_bytes())
ds=a['accepted_documents'][1:]+[x['review'] for x in a['independent_reviews']]
(log/'input.json').write_text(json.dumps(ds,indent=2))
for d in ds:
 p=pathlib.Path(d['path']); b=p.read_bytes(); assert len(b)==d['bytes'] and hashlib.sha256(b).hexdigest()==d['sha256']; print('\nDOCUMENT '+str(p)+'\n'+b.decode())
