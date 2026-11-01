"""Fresh final read-only bindings and focused PDF/link checks."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pypdf import PdfReader

O=Path(__file__).parent
P=O.parent
F=P.parents[2]
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=R/'report/data/private-potts-elimination-accepted-41282093488-20261101'
Q=F/'delegated/potts-elimination-accepted-private-report'
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
env.update(GIT_OPTIONAL_LOCKS='0',PYTHONDONTWRITEBYTECODE='1')
bindings={}
def sha(data):return hashlib.sha256(data).hexdigest()
def read(p):
    p=Path(p);data=p.read_bytes();bindings[str(p)]={'path':str(p),'bytes':len(data),'sha256':sha(data)};return data
def load(p):return json.loads(read(p))
def out(name,j):
    with (O/name).open('x') as h:h.write(json.dumps(j,indent=2)+'\n')
def command(name,args,cwd=R):
    d=O/name;d.mkdir();out(name+'/command.json',{'argv':args,'cwd':str(cwd),'environment':'inherited GIT_* stripped; GIT_OPTIONAL_LOCKS=0; PYTHONDONTWRITEBYTECODE=1'})
    c=subprocess.run(args,cwd=cwd,env=env,capture_output=True)
    (d/'stdout').write_bytes(c.stdout);(d/'stderr').write_bytes(c.stderr);out(name+'/result.json',{'exit_code':c.returncode});return c

# Bind all exact task, authority, current-review, custody, preview and command inputs.
for p in [P.parent/'TASK.md',F/'ROOT-next-publication-and-intake-20261101/COMMON.md',F/'ROOT-two-accepted-evidence-report-application-adoption.json',F/'ROOT-aggregate-evidence-report-application-adoption.json',Q/'HANDOFF.md',Q/'APPLICATION.json',Q/'GUARDED-APPLICATION.md',Q/'BRIEF.md',Q/'CURRENT-REVIEW.md',Q/'EVIDENCE-INDEX.md',Q/'receipt.json',Q/'ready.json',Q/'MANIFEST.json',Q/'SEAL.json',F/'delegated/DATA-potts-elimination-b/review-current.md',F/'delegated/DATA-potts-elimination-b/review.md',F/'delegated/DATA-potts-elimination-b/HANDOFF-current.md',F/'delegated/DATA-potts-elimination-a/review.md',F/'ROOT-path-potts-DATA-decisions/ROOT-potts-elimination-decision.json',P/'potts-owned.json',P/'potts-author-inspection.json',P/'potts-original-input-audit.json']:
    read(p)
for sub in ['potts-application-01','potts-semantic-01','potts-integration-preview-01']:
    for p in (P/sub).rglob('*'):
        if p.is_file():read(p)
for p in (P/'commands/potts-integration-preview-01-pdflatex').iterdir():
    if p.is_file():read(p)
expected_authority={str(P.parent/'TASK.md'):'dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2',str(F/'ROOT-next-publication-and-intake-20261101/COMMON.md'):'6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0',str(F/'ROOT-two-accepted-evidence-report-application-adoption.json'):'b49969a00ab27bad5089c723c18503fadb9b17ff6a3447754397c30938ed1a29',str(F/'ROOT-aggregate-evidence-report-application-adoption.json'):'7273c9a331afa3ceb6172bd3ca194b8ea5718aeedc3028b367f8c4140301464e',str(Q/'MANIFEST.json'):'37f7cb3e18de1cbd214fe0a74097b60d5403733ba9a8344bdc084e046b331f49'}
out('authority-hash-checks.json',[{'path':p,'expected':v,'actual':bindings[p]['sha256'],'match':v==bindings[p]['sha256']} for p,v in expected_authority.items()])
seal=load(Q/'SEAL.json');out('private-seal-checks.json',[{'role':k,'match':sha(read(v['path']))==v['sha256']} for k,v in seal.items() if isinstance(v,dict) and set(['path','sha256'])<=v.keys()])
decision=load(F/'ROOT-path-potts-DATA-decisions/ROOT-potts-elimination-decision.json')
out('current-DATA-review-bindings.json',[{'role':str(i)+':'+k,'path':v['path'],'match':sha(read(v['path']))==v['sha256']} for i,r in enumerate(decision['data_reviews']) for k,v in r.items() if isinstance(v,dict) and 'sha256' in v])
copies=[]
for name in ['ROOT-potts-elimination-decision.json','ROOT-two-accepted-evidence-report-application-adoption.json','ROOT-grid-receipt-retention-disposition.json','ROOT-final-six-test-and-retention-disposition.json']:
    p=R/'report/data/potts-publication-20261101'/name;origin=F/'ROOT-path-potts-DATA-decisions'/name if name=='ROOT-potts-elimination-decision.json' else F/name
    copies.append({'path':str(p),'origin':str(origin),'exact':read(p)==read(origin)})
out('authority-copy-checks.json',copies)

original=PdfReader(D/'component-original.pdf');preview=PdfReader(P/'potts-integration-preview-01/wrapper.pdf')
structure=load(O/'pdf-structure.json');pages=[]
ot=(O/'original.txt').read_text().split('\f');pt=(O/'preview.txt').read_text().split('\f')
for i,p in enumerate(original.pages):
    q=preview.pages[i];form=list(q['/Resources']['/XObject'].values())[0].get_object()
    pages.append({'page':i+1,'original_stream_exact':sha(p.get_contents().get_data())==sha(form.get_data()),'text_exact':ot[i]==pt[i],'geometry_exact':list(p.mediabox)==list(q.mediabox) and list(p.cropbox)==list(q.cropbox) and p.user_unit==q.user_unit==1 and p.rotation==q.rotation==0,'identity_form_matrix':list(form.get('/Matrix',[1,0,0,1,0,0]))==[1,0,0,1,0,0],'page_stream':q.get_contents().get_data().decode('latin1')})
out('twelve-page-preservation.json',pages)
out('pdf-links-and-destinations.json',{'original_standalone_links':[{str(k):str(v) for k,v in a.get_object().get('/A',{}).items()} for p in original.pages for a in p.get('/Annots',[])],'preview_page13_links':structure['pages'][12]['links'],'preview_page14_links':structure['pages'][13]['links'],'preview_named_destinations':list(preview.named_destinations),'preview_total_pages':len(preview.pages)})
root=ET.fromstring((O/'advice-bbox.html').read_bytes()); ns={'x':'http://www.w3.org/1999/xhtml'};bb=[]
for i,p in enumerate(root.findall('.//x:page',ns)):
    words=p.findall('.//x:word',ns);w=float(p.attrib['width']);h=float(p.attrib['height']);bad=[x.text for x in words if float(x.attrib['xMin'])<0 or float(x.attrib['yMin'])<0 or float(x.attrib['xMax'])>w or float(x.attrib['yMax'])>h]
    bb.append({'page':i+13,'words':len(words),'outside_page':bad,'extent':[min(float(x.attrib['xMin']) for x in words),min(float(x.attrib['yMin']) for x in words),max(float(x.attrib['xMax']) for x in words),max(float(x.attrib['yMax']) for x in words)]})
out('advice-bbox-checks.json',bb)
index=R/'report/data/potts-publication-20261101/INDEX.md';text=read(index).decode();links=[]
for label,target in re.findall(r'\[([^]]*)\]\(([^)]+)\)',text):
    if target.startswith('http'):links.append({'label':label,'target':target,'network_not_checked':True});continue
    path=Path(target) if target.startswith('/') else index.parent/target
    links.append({'label':label,'target':target,'resolved':str(path.resolve()),'exists':path.exists(),'sha256':sha(read(path)) if path.is_file() else None,'local_external':target.startswith('/')})
out('INDEX-link-checks.json',links)
owned=load(P/'potts-owned.json');headlist=command('HEAD-tree-owned',['git','ls-tree','-r','--name-only','HEAD','--',*owned]).stdout.decode().splitlines()
out('create-only-and-path-checks.json',{'owned_paths_absent_from_HEAD_except_main':headlist==['report/main.tex'],'HEAD_members':headlist,'canonical_relative_paths':all(not Path(x).is_absolute() and '..' not in Path(x).parts and str(Path(x))==x for x in owned),'symlink_components':[str(x) for rel in owned for x in [R/rel,*(R/rel).parents] if x.is_symlink()]})
for rel in ['report/tools/source_history.py','report/tools/measured_extension.py','report/tools/check_topic_report.py','report/data/source-history/revisions.json','report/data/source-history/baseline-events.json','report/data/measured-topic-extension/tranche.json','report/data/campaign-execution/topic-map.json','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-decisions/measured-decisions.json','report/decisions.csv']:
    data=read(R/rel);c=command('HEAD-metadata-'+str(len(bindings)),['git','show','HEAD:'+rel]);assert c.returncode==0
    bindings[str(R/rel)]['matches_HEAD']=c.stdout==data
code="from pathlib import Path;import sys,json;sys.path.insert(0,str(Path('report/tools').resolve()));from measured_extension import load_campaign;c=load_campaign(Path('report').resolve());print(json.dumps({'matrix':len(c['matrix']),'ledger':len(c['ledger']),'current_sources':len(c['current_sources']),'baseline_events':c['baseline_events'],'Potts_new_run_admitted':any(str(x['run'])=='41282093488' for x in c['matrix']),'current_source_type':type(c['current_sources']).__name__},indent=2))"
command('current-loader-counts',['python','-B','-c',code])
command('historical-main-pdfinfo',['pdfinfo',str(R/'report/main.pdf')]);read(R/'report/main.pdf')
pre=load('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json');exact=[str(p) for p,h in pre['files'].items() if sha(read(R/p))==h]
staged=command('exit-R-index',['git','diff','--cached','--name-only','-z']).stdout.decode().split('\0')
h=Path('/home/sgusev/repo/minlp-bench');hh=command('exit-H-head',['git','rev-parse','HEAD'],h);hs=command('exit-H-status',['git','status','--porcelain=v1','--untracked-files=all'],h)
prior=load(O/'input-bindings-entry.json');affected={str(R/p) for p in owned}|{str(P/'potts-integration-preview-01/wrapper.pdf'),str(R/'report/preamble/ot05-calibration.tex')}
changed=[]
for e in prior:
    if e['path'] in affected:
        now=read(e['path']);
        if sha(now)!=e['sha256']:changed.append({'before':e,'actual_sha256':sha(now)})
out('exit-guards.json',{'protected_exact':len(exact),'protected_total':len(pre['files']),'staged_originals':sorted(set(staged)&pre['files'].keys()),'H_head':hh.stdout.decode().strip(),'H_status':hs.stdout.decode(),'affected_inputs_changed_during_review':changed,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
out('input-bindings-finish.json',list(bindings.values()))
