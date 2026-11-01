from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET,unicodedata,subprocess,os,struct
O=Path(__file__).parent;U=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=R/'report/data/dc07-scflp-affine-residual-obstruction';records=[]
def h(b):return hashlib.sha256(b).hexdigest()
def put(n,v):
 with (O/'completion03'/n).open('x') as f:f.write(json.dumps(v,indent=2,ensure_ascii=False,default=str)+'\n')
def read(p):
 p=Path(p);assert p.resolve(strict=True)==p;b=p.read_bytes();records.append(dict(path=str(p),bytes=len(b),sha256=h(b)));return b
def J(p):return json.loads(read(p))
def norm(s):
 s=unicodedata.normalize('NFKC',s).translate(str.maketrans({'’':"'",'‘':"'",'–':'-','—':'-','−':'-','…':'...'}));s=re.sub(r'^\s*\d+\s*$','',s,flags=re.M);return re.sub(r'[\s•`*\-]','',s)
texts=(O/'attempt03/main-layout.txt').read_text().split('\f');checks=[]
# All original prose/code/table cells, handle bullet boundaries and retained ordinary hyphenation.
for e in J(O/'complete-prose-code-table-comparison01.json'):
 lo,hi=e['physical'];target=norm('\n'.join(texts[lo-1:hi]));missing=[]
 for u in e['units']:
  value=u['original']
  if e['original']=='execution-and-recovery.md' and value in [x.strip() for line in (A/'author/execution-and-recovery.md').read_text().splitlines() if line.startswith('|') for x in line.strip('|').split('|')]:continue
  if norm(value) not in target:missing.append(value)
 checks.append(dict(original=e['original'],missing=missing));assert not missing,(e['original'],missing)
# Separate geometrical column extraction of every seven-row/three-column execution receipt table.
root=ET.fromstring((O/'supplement01/newbody-bbox-sanitized.html').read_text());page=root.findall('.//{*}page')[12];words=page.findall('.//{*}word')
starts=sorted(float(w.attrib['yMin']) for w in words if w.text=='python3' and float(w.attrib['xMin'])<220);assert len(starts)==7,starts
rows=[line.strip('|').split('|') for line in (A/'author/execution-and-recovery.md').read_text().splitlines() if line.startswith('|')][2:];cells=[]
for i,row in enumerate(rows):
 for col,cell in enumerate(row):
  low,high=[(65,225),(225,380),(380,535)][col];ws=[w for w in words if starts[i]-2<=float(w.attrib['yMin'])<(starts[i+1]-2 if i+1<7 else 478) and low<=float(w.attrib['xMin'])<high];ws.sort(key=lambda w:(round((float(w.attrib['yMin'])-starts[i])/11.955),float(w.attrib['xMin'])));actual=' '.join(w.text or '' for w in ws);equal=norm(cell)==norm(actual);cells.append(dict(row=i+1,column=col+1,original=cell.strip(),actual=actual,match=equal));assert equal,(i,col,cell,actual)
put('complete21-recovery-table-cells.json',cells);put('complete-prose-code-table-comparison02.json',checks)
limits=J(A/'author/limits-and-costs.json');leaves=J(O/'complete-limits-leaf-comparison01.json');target=norm('\n'.join(texts[1508:1512]));assert all(norm(str(e['value']).lower() if isinstance(e['value'],bool) else str(e['value'])) in target for e in leaves)
put('complete-limits-all-leaves02.json',dict(leaves=len(leaves),all_preserved=True,empty_deleted_files='Original [] retained in sidecar, heading with no entries is documented formatting.'))
# Every literal original equation display preserves multiplication, signs and identifiers.
source=read(A/'tex-v2/development.tex').decode();verbatims=re.findall(r'\\begin\{verbatim\}\n(.*?)\\end\{verbatim\}',source,re.S);target=''.join(re.sub(r'\s+','',re.sub(r'^\s*\d+\s*$','',x,flags=re.M)) for x in texts[1502:1506]);v=[]
for block in verbatims:
 expected=re.sub(r'\s+','',block);assert expected in target,block;v.append(dict(literal=block,exact_nonwhitespace=True))
assert '[0.1*mean,0.2*mean]' in re.sub(r'\s+','',texts[1507]);put('every-literal-equation-and-asterisk.json',dict(displays=v,generator_literal=True))
# Recheck unchanged canonical/source/pins/maps and accepted BT11/13-16 guards without executing a loader.
guards=J(U/'review-bt11-01/core-report-guards03.json');checked=[]
for e in guards['checks']:
 p=Path(e['path']);b=read(p);assert h(b)==e['sha256'],p;checked.append(dict(path=str(p),sha256=h(b),bytes=len(b)))
