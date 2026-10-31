"""R142 affine-form differences over already checked shared root intervals."""
from fractions import Fraction as Q

def upper_difference(source,target,facts):
 delta={}
 for sign,form in [(1,target),(-1,source)]:
  for index,coefficient in form['terms']:
   assert isinstance(index,int)and 0<=index<len(facts)
   delta[index]=delta.get(index,Q(0))+sign*Q(coefficient)
 bound=Q(target['linear'])-Q(source['linear'])
 for index,coefficient in delta.items():
  lower,upper=Q(facts[index]['lower']),Q(facts[index]['upper']);assert lower<=upper
  bound+=coefficient*(upper if coefficient>=0 else lower)
 return bound

def generate(rows,anchor,facts):
 assert isinstance(anchor,int)and 0<=anchor<len(rows);removed={}
 for i,row in enumerate(rows):
  if i==anchor:continue
  target=rows[anchor];L,U=Q(row['left']),Q(row['right']);jL,jU=Q(target['left']),Q(target['right']);difference=upper_difference(row['form'],target['form'],facts);s=Q(target['slope'])-Q(row['slope'])
  if jL<=L<=U<=jU and difference+max(s*L,s*U)<=0:removed[i]=dict(anchor=anchor,upper_difference=difference)
 out=dict(anchor=anchor,removed=removed,retained=[i for i in range(len(rows))if i not in removed]);verify(rows,out,facts);return out

def verify(rows,proof,facts):
 anchor=proof['anchor'];assert isinstance(anchor,int)and 0<=anchor<len(rows);retained=proof['retained'];removed={int(i):edge for i,edge in proof['removed'].items()}
 assert len(retained)==len(set(retained))and anchor in retained and set(retained).isdisjoint(removed)and set(retained)|set(removed)==set(range(len(rows)))
 for i,edge in removed.items():
  assert edge['anchor']==anchor;row,target=rows[i],rows[anchor];L,U=Q(row['left']),Q(row['right']);assert Q(target['left'])<=L<=U<=Q(target['right']);bound=upper_difference(row['form'],target['form'],facts);assert Q(edge['upper_difference'])==bound;s=Q(target['slope'])-Q(row['slope']);assert bound+s*L<=0 and bound+s*U<=0
 return dict(removed=len(removed),retained=len(retained),data_only=True)
