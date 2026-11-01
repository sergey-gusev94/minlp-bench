from reader import *
import re
pins=[(Q.parent/'TASK.md','dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2'),(B/'ROOT-next-publication-and-intake-20261101/COMMON.md','6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0'),(B/'ROOT-event-report-and-Discopt-boundary-intake-20261101/ROOT-event-report-application-adoption.json','db8ff2b2b640e5f6b043ef5155839c13e91d1835d95ae3e33708da804eeef7e1'),(B/'ROOT-event-report-and-Discopt-boundary-intake-20261101/report-check/receipt.json','150abb9e8ec42c23ea81f6dbee88880867c552c94480e0695c2e39be558030a5'),(P/'MANIFEST.json','1833219fd5cfe026e7facb5a2bf8efa1bd7088f1a61de3c8fbea73e398985b00'),(P/'seal.json','799d580790f2e8409757918228ec0d54e167064dc06c3d2abd65b089626db3a1'),(P/'application-map-final.json','a2dc1bf1a15bfe282989a468c7848365ad1ae7f78a4a5177931ae230eca295e2')]
result={'pins':[bound(p,{'sha256':h}) for p,h in pins]}
manifest=j(P/'MANIFEST.json')
result['proposal']=[bound(P/x['path'],x) for x in manifest['files']]
cust=j(P/'custody.json')
result['packets']=[]
for pk in cust['packets']:
 m=Path(pk['manifest']['path']); md=j(m)
 result['packets'].append({'name':pk['name'],'manifest':bound(m,pk['manifest']),'seal':bound(pk['seal']['path'],pk['seal']),'files':[bound(m.parent/x['path'],x) for x in md['files']]})
result['copies']=[{'original':bound(x['original']['path'],x['original']),'copy':bound(P/x['copy'],x['original'])} for x in cust['copies']]
for key in ['external_recovery_inventory','material_external_edges','immutable_sources']:
 result[key]=[]
 for x in cust[key]:
  result[key].append({'record':x})
  def scan(v):
   if isinstance(v,dict):
    if isinstance(v.get('path'),str) and v['path'].startswith('/') and 'sha256' in v and 'bytes' in v:
     result[key][-1].setdefault('verified',[]).append(bound(v['path'],v))
    for w in v.values():scan(w)
   elif isinstance(v,list):
    for w in v:scan(w)
  scan(x)
app=j(P/'application-map-final.json'); prep=j(Q/'bt11event-application-01/prepared.json'); applied=j(Q/'bt11event-application-01/applied.json')
result['application']=[]
for x in app['create_only_payloads']:
 t=Path(x['target']);rel=str(t.relative_to(R))
 result['application'].append({'target':str(t),'source':bound(P/x['source'],x),'live':bound(t,x),'retained_postimage':bound(Q/'bt11event-application-01/postimages'/rel,x),'prepared_absence':prep[rel]['before'] is None,'prepared_postimage':prep[rel]['after'],'applied_sha':applied[rel],'all_ancestors_real_directories':all(a.is_dir() and not a.is_symlink() for a in t.parents),'HEAD_absence':None})
p=run('initial-R-head',['git','rev-parse','HEAD']);result['HEAD']=p.stdout.decode().strip()
tree=run('initial-R-head-tree',['git','ls-tree','-r','-z','HEAD']).stdout
tracked={x.split(b'\t',1)[1].decode() for x in tree.split(b'\0') if x}
for x in result['application']:x['HEAD_absence']=str(Path(x['target']).relative_to(R)) not in tracked
run('initial-R-status',['git','status','--porcelain=v1','-z','--untracked-files=all'])
run('initial-R-index',['git','diff','--cached','--name-only','-z'])
for n,a in [('H-head',['git','rev-parse','HEAD']),('H-status',['git','status','--porcelain=v1','-z','--untracked-files=all']),('H-index',['git','diff','--cached','--name-only','-z'])]:run('initial-'+n,a,H)
subject=j(Q/'bt11event-actual-review-subject-01.json');dump('subject-initial.json',subject)
result['subject']=[bound(R/n,x) for n,x in subject['files'].items()]
owned=j(Q/'bt11event-owned-with-build.json');result['owned_equals_subject']=set(owned)==set(subject['files'])
protected=j('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
result['protected476']=[bound(R/n,{'sha256':h}) for n,h in protected['files'].items()]
result['science2']=[bound(x['path'],x) for x in j(P/'old-science-guards.json')]
main=read(R/'report/main.tex'); before=read(Q/'bt11event-report-edit-01/preimages/report/main.tex'); after=read(Q/'bt11event-report-edit-01/postimages/report/main.tex')
line=app['edit']['insert_exact_utf8_line_before'].encode(); anchor=app['edit']['anchor_line_exact'].encode()
result['main_edit']={'exact_one_insert':main==after==before.replace(anchor,line+anchor),'anchor_count':before.count(anchor),'new_include_count':main.count(line),'all_other_bytes_preserved':main.replace(line,b'')==before}
stable=j(Q/'bt11event-report-edit-01/stable-current-active-files.json');result['unchanged_active']=[bound(R/n,x) for n,x in stable.items()]
build=Q/'final-main-build-08';source=j(build/'source-bindings.json');result['build_source']=[bound(R/n,x) for n,x in source.items()]
result['build_main_equals_live']=read(build/'main-source.tex')==main
result['build_passes']=[]
previous=None
for i in range(1,4):
 d=build/f'pass-{i:02d}';state=j(d/'retained-input-state.json')
 chain=[]
 for n,h in state.items():chain.append(bound(previous/n,{'sha256':h}))
 logs={}
 for f in sorted(d.rglob('*')):
  if f.is_file():
   b=read(f)
   if f.name=='main.log':logs={'output_lines':[l for l in b.decode(errors='replace').splitlines() if re.search(r'Output written|Warning|Overfull|Underfull|Missing character|^!',l)],'fatal':b'Fatal error' in b}
 result['build_passes'].append({'pass':i,'transported_input_count':len(state),'chain':chain,'logs':logs,'pdf':bound(d/'main.pdf',{})})
 previous=d
dump('authentication.json',result)
def bad(v):
 if isinstance(v,dict):
  if v.get('match') is False:return 1
  return sum(bad(x) for x in v.values())
 if isinstance(v,list):return sum(bad(x) for x in v)
 return 0
print(json.dumps({'bound_hash_failures':bad(result),'proposal':len(result['proposal']),'packets':[len(x['files']) for x in result['packets']],'application_files':len(result['application']),'application_bytes':sum(x['live']['bytes'] for x in result['application']),'protected':len(result['protected476']),'stable':len(result['unchanged_active']),'build_sources':len(result['build_source']),'main':result['main_edit'],'HEAD':result['HEAD']},indent=2))
