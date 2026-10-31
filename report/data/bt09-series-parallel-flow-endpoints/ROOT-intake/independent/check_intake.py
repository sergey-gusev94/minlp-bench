from pathlib import Path
import ast,hashlib,json,re,subprocess,unicodedata,datetime,atexit
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'theory/series-parallel-flow-endpoints';D=B/'bt09-root-intake-20261031/independent';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
records=[]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok,name,details=None):
 records.append({'check':name,'passed':bool(ok),'details':details})
 if not ok:raise AssertionError(name)
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
atexit.register(lambda:dump(D/'last-attempt-checks.json',{'checks':records}))
def checked_file(p,x,label):
 require(p.is_file() and not p.is_symlink(),label+':regular')
 require(p.stat().st_size==x['bytes'],label+':length')
 require(h(p)==x['sha256'],label+':sha256')
seal=json.loads((P/'seal.json').read_text());core=json.loads((P/'core-manifest.json').read_text())
require(h(P/'core-manifest.json')==seal['core_manifest_sha256'],'core binding')
require(seal['ready_for_code'] is False and seal['report_integration_pending'] is True and seal['native_speed_established'] is False,'seal scope flags')
listed=set()
for x in seal['files']:
 n=x['path'];require(not Path(n).is_absolute() and '..' not in Path(n).parts,'relative sealed path:'+n)
 require(n not in listed,'unique sealed path:'+n);listed.add(n);checked_file(P/n,x,'sealed:'+n)
physical={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file() or p.is_symlink()}
require(physical==listed|{'seal.json'},'complete exact physical file set',{'sealed':len(listed),'physical':len(physical)})
start={n:h(P/n) for n in sorted(physical)}
for x in core['files']:checked_file(P/x['path'],x,'core:'+x['path'])
require(len(core['files'])==94,'core payload count')
for entry in seal['reviews']:
 checked_file(P/entry['path'],{'bytes':(P/entry['path']).stat().st_size,'sha256':entry['sha256']},'sealed review:'+entry['reviewer'])
 require(entry['core_manifest_sha256']==h(P/'core-manifest.json'),'sealed identical-final review:'+entry['reviewer'])
for name,rel,verdict in [('A','reviews/A/final-binding.json','status'),('B','reviews/B/binding.json','verdict')]:
 q=json.loads((P/rel).read_text());require(q[verdict]=='PASS','final review PASS:'+name);require(q['core_manifest_sha256']==h(P/'core-manifest.json'),'same reviewed core:'+name)
 require(q['ready_for_code'] is False and q['native_speed_established'] is False and q['report_integration_pending'] is True,'final review scope:'+name)
 for field in ['required_fixes','required_corrections','unresolved_mathematical_objections','unresolved_objections']:
  if field in q:require(q[field]==[],'no required/unresolved finding:'+name+':'+field)
 for path,sha in q.get('key_hashes',q.get('key_files',{})).items():require(h(P/path)==sha,'review key binding:'+name+':'+path)
 if 'review_sha256' in q:require(h(P/('reviews/'+name+'/review.md'))==q['review_sha256'],'review text binding:'+name)
for rel,root in [('reviews/A/review-artifacts.json',P),('reviews/B/review-manifest.json',P/'reviews/B')]:
 q=json.loads((P/rel).read_text())
 for x in q['files']:checked_file(root/x['path'],x,'review closure:'+rel+':'+x['path'])
origins=json.loads((P/'inputs/origins.json').read_text());git_count=0;physical_origins=0;original_states={};repos={}
for x in origins:
 copy=P/x['copy'];checked_file(copy,x,'origin copy:'+x['copy'])
 if 'git_blob' in x:
  repo,revisionpath=x['original'].rsplit('@',1);revision,path=revisionpath.split(':',1)
  require(repo in ['/home/sgusev/repo/discopt-dev','/home/sgusev/repo/scip-dev',str(R)],'allowed immutable repository:'+repo)
  raw=subprocess.check_output(['git','-C',repo,'show',revision+':'+path]);require(raw==copy.read_bytes(),'immutable original bytes:'+x['original'])
  blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest();require(blob==x['git_blob'],'Git blob header:'+x['copy']);require('git_blob_recomputed' not in x or blob==x['git_blob_recomputed'],'optional recorded Git recomputation:'+x['copy'])
  repos[repo]=revision;git_count+=1
 else:
  original=Path(x['original']);checked_file(original,x,'physical original:'+x['original']);original_states[str(original)]=h(original);physical_origins+=1
for repo,revision in repos.items():
 label='discopt' if repo.endswith('discopt-dev') else 'scip' if repo.endswith('scip-dev') else 'report'
 tree=subprocess.check_output(['git','-C',repo,'ls-tree','-r',revision]);require(tree==(P/('inputs/source/'+label+'-tree.txt')).read_bytes(),'full captured tracked tree:'+label)
# Recompute the saved static literal ledger as text, not execution of captured scripts.
screens=json.loads((P/'checks/source-screens.json').read_text())
for i,screen in enumerate(screens):
 lines=(P/screen['file']).read_text().splitlines();matches=[{'line':j,'text':line} for j,line in enumerate(lines,1) if re.search(screen['pattern'],line,re.I)]
 require(len(lines)==screen['lines_scanned'],'static line count:'+str(i));require(matches==screen['matches'],'static pattern matches:'+str(i));require((not matches)==screen['zero_hit'],'static negative flag:'+str(i))
