from pathlib import Path
import pypdf,hashlib,json
D=Path(__file__).parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report/report')
a=pypdf.PdfReader(D.parent/'forest-report-preview-01/pass-02/wrapper.pdf');b=pypdf.PdfReader(R/'data/scip-binary-count-forest-b4/41283635455/accepted-private-report-v1/original-report.pdf')
def canon(x):
 if hasattr(x,'get_object'):x=x.get_object()
 if isinstance(x,dict):
  d={str(k):canon(v) for k,v in x.items() if k not in ['/Length','/Filter','/DecodeParms']}
  if hasattr(x,'get_data'):d['$stream']=hashlib.sha256(x.get_data()).hexdigest()
  return d
 if isinstance(x,list):return [canon(v) for v in x]
 if isinstance(x,bytes):return x.hex()
 return str(x)
x=canon(next(iter(a.pages[2]['/Resources']['/XObject'].values())).get_object()['/Resources']);y=canon(b.pages[0]['/Resources'])
(D/'pdf-resource-original.json').write_text(json.dumps(y,indent=2)+'\n');(D/'pdf-resource-imported.json').write_text(json.dumps(x,indent=2)+'\n')
def diff(a,b,p=''):
 if type(a)!=type(b): print(p,'type',type(a),type(b));return
 if isinstance(a,dict):
  for k in a.keys()|b.keys():
   if k not in a or k not in b: print(p+'/'+k,'missing',k in a,k in b)
   else:diff(a[k],b[k],p+'/'+k)
 elif isinstance(a,list):
  if a!=b:print(p,'list',a,b)
 elif a!=b:print(p,repr(a),repr(b))
diff(x,y)

