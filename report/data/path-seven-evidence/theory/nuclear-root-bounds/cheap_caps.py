"""Exact automatic-candidate diagnostic on already source-certified captured OSiL inputs."""
from pathlib import Path
from fractions import Fraction as F
import sys,json
from kernel import normalization_cap,peak_check
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P/'antecedents/research-20260922/benchmark-observations/code/review_nuclear'))
import parse,nstruct
original_load=parse.load
original_parse=parse.ET.parse
parse.ET.parse=lambda path:original_parse(P/'inputs/osil'/Path(path).name)
nstruct.load=original_load
out=[]
for prior in json.loads((P/'checks.json').read_text())['results']:
 name=prior['name'];_,_,_,_,S=nstruct.analyze(name)
 N=S['N'];G=[[S['G'].get((i,j),F(0)) for j in range(N)] for i in range(N)]
 h=[F(prior['KF'])]*N;V=[S['Vw'][i] for i in range(N)];c=[S['peak'][i,S['T']-1] for i in range(N)]
 beta=normalization_cap(G,h,V,c)
 assert peak_check(G,h,[V[i]*h[i] for i in range(N)],V,c,beta)[0]
 rowsum=h[0]*max(map(sum,G));optimized=F(prior['best'])
 out.append(dict(name=name,automatic_exact=str(beta),rowsum_exact=str(rowsum),historical_optimized_exact=str(optimized),automatic_better_than_rowsum=beta<rowsum,authority='same captured OSiL and K source proof as checks.json; new exact candidate, not native solve'))
# Nonuniform physical weights, caps and reactivity upper bounds.
G=[[F(1),F(1,2)],[F(0),F(2)]];h=[F(2),F(3)];V=[F(1),F(2)];c=[F(1),F(1)]
beta=normalization_cap(G,h,V,c);assert peak_check(G,h,[V[i]*h[i] for i in range(2)],V,c,beta)[0]
(P/'cheap-caps.json').write_text(json.dumps(dict(status='PASS',results=out,nonuniform_fixture='PASS',note='weaker than optimized historical certificate on all18; cheaper automatic acquisition'),indent=2)+'\n')
print('PASS: 18 exact automatic normalization candidates; nonuniform fixture; improved row-sum on',sum(x['automatic_better_than_rowsum'] for x in out),'cases; no speed claim')
