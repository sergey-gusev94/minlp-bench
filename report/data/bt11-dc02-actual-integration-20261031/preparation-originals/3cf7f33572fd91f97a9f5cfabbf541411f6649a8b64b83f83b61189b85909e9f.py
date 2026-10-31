from pathlib import Path
from collections import Counter
import hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'report-bt11-dc02-proposal-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=B/'bt11-dc02-root-preflight-20261031/independent'
bt=P/'postimages/report/data/bt11-laminar-derivative-screening/packet';dc=P/'postimages/report/data/dc02-ordered-scalar-guard-network/packet'
checks=[]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
def entries(v):return v['files'] if isinstance(v,dict) else v
def auth(root,manifest,label):
    for x in entries(manifest):check(label+' '+x['path'],h(root/x['path'])==x['sha256'] and (root/x['path']).stat().st_size==x['bytes'])
bs=json.loads((bt/'seal.json').read_text());core=json.loads((bt/'core-manifest.json').read_text());check('BT11 core final',h(bt/'core-manifest.json')==bs['core_manifest_sha256']=='b454c8136be9385a957b7f48ebdc06321afd68e7d0cbb88b8b9a703fb6705983');auth(bt,core,'BT11 core');auth(bt,bs,'BT11 seal')
check('BT11 physical seal coverage',{x['path'] for x in bs['files']}|{'seal.json'}=={str(f.relative_to(bt)) for f in bt.rglob('*') if f.is_file()})
for side in ['A','B']:
    v=json.loads((bt/f'reviews/{side}/binding.json').read_text());check('BT11 final binding '+side,v['disposition']=='PASS' and v['core_manifest_sha256']==bs['core_manifest_sha256'] and h(bt/f'reviews/{side}/final.md')==v['review_sha256'] and v['coverage']==['T'+str(i) for i in range(10)])
ds=json.loads((dc/'seal.json').read_text());check('DC02 final content hash',h(dc/'content-manifest.json')==ds['content_manifest_sha256']=='4eb026fbc607781278438204bc79475fadf32a7d5fc4ee2adc1f9f6785263bdc');check('DC02 full manifest hash',h(dc/'packet-manifest.json')==ds['packet_manifest_sha256']);auth(dc,json.loads((dc/'content-manifest.json').read_text()),'DC02 content');auth(dc,json.loads((dc/'packet-manifest.json').read_text()),'DC02 full')
for side in ['A','B']:
    v=json.loads((dc/f'reviews/{side}/final-review.json').read_text());check('DC02 final binding '+side,v['status']=='PASS' and v['content_manifest_sha256']==ds['content_manifest_sha256'] and h(dc/f'reviews/{side}/final-review.json')==ds['reviews'][side]['json_sha256'] and h(dc/f'reviews/{side}/final-review.md')==ds['reviews'][side]['markdown_sha256'])
sourceblobs=0
for x in json.loads((bt/'inputs/origins.json').read_text()):
    f=bt/x['copy'];check('BT11 input receipt '+x['copy'],h(f)==x['sha256'] and f.stat().st_size==x['bytes'])
    if 'git_blob' in x:
        data=f.read_bytes();blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();check('BT11 Git blob '+x['copy'],blob==x['git_blob']==x['git_blob_recomputed']);sourceblobs+=1
for x in json.loads((dc/'inputs/source-index.json').read_text()):
    f=dc/x['path'];data=f.read_bytes();check('DC02 Git blob '+x['path'],hashlib.sha256(data).hexdigest()==x['sha256'] and len(data)==x['bytes'] and hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==x['blob']);sourceblobs+=1
plan=json.loads((P/'planning/UNAPPLIED-work-remaining.json').read_text())
for s,e in [('discopt',{'accepted_measured_OFF':4,'reviewed_family_without_accepted_measurement':28,'family_theory_source_packet_not_completed_here':13}),('scip',{'accepted_measured_OFF':3,'reviewed_family_without_accepted_measurement':29,'family_theory_source_packet_not_completed_here':13})]:check('independently derived category count '+s,dict(Counter(x['ports'][s] for x in plan['families']))==e)
for f in plan['families']:
    if f['family'] in ['BT11','DC02']:check('planning exact new leaf '+f['family'],h(P/'postimages'/f['report_leaf']['path'])==f['report_leaf']['sha256'] and f['full_report_theory_packet'])
g=json.loads((P/'guards/before.json').read_text());status=subprocess.check_output(['git','--no-optional-locks','-C',str(R),'status','--porcelain=v1','-z','--untracked-files=all']);check('exit expanded status unchanged',status.hex()==g['status_hex']);check('exit index unchanged',h(Path(g['index_path']))==g['index_sha256'])
(O/'supplemental-checks.json').write_text(json.dumps(checks,indent=2)+'\n');(O/'supplemental-summary.json').write_text(json.dumps({'status':'PASS','checks':len(checks),'authenticated_Git_blob_records':sourceblobs,'review_texts_read_complete':4,'new_whole_theory_SOURCE_DATA_or_visual_vote':False},indent=2)+'\n');print(json.dumps({'checks':len(checks),'authenticated_Git_blob_records':sourceblobs}))
