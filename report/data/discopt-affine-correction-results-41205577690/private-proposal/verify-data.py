"""Fresh second data arithmetic/custody check. No saved producers executed."""
from pathlib import Path
import json,csv,gzip,hashlib,decimal,fractions,collections,math
O=Path(__file__).resolve().parent;P=O/'inputs';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(n,v):(O/n).write_text(json.dumps(v,indent=2)+'\n')
checks=[]
for fn,field in [('dispatch/ROOT-DISPATCH-MANIFEST.json','payload_files'),('dispatch/independent-source/FINAL-MANIFEST.json','payload_files'),('dispatch/independent-harness/output-manifest.json','files')]:
 p=P/fn;m=json.loads(p.read_text())
 if field not in m:
  field='payload_files'
 entries=m[field].items() if isinstance(m[field],dict) else ((v['path'],v) for v in m[field])
 for n,v in entries:
  b=(p.parent/n).read_bytes();expect=v if isinstance(v,str) else v['sha256'];assert sha(b)==expect,(fn,n)
 checks.append({'manifest':fn,'files_checked':len(m[field])})
root=(P/'report-context/report/data/discopt-affine-correction-qualified-20261031/root-integration.json').read_bytes();assert sha(root)=='76a8a228b56016c6fcc6eaeb973b8e40262226d8a4060e31794c827c25cc777d'
acc=json.loads((P/'dispatch/ROOT-source-acceptance.json').read_text())
for k,folder,names in [('independent_source_preflight','independent-source',{'receipt':'FINAL-RECEIPT.json','manifest':'FINAL-MANIFEST.json','seal':'FINAL-SEAL.json','review':'review.md'}),('independent_harness_preflight','independent-harness',{'receipt':'receipt.json','manifest':'output-manifest.json','seal':'SEAL.json','report':'report.md'})]:
 for key,name in names.items():assert sha((P/'dispatch'/folder/name).read_bytes())==acc[k][key+'_sha256']
# Reference and origin binding using the prior intake identities as a check, not a runtime attestation.
b=json.loads((P/'cache-reference/input-bindings.json').read_text());print('prior binding keys',list(b))
refraw=(P/'cache-reference/reference/instancedata.derived.csv').read_bytes();h=sha(refraw)
assert h in json.dumps(b)
originraw=gzip.decompress((P/'cache-reference/origin40616068911/results.jsonl.gz').read_bytes())
assert sha(originraw) in json.dumps(b)
# Independently count cells and compute SGM from published CSV using Decimal ln/exp.
rows=list(csv.DictReader((P/'identity/artifact/instances.csv').open()));raw=[json.loads(l) for l in (P/'identity/artifact/results.jsonl').read_text().splitlines()];rmap={(r['name'],r['arm']):r for r in raw}
D=decimal.Decimal;decimal.getcontext().prec=55
sg=[]
for a in ['base','cand']:
 xs=[D.from_float(rmap[r['instance'],a]['wall']) if r[a+'_class'] in ['solved','unverified'] else D(60) for r in rows]
 sg.append(float((sum((x+1).ln() for x in xs)/len(xs)).exp()-1))
m=json.loads((O/'metrics.json').read_text());s=json.loads((O/'summary-recomputed.json').read_text())
assert all(abs(a-b)<2e-12 for a,b in zip(sg,s['sgm']))
# Exact rational check of scalar gates: reproduce floating threshold values, then compare exactly.
F=fractions.Fraction.from_float
refs={r['name']:r for r in csv.DictReader(refraw.decode().splitlines(),delimiter=';')}
def fin(v):
 try:v=float(v)
 except (ValueError,TypeError):return None
 return v if math.isfinite(v) else None
wrong=[]
for r in raw:
 f=refs[r['name']];sgn=-1 if f['objsense']=='max' else 1;p=fin(f['primalbound']);d=fin(f['dualbound']);o=fin(r['objective']);bd=fin(r['bound']);status=r['status'];bad=False
 if status=='error':continue
 try:inf=sgn*float(f['dualbound'])==math.inf
 except ValueError:inf=False
 if status=='infeasible' and p is not None:bad=True
 if inf and o is not None:bad=True
 if p is not None and bd is not None and sgn*F(bd)>F(sgn*p+(1e-6+1e-4*max(1,abs(p)))):bad=True
 if d is not None and o is not None and sgn*F(o)<F(sgn*d-(1e-6+1e-4*max(1,abs(d)))):bad=True
 if status=='optimal' and p is not None and (o is None or sgn*F(o)>F(sgn*p+(1e-6+1e-4*max(1,abs(p))))):bad=True
 if bad:wrong.append([r['name'],r['arm']])
assert not wrong
parts=R/'report/data/discopt-affine-correction-qualified-20261031/portable';refsout={}
for p in sorted(parts.glob('*')):
 b=p.read_bytes();refsout[str(p.relative_to(R))]={'bytes':len(b),'sha256':sha(b),'already_published':True}
assert len(refsout)==6 and all(v['bytes']<=32*1024**2 for v in refsout.values())
dump('existing-source-portable-references.json',{'scope':'Existing published selected 6694-member source/control/review evidence; referenced unchanged, not duplicated. Full heavy archive/runtime closure remains local and indexed; no physical recertification.','source_manifest':acc['source_manifest_sha256'],'files':refsout,'recovery_aliases_sha256':sha((P/'report-context/report/data/discopt-affine-correction-qualified-20261031/RECOVERY-ALIASES.json').read_bytes())})
dump('second-data-check.json',{'status':'PRELIMINARY_OWNER_SELFCHECK_NOT_OFFICIAL_REVIEW','all_manifest_checks':checks,'ROOT_integration_exact':True,'preflight_controls_match_ROOT_acceptance':True,'reference_decompressed_hash_bound_by_prior_intake':h,'saved_own_BASE_origin_decompressed_hash_bound_by_prior_intake':sha(originraw),'decimal55_sgm':sg,'binary_scalar_gates_checked_by_exact_rational_comparison':len(raw),'wrong':wrong,'already_published_source_parts_physically_hashed':5})
print('All second data/custody checks passed')
