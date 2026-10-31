"""Reviewer A's independent report checks. No solver/native calls."""
from pathlib import Path
from collections import Counter
from fractions import Fraction
import csv,json,math,hashlib,subprocess,re,gzip
P=Path(__file__).resolve().parents[2];A=Path(__file__).resolve().parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=P.parent/'download/bench-41010901828'
sha=lambda b:hashlib.sha256(b).hexdigest()
def jf(p):return json.loads(Path(p).read_text())
def finite(v):
 try:v=float(v)
 except (ValueError,TypeError):return None
 return v if math.isfinite(v) else None
def tolerance(v):return 0.000001+0.0001*max(1,abs(v))
def checkclass(x,r):
 status=x['status'];sg=-1 if r['objsense']=='max' else 1
 p,d,o,b=map(finite,[r['primalbound'],r['dualbound'],x['objective'],x['bound']]);kill=x['killed']
 try:inf=sg*float(r['dualbound'])==math.inf
 except (ValueError,TypeError):inf=False
 if status=='error' or status is None and not kill:return 'error'
 if (status=='infeasible' and p is not None) or (inf and o is not None):return 'wrong'
 if p is not None and b is not None and sg*b>sg*p+tolerance(p):return 'wrong'
 if d is not None and o is not None and sg*o<sg*d-tolerance(d):return 'wrong'
 if status=='optimal':
  if p is None:return 'limit' if kill else 'unverified'
  if o is None or sg*o>sg*p+tolerance(p):return 'wrong'
  return 'limit' if kill else 'solved'
 if status=='infeasible':return 'limit' if kill else 'solved' if inf else 'unverified'
 return 'limit'
def distance(x,y):
 if x is None or y is None:return 1.
 if abs(x-y)<=tolerance(y):return 0.
 if x*y<0:return 1.
 return abs(x-y)/max(abs(x),abs(y))
def change(b,c):
 if b is None:return 0 if c is None else 1
 if c is None:return -1
 if c<b-tolerance(b):return 1
 if c>b+tolerance(b):return -1
 return 0
