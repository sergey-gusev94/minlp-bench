"""New explicit fixtures, writing every model coefficient; no source execution."""
from pathlib import Path
import json
def label(lo,hi,p=0,r=0):return dict(guard=[[-1,str(lo)],[1,str(-hi)]],p=str(p),r=str(r))
def menu(i,labels):return dict(coordinate=i,labels=labels)
a=[label(0,0),label(1,2,r='1/8')]
models=[dict(id='interior',bounds=[[0,2],[0,2]],H=[[4,-2],[-2,4]],g=[-3,-3],c='9/2',arcs=[[1,0,0],[0,1,1]],menus=[menu(0,a),menu(1,a)]),dict(id='point',bounds=[[0,2]],H=[[2]],g=[-3],c='9/4',arcs=[],menus=[menu(0,[label(0,2),label(1,1,r=-1)])]),dict(id='shared',bounds=[[0,3],[0,3]],H=[[4,-1],[-1,3]],g=[-3,1],c='-1/7',arcs=[[1,0,'1/2'],[0,1,1]],menus=[menu(0,[label(0,2,p=2,r=1),label(1,3,p=-1,r=2),label(1.5,1.5,r=-1),label(3,2)]),menu(0,[label(0,1),label(1,3,r='1/2')]),menu(1,[label(0,0),label(1,3,p='-1/2',r='1/3'),label(0,3,r='3/4')])]),dict(id='singular',bounds=[[0,2],[0,2]],H=[[2,-2],[-2,2]],g=[1,0],c=0,arcs=[[0,1,0],[1,0,0]],menus=[menu(0,a),menu(1,a)]),dict(id='zero_width',bounds=[[1,1]],H=[[0]],g=[0],c=0,arcs=[],menus=[menu(0,[label(0,2),label(1,1,r=1)])]),dict(id='dominance',bounds=[[0,2]],H=[[2]],g=[-2],c=0,arcs=[],menus=[menu(0,[label(0,2),label(0,2,r=2),dict(guard=[[0,1]],p='0',r='-100')])])]
# Decimal literal above is exactly 3/2; store rational strings to avoid implicit float semantics.
models[2]['menus'][0]['labels'][2]=label(1.5,1.5,r=-1)
for row in models[2]['menus'][0]['labels'][2]['guard']:row[1]='3/2' if row[0]<0 else '-3/2'
Path(__file__).with_name('models.json').write_text(json.dumps(models,indent=2)+'\n')
