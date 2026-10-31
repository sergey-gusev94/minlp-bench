from pathlib import Path
import collections,copy,hashlib,json,os,re,stat,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=B/'bt06-bt09-actual-review-20261031';D=B/'bt06-bt09-actual-integration-20261031';P1=B/'report-bt06-proposal-20261031';P2=B/'report-bt09-proposal-20261031';HEAD='bd86f6e62bcc374a7a3f6c33f24bd8ffdd8f2a6b'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def ck(ok,label,detail=None):
 checks.append({'label':label,'ok':bool(ok),'detail':detail});assert ok,(label,detail)
def dump(name,x):(O/name).write_text(json.dumps(x,indent=2)+'\n')
app=json.loads((D/'application.json').read_text());ck(app['antecedent']==HEAD,'application antecedent')
for x in app['changes']:
 old=subprocess.check_output(['git','-C',str(R),'show',HEAD+':'+x['path']]);ck(hashlib.sha256(old).hexdigest()==x['before_sha256'],'guarded exact preimage',x['path']);ck(h(R/x['path'])==x['after_sha256'],'actual changed postimage',x['path'])
for x in app['new_files']:ck(h(R/x['path'])==x['sha256'] and (R/x['path']).stat().st_size==x['bytes'],'actual new postimage',x['path'])
ck(len(app['changes'])==6 and len(app['new_files'])==346,'application counts')
main=(R/'report/main.tex').read_text();oldmain=subprocess.check_output(['git','-C',str(R),'show',HEAD+':report/main.tex']).decode();ins='\\include{chapters/bt06-affine-forest-backend}\n\\include{chapters/bt09-series-parallel-flow-endpoints}\n\n'
ck(main==oldmain.replace('\\appendix\n',ins+'\\appendix\n'),'only two composed includes before appendix')
oldctx=subprocess.check_output(['git','-C',str(R),'show',HEAD+':report/chapters/evidence/root-adoption-context-20261031.tex']);ctx=(R/'report/chapters/evidence/root-adoption-context-20261031.tex').read_bytes();ck(ctx==oldctx+b'\n\\input{chapters/evidence/root-bt06-bt09-adoption-20261031}\n','Root context old exact prefix')
# Independently reverse each scientific normalization.
orig=(B/'theory/affine-forest-backend/report-ready.tex').read_text();start=orig.index('\\maketitle\n')+len('\\maketitle\n');end=orig.rindex('\\end{document}');body=orig[start:end]
norm=json.loads((P1/'audit/normalization.json').read_text());actual=(R/'report/chapters/evidence/bt06-affine-forest-body.tex').read_text()
for label in norm['original_labels']:body=body.replace('\\hypertarget{'+label+'}', '\\hypertarget{bt06-'+label+'}').replace('\\label{'+label+'}', '\\label{bt06-'+label+'}')
ck(body==actual,'BT06 exact normalization',{'original_labels':len(norm['original_labels']),'actual_bytes':len(actual.encode())})
norm9=json.loads((P2/'ops/normalization.json').read_text());orig9=(B/'theory/series-parallel-flow-endpoints/report-ready.tex').read_bytes();actual9=(R/'report/chapters/evidence/bt09-series-parallel-flow-body.tex').read_bytes();ck(orig9[norm9['removed_standalone_prefix_bytes']:len(orig9)-norm9['removed_suffix_bytes']]==actual9,'BT09 exact full scientific body',len(actual9))
# Check true physical file/dir metadata scopes, not Git's path-only representation.
for stem,index,kindkey in [('bt06-affine-forest-backend','transport-index.json','members'),('bt09-series-parallel-flow-endpoints','custody/original-inventory.json','records')]:
 base=R/'report/data'/stem;meta=json.loads((base/index).read_text());records=meta[kindkey];root=base/'packet' if stem.startswith('bt06') else base
 for rec in records:
  p=root/rec['path'];ck(p.exists(),'physical original entry exists',str(p.relative_to(R)))
  s=p.stat();mode=int(rec['mode'],8) if isinstance(rec['mode'],str) else rec['mode'];ck((stat.S_IMODE(s.st_mode),s.st_uid,s.st_gid,s.st_mtime_ns)==(mode,rec['uid'],rec['gid'],rec['mtime_ns']),'portable original metadata',str(p.relative_to(R)))
  if rec['kind']=='file':ck(p.is_file() and h(p)==rec['sha256'] and s.st_size==rec['bytes'],'physical original bytes',str(p.relative_to(R)))
  else:ck(p.is_dir(),'physical original directory',str(p.relative_to(R)))
  if 'xattrs' in rec:ck(not os.listxattr(p) and rec['xattrs']=={},'original empty xattrs',str(p.relative_to(R)))
 if stem.startswith('bt06'):
  expected={r['path'] for r in records};actualset={'.'}|{str(p.relative_to(root)) for p in root.rglob('*')};ck(expected==actualset,'BT06 exact physical entry set')
 else:
  expected={r['path'] for r in records};actualset=set()
  for label in ['packet','ROOT-intake','authority']:
   p=root/label;actualset.add(label);actualset|={str(q.relative_to(root)) for q in p.rglob('*')}
  ck(expected==actualset-{'authority'} and actualset-expected=={'authority'},'BT09 exact original subtree entry set; synthetic authority container separately recognized')
