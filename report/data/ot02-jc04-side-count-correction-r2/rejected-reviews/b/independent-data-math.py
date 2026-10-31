import json,pathlib,csv,collections,math,re,itertools
from fractions import Fraction as F
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');O=pathlib.Path(__file__).parent;D=R/'report/data/ot02-results-41097288193-b883/evidence/intake';raw=[json.loads(x) for x in (D/'canonical/results.jsonl').read_text().splitlines()];records={(x['arm'],x['name']):x for x in raw};rows=list(csv.DictReader((D/'canonical/instances.csv').open()));pairs=json.loads((D/'intake/paired-all1609.json').read_text());leaf=(R/'report/chapters/evidence/ot02-results-41097288193-b883.tex').read_text();checks=[]
def ck(v,label):
 if not v:raise AssertionError(label)
 checks.append(label)
ck(len(raw)==len(records)==3218 and len(rows)==len(pairs)==1609,'all raw/CSV/pair identities')
for p in pairs:
 n=p['instance'];c=next(x for x in rows if x['instance']==n);ck(c==p['csv'],'full CSV '+n)
 for arm in ['base','cand']:
  ck({k:v for k,v in p[arm].items() if k!='class'}==records[arm,n],'raw pair '+arm+' '+n)
 cls={'solved':'S','limit':'L','wrong':'W','error':'E','unverified':'U'};sts={'optimal':'o','time_limit':'t','infeasible':'i',None:'x'}
 def display(x,fmt):return '--' if x is None else format(x,fmt)
 def pair(field,fmt):return display(p['base'][field],fmt)+' / '+display(p['cand'][field],fmt)
 name=n.replace('_',r'\_');status=' / '.join(cls[p[a]['class']]+'/'+sts[p[a]['status']] for a in ['base','cand']);expected='\\texttt{\\seqsplit{'+name+'}} & '+status+' & '+pair('wall','.6f')+' & '+pair('solver_time','.2f')+' & '+pair('nodes','.0f')+' & '+format(p['cand']['wall']-p['base']['wall'],'.6f')+r' \\'
 ck(expected in leaf,'readable cost/status/node row '+n)
classes={a:dict(collections.Counter(p[a]['class'] for p in pairs)) for a in ['base','cand']};finished=lambda p,a:p[a]['class'] in ['solved','unverified'];common=[p for p in pairs if all(finished(p,a) for a in ['base','cand'])];lost=[p['instance'] for p in pairs if finished(p,'base') and not finished(p,'cand')];gains=[p['instance'] for p in pairs if not finished(p,'base') and finished(p,'cand')];strict=[p['instance'] for p in pairs if F(p['cand']['wall'])>2*F(p['base']['wall']) and F(p['cand']['wall'])>F(p['base']['wall'])+5];over=[p['instance'] for p in pairs if F(p['cand']['wall'])>F(p['base']['wall'])+5]
ck(lost==['blend480','fo8'] and not gains and not strict and len(common)==796,'finish/strict slowdown arithmetic');ck(over==['autocorr_bern20-10','clay0205hfsg','truck'],'all >5s costs')
sgm={}
for tag,pop in [('full',pairs),('common',common)]:
 vals=[]
 for a in ['base','cand']:
  times=[float(p['csv'][a+'_time']) if finished(p,a) else 60 for p in pop];vals.append(math.expm1(math.fsum(math.log1p(x) for x in times)/len(times)))
 sgm[tag]={'base':vals[0],'cand':vals[1],'ratio':vals[1]/vals[0]}
ck(abs(sgm['full']['ratio']-1.013617062633995)<1e-13 and abs(sgm['common']['ratio']-1.03771943525674)<1e-13,'SGM summaries independent floating corroboration only')
qpop={}
for tag,choose in [('both',lambda p:all(p[a]['class']=='limit' for a in ['base','cand'])),('any',lambda p:any(p[a]['class']=='limit' for a in ['base','cand']))]:
 pp=[p for p in pairs if choose(p)];qpop[tag]={'n':len(pp),'incumbents':[sum(p[a]['objective'] is not None for p in pp) for a in ['base','cand']],'bounds':[sum(p[a]['bound'] is not None for p in pp) for a in ['base','cand']],'incumbent_missing':dict(collections.Counter(tuple(p[a]['objective'] is not None for a in ['base','cand']) for p in pp))}
