from pathlib import Path
import json,hashlib,xml.etree.ElementTree as ET
from PIL import Image,ImageChops
D=Path(__file__).parent;O=D.parent
p=D/'commands/fresh-loader-04/stdout';b=p.read_bytes();j=json.loads(b)
comparisons={}
for label in ['forest-loader-before','forest-loader-after']:
 q=O/'commands'/label/'stdout';assert q.read_bytes()==b,label
 comparisons[label]={'path':str(q),'sha256':hashlib.sha256(b).hexdigest(),'complete_JSON_and_bytes_equal':True}
counts={'matrix':len(j['matrix']),'ledger':len(j['ledger']),'sources':len(j['current_sources']),'baseline_events':j['baseline_events']}
assert list(counts.values())==[81,94,51,2]
bbox=ET.parse(D/'advice-bbox.html');bounds=[]
for page in bbox.findall('.//{*}page'):
 w,h=float(page.attrib['width']),float(page.attrib['height']);words=page.findall('.//{*}word')
 outside=[]
 for word in words:
  a=word.attrib
  if not (0<=float(a['xMin'])<=float(a['xMax'])<=w and 0<=float(a['yMin'])<=float(a['yMax'])<=h):outside.append(word.text)
 assert not outside
 bounds.append({'page':len(bounds)+1,'words':len(words),'width':w,'height':h,'min_x':min(float(x.attrib['xMin']) for x in words),'max_x':max(float(x.attrib['xMax']) for x in words),'min_y':min(float(x.attrib['yMin']) for x in words),'max_y':max(float(x.attrib['yMax']) for x in words),'outside':outside})
pixels=[]
for i in range(1,10):
 a=Image.open(D/f'original-check-{i}.png').convert('RGB');b=Image.open(D/f'imported-check-{i+2:02}.png').convert('RGB')
 assert a.size==b.size
 diff=ImageChops.difference(a,b)
 hist=diff.histogram(); total=sum(hist)
 pixels.append({'original_page':i,'preview_page':i+2,'size':list(a.size),'difference_bbox':diff.getbbox(),'mean_absolute_channel_difference':sum((k%256)*v for k,v in enumerate(hist))/total,'nonzero_channel_fraction':sum(v for k,v in enumerate(hist) if k%256)/total,'raster_equal':diff.getbbox() is None})
(D/'loader-equivalence.json').write_text(json.dumps({'counts':counts,'comparisons':comparisons,'fresh_exit_code':0,'result_repr':'loader-complete-result.repr','scope':'fresh full installed load_campaign, absolute report root; complete parent projection compared without source/Snapshot/validator/pin overrides'},indent=2)+'\n')
(D/'advice-bounds.json').write_text(json.dumps(bounds,indent=2)+'\n')
(D/'raster-differences.json').write_text(json.dumps(pixels,indent=2)+'\n')
print(json.dumps({'loader_counts':counts,'complete_parent_bytes_equal':True,'advice_bounds':bounds,'raster_comparison':pixels},indent=2))