# Check new family classification is a version of the established45-object record.
oldpath='report/data/jc01-qualified-cancellation-integration-b4ca/work-remaining.json';old=json.loads((R/oldpath).read_text());new=json.loads((R/'report/data/bt06-bt09-actual-integration-20261031/work-remaining.json').read_text());fs=new['families'];ck(len(fs)==45 and len({f['family'] for f in fs})==45,'45 unique family IDs');ck([f['family'] for f in fs]==[f['family'] for f in old['families']],'family ID order preserved')
allowed={f['family']:copy.deepcopy(f) for f in old['families']}
for p,name in [(P1,'BT06'),(P2,'BT09')]:allowed[name]=json.loads((p/'guidance'/f'{name}-family-replacement.json').read_text())
allowed['JC01']['ports']['discopt']='accepted_measured_OFF';allowed['OT02']['ports']['scip']='accepted_measured_OFF'
for f in fs:
 ck(f==allowed[f['family']],'only intended family record changes',f['family'])
 for rec in [f.get('report_leaf')]+f.get('report_followups',[]):
  if rec:ck(h(R/rec['path'])==rec['sha256'],'current exact science leaf binding',rec['path'])
ck(sum(f['full_report_theory_packet'] for f in fs)==29,'29 integrated completed families')
for solver,desired in [('discopt',{'accepted_measured_OFF':4,'reviewed_family_without_accepted_measurement':25,'family_theory_source_packet_not_completed_here':16}),('scip',{'accepted_measured_OFF':3,'reviewed_family_without_accepted_measurement':26,'family_theory_source_packet_not_completed_here':16})]:
 c=dict(collections.Counter(f['ports'][solver] for f in fs));ck(c==desired,'derived disjoint port partition',{'solver':solver,'actual':c})
 ck(sum(c.values())==45,'per-solver45 slots',solver)
trpath=R/'report/data/measured-topic-extension/tranche.json';tr=json.loads(trpath.read_text());ck(new['accepted_first_admissions']==[a['feature'] for a in tr['admissions']],'seven admitted feature identities match current tranche')
ports=json.loads((D/'accepted-port-inputs.json').read_text());ck(h(trpath)==ports['tranche_sha256'],'bound current tranche')
for rec in ports['admissions']:
 acc=rec['acceptance'];ck(h(R/acc['path'])==acc['sha256'],'accepted exact normalization',rec['feature']);j=rec['original_judgment'];ck(h(R/j['path'])==j['sha256'],'accepted original Root judgment',rec['feature']);v=json.loads((R/j['path']).read_text())[j['field']];ck(v==j['value'] and v.upper()=='OFF','prior OFF judgment only',rec['feature'])
ck(new['counts']['completed_report_theory_packets']==29 and new['counts']['remaining_family_theory_source_packets']==16,'current theory counts')
ck(new['counts']['accepted_measured_ports']==7 and new['counts']['authorized_unmeasured_investigations']==0 and new['counts']['other_unmeasured_ports_in_reviewed_families']==51 and new['counts']['port_slots_in_remaining_families']==32,'current90-slot partition')
# Authenticate unchanged original source/metadata guards rather than re-review old science.
oldinputs=json.loads((R/'report/data/discopt-affine-observer-continuation-20261031/ROOT-controls/source-inputs.json').read_text());changed={x['path'] for x in app['changes']}
for n,v in oldinputs.items():
 if n not in changed:ck(h(R/n)==v['sha256'] and (R/n).stat().st_size==v['bytes'],'unchanged prior project input',n)
guards=json.loads((B/'report-discopt-native-followups-20261031/unchanged-authority-guards.json').read_text())['files']
for n,v in guards.items():
 if n!='report/main.tex':ck(h(R/n)==v['sha256'],'unchanged frozen authority',n)
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():ck(h(R/n)==v and n not in staged,'protected original exact UNSTAGED',n)
ck(subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD']).decode().strip()==HEAD,'HEAD stays antecedent')
dump('source-audit.json',{'status':'PASS','checks':checks,'summary':{'passed':len(checks),'new_files':len(app['new_files']),'changed_files':len(app['changes']),'old_project_inputs_unchanged':len([n for n in oldinputs if n not in changed]),'authority_guards_unchanged':37,'protected':len(pro)}})
print(json.dumps({'status':'PASS','checks':len(checks)}))
