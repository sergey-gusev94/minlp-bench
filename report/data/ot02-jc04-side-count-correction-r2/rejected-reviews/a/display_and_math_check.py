from pathlib import Path
from fractions import Fraction as F
import json,re,itertools,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent;fail=[]
def ck(ok,x):
 if not ok:fail.append(x)
source=(R/'report/chapters/evidence/ot02-results-41097288193-b883.tex').read_text();paired=json.loads((R/'report/data/ot02-results-41097288193-b883/evidence/intake/intake/paired-all1609.json').read_text());pm={e['instance']:e for e in paired}
def parse(block):
 rows=[]
 for line in block.splitlines():
  m=re.match(r'\\texttt\{\\seqsplit\{(.*?)\}\} & (.*) \\\\$',line)
  if m:rows.append((m[1].replace('\\_','_'),m[2].split(' & ')))
 return rows
def fmt(x,n):return '--' if x is None else f'{x:.{n}f}'
def both(e,field,n):return fmt(e['base'].get(field),n)+' / '+fmt(e['cand'].get(field),n)
start=source.index('\\subsection{Appendix: all 1609');stop=source.index('\\subsection',start+20);costrows=parse(source[start:stop]);costcodes={'solved':'S','limit':'L','wrong':'W','error':'E','unverified':'U'};statuscodes={'optimal':'o','time_limit':'t','infeasible':'i',None:'x'}
for name,cells in costrows:
 e=pm[name];expected=[' / '.join(costcodes[e[a]['class']]+'/'+statuscodes.get(e[a]['status'],'?') for a in ['base','cand']),both(e,'wall',6),both(e,'solver_time',2),both(e,'nodes',0),f'{e["cand"]["wall"]-e["base"]["wall"]:.6f}'];ck(cells==expected,['cost table',name,cells,expected])
start=source.index('\\subsection{Appendix: fixed limit-quality');stop=source.index('\\subsection',start+20);qrows=parse(source[start:stop]);changes={-1:'-',1:'+',0:'=',None:'?'}
for name,cells in qrows:
 q=pm[name]['quality'];expected=['B' if q['both_limit'] else 'A','F' if q['reference_primal_normalized'] is not None else 'X',''.join(str(int(q['incumbent_presence'][a])) for a in ['base','cand']),''.join(str(int(q['bound_presence'][a])) for a in ['base','cand']),'?' if not any(q['incumbent_presence'].values()) else changes[q['incumbent_change']],'?' if not any(q['bound_presence'].values()) else changes[q['bound_change']]]
 expected+=[' / '.join(fmt(q[field][a],6) for a in ['base','cand']) for field in ['final_gap','primal_gap','dual_gap']];ck(cells==expected,['quality table',name,cells,expected])
ck(len(costrows)==1609 and len(set(n for n,_ in costrows))==1609,'cost membership');ck(len(qrows)==802 and len(set(n for n,_ in qrows))==802,'quality membership')
# Own exact fixtures, with all arithmetic in Fraction and no saved checker or calculator imports.
price_count=0
for p0,beta in itertools.product([F(0),F(1,4),F(1,2),F(1)],[F(-3),F(0),F(6,5),F(7)]):
 V=[F(1),F(2)];p=[p0,(1-p0)/2];c=[F(1),F(1,2)];A=[F(7,5),F(11,4)];value=sum(a*x for a,x in zip(A,p));D=beta+sum(cap*max(F(0),a-beta*v) for cap,a,v in zip(c,A,V));slack=sum(max(F(0),a-beta*v)*(cap-x)+max(F(0),beta*v-a)*x for cap,a,v,x in zip(c,A,V,p));ck(sum(v*x for v,x in zip(V,p))==1 and D-value==slack>=0,'price proof fixture');price_count+=1
scale_count=0
for k in [-20,-1,0,3,20]:
 lam=F(2)**k
 for A,B,C,D,E,t in [(F(1),F(0),F(4),F(0),F(3),F(5)),(F(4),F(4),F(1),F(1),F(2),F(7,3))]:
  tp=t/lam;ck((lam*lam*A)*tp*tp+(lam*B)*tp+C==A*t*t+B*t+C and (lam*D)*tp+E==D*t+E,'ray restriction covariance');alpha=F(17,3);ap=alpha/lam;ck((1/ap)/lam==1/alpha,'coefficient division return');scale_count+=1
# Negative support errors are valid: rounding coefficient downward on a positive box.
delta=F(-1,8);L,U=F(2),F(3);support=max(delta*L,delta*U);ck(support<0 and all(delta*x<=support for x in [L,(L+U)/2,U]),'signed support fixture')
result={'status':'PASS' if not fail else 'FAIL','failures':fail,'complete_printed_cost_rows':len(costrows),'complete_printed_quality_rows':len(qrows),'finite_price_exact_fixtures':price_count,'ray_scaling_and_coefficient_return_exact_fixtures':scale_count,'negative_support_fixture':str(support),'limits':'Finite fixtures corroborate the independently read algebra; they are not universal-proof substitutes, native runs or full historical theory recertification.'}
(O/'display-and-math-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
