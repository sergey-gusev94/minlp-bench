from pathlib import Path
import hashlib,json,re,subprocess,shutil,concurrent.futures
R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
groups={'introduction':list(range(12,15)),'final':list(range(409,414)),'development-status':list(range(438,442)),'OT02-owner-and-results':list(range(449,516)),'JC04-post-fixed-and-conditional':list(range(766,774))}
pages=(D/'full-readback.txt').read_text().split('\f');assert len(pages)==1428
for name,nums in groups.items():(D/(name+'.txt')).write_text('\n\n'.join(f'PHYSICAL PAGE {n}\n'+pages[n-1] for n in nums))
(D/'page-groups.json').write_text(json.dumps(groups,indent=2)+'\n')
files=['report/main.tex','report/main.pdf','report/README.md','report/chapters/introduction.tex','report/chapters/final.tex','report/chapters/development-status.tex','report/chapters/evidence/current-work-remaining.tex','report/chapters/nuclear-root-bounds.tex','report/chapters/shared-scalar-graphs.tex','report/chapters/evidence/ot02-results-41097288193-b883.tex','report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex','report/data/ot02-jc04-followup-integration-b883/ROOT-application.json','report/data/ot02-jc04-followup-integration-b883/README.md','report/data/ot02-jc04-followup-integration-b883/work-remaining.json']
(D/'initial-source-hashes.json').write_text(json.dumps({f:{'bytes':(R/f).stat().st_size,'sha256':sha(R/f)} for f in files},indent=2)+'\n')
compiler={}
for line in (R/'report/main.fls').read_text().splitlines():
 if not line.startswith('INPUT '):continue
 p=Path(line[6:]);p=(R/'report'/p).resolve() if not p.is_absolute() else p.resolve()
 if p.is_relative_to(R/'report') and p.is_file() and p.suffix in ['.tex','.txt','.json','.csv','.sty','.cls','.md','.png','.jpg','.pdf'] and p!=R/'report/main.pdf':compiler[p.relative_to(R).as_posix()]={'bytes':p.stat().st_size,'sha256':sha(p)}
(D/'initial-compiler-source-hashes.json').write_text(json.dumps(compiler,indent=2)+'\n')
# Metadata-only exact source, owner-prefix and existing twelve admission checks.
b=Path('/home/sgusev/work/minlp-theory-speed-20261030');o=json.loads((b/'report-ot02-results-proposal-41097288193-b883/application-manifest.json').read_bytes());j=json.loads((b/'report-jc04-post-fixed-proposal-b883/application-manifest.json').read_bytes())
assert sha(R/'report/chapters/evidence/ot02-results-41097288193-b883.tex')=='664ea4b4b8a20d9c178483aaad1fdc26a3292d17d007ad468f129eae68ec958d'
assert sha(R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex')=='d8a8df4ec744c8634075089c3d0e68eb7640e930e1e5a1f2e786cdc931a82f64'
assert sha(R/o['owner']['path'])==o['owner']['postimage']['sha256']
for x in j['files']:
 if x['action']=='append_existing_owner_at_eof':assert sha(R/x['path'])==x['sha256']
mapping=json.loads((R/'report/data/campaign-execution/topic-map.json').read_bytes());old=[]
for topic in mapping['topics']:
 if topic['id'] not in ['im02-onehot-transport-monge','jc04-shared-scalar-graphs']:continue
 names=[topic['chapter'],topic['theory'],topic['discussion']]
 for feature in topic['features']:names += [feature[k] for k in ['implementation','results','provenance']]
 for name in names:
  before=subprocess.check_output(['git','--no-optional-locks','-C',str(R),'show','b88359fc660a6f595e92334c5240b6a87ca0bff8:'+name]);assert (R/name).read_bytes()==before;old.append({'path':name,'sha256':sha(R/name)})
assert len(old)==12;(D/'twelve-admission-layer-check.json').write_text(json.dumps(old,indent=2)+'\n')
(D/'pages').mkdir();(D/'contacts').mkdir()
def render(item):
 name,nums=item
 command=['pdftoppm','-r','100','-f',str(nums[0]),'-l',str(nums[-1]),'-png',str(D/'initial-main.pdf'),str(D/'pages'/name)]
 p=subprocess.run(command,capture_output=True);(D/(name+'-render.stdout')).write_bytes(p.stdout);(D/(name+'-render.stderr')).write_bytes(p.stderr);assert p.returncode==0
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:list(pool.map(render,groups.items()))
from PIL import Image,ImageDraw
ordered=[]
for name,nums in groups.items():
 for n in nums:
  matches=list((D/'pages').glob(name+'-'+str(n).zfill(4)+'.png'));assert len(matches)==1,(name,n);ordered.append((n,matches[0]))
contactmap=[]
for k in range(0,len(ordered),4):
 entries=ordered[k:k+4];ims=[Image.open(p).convert('RGB') for n,p in entries];w=max(i.width for i in ims);h=max(i.height for i in ims);out=Image.new('RGB',(2*w,2*(h+28)), 'white');draw=ImageDraw.Draw(out)
 for i,((n,path),im) in enumerate(zip(entries,ims)):
  x=(i%2)*w;y=(i//2)*(h+28);draw.text((x+10,y+7),f'PHYSICAL PAGE {n}',fill='black');out.paste(im,(x,y+28))
 rel=f'contacts/contact-{k//4+1:02}.png';out.save(D/rel);contactmap.append({'path':rel,'pages':[n for n,p in entries]})
(D/'contacts-map.json').write_text(json.dumps(contactmap,indent=2)+'\n');print(json.dumps({'affected_pages':len(ordered),'contact_sheets':len(contactmap),'compiler_inputs':len(compiler),'groups':groups,'source_and_twelve_layers':'PASS'}))
