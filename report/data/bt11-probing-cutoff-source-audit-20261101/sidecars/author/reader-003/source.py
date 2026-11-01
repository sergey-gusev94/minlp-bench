import os,sys,json,pathlib,hashlib,subprocess,datetime
out=pathlib.Path.cwd(); log=out/'reader-003'; log.mkdir()
(log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}))
prior=json.loads((out/'protected-before.json').read_bytes())
print(json.dumps({k:v for k,v in prior.items() if k!='checks'},indent=2))
a=json.loads((out.parent/'ROOT-BT11-contract-adoption.json').read_bytes()); inputs=a['accepted_documents']
(log/'input.json').write_text(json.dumps(inputs,indent=2))
for d in inputs[:1]:
 p=pathlib.Path(d['path']); b=p.read_bytes(); assert len(b)==d['bytes'] and hashlib.sha256(b).hexdigest()==d['sha256']; print('\nDOCUMENT '+str(p)+'\n'+b.decode())
(out/'bootstrap-failure.json').write_text(json.dumps({'attempt':'reader-002','body_completed':True,'wrapper_exit_code':1,'stderr':"AttributeError: 'dict' object has no attribute 'getvalue'",'cause':'exec used wrapper globals; stdout buffer replaced by reader local; source and subprocess log retained; protected-before.json retained; DEVELOPMENT will be read again with isolated namespace','initial_task_read':{'sha256':'c9087e69b47ba10724634b21b790a4a895eecb756e5b1a2d1d1132c4391253d8','commands':['sha256sum TASK.md absolute path','cat TASK.md absolute path'],'returncodes':[0,0]}},indent=2))