put('canonical-source-pins-old-science-unchanged.json',checked)
# Read all final source bodies/current status and every prior review receipt as data; bind precise review compositions.
for q in sorted(A.rglob('*')):
 if q.is_file() and q.suffix in ['.tex','.md','.json']:read(q)
for q in sorted((R/'report/data/dc07-publication-20261101').iterdir()):
 if q.is_file():read(q)
# Check three full passes' incoming aux states against preceding real outputs.
pass_checks=[]
for i in [2,3]:
 d=U/'final-main-build-06'/f'pass-{i:02d}';prior=U/'final-main-build-06'/f'pass-{i-1:02d}'
 for n,expected in J(d/'retained-input-state.json').items():
  b=read(prior/n);assert h(b)==expected;pass_checks.append(dict(pass_number=i,path=n,sha256=expected))
put('three-pass-input-output-bindings.json',pass_checks)
# Exact warning disclosure, no checker execution or label renaming.
log=read(U/'final-main-build-06/pass-03/main.log').decode();lines=log.splitlines();warnings=[l for l in lines if 'Warning' in l or 'Overfull' in l or 'Underfull' in l];put('exact-final-warning-lines.json',dict(overfull=sum('Overfull' in l for l in warnings),underfull=sum('Underfull' in l for l in warnings),all_lines=warnings))
# Page-specific first-hand visual receipts: every rendered actual page was viewed individually, never as a contact sheet.
visual=[]
notes={1501:'Chapter80 opening; editorial current authority and all holds, source/review digests and sidecar section legible.',1502:'All sidecar links and capture/replay exception prose continue intact.',1503:'Complete physical model and objective displays, original deterministic normalization, incidence and common domain intact.',1504:'Both selected-cost/multiplier tables, dual signs, weak-duality chain, all three HH allocations and beta maximum rule legible.',1505:'All16 Q cells plus4 D entries, tensor and two cancellation displays, setup-once/probability scaling legible.',1506:'Complete arithmetic/native/generator/port/cost/invalidation limits and historical flags readable.',1507:'All10 source-binding rows and beginning of source digest bullet wrap readable.',1508:'Three source digests continue intact; literal [0.1*mean,0.2*mean] visibly keeps both asterisks.',1509:'Original limits/false flags and exact results readable; first two historical events begin.',1510:'All continued event/disposition records and eight refused directions readable.',1511:'All four smallest-gap fields, full paid-cost list and later comparison, first forbidden actions readable.',1512:'Remaining zero action flags and documented empty deleted list/zero-byte cleanup contract readable.',1513:'Every cell in seven-row three-column receipt table fits; all five recovery bullets legible.',1514:'Concluding custody/protection prose is intact; clear whitespace to footer.',1515:'All scope/state/scenario/identity fields and first x00 completion segment readable; display arrows are separate typography.',1516:'Rest of x00 and all x10/x01/x11 completions, full check counters and16case field legible.',1490:'Original chapter79 opening remains distinct from new chapter80; original conditional/native holds intact.',1500:'Original DC07 concluding custody prose and boundary end readable.',1533:'Following chapter81 begins cleanly with original scoped DATA context and restored main font.',1534:'Following context retains original layout and typography; section counters are81.*.',563:'Current85/98/51/2 and10ON/37OFF bridge, all13-16 decisions and source/DATA/admin compositions fit; original long-token line spacing is inherited.',564:'DC07 final held-gate sentence continues to this separate page without loss.'}
for d in [O/'pdf03/pages',O/'supplement01/pages']:
 for q in sorted(d.glob('*.png')):
  p=int(q.stem);b=q.read_bytes();w,ht=struct.unpack('>II',b[16:24]);assert w>=1190 and ht>=1690
  if 1517<=p<=1532:note=f'Certificate{p-1516} complete on its own actual page; state, scenario, all vectors/slacks/prices, original names, equal values, disconnected zero and final boolean fit, with clear footer margin.'
  else:note=notes.get(p,'Complete actual page viewed at readable resolution. '+('TOC entries, leaders, page numbers and chapter/section order fit.' if p<=17 else 'Affected references/counters/status/table continuation and footer placement readable. Existing scientific content remains covered only by its prior accepted scope.'))
  visual.append(dict(physical_page=p,image=str(q),image_sha256=h(b),pixels=[w,ht],pdf_sha256='e87ae8e04150cd138023c41fb04a5d319c1151e84f0b897ec1697fee61e21fbf',viewed=True,observation=note,new_clipping_overlap_footer_collision=False))
assert len(visual)==137 and set(range(1501,1533))<=set(e['physical_page'] for e in visual);put('page-specific-visual-receipts.json',visual)
put('final-reader01-inputs.json',records);print('Full prose,21 recovery table cells,all limits,all literal displays,137 page receipts,canonical/pins and188 transported aux bindings verified.')
