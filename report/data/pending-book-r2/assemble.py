from pathlib import Path
import csv,json,gzip,hashlib,subprocess
P=Path(__file__).resolve().parent;B=P.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');C='977bc55b0fdd7d724a2b17605525b12b52a94a2b';T=P/'tables';T.mkdir(exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def J(s):return json.load(open(P/'derived'/s))
def out(p,s):p=P/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
def path(s):return r'\path{'+str(s)+'}'
def num(x):return '--' if x is None or x=='' else str(x)
def trow(x):return ' & '.join(map(str,x))+r'\\'+'\n'
def table(file,head,cols,rows,caption):
 out(Path('tables')/file,r'\begingroup\scriptsize\setlength{\tabcolsep}{3pt}'+'\n'+r'\begin{longtable}{'+cols+'}\n'+r'\caption{'+caption+r'}\\\toprule'+'\n'+trow(head)+r'\midrule\endfirsthead\toprule'+'\n'+trow(head)+r'\midrule\endhead'+'\n'+''.join(trow(row) for row in rows)+r'\bottomrule\end{longtable}\endgroup'+'\n')
a=J('analysis.json');q=J('adverse-paired-limits.json');qs=J('paired-limits.json');loss=J('losses.json')['lost'];incs=J('wall-increases-over5.json');proc=J('process.json')
rr=[]
for x in loss:
 rr.append([r'\multicolumn{7}{l}{'+path(x['name'])+(' (borderline)' if x['borderline_raw'] else ' (clear loss)')+'}','','','','','',''])
 # multicolumn needs no extra cells
 rr.pop();rr.append([path(x['name']),'B',f"{x['base']['wall']:.6f}",num(x['base']['objective']),num(x['base']['bound']),num(x['base']['nodes']),'solved'])
 rr.append(['','C',f"{x['cand']['wall']:.6f}",num(x['cand']['objective']),num(x['cand']['bound']),num(x['cand']['nodes']),'limit'])
table('losses.tex',['Instance','Arm','Wall s','Objective','Bound','Nodes','Class'],'p{3.5cm}lrrrrl',rr,'All four R2 completion losses; B=BASE, C=CAND. Exact raw values are in losses.json.')
rr=[]
for x in q:
 for i,arm in enumerate(['base','cand']):
  r=x[arm];rr.append([path(x['name']) if i==0 else '',arm[0].upper(),f"{r['wall']:.6f}",'--' if r['objective'] is None else format(r['objective'],'.12g'),'--' if r['bound'] is None else format(r['bound'],'.12g'),f"{x['gaps']['final'][i]:.6f}",num(r['nodes'])])
table('adverse.tex',['Instance','Arm','Wall s','Objective','Bound','Gap','Nodes'],'p{3.7cm}lrrrrr',rr,'All 296 paired-limit directional adverse names. Missing is --. Objective/bound display uses 12 significant digits; exact raw/CSV values and all gaps are in JSON.')
rr=[]
for x in incs:rr.append([path(x['name']),f"{x['base']['wall']:.6f}",f"{x['cand']['wall']:.6f}",f"{x['raw_delta']:.6f}",x['csv']['base_class'],x['csv']['cand_class']])
table('wall-increases.tex',['Instance','BASE wall','CAND wall','Added s','BASE class','CAND class'],'p{5cm}rrrll',rr,'Every R2 wall increase above five seconds. None also exceeds twice BASE time.')
rr=[]
for k in ['incumbent_lost','incumbent_gained','bound_lost','bound_gained']:
 for n in a['quality_full'][k]:rr.append([k.replace('_',r'\_'),path(n)])
table('missingness.tex',['Change','Instance'],'lp{10cm}',rr,'Every lost/gained incumbent or bound among the 1000 paired limits, separately from completion losses.')
rr=[]
for arm,xs in proc.items():
 for x in sorted(xs,key=lambda x:x['name']):rr.append([path(x['name']),arm[0].upper(),f"{x['wall']:.6f}",path(x['status']) if x['status'] else '--',x['rc'],num(x['nodes']),num(x.get('solver_time'))])
table('process.tex',['Instance','Arm','Wall s','Status','RC','Nodes','Solver s'],'p{5cm}lrllrr',rr,'All eight hard kills. All have limit class; missing fields are --. Complete tails remain in process.json.')
rr=[]
for k in ['wall','load_time','solver_time','residual']:
 for arm in ['base','cand']:
  x=a['cost'][arm][k];rr.append([k.replace('_',r'\_'),arm[0].upper(),x['n'],num(x['sum']),num(x.get('max')),num(x.get('over60'))])
table('costs.tex',['Timing','Arm','Available n','Sum seconds','Max seconds','Over 60'],'llrrrr',rr,'Uncapped recorded costs. Residual uses only rows with both component times; wall sum includes every record.')
td=J('quality-threshold-differences.json');rr=[]
for k in ['exact_only','material_only','raw_final_only_vs_CSV','CSV_final_only_vs_raw']:
 for n in td[k]:rr.append([k.replace('_',r'\_'),path(n)])
table('threshold-differences.tex',['Criterion only','Instance'],'lp{10cm}',rr,'All quality-threshold differences: 68 distance-only, 19 directional-only and 38 raw-final-gap increases hidden by six-decimal CSV rounding. The underlying directional-adverse and exact-gap-increase unions overlap on 277 names.')
intake=json.load(open(B/'artifact-intake.json'));rr=[]
for f,v in intake['files'].items():rr.append([path(f),v['bytes'],path(v['sha256'])])
table('artifact-hashes.tex',['Original file','Bytes','SHA256'],'lrl',rr,'Five original artifacts already published at the exact report commit cited above.')
# Unmodified original calculator outputs, not copies of an entire report/fixture.
for dest,src in [('calculator-full',B/'analysis-full'),('calculator-leads',B/'review-preparation/analysis-raw-leads')]:
 for f in ['analysis.json','summary.tex','affected.tex']:
  p=P/dest/f;p.parent.mkdir(exist_ok=True);p.write_bytes((src/f).read_bytes())
