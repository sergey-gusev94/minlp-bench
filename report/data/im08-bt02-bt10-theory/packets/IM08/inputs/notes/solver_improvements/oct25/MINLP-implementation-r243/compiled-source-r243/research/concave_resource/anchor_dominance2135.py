"""Exact envelope-endpoint dominance reference. Data-only, not original-model admission."""
from fractions import Fraction as Q

def normalized(rows):
 out=[]
 for r in rows:
  lo,up,left,right,slope=map(Q,[r['lower'],r['upper'],r['left'],r['right'],r['slope']])
  assert lo<=up and left<=right
  out.append((lo,up,left,right,slope))
 return out

def generate(rows,anchors):
 data=normalized(rows);anchors=list(anchors);assert len(anchors)==len(set(anchors))and anchors
 assert all(isinstance(j,int)and 0<=j<len(data)for j in anchors)
 removed={}
 for i,(lo,up,L,U,s)in enumerate(data):
  if i in anchors:continue
  for j in anchors:
   jl,ju,jL,jU,js=data[j]
   if jL<=L<=U<=jU and ju-lo+max((js-s)*L,(js-s)*U)<=0:
    removed[i]=j;break
 out=dict(anchors=anchors,removed=removed,retained=[i for i in range(len(data))if i not in removed])
 verify(rows,out);return out

def verify(rows,proof):
 data=normalized(rows);anchors=proof['anchors'];retained=proof['retained'];removed={int(i):j for i,j in proof['removed'].items()}
 assert anchors and len(anchors)==len(set(anchors))and len(retained)==len(set(retained))
 assert all(isinstance(i,int)and 0<=i<len(data)for i in anchors+retained)
 assert set(anchors)<=set(retained)
 assert set(retained).isdisjoint(removed)and set(retained)|set(removed)==set(range(len(data)))
 for i,j in removed.items():
  assert isinstance(j,int)and j in anchors and j in retained
  lo,up,L,U,s=data[i];jl,ju,jL,jU,js=data[j]
  assert jL<=L and U<=jU
  assert ju-lo+(js-s)*L<=0 and ju-lo+(js-s)*U<=0
 return dict(retained=len(retained),removed=len(removed),strict_data_only=True)
