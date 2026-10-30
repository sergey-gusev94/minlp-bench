"""Private document-only extraction/rendering and presentation/custody assertions."""
from pathlib import Path
import hashlib,json,re,subprocess,time
from PIL import Image,ImageOps,ImageDraw
O=Path(__file__).resolve().parent;V=O/'validation';P=Path('/home/sgusev/work/minlp-theory-speed-20261030/diagnostics/jc04-post-fixed-native-checkpoint')
def run(args):
 start=time.monotonic();p=subprocess.run(args,cwd=V,capture_output=True);name=f'command-{len(commands):02}.log';(V/name).write_bytes(p.stdout+p.stderr);commands.append({'args':args,'returncode':p.returncode,'seconds':time.monotonic()-start,'log':name});assert p.returncode==0
commands=[]
run(['pdfinfo','component.pdf']);run(['pdftotext','-layout','component.pdf','component.txt']);run(['pdftotext','-bbox-layout','component.pdf','component.bbox.html']);run(['pdftoppm','-r','110','-png','component.pdf','page'])
text=(V/'component.txt').read_text();log=(V/'component.log').read_text();pages=text.split('\f');assert len(pages)==9 and not pages[-1].strip()
assert not re.search(r'Overfull|undefined|multiply defined|Missing character|LaTeX Warning|Package .* Warning',log)
compact=''.join(text.split());leaf=(O/'proposed/report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex').read_bytes();assert leaf== (P/'report.tex').read_bytes() and len(leaf)==26529
ids=sorted(set(re.findall(r'(?<![0-9a-f])[0-9a-f]{40}(?:[0-9a-f]{24})?(?![0-9a-f])',leaf.decode())))
for h in ids:assert h in compact,h
phrases=['write parameters','set save','A_s=t-(a+2s)v+(s^2+2as)m-a*s^2 >=0,','B_s=-t+(b+2s)v-(s^2+2bs)m+b*s^2 >=0.','a≤m≤b','h>0','h<0','h_float≤2^-40','B≥b0+E','UNKNOWN_NOT_SOLVED','ready_for_code=false']
for s in phrases:assert ''.join(s.split()) in compact,s
assert re.search(r'write\s+parameters',text) and re.search(r'set\s+save',text)
# Table rows must survive in order, independently of typeset column line breaks.
for s in ['old 37 13 34 85 0 473','fixed 24 0 17 115 0 137','midpoint 19 13 19 118 0 192','mean 32 13 25 99 0 301','finite 37 13 13 77 29 309']:assert ''.join(s.split()) in compact,s
images=sorted(V.glob('page-*.png'));assert len(images)==8
for offset in range(0,len(images),4):
 thumbs=[]
 for k,p in enumerate(images[offset:offset+4],offset+1):
  im=Image.open(p).convert('RGB');im.thumbnail((1000,1415));tile=Image.new('RGB',(1020,1460),'#d9dde1');tile.paste(im,((1020-im.width)//2,35));ImageDraw.Draw(tile).text((20,10),f'Component page {k}',fill='black');thumbs.append(tile)
 canvas=Image.new('RGB',(2040,2920),'white')
 for k,im in enumerate(thumbs):canvas.paste(im,((k%2)*1020,(k//2)*1460))
 canvas.save(V/f'contact-{offset//4+1}.png')
# Every source label in the frozen current report checked against new labels.
R=Path('/home/sgusev/worktrees/minlp-campaign-report');oldlabels=[]
for p in (R/'report').rglob('*.tex'):oldlabels+=re.findall(r'\\label\{([^}]+)\}',p.read_text(errors='replace'))
newlabels=re.findall(r'\\label\{([^}]+)\}',(O/'owner-append.tex').read_text()+leaf.decode());assert len(newlabels)==len(set(newlabels));assert not set(newlabels)&set(oldlabels)
receipt={'status':'PASS_PRIVATE_COMPONENT_TEXT_AND_BUILD','pages':8,'class':'report 11pt a4paper','fonts':'T1 Latin Modern, current main packages','margins':'2.5cm','scientific_leaf_bytes':26529,'scientific_leaf_sha256':hashlib.sha256(leaf).hexdigest(),'direct_input_no_token_transform':True,'presentation_scope':'local small/raggedright; reserve 18 baselines before sole short longtable','overfull':0,'undefined_refs':0,'duplicate_new_labels':0,'missing_glyphs':0,'complete_identifiers':ids,'literal_spaces_verified':['write parameters','set save'],'new_labels':newlabels,'cross_reference_stand_ins':[],'actual_combined_report':False,'visual_inspection':'recorded separately after viewing every page','commands':commands}
(V/'document-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2))
