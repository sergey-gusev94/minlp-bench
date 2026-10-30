from pathlib import Path
import json,csv,math,collections,tarfile,subprocess,hashlib
R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path(__file__).parent;D=R/'report/data';out={}
# Definitions are independent; no saved analyzer or scientific checker is imported.
def number(x):
 try:y=float(x)
 except (ValueError,TypeError):return None
 return y if math.isfinite(y) else None
def direction(a,b,s):
 a,b=number(a),number(b)
 if a is None or b is None:return (a is None)-(b is None)
 a,b=s*a,s*b;t=1e-6+1e-4*max(1,abs(a))
 return 1 if b<a-t else -1 if b>a+t else 0
for folder,cohort in [('discopt-onehot-transport-floor/41036228871',D/'discopt-im02-local-pilot/packet/affected.txt'),('scip-shared-scalar-graphs/41048856763',D/'scip-shared-scalar-graphs/41048856763/evidence/intake/prospective9.txt')]:
 p=D/folder;names={n.removesuffix('.nl') for n in cohort.read_text().splitlines() if n and not n.startswith('#')};rows=list(csv.DictReader((p/'instances.csv').open()));scope=[r for r in rows if r['instance'] in names];assert len(scope)==len(names)
 def sgm(a):return math.expm1(sum(math.log1p(float(r[a+'_time']) if r[a+'_class'] in ('solved','unverified') else 60) for r in scope)/len(scope))
 out[folder]={'cohort_size':len(scope),'cohort_ratio':sgm('cand')/sgm('base')}
 if folder.startswith('scip'):
  refs={r['name']:r for r in csv.DictReader((p/'evidence/intake/reference/instancedata.csv').open(),delimiter=';')};raw={(r['name'],r['arm']):r for r in map(json.loads,(p/'results.jsonl').read_text().splitlines())};union={};counts=collections.Counter()
  for r in rows:
   n=r['instance'];a,b=raw[n,'base'],raw[n,'cand'];reasons=[]
   if r['base_class']=='solved' and r['cand_class']!='solved':reasons.append('L')
   if b['wall']-a['wall']>5:reasons.append('W')
   if 'limit' in (r['base_class'],r['cand_class']):
    sign=-1 if refs[n]['objsense']=='max' else 1
    if direction(r['base_objective'],r['cand_objective'],sign)==-1:reasons.append('I')
    if direction(r['base_bound'],r['cand_bound'],-sign)==-1:reasons.append('D')
   if a.get('nodes') is not None and b.get('nodes') is not None and b['nodes']>a['nodes']:reasons.append('N')
   if a.get('status')!=b.get('status'):reasons.append('S')
   if b.get('killed') and not a.get('killed'):reasons.append('K')
   if r['cand_class']=='wrong':reasons.append('X')
   if r['cand_class']=='error':reasons.append('E')
   if any(z.get('rc')!=0 or z.get('killed') or z.get('status') in (None,'error') for z in [a,b]):reasons.append('P')
   if reasons:union[n]=reasons;counts.update(reasons)
  assert len(union)==331 and dict(counts)==dict(L=4,W=6,I=35,D=290,N=3,S=5,K=1,X=4,E=7,P=13)
  out['JC04_adverse_union']={'count':len(union),'reason_counts':dict(counts)}
  for ref in ['ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','8cb2898625bb82136e9276f7037ace461912f7fb']:
   actual={}
   with tarfile.open(p/f'evidence/intake/solver-source/{ref}/source.tar.gz') as tar:
    for member in tar:
     if member.isfile() or member.issym():
      rawfile=member.linkname.encode() if member.issym() else tar.extractfile(member).read();actual[member.name]=hashlib.sha1(b'blob '+str(len(rawfile)).encode()+b'\0'+rawfile).hexdigest()
   tree=subprocess.check_output(['git','-C','/home/sgusev/repo/scip-dev','ls-tree','-rz',ref])
   expected={z.split(b'\t',1)[1].decode():z.split(b'\t',1)[0].split()[-1].decode() for z in tree.split(b'\0') if z and z.split()[1]==b'blob'}
   assert actual==expected
   out[ref+'_archive_Git_blobs']=len(actual)
w=json.loads((D/'measurement-followup-3db-integration/work-remaining.json').read_bytes());fam=w['families'];assert len(fam)==len({f['family'] for f in fam})==45 and sum(f['full_report_theory_packet'] for f in fam)==25
for f in fam:
 if f.get('report_leaf'):
  x=f['report_leaf'];assert hashlib.sha256((R/x['path']).read_bytes()).hexdigest()==x['sha256']
out['family_ports']={solver:dict(collections.Counter(f['ports'][solver] for f in fam)) for solver in ['discopt','scip']}
(B/'supplement.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
