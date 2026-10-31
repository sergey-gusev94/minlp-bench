from pathlib import Path
import hashlib,json,re,subprocess

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'bt11-dc02-integration-20261031'
O=B/'bt11-dc02-actual-review-20261031'
P=B/'bt11-dc02-preparation-preservation-20261031'
checks=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ck(name,ok):
    checks.append({'check':name,'pass':bool(ok)})
    assert ok,name
def save(name,x):(O/name).write_text(json.dumps(x,indent=2)+'\n')

binding=json.loads((O/'ROOT-actual-input-binding.json').read_text())
ck('same frozen actual binding',sha(D/'actual-input-binding.json')==sha(O/'ROOT-actual-input-binding.json'))
for p,x in binding['source_inputs'].items():ck('exit source '+p,sha(R/p)==x['sha256'])
for x in json.loads((O/'ROOT-composed-application.json').read_text())['operations']:
    ck('exit postimage '+x['target'],sha(R/x['target'])==x['sha256'])
pdfhash='3bc76515288b2ea022cf3919f86076717d290cd1550cc2f7389009457621e1dd'
ck('exit frozen PDF',sha(D/'actual-report.pdf')==pdfhash==sha(R/'report/main.pdf'))

dest={}
for line in (O/'destinations.txt').read_text().splitlines():
    m=re.match(r'^\s*(\d+) .* "([^"]+)"$',line)
    if m:dest[m[2]]=int(m[1])
anchors=[]
for family in ['BT11','DC02']:
    p=R/'report/chapters'/('bt11-dc02-'+family.lower()+'.aux')
    (O/('actual-'+family.lower()+'.aux')).write_bytes(p.read_bytes())
    for line in p.read_text().splitlines():
        m=re.match(r'^\\newlabel\{('+family+r':[^}]+)\}\{\{[^}]*\}\{(\d+)\}.*\{(section\*\.\d+)\}\{\}\}$',line)
        if not m:continue
        name,printed,section=m[1],int(m[2]),m[3]
        physical=printed+13
        ck('ordinary label/TOC target '+name,dest[section]==physical)
        ck('custom alias exists '+name,name in dest)
        anchors.append({'name':name,'printed_heading_page':printed,'physical_heading_page':physical,'ordinary_label_and_TOC_destination':section,'ordinary_destination_page':dest[section],'custom_alias_destination_page':dest[name],'custom_alias_on_previous_page':dest[name]!=physical})
ck('all 23 local label/anchor mappings',len(anchors)==23)
ck('13 BT11 labels',sum(x['name'].startswith('BT11:') for x in anchors)==13)
ck('10 DC02 labels',sum(x['name'].startswith('DC02:') for x in anchors)==10)
ck('four custom-only previous-page aliases',sum(x['custom_alias_on_previous_page'] for x in anchors)==4)
for name,page in [('chapter.67',1211),('chapter.68',1221),('appendix.A',1230)]:ck('chapter boundary '+name,dest[name]==page)
ck('restored Appendix A numbered section','A.1' in (O/'pages/page-1230.txt').read_text())
save('anchor-mappings.json',anchors)

ready=json.loads((P/'ready.json').read_text());seal=json.loads((P/'SEAL.json').read_text())
for name,key in [('MANIFEST.json','manifest_sha256'),('APPLICATION-MANIFEST.json','application_manifest_sha256')]:
    ck('preparation '+name,sha(P/name)==ready[key]==seal[key])
ck('preparation seal',sha(P/'SEAL.json')==ready['seal_sha256'])
for name,key in [('inventory.json','inventory_sha256'),('storage-map.json','storage_map_sha256'),('reconstruction.json','reconstruction_sha256')]:ck('preparation '+name,sha(P/name)==seal[key])
for p,x in json.loads((P/'MANIFEST.json').read_text())['files'].items():ck('preparation original '+p,sha(P/p)==x['sha256'] and (P/p).stat().st_size==x['bytes'])
app=json.loads((P/'APPLICATION-MANIFEST.json').read_text())
for x in app['operations']:ck('applied preparation '+x['target'],sha(R/x['target'])==x['sha256'] and (R/x['target']).stat().st_size==x['bytes'])
for name,target in app['controls_copied_separately'].items():ck('applied preparation control '+name,sha(R/target)==sha(P/name))
storage=json.loads((P/'storage-map.json').read_text());seen={}
for logical,x in storage['files'].items():
    p=R/x['target']
    if x['target'] not in seen:seen[x['target']]=(sha(p),p.stat().st_size)
    ck('published recovery bytes '+logical,seen[x['target']]==(x['sha256'],x['bytes']))
ck('3532 logical preparation originals',len(storage['files'])==3532)
ck('447 distinct preparation storage targets',len(seen)==447)
save('preparation-binding.json',{'controls_sha256':{n:sha(P/n) for n in ['ready.json','SEAL.json','MANIFEST.json','APPLICATION-MANIFEST.json','inventory.json','storage-map.json','reconstruction.json','ROOT-APPLY.md']},'logical_originals':len(storage['files']),'distinct_published_storage_targets':len(seen),'new_unique_objects':storage['new_unique_objects'],'reused_immutable_files':storage['existing_unique_files'],'complete_fresh_reconstruction_reperformed':False,'scope':'Fresh control, application and all published byte/size mappings; existing reconstruction receipt supplies portable mode/mtime/path scope. No stored recovery program executed.'})

protected=json.loads((B/'preserved-worktree.json').read_text())['files']
staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,h in protected.items():ck('exit protected exact UNSTAGED '+n,sha(R/n)==h and n not in staged)
ck('476 protected',len(protected)==476)
save('supplemental-checks.json',checks)
print(json.dumps({'status':'PASS','checks':len(checks),'anchors':len(anchors),'preparation_logical_originals':len(storage['files']),'protected':len(protected),'PDF_sha256':pdfhash}))
