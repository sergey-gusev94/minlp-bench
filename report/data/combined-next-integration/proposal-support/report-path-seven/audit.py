from common import *
import gzip,sys,re,os
checks=[]
def check(p,expected,role):
 assert sha(p)==expected,(role,str(p),expected,sha(p));checks.append({'path':str(p),'sha256':expected,'role':role})
manifest=load(P/E/'copy-omission-manifest.json')
for r in manifest['files']:
 check(Path(r['source']),r['source_sha256'],'original inventory source')
 if r['action']=='omit':continue
 p=P/r['destination'];check(p,r['destination_sha256'],'publication equivalence');b=p.read_bytes()
 if r['action']=='gzip' or r.get('encoding')=='gzip':b=gzip.decompress(b)
 assert b==Path(r['source']).read_bytes(),r['source']
for root in manifest['roots']:
 assert {str(p) for p in Path(root).rglob('*') if p.is_file()}=={r['source'] for r in manifest['files'] if Path(r['source']).is_relative_to(root)}
# Audit exact sealed payload and review paths without executing scientific programs.
audit=load(C/'expanded-theory-root-audit/integrity.json')
assert sum(r['payload_files'] for r in audit['topics'])==1009
assert sum(len(r['verified_paths']) for r in audit['topics'])==1409
for row in audit['topics']:
 root=Path(row['root']);check(root/'seal.json',row['seal_sha256'],'theory seal')
 for name,expected in row['verified_paths'].items():check(root/name,expected,'theory payload/review binding')
for code,name,leaf in SPECS:
 source=C/'theory'/name/('theory.tex' if code=='IM10' else leaf)
 assert (P/'report/chapters/evidence'/ (name+'.tex')).read_bytes()==source.read_bytes()
 assert load(C/'theory'/name/'seal.json').get('ready_for_code') is not True
# Qualification source objects: authenticate all changed production/test bytes.
q=load(C/'quadratic-path-cuts/discopt/release-35233f68/final-194824b5/ready.json')
for name,expected in q['source_files_sha256'].items():
 b=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','show',q['exact_head']+':'+name]);assert h(b)==expected;checks.append({'git_commit':q['exact_head'],'path':name,'sha256':expected,'role':'immutable changed source'})
# Entire original DATA review chains bind all their own delivered files.
B=C/'quadratic-path-cuts/discopt/benchmark-41002436370';judgment=load(B/'root-r1-data-judgment.json')
for r in judgment['original_reviews']:
 check(Path(r['review']),r['sha256'],'root accepted original DATA review');check(Path(r['receipt']),r['receipt_sha256'],'original DATA receipt')
 receipt=load(Path(r['receipt']));folder=Path(r['receipt']).parent
 if isinstance(receipt.get('files'),list):
  for f in receipt['files']:check(folder/f['path'],f['sha256'],'DATA reviewed deliverable')
 elif isinstance(receipt.get('files'),dict):
  for n,v in receipt['files'].items():check(folder/n,v['sha256'] if isinstance(v,dict) else v,'DATA reviewed deliverable')
# All canonical data and independent accepted calculators exact.
for folder,replay in [('analysis-full','full'),('analysis-raw-leads','raw-leads')]:
 for n in ['analysis.json','summary.tex','affected.tex']:
  a=B/folder/n;b=O/'calculator-replay'/replay/n;c=P/'report/features/generated/path-r1'/folder/n
  assert a.read_bytes()==b.read_bytes()==c.read_bytes(),('calculator',folder,n)
# Frozen book R1 object, row, source, receipt, six layers/evidence unchanged.
sys.path.insert(0,str(P/'report/tools'));import measured_extension as ext;import check_topic_report as ck
oldmap=load(R/ext.REGISTRIES[0]);newmap=load(P/ext.REGISTRIES[0]);oldsr=load(R/ext.REGISTRIES[1]);newsr=load(P/ext.REGISTRIES[1]);oldmat=load(R/ext.REGISTRIES[2]);newmat=load(P/ext.REGISTRIES[2]);
assert newmap['topics'][:-1]==oldmap['topics'];assert newsr['features'][:-1]==oldsr['features'];assert newmat[:-1]==oldmat
book=next(t for t in oldmap['topics'] if t['id']=='jc03-book-star');booksrc=next(s for s in oldsr['features'] if s['solver']=='discopt' and s['feature']=='book-star-cuts')
for key in ext.LAYERS:assert (P/booksrc[key]).read_bytes()==(R/booksrc[key]).read_bytes()
for p in (R/'report/data/measured-topic-extension/book-r1').rglob('*'):
 if p.is_file():assert (P/p.relative_to(R)).read_bytes()==p.read_bytes()
assert (P/'report/decisions.csv').read_bytes().startswith((R/'report/decisions.csv').read_bytes())
assert re.sub(r"TRANCHE_SHA256 = '[0-9a-f]{64}'",'PIN',(P/'report/tools/measured_extension.py').read_text())==re.sub(r"TRANCHE_SHA256 = '[0-9a-f]{64}'",'PIN',(R/'report/tools/measured_extension.py').read_text())
assert (P/'report/tools/check_topic_report.py').read_bytes()==(R/'report/tools/check_topic_report.py').read_bytes()
assert sha(P/'report/topics/theory/quadratic-path-cuts.tex')=='71a7704d404c4259f1ef9cf5bd25b5d19b1d125ab4cab8063179f34642675770'
for n,r in load(O/'input-files.json').items():assert sha(R/n)==r['sha256'],('shared file changed',n)
assert git('status','--porcelain=v1','--untracked-files=all')==(O/'input-status.txt').read_bytes()
for n,expected in load(C/'preserved-worktree.json')['files'].items():check(R/n,expected,'protected original')
os.environ['GIT_DIR']='/home/sgusev/repo/minlp-bench/.git/worktrees/minlp-campaign-report'
graphs={d:ck.include_graph(P/'report',d+'.tex') for d in ['main','heuristics','engineering']};campaign=ext.load_campaign(P/'report');current=ext.check_graphs(campaign,graphs)
for code,name,leaf in SPECS:assert graphs['main']['counts'][(P/'report/chapters/evidence'/ (name+'.tex')).resolve()]==1
assert graphs['main']['counts'][(P/'report/chapters/quadratic-path-qualified.tex').resolve()]==0
j={'status':'PASS','checks':checks,'current':current,'original_dirty_files_preserved':476,'shared_status_unchanged':True,'sealed_payload_files':1009,'sealed_bound_paths':1409,'calculator_six_files_exact':True,'book_r1_unchanged':True,'runtime_admission_only_pin_changed':True,'scope':'Read-only hash/source/graph/canonical/copy checks; no original scientific capture/checker or solver rerun. Actual ROOT integration remains separate.'}
dump(O/'source-audit.json',j)
print('PASS',len(checks),'bindings;',current['documents']['main'])
