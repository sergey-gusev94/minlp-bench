from pathlib import Path
import hashlib,json,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'four-family-correction-integration-20261031';E=B/'four-family-correction-locator-delta-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
bad='report/data/four-family-correction-actual-integration-20261031/work-remaining.json';good=bad.removeprefix('report/');app=json.loads((D/'composed-application.json').read_text());ops={x['target']:x for x in app['operations']};records=[]
for f in ['report/README.md','report/chapters/evidence/current-work-remaining.tex']:
 p=R/f;assert h(p)==ops[f]['sha256'];s=p.read_text();assert s.count(bad)==1;pre=E/'preimages'/f;pre.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,pre);new=s.replace(bad,good);post=E/'postimages'/f;post.parent.mkdir(parents=True,exist_ok=True);post.write_text(new);records.append({'target':f,'before_bytes':p.stat().st_size,'before_sha256':h(p),'after_bytes':post.stat().st_size,'after_sha256':h(post),'source':str(post.relative_to(E))})
(E/'application.json').write_text(json.dumps({'scope':'Correct two report-root-relative locators only, no math/evidence/count/decision change','operations':records,'old_integration_frozen_unchanged':True,'review_scope_additions':[79,1432]},indent=2)+'\n')
for x in records:shutil.copy2(E/x['source'],R/x['target']);assert h(R/x['target'])==x['after_sha256']
print('APPLIED_TWO_RELATIVE_LOCATOR_CORRECTIONS')
