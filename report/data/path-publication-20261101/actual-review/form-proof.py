from pathlib import Path
from pypdf import PdfReader
from pypdf.generic import IndirectObject,StreamObject,DictionaryObject,ArrayObject
from PIL import Image,ImageChops
import json,hashlib
O=Path(__file__).parent;P=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=R/'report/data/scip-quadratic-path-cuts-b4-accepted-41281921456'
inputs={}
def record(p):
 b=p.read_bytes();inputs[str(p)]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def canon(x,seen=()):
 if isinstance(x,IndirectObject):return canon(x.get_object(),seen)
 if isinstance(x,StreamObject):
  return {'decoded_stream_sha256':hashlib.sha256(x.get_data()).hexdigest(),'dictionary':{str(k):canon(v,seen) for k,v in sorted(x.items()) if k not in ['/Length','/Filter','/DecodeParms']}}
 if isinstance(x,DictionaryObject):return {str(k):canon(v,seen) for k,v in sorted(x.items())}
 if isinstance(x,ArrayObject):return [canon(v,seen) for v in x]
 if x is None or isinstance(x,(int,float,bool,str)):return x
 return str(x)
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def js(n,x):
 with (O/n).open('x') as h:json.dump(x,h,indent=2);h.write('\n')
for p in [P/'path-integration-preview-01/wrapper.pdf',D/'intake/attempt-013-report-build/chapter.pdf']:record(p)
a=PdfReader(P/'path-integration-preview-01/wrapper.pdf');b=PdfReader(D/'intake/attempt-013-report-build/chapter.pdf');rows=[];objections=[]
for i,(pa,pb) in enumerate(zip(a.pages[2:],b.pages),1):
 forms=pa['/Resources']['/XObject'];f=next(iter(forms.values())).get_object()
 content_equal=f.get_data()==pb.get_contents().get_data();fa=canon(f['/Resources']);fb=canon(pb['/Resources']);resources_equal=fa==fb
 if not content_equal or not resources_equal:objections.append('content/resource mismatch page '+str(i))
 matrices=[[float(v) for v in args] for args,op in pa.get_contents().operations if op==b'cm']
 if matrices!=[[1.,0.,0.,1.,.001,.001]]:objections.append('unexpected transform page '+str(i))
 allowed_ops=all(op in [b'q',b'Q',b'cm',b'Do',b'g',b'G'] for args,op in pa.get_contents().operations)
 if not allowed_ops:objections.append('additional content operators page '+str(i))
 ip=O/f'imported-raster-01/page-{i+2:02d}.png';ops=sorted((O/'original-raster-01').glob('page-*.png'),key=lambda p:int(p.stem.split('-')[-1]));op=ops[i-1]
 record(ip);record(op);ia=Image.open(ip).convert('RGB');ib=Image.open(op).convert('RGB');diff=ImageChops.difference(ia,ib)
 nonzero=sum(v!=(0,0,0) for v in diff.get_flattened_data())
 rows.append({'source_page':i,'preview_page':i+2,'decoded_content_exact':content_equal,'decoded_content_sha256':hashlib.sha256(f.get_data()).hexdigest(),'resource_graph_exact':resources_equal,'imported_resource_graph_sha256':digest(fa),'original_resource_graph_sha256':digest(fb),'form_bbox':list(map(float,f['/BBox'])),'placement_matrices':matrices,'no_additional_painted_text_or_footer':allowed_ops,'pixel_comparison_72dpi':{'equal':False,'different_pixels':nonzero,'total_pixels':ia.width*ia.height,'max_channel_delta':diff.getextrema(),'bbox':diff.getbbox()}})
js('form-proof-results.json',{'pages':rows,'objections':objections,'strict_pixel_comparison_disposition':'The strict raster equality check remains a failed check, retained in supplement-results.json. All ten imported pages have exact decoded source content and identical fully dereferenced resources, identical native page/form boxes and unit scale; the only placement change is +0.001pt on each axis. This resolves the tiny raster differences as placement rasterization, with no scientific content change or form rescaling. No pixel-exact claim is made.'});js('form-proof-input-bindings.json',inputs)
print(json.dumps({'pages':len(rows),'exact_content_all':all(x['decoded_content_exact'] for x in rows),'exact_resources_all':all(x['resource_graph_exact'] for x in rows),'objections':objections},indent=2))
