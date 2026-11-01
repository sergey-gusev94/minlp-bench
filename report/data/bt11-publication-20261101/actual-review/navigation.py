from reader import *
import re,difflib
q=json.loads((O/'fresh-pdf-json.stdout').read_bytes());obj=q['qpdf'][1];pages=q['pages'];pmap={p['object']:p['pageposfrom1'] for p in pages}
def val(ref):return obj['obj:'+ref]['value'] if isinstance(ref,str) and 'obj:'+ref in obj else ref
dests={}
for k,x in obj.items():
 v=x.get('value',{})
 if isinstance(v,dict) and '/Names' in v and isinstance(v['/Names'],list):
  a=v['/Names']
  for i in range(0,len(a),2):
   z=val(a[i+1]);d=z.get('/D') if isinstance(z,dict) else None
   if isinstance(d,list) and d[0] in pmap:dests[a[i].removeprefix('u:')]={'page':pmap[d[0]],'dest':d}
put('fresh-destinations.json',dests)
chs=[]
def walk(outlines):
 for item in outlines:
  d=item.get('dest',{}).get('/D',[]);p=pmap.get(d[0]) if d else None
  if any(x in item['title'].lower() for x in ['endpoint existence','current development','final','binary interaction','finite energy','diagonal attainment','matching','remaining','current status']):chs.append({'title':item['title'],'page':p,'dest':d})
  walk(item.get('kids',[]))
walk(q['outlines']);print('OUTLINES',chs)
print('CHAPTER DESTS',[(k,v['page']) for k,v in dests.items() if k in ['chapter.1','chapter.11','chapter.20','chapter.21','chapter.24','chapter.31','chapter.32','chapter.35','chapter.36','chapter.67','chapter.68','chapter.69','chapter.70']])
print('BT11 labels',[(k,v['page']) for k,v in dests.items() if k.startswith('section.68') or k.startswith('subsection.68')])
text=(O/'actual-main-layout.txt').read_text().split('\f');print('TEXT PAGES',len(text))
for i,p in enumerate(text):
 if any(t in p for t in ['Current thirteenth','Current fourteenth','Current fifteenth','Current sixteenth','85 matrix','85matrix','47 selected','Current bridge','Canonical thirteenth','Canonical fourteenth']):print('MATCH',i+1,p[:180].replace('\n',' '))
print('FORM PROOF SUMMARY')
f=js(P/'final-main-build-05/original-form-and-navigation-proof.json')
for k,v in f.items():print(k,str(v)[:750])
print('GRAPHSTRUCT',str(js(R/'report/data/bt11-current-endpoint-contract/input-dependency-graph-v1.json'))[:1800])
print('DOCVERIFY',str(js(R/'report/data/bt11-current-endpoint-contract/document-verification-v1.json'))[:2000])
print('SOURCEBIND',str(js(P/'final-main-build-05/source-bindings.json'))[:500])
for p in (P/'bt11-report-edit-01/preimages').rglob('*'):
 if p.is_file():
  rel=p.relative_to(P/'bt11-report-edit-01/preimages');post=P/'bt11-report-edit-01/postimages'/rel
  d=read(p).decode();e=read(post).decode();diff=''.join(difflib.unified_diff(d.splitlines(True),e.splitlines(True),fromfile=str(p),tofile=str(post)));put('bt11-edit-diffs/'+str(rel)+'.diff',diff);print('DIFF',diff[:10000])
