from pathlib import Path
from PIL import Image, ImageChops
from pypdf import PdfReader
import json,hashlib,subprocess,os,sys
O=Path(__file__).parent;P=O.parent;F=P.parents[2]
R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=R/'report/data/scip-quadratic-path-cuts-b4-accepted-41281921456'
Q=F/'delegated/quadratic-path-cuts-accepted-private-report'
inputs={};res={};objections=[]
def read(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)};return b
def js(n,v):
 with (O/n).open('x') as h:json.dump(v,h,indent=2);h.write('\n')
def run(n,args):
 env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
 p=subprocess.run(args,capture_output=True,env=env)
 for x,b in [('stdout',p.stdout),('stderr',p.stderr)]:
  with (O/(n+'.'+x)).open('xb') as h:h.write(b)
 js(n+'.command.json',{'args':args,'exit_code':p.returncode});return p
for name,pdf,first,last in [('imported',P/'path-integration-preview-01/wrapper.pdf',3,12),('original',D/'intake/attempt-013-report-build/chapter.pdf',1,10)]:
 target=O/(name+'-raster-01');target.mkdir();read(pdf)
 p=run(name+'-raster',['pdftoppm','-f',str(first),'-l',str(last),'-r','72','-png',str(pdf),str(target/'page')])
 if p.returncode:objections.append(name+' raster command failed')
a=sorted((O/'imported-raster-01').glob('page-*.png'));b=sorted((O/'original-raster-01').glob('page-*.png'),key=lambda p:int(p.stem.split('-')[-1]));rows=[]
for i,(pa,pb) in enumerate(zip(a,b),1):
 ia=Image.open(pa).convert('RGB');ib=Image.open(pb).convert('RGB');same=ia.size==ib.size and ImageChops.difference(ia,ib).getbbox() is None
 if not same:objections.append('original raster mismatch '+str(i))
 rows.append({'source_page':i,'preview_page':i+2,'size':list(ia.size),'pixels_exact':same,'preview_png_sha256':hashlib.sha256(read(pa)).hexdigest(),'original_png_sha256':hashlib.sha256(read(pb)).hexdigest()})
if len(a)!=10 or len(b)!=10:objections.append('raster page count')
res['all_ten_original_rasters']=rows
# Read the complete original review reports to reuse their explicitly bounded scientific and visual coverage.
reviews=[]
for p in [D/'reviews/A/review.md',D/'reviews/B/attempt-008-review/review.md']:
 text=read(p).decode();reviews.append({'path':str(p),'bytes':len(text.encode()),'lines':len(text.splitlines()),'PASS_mentions':text.count('PASS'),'coverage_reused':'Complete SOURCE/DATA/math/original ten-page scientific and personal visual review; no new vote.'})
res['reused_reviews']=reviews
# Inventory already accepted adverse table, without deriving any scientific quantity again.
p=D/'intake/attempt-009-calculation/tables/quality-adverse-union.jsonl';lines=read(p).decode().splitlines();records=[json.loads(x) for x in lines]
res['adverse_table']={'path':str(p),'retained_nonempty_lines':len(lines),'sample_keys':list(records[0]),'radar_records':[x for x in records if 'radar-2000-10-a-6_lat_7' in json.dumps(x)]}
if len(lines)!=93 or len(res['adverse_table']['radar_records'])!=1:objections.append('adverse evidence table inventory')
# Preserve and bind the real inherited failure; it must never be called a whole-check PASS.
for n in ['command.json','result.json','stdout','stderr']:read(P/'current-whole-check-01'/n)
res['inherited_whole_check']={'exit_code':json.loads(read(P/'current-whole-check-01/result.json'))['exit_code'],'failure':read(P/'current-whole-check-01/stderr').decode()}
# Current parent-preview warnings are retained, and the fresh compile gives separate current evidence.
for path in [P/'path-integration-preview-01/wrapper.log',O/'fresh-build-01/wrapper.log']:
 t=read(path).decode(errors='replace');res[str(path)]={'warning_lines':[x for x in t.splitlines() if any(s in x for s in ['Warning','Overfull','Underfull'])]}
res['objections']=objections;js('supplement-results.json',res);js('supplement-input-bindings.json',inputs)
print(json.dumps({'objections':objections,'raster_pages':len(rows),'all_pixels_exact':all(x['pixels_exact'] for x in rows),'adverse_table_lines':len(lines),'inherited_check_exit_code':res['inherited_whole_check']['exit_code']},indent=2))
