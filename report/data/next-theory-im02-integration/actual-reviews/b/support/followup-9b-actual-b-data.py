from pathlib import Path
import csv,json,gzip,math,hashlib,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=R/'report/data/discopt-onehot-transport-floor/41036228871';ref={r['name']:r for r in csv.DictReader(gzip.open(P/'packet/intake/reference/instancedata.csv.gz','rt'),delimiter=';')}
origin=gzip.decompress((P/'packet/intake/origin40616068911/results.jsonl.gz').read_bytes()).splitlines(keepends=True);originbase=[b for b in origin if json.loads(b)['arm']=='base'];out={}
for pre in ['discopt-onehot-transport-floor/41036228871','discopt-book-star-cuts/41010901828']:
 p=R/'report/data'/pre;rawlines=(p/'results.jsonl').read_bytes().splitlines(keepends=True);raw=[json.loads(b) for b in rawlines];by={(r['name'],r['arm']):r for r in raw};rows=list(csv.DictReader((p/'instances.csv').open()));sgm=lambda a:math.expm1(sum(math.log1p(v) for v in a)/len(a));finished=lambda r,arm:r[arm+'_class'] in ['solved','unverified'];pair=[r for r in rows if r['base_class']==r['cand_class']=='limit'];adverse=set();directional=set();counts={}
 def compare(a,b,sense,bound=False):
  if a is None and b is None:return 'missing'
  if a is None:return 'better'
  if b is None:return 'worse'
  if abs(a-b)<=1e-6+1e-4*max(1,abs(a)):return 'same'
  better=(b<a) if sense=='min' else (b>a)
  if bound:better=not better
  return 'better' if better else 'worse'
 for field in ['objective','bound']:
  c=collections.Counter()
  for r in pair:
   name=r['instance'];sense='max' if ref[name]['objsense']=='max' else 'min'
   change=compare(by[name,'base'].get(field),by[name,'cand'].get(field),sense,field=='bound');c[change]+=1
   if change=='worse':adverse.add(name)
   if change in ['worse','better']:directional.add(name)
  counts[field]=dict(c)
 common=[r for r in rows if finished(r,'base') and finished(r,'cand')];timings={}
 for mode in ['csv','raw']:
  values=[];cv=[]
  for a in ['base','cand']:
   ts=[float(r[a+'_time']) if mode=='csv' else by[r['instance'],a]['wall'] for r in rows]
   values.append(sgm([t if finished(r,a) else 60 for r,t in zip(rows,ts)]));cv.append(sgm([float(r[a+'_time']) if mode=='csv' else by[r['instance'],a]['wall'] for r in common]))
  timings[mode]={'sgm':values,'ratio':values[1]/values[0],'common_ratio':cv[1]/cv[0]}
 rawincreases=[r['instance'] for r in pair if by[r['instance'],'cand']['wall']>by[r['instance'],'base']['wall']];csvincreases=[r['instance'] for r in pair if float(r['cand_time'])>float(r['base_time'])]
 baselines=[b for b in rawlines if json.loads(b)['arm']=='base'];assert baselines==originbase
 out[pre]={'raw_count':len(raw),'unique_pairs':len(by),'csv_count':len(rows),'base_lines_exact_origin':len(baselines),'base_lines_sha256':hashlib.sha256(b''.join(baselines)).hexdigest(),'classes':{a:dict(collections.Counter(r[a+'_class'] for r in rows)) for a in ['base','cand']},'gains':[r['instance'] for r in rows if finished(r,'cand') and not finished(r,'base')],'losses':[r['instance'] for r in rows if finished(r,'base') and not finished(r,'cand')],'timings':timings,'paired_limits':len(pair),'direction_counts':counts,'directional_union':len(directional),'adverse_union':len(adverse),'killed':[sum(r['killed'] for r in raw if r['arm']==a) for a in ['base','cand']],'paired_limit_raw_wall_increases':len(rawincreases),'paired_limit_csv_wall_increases':len(csvincreases),'hidden_raw_wall_increases':len(set(rawincreases)-set(csvincreases))}
Path('/tmp/followup-9b-actual-b-data.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
