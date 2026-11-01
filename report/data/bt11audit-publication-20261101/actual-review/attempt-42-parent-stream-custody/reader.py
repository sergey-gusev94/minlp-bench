import pathlib,json,hashlib,re
O=pathlib.Path.cwd();P=O.parent;cmd=P/'commands';records=[];summaries=[]
for d in sorted(cmd.iterdir()):
 if not ('final-main-07-' in d.name or 'bt11audit' in d.name):continue
 assert d.is_dir() and not d.is_symlink();items=[]
 for p in sorted(d.rglob('*')):
  if not p.is_file():continue
  assert not p.is_symlink();b=p.read_bytes();r={'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()};records.append(r);items.append(p.name)
  if p.name in ['status.json','return.json','command.json']:
   j=json.loads(b);summaries.append({'directory':d.name,'record':p.name,'value':j})
 print(d.name,items)
(O/'parent-command-input-map.json').write_text(json.dumps({'files':records,'command_and_status':summaries,'execution':'No saved program or loader invoked. All read as retained data.'},indent=2)+'\n')
print('retained stream files authenticated',len(records))
for d in [cmd/'bt11audit-loader-before',cmd/'bt11audit-loader-after']:
 print(d.name,[(p.name,p.stat().st_size) for p in d.iterdir()]);
for p in sorted(cmd/'bt11audit-loader-before' / x.name for x in (cmd/'bt11audit-loader-before').iterdir() if x.name.endswith('.json')):
 if p.name!='command.json':print('loader record excerpt',p.name,p.read_text()[:700])