# Parse the gas construction as syntax only; no import, builder call or model evaluation.
gas=json.loads((P/'checks/gas-model-map.json').read_text());source=(P/gas['source']).read_text();tree=ast.parse(source);calls=[];columns=0
for node in ast.walk(tree):
 if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and isinstance(node.func.value,ast.Name) and node.func.value.id=='m' and node.func.attr in ['continuous','binary','minimize','subject_to']:
  calls.append({'kind':node.func.attr,'line':node.lineno,'end_line':node.end_lineno,'expression':ast.get_source_segment(source,node)})
  if node.func.attr in ['continuous','binary']:
   shape=next((ast.literal_eval(k.value) for k in node.keywords if k.arg=='shape'),())
   size=1
   for width in shape:size*=width
   columns+=size
calls.sort(key=lambda x:x['line']);require(calls==gas['all_builder_model_calls'],'complete gas builder syntax map');require(columns==len(gas['declared_scalar_columns'])==19,'gas scalar column map')
require(sum(x['kind']=='subject_to' for x in calls)==20,'gas full row count');require(sum(x['kind']=='minimize' for x in calls)==1,'gas objective count')
# Authenticate recorded bounded results and sum the retained comparison ledger.
results=json.loads((P/'checks/results.json').read_text());require(results['status']=='PASS','saved exact results PASS');require(results['checker_sha256']==h(P/'checks/exact_profiles.py'),'saved exact checker binding')
total=sum(p['point_checks']+p['endpoint_checks'] for c in results['cases'] for p in c.get('profiles',{}).values())+sum('group' in c for c in results['cases'])+sum(c['name']=='integer-data-fractional-endpoint' for c in results['cases'])
require(total==results['comparisons']==112,'saved exact comparison sum',total);require(results['witness_replays']==146 and len(results['refusals'])==7,'saved witness/refusal ledger')
price=json.loads((P/'checks/price-results.json').read_text());require(price['status']=='PASS' and price['conditional_price_inequalities']==288 and price['cutoff_implications']==576,'saved price ledger')
readback=json.loads((P/'render/text-readback.json').read_text());visual=json.loads((P/'render/visual-readback.json').read_text())
require(readback['status']=='PASS' and readback['blocks_or_cells']==len(readback['checks'])==149,'recorded text readback coverage');require(readback['pdf_sha256']==h(P/'render/report-ready.pdf') and readback['text_sha256']==h(P/'render/report-ready.txt'),'text readback byte binding')
require(visual['status']=='PASS' and visual['pdf_sha256']==h(P/'render/report-ready.pdf') and len(visual['pages'])==12,'visual readback PDF/page binding')
for x in visual['pages']:require(h(P/x['file'])==x['sha256'],'recorded page raster:'+x['file'])
newtext=D/'fresh-pdf-extraction.txt';subprocess.run(['pdftotext','-layout',str(P/'render/report-ready.pdf'),str(newtext)],check=True);require(newtext.read_bytes()==(P/'render/report-ready.txt').read_bytes(),'fresh PDF text equals frozen text')
raw=re.sub(r'^\s*\d+\s*$','',newtext.read_text(),flags=re.M)
def canon(s):return ''.join(c.lower() for c in unicodedata.normalize('NFKD',s) if c.isalnum())
whole=canon(raw)
for i,x in enumerate(readback['checks']):require(x['canonical_present'] is True and canon(x['source_text']) in whole,'full text source block:'+str(i))
require(newtext.read_text().count('\f')==12,'fresh PDF twelve pages')
# Current protected work is the only inspected mutable worktree, never solver files.
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
require(len(protected)==476,'protected count')
for name,sha in protected.items():require(h(R/name)==sha,'protected byte:'+name);require(name not in staged,'protected UNSTAGED:'+name)
head=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD']).decode().strip();require(head=='bd86f6e62bcc374a7a3f6c33f24bd8ffdd8f2a6b','current published report antecedent',head)
for name,sha in start.items():require(h(P/name)==sha,'packet unchanged at end:'+name)
for name,sha in original_states.items():require(h(Path(name))==sha,'original notes unchanged at end:'+name)
summary={'status':'PASS','checks':len(records),'sealed_members':len(listed),'physical_files':len(physical),'core_files':len(core['files']),'origin_records':len(origins),'physical_notes_origins':physical_origins,'immutable_git_blobs':git_count,'static_pattern_screens':len(screens),'negative_screens':sum(x['zero_hit'] for x in screens),'full_original_gas_map':{'columns':columns,'rows':20,'objective':1},'recorded_exact_comparisons':112,'recorded_witness_replays':146,'recorded_refusals':7,'pdf_pages':12,'full_text_blocks':149,'protected_exact_UNSTAGED':len(protected),'current_report_head':head,'scope':'Fresh metadata, original-source and saved-readback verification only; existing two mathematical reviews reused. No saved scientific/producer/checker/recovery/native execution or source/DATA/whole-report/speed/release vote.'}
dump(D/'check-results.json',{'summary':summary,'checks':records});dump(D/'input-identities.json',{'packet':start,'physical_notes_originals':original_states,'protected_manifest_sha256':h(B/'preserved-worktree.json'),'seal_sha256':h(P/'seal.json'),'core_manifest_sha256':h(P/'core-manifest.json'),'report_head':head});print(json.dumps(summary))
