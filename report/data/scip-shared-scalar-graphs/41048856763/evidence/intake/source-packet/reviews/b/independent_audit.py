"""Reviewer B independent read-only provenance, log and exact-arithmetic audit."""
from pathlib import Path
import hashlib,json,re,subprocess,sys
from fractions import Fraction as Q
R=Path(__file__).resolve().parents[2]
P=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else R
C=Path('/home/sgusev/repo/scip-dev')
F=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
W=R.parents[1]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
m=json.loads((P/'content-manifest.json').read_text())
for p,d in m['files'].items():assert h(P/p)==d,p
head=m['head'];changed=subprocess.check_output(['git','-C',str(C),'diff','--name-only',m['base'],head],text=True).splitlines()
for p in changed:
 raw=subprocess.check_output(['git','-C',str(C),'show',head+':'+p]);assert raw==(P/'source'/p).read_bytes(),p
prior=json.loads((P/'upstream-before.json').read_text())
for p,d in prior.items():assert h(Path(p))==d,p
for d in ['theory/shared-scalar-graphs','diagnostics/jc04-native-checkpoint']:
 top=W/d;seal=json.loads((top/'seal.json').read_text());content=json.loads((top/'content-manifest.json').read_text())
 assert h(top/'content-manifest.json')==seal['content_manifest_sha256']
 for p,entry in content['files'].items():assert h(top/p)==(entry if isinstance(entry,str) else entry['sha256']),p
 entries=seal.get('fresh_independent_final_whole_reviews',seal.get('two_fresh_independent_whole_diagnostic_reviews'))
 assert len(entries)==2
 for e in entries:
  assert h(top/e['receipt'])==e['receipt_sha256'];assert h(top/e['review'])==e['review_sha256']
source=json.loads((P/'baseline-source-manifest.json').read_text());assert len(source)==2928
for e in source:
 p=F/'source'/e['path'];raw=p.readlink().as_posix().encode() if p.is_symlink() else p.read_bytes()
 assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==e['blob'],e['path']
 assert hashlib.sha256(raw).hexdigest()==e['sha256']
receipt=json.loads((F/'snapshot-receipt.json').read_text());release=[e for e in receipt['files'] if e.get('mode')=='release'];assert len(release)==439
for e in release:assert h(Path(e['snapshot']))==e['sha256'],e['snapshot']
build=json.loads((P/'build.json').read_text());assert build['head']==head
for p,d in build['direct_libraries'].items():assert h(Path(p))==d,p
assert h(P/'scip')==build['binary_sha256'];assert h(F/'release/scip/config.h')==build['config_sha256']
controls=json.loads((P/'controls.json').read_text());assert len(controls)==12
independent={}
for name in ['waterno2_06','nuclearva']:
 parsed=[]
 for e in controls:
  if e['model']!=name:continue
  text=(P/e['log']).read_text();assert 'time limit reached' not in text.lower()
  def field(label):return re.search(r'^'+label+r'\s*:\s*(.*)$',text,re.M)[1].strip()
  tail=text.split('LP                 :',1)[1].split('NLP',1)[0]
  entries={}
  for line in tail.splitlines():
   if ':' not in line:continue
   key,values=line.split(':',1);a=values.split()
   if key.strip() in ['primal LP','dual LP','lex dual LP','barrier LP','resolve instable','diving/probing LP','strong branching']:
    entries[key.strip()]=tuple(a[1:3])
  assert len(entries)==7,entries
  fields={'status':field('SCIP Status'),'nodes':field('Solving Nodes'),'primal':field('Primal Bound'),'dual':field('Dual Bound'),'lp':entries}
  parsed.append(fields);assert e['returncode']==0 and e['wall_seconds']<180
 assert len(parsed)==6 and all(x==parsed[0] for x in parsed)
 independent[name]=parsed[0]
# Independent exact arithmetic corroborates factorization on signed, crossing and degenerate boxes.
checks=0
for a,b in [(Q(-3),Q(-1)),(Q(-2),Q(3)),(Q(0),Q(4,5)),(Q(1),Q(2)),(Q(0),Q(0))]:
 for k in range(33):
  x=a+(b-a)*Q(k,32);v=x*x;t=v*x
  assert t-a*v==(x-a)*x*x>=0
  assert b*v-t==(b-x)*x*x>=0;checks+=2
# A free cube epigraph defeats the upper graph row even when x/v satisfy their graph.
a=Q(0);b=Q.from_float(0.8);x=Q(0);v=Q(0);t=Q(1);assert b*v-t<0
assert Q.from_float(0.8)!=Q(4,5)
# Native compressed aggregation can hide a nonunit exact rational composition.
assert 3.0*(1.0/3.0)==1.0 and Q.from_float(3.0)*Q.from_float(1.0/3.0)!=1
corpus=json.loads((P/'full1609-identities.json').read_text());assert len(corpus)==1609
print(json.dumps({'status':'PASS','head':head,'manifest_sha256':h(P/'content-manifest.json'),'payload_files':len(m['files']),'all_changed_git_files':len(changed),'baseline_git_blobs':len(source),'baseline_release_entries':len(release),'prior_files_preserved':len(prior),'independent_baseline_OFF':independent,'exact_factor_checks':checks,'epigraph_counterexample':True,'binary64_endpoint_not_decimal':True,'aggregation_history_counterexample':True,'scope':'read-only evidence/provenance/exact arithmetic audit; no native solve or full rebuild'},indent=2))
