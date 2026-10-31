"""Diagnostic contract checks; no committed production regression is claimed."""
from fractions import Fraction as F
from random import Random
from generic31 import matrix,price
import json,hashlib
from pathlib import Path

def fan(a,b,g,d,e):
    return a*a+b*b+g*g+d*d+e*e-2*a*b-2*b*g-2*g*d-2*d*e+2*a*g+2*b*d+2*g*e

rng=Random(20261030)
for k in range(120):
    a,b,g,d,e=[F(rng.randrange(20),rng.randrange(1,20)) for _ in range(5)]
    v=fan(a,b,g,d,e)
    assert v==(b-g+d-e)**2+a*a+2*a*g+2*(e-a)*b
    assert v==(a-b+g-d)**2+e*e+2*e*g+2*(a-e)*d and v>=0

# A graph atom, including boundary/singular data, cannot be separated.
singular=0
for atom in [[F(0)]*4,[F(1)]*4,[F(0),F(1,3),F(0),F(0)],[F(1,2)]*4]:
    B=matrix(atom,[x*x for x in atom],[atom[i]*atom[i+1] for i in range(3)])
    (v,s),n=price(B);assert v>=0;singular+=n

# Nonpositive arbitrary query data need generic pricing without compact promises.
B=matrix([F(0)]*4,[F(-1),F(0),F(0),F(0)],[F(0)]*3)
assert price(B)[0][0]==-1
B=[[F(0)]*5 for _ in range(5)]
assert price(B)[0][0]==0 and price(B)[1]>0

# Released exact strong-triple witness, independently evaluated in the fan form.
m=list(map(F,['21/200','69/250','69/250','21/200']))
q=list(map(F,['3/50','181/1000','181/1000','3/50']))
e=list(map(F,['19/200','0','19/200']))
B=matrix(m,q,e);s=list(map(F,[3,3,1,3,3]))
assert sum(s[i]*B[i][j]*s[j] for i in range(5) for j in range(5))==-F(67,500)
(v,s),_=price(B);assert v<0
p=Path(__file__).resolve().parent
(p/'math-checks.json').write_text(json.dumps({'status':'PASS','fan_fixtures':120,'graph_atoms':4,'singular_systems_skipped_on_graph_atoms':singular,'arbitrary_negative_square_and_zero_matrix':True,'strong_triple_witness_q3':'-67/500','strong_triple_witness_generic_simplex_value':str(v),'source_hashes':{f:hashlib.sha256((p/f).read_bytes()).hexdigest() for f in ['generic31.py','check_math.py']}},indent=2)+'\n')
print('diagnostic math checks PASS')
