from pathlib import Path
from fractions import Fraction as F
import json,math,hashlib
P=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent
commands=json.loads((P/'commands.json').read_text());cmd=next(r for r in reversed(commands) if Path(r['argv'][0]).name=='dyadic' and 'dyadic-fixtures' in r['stdout']);out=(P/cmd['stdout']).read_text().splitlines();lines=(P/'dyadic-fixtures.tape').read_text().splitlines();data=json.loads((P/'dyadic-fixtures-exact.json').read_text());assert lines==data['input'];assert hashlib.sha256((P/'dyadic-fixtures.tape').read_bytes()).hexdigest()==cmd['stdin_sha256']
def norm(x):
 n=x.numerator;e=1-x.denominator.bit_length()
 if not n:return 0,0
 while not n&1:n//=2;e+=1
 return n,e
vals=[];refusals=0;maxraw=0;maxstored=0
for ix,line in enumerate(lines):
 p=line.split();op=p[0];x=None;raw=0
 if op=='F':
  z=float.fromhex(p[1]) if p[1] not in ['nan','inf','-inf'] else float(p[1]);x=F(z) if math.isfinite(z) else None
 elif op in ['A','M','C','N']:
  try:indices=list(map(int,p[1:]));valid=all(0<=i<ix and vals[i] is not None for i in indices)
  except ValueError:valid=False
  if valid:
   a=vals[indices[0]];an,ae=norm(a)
   if op=='N':x=-a
   else:
    b=vals[indices[1]];bn,be=norm(b)
    if op=='C':x=F((a>b)-(a<b))
    elif op=='M':
     if abs(an).bit_length()+abs(bn).bit_length()<=127:x=a*b;raw=abs(an*bn).bit_length()
    else:
     e=min(ae,be)
     if not an or not bn:x=a+b;raw=max(abs(an).bit_length(),abs(bn).bit_length())
     elif max(abs(an).bit_length()+ae-e,abs(bn).bit_length()+be-e)<=120:
      aa=an<<(ae-e);bb=bn<<(be-e);x=a+b;raw=max(abs(aa).bit_length(),abs(bb).bit_length(),abs(aa+bb).bit_length())
 if x is not None:
  n,e=norm(x);raw=max(raw,abs(n).bit_length());maxraw=max(maxraw,raw)
  if abs(n).bit_length()>120 or not -4096<=e<=4096:x=None
 if x is None:assert out[ix]=='R' and data['expected'][ix]=='REFUSE';refusals+=1
 else:
  n,e=norm(x);assert out[ix]==f'{(n>0)-(n<0)} {abs(n)} {e}' and x==F(data['expected'][ix]);maxstored=max(maxstored,abs(n).bit_length())
 vals.append(x)
assert len(out)==len(lines)+1
summary=dict(operations=len(lines),refusals=refusals,raw_bits=maxraw,stored_bits=maxstored,native=out[-1],all_pass=True)
(O/'fixture-check.json').write_text(json.dumps(summary,indent=2)+'\n');print(summary)
