from pathlib import Path
import hashlib,json,gzip,subprocess,collections,csv,math
R=Path('/home/sgusev/worktrees/minlp-campaign-report');W=Path('/home/sgusev/work/minlp-theory-speed-20261030');M=R/'report/data/combined-next-integration/publication-inputs.json'
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*a):return subprocess.check_output(['git','-C',str(R),*a])
def load(p):return json.loads((R/p).read_bytes())
m=json.loads(M.read_bytes());assert len(m['files'])==2810;assert sha(M.read_bytes())=='e8f1df26354baa9e16ddb58c07f586f369c8e01d56a1ec69336f4594aba6bd05'
index={}
for line in git('ls-files','--stage','-z').split(b'\0'):
 if line:
  meta,p=line.decode().split('\t');mode,obj,stage=meta.split();assert stage=='0';index[p]=obj
allfiles={**m['files'],str(M.relative_to(R)):sha(M.read_bytes())}
for p,h in allfiles.items():
 b=(R/p).read_bytes();assert sha(b)==h,p;assert index[p]==hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),p
protected=json.loads((W/'preserved-worktree.json').read_bytes())['files'];staged=set(git('diff','--cached','--name-only','-z').decode().strip('\0').split('\0'))
assert not staged.intersection(protected)
for p,h in protected.items():assert sha((R/p).read_bytes())==h,p
assert set(allfiles)<=staged
cp='a0234554e6d7906b4a3f6e89085dc95883e3253a';old=lambda p:json.loads(git('show',cp+':'+p))
for p,key in [('report/data/campaign-execution/topic-map.json','topics'),('report/data/campaign-execution/current-source-chapters.json','features')]:
 assert load(p)[key][:len(old(p)[key])]==old(p)[key]
p='report/data/campaign-decisions/measured-decisions.json';assert load(p)[:len(old(p))]==old(p);assert len(load(p))==64
assert (R/'report/decisions.csv').read_bytes().startswith(git('show',cp+':report/decisions.csv'))
ledger=list(csv.DictReader((R/'report/decisions.csv').open()));assert len(ledger)==75
bookroots=['report/data/measured-topic-extension/book-r1/','report/data/next-results-integration/','report/data/next-results-evidence/book-star-cuts/','report/data/theory-development/jc03-solver-qualification/','report/data/discopt-book-star-cuts/40995788260/','report/features/generated/book-star-r1/'];bookn=0
for e in git('ls-tree','-rz',cp,'--',*bookroots).split(b'\0'):
 if e:
  z,p=e.decode().split('\t');b=(R/p).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==z.split()[2],p;bookn+=1
inventory={}
for name in ['report/data/late-theory-addenda/copy-omission-manifest.json','report/data/scip-path-r1-evidence/copy-omission-manifest.json','report/data/cheap-quadratic-followup/copy-omission-manifest.json']:
 j=load(name);ac=collections.Counter()
 for v in j['files']:
  b=Path(v['source']).read_bytes();assert sha(b)==v['source_sha256'] and len(b)==v['source_bytes'];ac[v['action']]+=1
  if v['action']=='omit':continue
  z=(R/v['destination']).read_bytes();assert sha(z)==v.get('destination_sha256',v.get('payload_sha256')) and len(z)==v.get('destination_bytes',v.get('payload_bytes'));d=gzip.decompress(z) if v.get('encoding')=='gzip' else z;assert d==b
 inventory[name]=dict(ac)
cor=load('report/data/combined-next-integration/final-root-corrections.json');assert len(cor['canonical_publication'])==20
for p,h in cor['canonical_publication'].items():assert m['files'][p]==h and p in staged
j=load('report/data/measured-topic-extension/tranche.json');assert len(j['admissions'])==3;assert j['admissions'][0]==old('report/data/measured-topic-extension/tranche.json')['admissions'][0]
assert not (R/'report/data/source-history/revisions.json').exists();assert 'HISTORY_SHA256 = None' in (R/'report/tools/source_history.py').read_text();assert sha((R/'report/data/measured-topic-extension/tranche.json').read_bytes())=='9aadf9131681a5c38200b26789642bcd970aeb968422774ee6f8c783dc0c70dc'
# Independently recalculate the complete canonical SCIP CSV measurement.
p=R/'report/data/scip-quadratic-path-cuts/41010769189';rows=list(csv.DictReader((p/'instances.csv').open()));raw=[json.loads(z) for z in (p/'results.jsonl').read_text().splitlines()];assert len(rows)==1609 and len(raw)==3218;assert len({(z['name'],z['arm']) for z in raw})==3218
finished=lambda x:x in ['solved','unverified'];fc={a:collections.Counter(r[a+'_class'] for r in rows) for a in ['base','cand']};loss=[r['instance'] for r in rows if finished(r['base_class']) and not finished(r['cand_class'])];gain=[r['instance'] for r in rows if not finished(r['base_class']) and finished(r['cand_class'])]
def sgm(a):return math.expm1(sum(math.log1p(float(r[a+'_time']) if finished(r[a+'_class']) else 60) for r in rows)/len(rows))
ratio=sgm('cand')/sgm('base');assert len(loss)==6 and len(gain)==0 and abs(ratio-1.0346441985470916)<1e-13
an=load('report/features/generated/scip-path-r1/analysis.json');mat=load('report/data/campaign-decisions/measured-decisions.json')[-1];assert mat['full']['lost']==loss and abs(mat['full']['sgm_ratio']-ratio)<1e-13
for leaf in ['acceptance.json','normalization.json','data-review-a.json','data-review-b.json','qualification.json']:
 z=load('report/data/measured-topic-extension/scip-path-r1/'+leaf)
 def pins(a):
  if isinstance(a,dict):
   if isinstance(a.get('path'),str) and isinstance(a.get('sha256'),str):assert sha((R/a['path']).read_bytes())==a['sha256'],a['path']
   for b in a.values():pins(b)
  elif isinstance(a,list):
   for b in a:pins(b)
 pins(z)
text=Path('/tmp/combined-actual-b-final-pdf.txt').read_text();assert text.count('\f')==945
assert sha((R/'report/main.pdf').read_bytes())=='e14d55319f476f250bf532c7152412c287da9dcd1fc1d645ee41aa83e7d528df'
out={'status':'PASS independent final integrity/staged publication/negative DATA checks','manifest_sha256':sha(M.read_bytes()),'manifest_files':len(m['files']),'frozen_staged_paths':len(allfiles),'total_staged_paths':len(staged),'protected_unchanged_unstaged':len(protected),'checkpoint_book_files_unchanged':bookn,'all_twenty_canonical_files_exactly_staged':True,'inventories':inventory,'SCIP_full_counts':{k:dict(v) for k,v in fc.items()},'SCIP_losses':loss,'SCIP_gains':gain,'SCIP_full_CSV_ratio':ratio,'ledger_rows':len(ledger),'PDF_sha256':sha((R/'report/main.pdf').read_bytes()),'PDF_pages':text.count('\f'),'source_history_successors':0,'root_gate_receipt':'excluded to avoid circularity; ROOT will supply identical receipts under combined-next-integration and path-seven-integration after final reviews','scope':'Read-only Git/hash/JSON/CSV arithmetic/PDF extraction; no production edits, solver runs/builds/imports, frozen checker executions, PR or workflow actions.'}
Path('/tmp/combined-actual-b-final-audit.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