# Select inputs from the existing complete preparation inventory, using exact published references.
inv=json.load(open(B/'review-preparation/inventory.json'));entries={}
for mp in ['report/data/path-seven-evidence/copy-omission-manifest.json','report/data/next-results-evidence/copy-omission-manifest.json']:
 for e in json.load(open(R/mp)).get('files',[]):
  if e.get('destination'):entries[e['source']]=e|{'publication_inventory':mp}
# Hash index uses existing preimage metadata, reading no duplicated whole checkout.
pre=json.load(open(P/'protected-preimages.json'));hashindex={}
for rp,v in pre['files'].items():hashindex.setdefault(v['sha256'],rp)
items=[]
selected=dict(inv['file_inventory'])
for f in (B/'review-preparation').rglob('*'):
 if f.is_file():selected.setdefault(str(f),{'group':'review_preparation'})
for f in [B/'artifact-intake.json',Path('/home/sgusev/work/minlp-theory-speed-20261030/root-integration-next/published-verification.json'),Path('/home/sgusev/work/minlp-theory-speed-20261030/next-launch-briefs/released-two-pilots.json')]:selected.setdefault(str(f),{'group':'ROOT_gate_or_intake'})
for src,v in selected.items():
 p=Path(src);b=p.read_bytes();h=sha(b);e={'source':src,'group':v.get('group'),'sha256':h,'bytes':len(b)}
 rp=None;enc='identity'
 if src in entries:
  old=entries[src];rp=old['destination'];enc=old.get('encoding','identity')
 elif p.is_relative_to(R):rp=str(p.relative_to(R)) if str(p.relative_to(R)) in pre['files'] and pre['files'][str(p.relative_to(R))]['sha256']==h else None
 if not rp and h in hashindex:rp=hashindex[h]
 if rp:
  stored=subprocess.check_output(['git','-C',str(R),'show',f'{C}:{rp}']);enc='gzip' if stored[:2]==b'\x1f\x8b' else 'identity';decoded=gzip.decompress(stored) if enc=='gzip' else stored
  assert sha(decoded)==h,(src,rp,enc)
  e.update(action='reference',commit=C,path=rp,encoding=enc,stored_sha256=sha(stored),stored_bytes=len(stored))
 elif p.name.endswith(('.so','.zip')):
  e.update(action='omit',reason='Binary/runtime or full dataset archive: exact identity retained; source, commands and qualifications referenced separately. No native or remote replay promised.')
 elif v.get('group')=='r1_download':
  e.update(action='omit',reason='Immutable historical R1 download; original path/hash retained; canonical R1 and accepted receipts are separately referenced.')
 else:
  rel=Path('evidence')/(str(len(items)).zfill(3)+'-'+p.name);gz=len(b)>80000
  if gz:rel=Path(str(rel)+'.gz')
  dest=P/rel;dest.parent.mkdir(exist_ok=True);stored=gzip.compress(b,mtime=0) if gz else b;dest.write_bytes(stored)
  e.update(action='copy',path=str(rel),encoding='gzip' if gz else 'identity',stored_sha256=sha(stored),stored_bytes=len(stored))
 items.append(e)
out(Path('copy-omission-inventory.json'),json.dumps({'schema':1,'scope':'Scientific/report inputs and full adverse evidence; no whole checkout, executable or fixture copy. All preparation inputs explicitly disposed; original source bytes untouched. Derived outputs and own scripts bound by candidate manifest.','files':items},indent=2)+'\n')
# Chapter uses a single packet base macro for both ROOT integration and standalone build.
out(Path('pending-r2-chapter.tex'),r'''\chapter{Pending Discopt book/star repaired-source R2 evidence}
\label{chap:pending-book-r2}

\input{data/pending-book-r2/pending-r2-results}
\input{data/pending-book-r2/pending-r2-provenance}
''')
out(Path('standalone.tex'),r'''\documentclass[11pt,a4paper]{report}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.5cm]{geometry}
\usepackage{booktabs,array,amsmath,amssymb,seqsplit,longtable}
\usepackage[obeyspaces,spaces]{xurl}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{2em}

\title{Pending Discopt book/star R2 report proposal}
\author{Report/evidence author; no official DATA judgment}
\date{2026-10-30}
\begin{document}
\hypersetup{pageanchor=false}\maketitle\pagenumbering{roman}\hypersetup{pageanchor=true}\tableofcontents\clearpage\pagenumbering{arabic}
\input{pending-r2-chapter}
\end{document}
''')
main=(R/'report/main.tex').read_bytes();out(Path('main-preimage.tex'),main.decode());snippet='\\include{chapters/pending-book-r2}\n\n';assert main.count(b'\\appendix')==1
post=main.replace(b'\\appendix',snippet.encode()+b'\\appendix')
out(Path('proposed-include-snippet.tex'),'% Insert immediately before \\appendix in report/main.tex\n'+snippet)
out(Path('main-proposed.tex'),post.decode())
# Correct a narrative transcription against exact raw record.
p=P/'pending-r2-results.tex';s=p.read_text().replace('116.5732214831356','116.5732208210975');p.write_text(s)
(P/'data').mkdir(exist_ok=True)
if not (P/'data/pending-book-r2').exists():(P/'data/pending-book-r2').symlink_to('..',target_is_directory=True)
print('tables generated; copy/reference/omission inventory',len(items),dict((k,sum(x['action']==k for x in items)) for k in ['copy','reference','omit']))
