import sys,os,json,pathlib,hashlib,subprocess,datetime,re
out=pathlib.Path.cwd(); log=out/'reader-005'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}))
a=json.loads((out.parent/'ROOT-BT11-contract-adoption.json').read_bytes())
ds=[a['accepted_documents'][-1],a['independent_reviews'][0]['review']]
for d in ds:
 b=pathlib.Path(d['path']).read_bytes(); assert len(b)==d['bytes'] and hashlib.sha256(b).hexdigest()==d['sha256']; print('\nDOCUMENT '+d['path']+'\n'+b.decode())
b=(out.parent/'ROOT-named-source-bindings.json').read_bytes(); assert hashlib.sha256(b).hexdigest()=='064ffc3213d43dcde440b94303bb2bef1a6e8030b610e3e606102bb44d1e655f'
m=json.loads(b); assert len(m['files'])==18
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}; env['GIT_OPTIONAL_LOCKS']='0'
(log/'input.json').write_text(json.dumps({'documents':ds,'source_authority':m},indent=2)); src=out/'sources'; src.mkdir(); pins=[]
for i,d in enumerate(m['files']):
 argv=['git','-C',m['repository_read_only'],'cat-file','blob',m['revision']+':'+d['source_path']]
 p=subprocess.run(argv,env=env,capture_output=True); base=log/str(i+1); base.mkdir()
 (base/'argv.json').write_text(json.dumps(argv)); (base/'stdout.bin').write_bytes(p.stdout); (base/'stderr.bin').write_bytes(p.stderr); (base/'status.json').write_text(json.dumps(p.returncode))
 assert p.returncode==0
 data=p.stdout; sha=hashlib.sha256(data).hexdigest(); blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
 assert len(data)==d['bytes'] and sha==d['sha256'] and blob==d['blob']
 (src/pathlib.Path(d['source_path']).name).write_bytes(data)
 pins.append({**d,'verified':True})
(out/'source-bindings.json').write_text(json.dumps({'revision':m['revision'],'repository_read_only':m['repository_read_only'],'files':pins},indent=2))
print('\nAll 18 named immutable sources verified by full size/SHA256/Git-blob identity. Copies are DATA ONLY.')