refs={r['name']:r for r in csv.DictReader(open('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),delimiter=';')}
raw=[json.loads(s) for s in (D/'results.jsonl').read_text().splitlines()];rawdict={(r['name'],r['arm']):r for r in raw};assert len(raw)==len(rawdict)==3218
csvrows=list(csv.DictReader((D/'instances.csv').open()));rows={r['instance']:r for r in csvrows};names=sorted(rows);assert len(names)==len(csvrows)==1609
assert set(rawdict)=={(n,a) for n in names for a in ['base','cand']}
cl={};csverrors=[]
for n in names:
 row=rows[n];ref=refs[n]
 assert row['ref_primal']==ref['primalbound'] and row['ref_dual']==ref['dualbound']
 for a in ['base','cand']:
  x=rawdict[n,a];c=checkclass(x,ref);cl[n,a]=c
  check={'class':c,'status':x['status'],'time':round(x['wall'],2),'objective':x['objective'],'bound':x['bound'],'nodes':x['nodes'],'gap':round(distance(finite(x['objective']),finite(x['bound'])),6) if c=='limit' else None}
  for k,v in check.items():
   if row[a+'_'+k]!=('' if v is None else str(v)):csverrors.append([n,a,k])
assert not csverrors
fin=lambda n,a:cl[n,a] in ('solved','unverified')
gains=[n for n in names if fin(n,'cand') and not fin(n,'base')];losses=[n for n in names if fin(n,'base') and not fin(n,'cand')]
common=[n for n in names if fin(n,'base') and fin(n,'cand')]
leads=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072/raw-source-leads.txt').read_text().splitlines();assert len(set(leads))==len(leads)==41
sgm=lambda v:math.exp(sum(math.log1p(x) for x in v)/len(v))-1
results={}
for label,ns in [('full',names),('leads',leads)]:
 cm=[n for n in ns if n in common];results[label]={}
 for source in ['csv','raw']:
  tm=lambda n,a:float(rows[n][a+'_time']) if source=='csv' else rawdict[n,a]['wall']
  allv=[sgm([tm(n,a) if fin(n,a) else 60 for n in ns]) for a in ['base','cand']];cmv=[sgm([tm(n,a) for n in cm]) for a in ['base','cand']]
  results[label][source]={'sgm':allv,'ratio':allv[1]/allv[0],'common_sgm':cmv,'common_ratio':cmv[1]/cmv[0],'finished':[sum(fin(n,a) for n in ns) for a in ['base','cand']]}
q=[]
for n in names:
 if cl[n,'base']!='limit' or cl[n,'cand']!='limit':continue
 ref=refs[n];sg=-1 if ref['objsense']=='max' else 1
 ob=[finite(rawdict[n,a]['objective']) for a in ['base','cand']];bd=[finite(rawdict[n,a]['bound']) for a in ['base','cand']];pb=finite(ref['primalbound'])
 inc=change(*[None if x is None else sg*x for x in ob]);bound=change(*[None if x is None else -sg*x for x in bd])
 gps={'final':[distance(ob[i],bd[i]) for i in [0,1]],'primal':[distance(x,pb) for x in ob] if pb is not None else None,'dual':[distance(x,pb) for x in bd] if pb is not None else None}
 q.append({'name':n,'inc':inc,'bound':bound,'ob':ob,'bd':bd,'gaps':gps,'adverse':inc==-1 or bound==-1,'gap_increase':[k for k,v in gps.items() if v is not None and v[1]>v[0]],'csv_gap_increase':float(rows[n]['cand_gap'])>float(rows[n]['base_gap'])})
ad={x['name'] for x in q if x['adverse']};gd={x['name'] for x in q if x['gap_increase']}
graw={x['name'] for x in q if 'final' in x['gap_increase']};gcsv={x['name'] for x in q if x['csv_gap_increase']}
assert len(q)==1000 and len(ad)==296 and len(gd)==345
qorig={x['name']:x for x in jf(P/'derived/paired-limits.json')};assert len(qorig)==1000
for x in q:
 a=qorig[x['name']];assert a['incumbent_change']==x['inc'] and a['bound_change']==x['bound'] and a['gaps']==x['gaps']
assert ad=={x['name'] for x in jf(P/'derived/adverse-paired-limits.json')}
strict={s:[] for s in ['raw','csv']};delta={s:[] for s in ['raw','csv']}
for n in names:
 for source in ['raw','csv']:
  b,c=[rawdict[n,a]['wall'] for a in ['base','cand']] if source=='raw' else [Fraction(rows[n][a+'_time']) for a in ['base','cand']]
  if c-b>5:delta[source].append(n)
  if c>2*b and c-b>5:strict[source].append(n)
assert not strict['raw'] and not strict['csv'] and len(delta['raw'])==61 and delta['raw']==delta['csv']
# Completeness of every adverse and cost evidence table.
def table_names(s):return re.findall(r'\\path\{([^}]+)\}',(P/s).read_text())
assert set(table_names('tables/adverse.tex'))==ad
assert set(table_names('tables/wall-increases.tex'))==set(delta['raw'])
assert set(table_names('tables/losses.tex'))==set(losses)
over=[n for n in names if any(rawdict[n,a]['wall']>60 or finite(rawdict[n,a].get('solver_time')) is not None and rawdict[n,a]['solver_time']>60 for a in ['base','cand'])]
assert set(over)=={x['name'] for x in jf(P/'derived/overruns.json')}
proc={a:[x for x in raw if x['arm']==a and (x['killed'] or x['rc']!=0 or x['status'] not in ['optimal','feasible','infeasible','time_limit'])] for a in ['base','cand']}
assert proc==jf(P/'derived/process.json')
# Original canonical/download equality and immutable Git object references.
intake=jf(P.parent/'artifact-intake.json')
for f,e in intake['files'].items():
 orig=(D/f).read_bytes();assert sha(orig)==e['sha256'];assert orig==Path(e['canonical']).read_bytes();assert orig==subprocess.check_output(['git','-C',str(R),'show','977bc55b0fdd7d724a2b17605525b12b52a94a2b:report/data/discopt-book-star-cuts/41010901828/'+f])
origin=Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911/results.jsonl')
originbase=[s for s in origin.read_bytes().splitlines(keepends=True) if json.loads(s)['arm']=='base'];actualbase=[s for s in (D/'results.jsonl').read_bytes().splitlines(keepends=True) if json.loads(s)['arm']=='base'];assert originbase==actualbase
# Apply boundaries: only disjoint additions and one literal include.
app=jf(P/'root-apply-manifest.json');changes=[x for x in app['operations'] if x['operation']!='add'];assert len(changes)==1 and changes[0]['destination']=='report/main.tex'
before=(P/'main-preimage.tex').read_bytes();after=(P/'main-proposed.tex').read_bytes();snippet=b'\\include{chapters/pending-book-r2}\n\n';assert before.count(b'\\appendix')==1;assert after==before.replace(b'\\appendix',snippet+b'\\appendix')
assert all(x['destination'].startswith('report/data/pending-book-r2/') or x['destination']=='report/chapters/pending-book-r2.tex' for x in app['operations'] if x['operation']=='add')
# Whole-proposal include graph in memory, using exactly staged proposed bytes, no shared write.
bydest={x['destination']:(P/x['source']).read_bytes() for x in app['operations']};seen=[];labels=Counter()
def walk(s):
 b=bydest[s].decode();seen.append(s);labels.update(re.findall(r'\\label\{([^}]+)\}',b))
 for f in re.findall(r'\\(?:input|include)\{([^}]+)\}',b):
  t='report/'+f+('' if Path(f).suffix else '.tex');assert t in bydest,t;walk(t)
walk('report/chapters/pending-book-r2.tex');assert all(v==1 for v in labels.values())
summary={'scope':'Independent whole report-proposal numerical/inventory check, not official R2 DATA acceptance','classes':{a:dict(Counter(cl[n,a] for n in names)) for a in ['base','cand']},'gained':gains,'lost':[{'name':n,'borderline':rawdict[n,'base']['wall']>55,'base_wall':rawdict[n,'base']['wall'],'cand_wall':rawdict[n,'cand']['wall']} for n in losses],'cohorts':results,'paired_limits':len(q),'material_adverse':len(ad),'gap_increase':len(gd),'intersection':len(ad&gd),'distance_only':len(gd-ad),'directional_only':len(ad-gd),'raw_final_gap_increase':len(graw),'csv_final_gap_increase':len(gcsv),'raw_final_only':sorted(graw-gcsv),'csv_final_only':sorted(gcsv-graw),'strict':strict,'wall_increases_gt5':delta,'process_kills':{a:[r['name'] for r in xs] for a,xs in proc.items()},'origin_base_lines_exact':len(originbase),'proposed_graph_files':len(seen),'proposed_graph_labels':list(labels),'apply_single_insert_exact':True,'all_scientific_original_hashes_match':True}
(A/'independent-checks.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
