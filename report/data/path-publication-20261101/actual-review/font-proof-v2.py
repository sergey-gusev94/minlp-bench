from pathlib import Path
from pypdf import PdfReader
from fontTools.t1Lib import T1Font
from fontTools.pens.recordingPen import RecordingPen
import hashlib,json
O=Path(__file__).parent;P=O.parent;D=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-quadratic-path-cuts-b4-accepted-41281921456')
a=PdfReader(P/'path-integration-preview-01/wrapper.pdf');b=PdfReader(D/'intake/attempt-013-report-build/chapter.pdf')
T=O/'font-proof-02';T.mkdir();cache={};rows=[];objections=[]
def font(f):
 f=f.get_object();d=f['/FontDescriptor']['/FontFile'].get_object().get_data();h=hashlib.sha256(d).hexdigest()
 if h not in cache:
  p=T/(h+'.type1');p.write_bytes(d);t=T1Font.__new__(T1Font);t.data=d;t.encoding='ascii';t.parse();cache[h]=t.font
 return cache[h]
def glyphs(f):
 out={}
 for n,c in f['CharStrings'].items():
  p=RecordingPen();c.draw(p);out[n]={'outline':p.value,'width':c.width}
 return out
memo={}
def decoded_glyphs(f):
 k=id(f)
 if k not in memo:memo[k]=glyphs(f)
 return memo[k]
def encoding(f,t):
 enc=f.get('/Encoding');enc=enc.get_object() if enc else None
 if isinstance(enc,dict):
  base=enc.get('/BaseEncoding')
  if base is None:ans=dict(enumerate(t['Encoding']))
  elif str(base)=='/StandardEncoding':
   from fontTools.encodings.StandardEncoding import StandardEncoding
   ans=dict(enumerate(StandardEncoding))
  else:raise ValueError('unsupported base encoding '+str(base))
  pos=0
  for v in enc.get('/Differences',[]):
   if isinstance(v,int):pos=int(v)
   else:ans[pos]=str(v).lstrip('/');pos+=1
  return ans
 if enc is None:return dict(enumerate(t['Encoding']))
 raise ValueError('unsupported encoding '+str(enc))
for i,(pa,pb) in enumerate(zip(a.pages[2:],b.pages),1):
 form=next(iter(pa['/Resources']['/XObject'].values())).get_object();af=form['/Resources']['/Font'];bf=pb['/Resources']['/Font']
 for name,ref in bf.items():
  src=ref.get_object();dst=af[name].get_object()
  if src['/Subtype']!='/Type1' or dst['/Subtype']!='/Type1':raise ValueError('unexpected font subtype')
  sf=font(src);df=font(dst);sg=decoded_glyphs(sf);dg=decoded_glyphs(df)
  bad=[n for n,v in sg.items() if n not in dg or dg[n]!=v]
  se=encoding(src,sf);de=encoding(dst,df);enc_bad=[str(k) for k,v in se.items() if v in sg and v!='.notdef' and de.get(k)!=v]
  sw={int(src['/FirstChar'])+j:float(v) for j,v in enumerate(src['/Widths'])};dw={int(dst['/FirstChar'])+j:float(v) for j,v in enumerate(dst['/Widths'])}
  width_bad=[str(k) for k,v in sw.items() if dw.get(k)!=v]
  matrix_equal=sf['FontMatrix']==df['FontMatrix']
  if bad or enc_bad or width_bad or not matrix_equal:objections.append({'page':i,'font':str(name),'glyphs':bad,'encoding_slots':enc_bad,'width_slots':width_bad,'matrix_equal':matrix_equal})
  rows.append({'page':i,'font':str(name),'source_basefont':str(src['/BaseFont']),'import_basefont':str(dst['/BaseFont']),'source_glyphs':len(sg),'import_glyphs':len(dg),'original_glyph_outlines_and_advances_exact':not bad,'original_codepoint_mapping_exact':not enc_bad,'original_pdf_widths_exact':not width_bad,'font_matrix_exact':matrix_equal})
with (O/'font-proof-v2-results.json').open('x') as h:json.dump({'rows':rows,'objections':objections,'disposition':'pdfTeX merges compatible Type1 font subsets with the live advice fonts. Resource dictionary, font subset names, descriptor extents, glyph inventory and embedded stream bytes can therefore differ. Every original glyph outline and advance, original encoding slot, original PDF width and FontMatrix are checked above. Strict whole-resource equality was overbroad and remains retained as a failed check in form-proof-results.json.'},h,indent=2)
print(json.dumps({'font_occurrences':len(rows),'distinct_font_programs':len(cache),'objections':objections},indent=2))
