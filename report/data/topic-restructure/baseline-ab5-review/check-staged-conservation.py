from pathlib import Path
import subprocess,hashlib,json,csv,io,re
from datetime import datetime,timezone
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';Q=R/'data/topic-restructure/baseline-ab5-review'
def git(*a):return subprocess.check_output(['git',*a],cwd=W)
def h(b):return hashlib.sha256(b).hexdigest()
def blob(p):return git('show',':'+p)
parent=git('rev-parse','HEAD').decode().strip();assert parent=='a79f23482890cb6c80a208cb7649c466e760ff08'
old=git('show','HEAD:report/decisions.csv');new=blob('report/decisions.csv');assert new.startswith(old) and len(new)>len(old)
rows=list(csv.DictReader(io.StringIO(new.decode())));assert len(rows)==42 and rows[-1]['outcome']=='moved';assert '40771432260' in str(rows[-1]) and 'ab5d7f0d' in str(rows[-1]);assert new[len(old):].count(b'\n')==1
master='report/data/campaign-decisions/measured-decisions.json';assert blob(master)==git('show','HEAD:'+master)
src=json.loads(blob('report/data/campaign-execution/current-source-chapters.json'));methods=sorted({x[k] for x in src['features'] if x.get('document')=='main' for k in ['implementation','theory']});assert len(methods)==65
for p in methods:assert blob(p)==git('show','HEAD:'+p),p
assert blob('report/heuristics.pdf')==git('show','HEAD:report/heuristics.pdf')
sourcepaths=0
for x in src['features']:
 for k in ['chapter','implementation','theory','results','discussion','provenance']:
  if x.get(k) and x.get(k+'_sha256'):
   assert h(blob(x[k]))==x[k+'_sha256'],(x.get('feature'),k)
   sourcepaths+=1
for p,exp in json.loads((Q/'integration.json').read_text())['math_v2_source_bodies_unchanged'].items():assert h(blob('report/baselines/repairs/'+p))==exp,p
for base in ['report/data/scip-baseline-transition/comparison-40771432260','report/data/scip-baseline-transition/promoted-ab5-baseline','report/data/topic-restructure/baseline-ab5-review']:
 d=json.loads(blob(base+'/evidence-index.json'))
 for p,exp in d['sha256'].items():assert h(blob(base+'/'+p))==exp,p
assert h(blob('PROTOCOL.md'))=='a3d73df319f93039470da6e4779f6febbced9870b7d6deb570090186a18616f0'
assert h(blob('report/main.pdf'))=='36a21b76d8de604f8b5665581c24f494739ada4ce31921280bd8c6de1965efb2'
changed=git('diff','--cached','--name-only').decode().splitlines();assert not any('/declaration/' in x or '/scip-corrected-' in x or '/discopt-baseline-control-2/407718' in x for x in changed)
# Preserve the exact immutable exported CRLF, Markdown hard breaks and frozen source snapshots.
wc=subprocess.run(['git','diff','--cached','--check'],cwd=W,stdout=subprocess.PIPE,text=True).stdout
warnings=[]
for line in wc.splitlines():
 m=re.match(r'([^:]+):(\d+): (.+)',line)
 if m:warnings.append(m.groups())
allowed=[];unexpected=[]
for p,n,reason in warnings:
 b=blob(p)
 is_csv=p.endswith('instances.csv') and b'\r\n' in b
 is_report=p.endswith('report.md') and ('/authority/' in p or '/40771432260/' in p)
 is_frozen_tex=p.endswith('history/original-regressions.tex') or p.endswith('input-snapshots/baseline-correctness-before-assembly.tex') or p.endswith('baseline-correctness-before-assembly.tex')
 is_frozen_facts='/authority/' in p and p.endswith('facts.md')
 (allowed if is_csv or is_report or is_frozen_tex or is_frozen_facts else unexpected).append([p,int(n),reason])
assert not unexpected,unexpected
out={'result':'PASS','checked_utc':datetime.now(timezone.utc).isoformat(),'parent_commit':parent,'scope':'Exact staged data/source/status/PDF bindings and historical conservation; no new solver or mathematical audit.','ledger_rows':42,'prior41_ledger_bytes_exact':True,'last_event':'ACTUAL moved; comparison40771432260, tagAB5; no frozen event','master35_bytes_unchanged':True,'all65_feature_method_files_unchanged':True,'archive_pdf_unchanged':True,'current_source_layer_hashes_checked':sourcepaths,'pdf_pages':458,'pdf_sha256':h(blob('report/main.pdf')),'protocol_sha256':h(blob('PROTOCOL.md')),'changed_paths':len(changed),'coordinator_dirty_paths_excluded':True,'immutable_whitespace_notices':{'count':len(allowed),'files':sorted({p for p,_,_ in allowed}),'scope':'Original CRLF exports, Markdown hard breaks and hash-bound frozen source EOF bytes are preserved.'}}
(Q/'owner-staged-conservation-review.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['result','ledger_rows','current_source_layer_hashes_checked','changed_paths','pdf_sha256']}))