ck(qpop['both']['n']==800 and qpop['any']['n']==802,'fixed limit populations');ck(qpop['both']['incumbents']==[633,633] and qpop['both']['bounds']==[740,743],'masked missing/present scalar counts')
# Universal formula derivations are assessed in review.md; these finite fixtures are independent corroboration.
fixtures=0
for A in [(F(1),F(3)),(F(-2),F(5))]:
 V=(F(1,2),F(1,3));c=(F(2),F(3))
 for p0 in [F(i,10) for i in range(21)]:
  p=(p0,(1-V[0]*p0)/V[1])
  if not all(0<=p[i]<=c[i] for i in range(2)):continue
  for beta in [F(-7),F(0),F(6,5),F(19)]:
   dual=beta+sum(c[i]*max(0,A[i]-beta*V[i]) for i in range(2));value=sum(A[i]*p[i] for i in range(2));slack=sum(max(0,A[i]-beta*V[i])*(c[i]-p[i])+max(0,beta*V[i]-A[i])*p[i] for i in range(2));ck(dual-value==slack and slack>=0,'dual-price fixture');fixtures+=1
# Independently authenticate all stored JC04 final rows against exact ideal rows and support errors.
J=O/'recovered/P';res=json.loads((J/'results.json').read_text());source=json.loads((J/'source-map.json').read_text());exports=vertices=0;significant=collections.Counter();ownsignificant=collections.Counter();statuses=collections.defaultdict(collections.Counter)
for row in res:
 method=row['method'];statuses[method][row['status']]+=1;ck(row['general_combination_implication']=='UNKNOWN_NOT_SOLVED','no invented implication '+str(row['root']))
 if 'C' not in row:continue
 tr=source['triples'][str(row['root'])];a,b=map(F,tr['scalar_box']);u,w=map(F,row['direction']);poly=([ -a*u*u,u*u-2*a*u*w,2*u*w-a*w*w,w*w] if row['side']=='A' else [b*u*u,2*b*u*w-u*u,b*w*w-2*u*w,-w*w]);ck(list(map(F,row['polynomial']))==poly,'centered polynomial')
 ideal={}
 for col,coef in zip(tr['columns'],poly[1:]):ideal[str(col)]=ideal.get(str(col),F(0))-coef
 ideal={k:v for k,v in ideal.items() if v};scale=max(map(abs,ideal.values()));ideal={k:v/scale for k,v in ideal.items()};rhs=poly[0]/scale
 ck(ideal=={k:F(v) for k,v in row['exact'].items()} and rhs==F(row['exact_rhs']),'alias-before-scale ideal row')
 C={k:F(float.fromhex(v)) for k,v in row['C'].items()};B=F(float.fromhex(row['B']));boxes={k:tuple(map(F,v)) for k,v in row['boxes'].items()};E=sum(max((C[k]-ideal[k])*boxes[k][0],(C[k]-ideal[k])*boxes[k][1]) for k in C);ck(E==F(row['E']) and B>=rhs+E,'signed support error/upward RHS')
 for point in itertools.product(*boxes.values()):ck(sum((C[k]-ideal[k])*v for k,v in zip(boxes,point))<=E,'box vertex');vertices+=1
 query={str(k):F(v) for k,v in zip(tr['columns'],tr['query'])};violation=sum(C[k]*query[k] for k in C)-B;n2=sum(x*x for x in C.values());ck(violation==F(row['violation']) and n2==F(row['norm2']),'represented violation/norm')
 lo,hi=map(F,row['efficacy']);ck(lo<=hi and (lo*lo*n2<=violation*violation<=hi*hi*n2 if violation>=0 else hi*hi*n2<=violation*violation<=lo*lo*n2),'efficacy squared enclosure')
 if lo>F(0.0001):significant[method]+=1;ownsignificant[method]+=row['same_triple_fixed_satisfied']
 exports+=1
ck(exports==668 and vertices==4202 and significant=={'old':37,'fixed':24,'midpoint':19,'mean':32,'finite':37},'all780/668/4202/counts');ck(ownsignificant=={'old':13,'fixed':0,'midpoint':13,'mean':13,'finite':13},'same-triple significant counts')
result={'status':'PASS','checks':len(checks),'ot02':{'raw':len(raw),'paired':len(pairs),'displayed_paired_rows':1609,'classes':classes,'lost':lost,'gains':gains,'strict_slowdown':strict,'added_wall_over5':over,'sgm_float_corroboration':sgm,'quality_counts':{k:{x:y for x,y in v.items() if x!='incumbent_missing'} for k,v in qpop.items()}},'dual_price_fixtures':fixtures,'jc04':{'records':len(res),'exports':exports,'vertices':vertices,'significant':dict(significant),'own_significant':dict(ownsignificant),'statuses':{k:dict(v) for k,v in statuses.items()}},'limits':'Own fixture checks do not replace universal proofs, complete source authority or full mathematical/report review. SGM values use ordinary floating arithmetic for corroboration.'}
(O/'independent-data-math.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
