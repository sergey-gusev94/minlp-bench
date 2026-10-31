from pathlib import Path
import json,hashlib,gzip,shutil
S=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-compact-threshold-followup')
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-im02-compact-proposal-current')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=O/'proposed'; P.mkdir()
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
def write(rel,b):p=P/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
manifest=json.loads((S/'content-manifest.json').read_text())
print('manifest keys',list(manifest))
# Exact closure verification uses path-specific root exclusions, not basename exclusions.
entries=manifest['files'] if 'files' in manifest else manifest['payloads']
if isinstance(entries,dict): entries=[{'path':k,'sha256':v} if isinstance(v,str) else {'path':k,**v} for k,v in entries.items()]
for e in entries:
 b=(S/e['path']).read_bytes(); assert sha(b)==e['sha256'];assert len(b)==e['bytes']
actual={str(p.relative_to(S)) for p in S.rglob('*') if p.is_file() and str(p.relative_to(S)) not in {'content-manifest.json','seal.json'} and not str(p.relative_to(S)).startswith('reviews/')}
assert actual=={e['path'] for e in entries}
seal=json.loads((S/'seal.json').read_text()); assert sha((S/'content-manifest.json').read_bytes())==seal['content_manifest']['sha256']
for e in seal['review_and_history_files']:
 b=(S/e['path']).read_bytes();assert sha(b)==e['sha256'];assert len(b)==e['bytes']
for rv in seal['reviews']:
 assert rv['decision']=='ACCEPT' and rv['whole_final'] and rv['manifest_sha256']==seal['content_manifest']['sha256']
 for key in ['review','receipt']:
  e=rv[key];assert sha((S/e['path']).read_bytes())==e['sha256']
transport=[]
for p in sorted(S.rglob('*')):
 if not p.is_file():continue
 rel=str(p.relative_to(S));b=p.read_bytes(); compress=len(b)>262144
 dst='report/data/im02-compact-threshold-followup/packet/'+rel+('.gz' if compress else '')
 stored=gzip.compress(b,compresslevel=9,mtime=0) if compress else b
 write(dst,stored)
 transport.append({'source':rel,'destination':dst,'encoding':'gzip' if compress else 'identity','source_bytes':len(b),'source_sha256':sha(b),'stored_bytes':len(stored),'stored_sha256':sha(stored)})
leaf='report/chapters/evidence/im02-compact-threshold-followup.tex';write(leaf,(S/'report.tex').read_bytes())
wrapper=r'''\chapter{IM02 follow-up: compact threshold reformulation}
\label{ch:im02-compact-threshold-followup}
This chapter records a later theory and source/cost investigation within
IM02. The owning derivation, Discopt scalar-floor implementation and its
full observation remain in Chapter~\ref{ch:onehot-transport-monge}; the
current accepted recommendation is recorded in the measured topic,
Chapter~\ref{topic:onehot-transport-floor}.
The scalar-floor OFF judgment and its original DATA remain unchanged.
This follow-up adds no family to the 45-family inventory, measured port,
new experiment, recommendation or ledger event.

The final author packet proves the compact formulation on its exact source
class, finds that the audited ideal Discopt default LP already has the
relevant transport strength, and preserves an optional mathematically
checked integer floor of $13117$. Both solvers' native replacement and
cost gates remain deferred. The stronger floor is neither an original
optimum nor a qualified production improvement.

\paragraph{Dated author status and actual report gate.}
The complete exposition below is preserved byte for byte. Its references
to immutable report commit \texttt{3dbdf186} and registry admission pending
record the author's capture-time checkpoint; the current measured-topic
admission is separate. Its statement that no report was built describes
the author's theory packet. This private integration proposal builds only
a local component. ROOT must still apply the new chapter, build and read
back the actual report, and obtain two fresh whole-actual-report reviews.
Publication supplies no automatic code release.

\begingroup
\small
\sloppy
\setlength{\emergencystretch}{4em}
\setlength{\tabcolsep}{3pt}
\let\imtwocompactoriginaltexttt\texttt
\renewcommand{\texttt}[1]{\imtwocompactoriginaltexttt{\seqsplit{#1}}}
\input{chapters/evidence/im02-compact-threshold-followup}
\endgroup

\section{Evidence and remaining decision}
The complete original packet, both final whole-packet ACCEPT reviews,
the failed first-round snapshot and reviews, all captured source bytes,
checkers, exact results and failures are retained through
\path{data/im02-compact-threshold-followup/transport.json}.
The manifest maps every original path to its exact published bytes;
large files use lossless gzip. It preserves the original source manifest
and seal without editing their paths or claims.

The exact source class, integer objective maps, fixed-marginal LP proof,
full default-baseline comparison, arithmetic and lifecycle contracts,
representation counts and improvement dispositions remain in the full
exposition. The native replacement, final modified-model readback and
complete cost evidence remain independently unqualified for Discopt and
SCIP. No speed result or absence of future useful improvement follows.
'''
# Avoid guessing the active measured-topic label; validate and use its real label.
topic=(R/'report/topics/onehot-transport-floor.tex').read_text();import re
labels=re.findall(r'\\label\{([^}]+)\}',topic);assert len(labels)>=1
wrapper=wrapper.replace('topic:onehot-transport-floor',labels[0])
wr='report/chapters/im02-compact-threshold-followup.tex';write(wr,wrapper.encode())
transport_doc={'schema':1,'scope':'Complete lossless transport of sealed IM02 compact theory/source-cost packet; no native or speed qualification','source_root':str(S),'source_content_manifest_sha256':sha((S/'content-manifest.json').read_bytes()),'source_seal_sha256':sha((S/'seal.json').read_bytes()),'source_report_sha256':sha((S/'report.tex').read_bytes()),'files':transport,'original_files':len(transport),'original_bytes':sum(e['source_bytes'] for e in transport),'self_excluded':'This transport.json binds original packet files only; application-manifest.json binds this file.'}
write('report/data/im02-compact-threshold-followup/transport.json',(json.dumps(transport_doc,indent=2)+'\n').encode())
readme='''# IM02 compact follow-up evidence\n\nThis directory preserves every file of the sealed original theory/source-cost packet, including both complete review rounds and the rejected first-round scientific snapshot. `transport.json` maps each original relative path to its published file, source hash and byte count. Files marked `gzip` are exact lossless copies: `gzip -dc <destination>` restores the original bytes. All other files are byte-identical. The original manifest and seal inside `packet/` retain their exact bytes; their original relative paths resolve through this mapping.\n\nThe full report-ready author exposition is also the byte-identical `chapters/evidence/im02-compact-threshold-followup.tex` leaf. The local wrapper supplies capture-time status context, smaller type, breakable identifiers and table spacing only. No author mathematics or evidence is changed.\n\nOriginal IM02 scalar-floor DATA and ROOT OFF judgment are preserved. The optional floor 13117 is mathematical evidence, with native replacement and total-cost gates deferred for both solvers. Actual report integration/build/readback/two fresh whole-actual reviews and a separate source-specific code release remain ROOT-controlled. No code, native result, new measured port or speed claim is supplied.\n'''
write('report/data/im02-compact-threshold-followup/README.md',readme.encode())
owner=R/'report/chapters/onehot-transport-monge.tex';main=R/'report/main.tex'
context={'schema':1,'owning_chapter':{'path':str(owner.relative_to(R)),'bytes':owner.stat().st_size,'sha256':sha(owner.read_bytes()),'action':'PRESERVE_BYTE_EXACT_NO_PATCH'},'main_context':{'path':'report/main.tex','bytes':main.stat().st_size,'sha256':sha(main.read_bytes()),'root_action':'Insert \\include{chapters/im02-compact-threshold-followup} exactly once after \\include{chapters/onehot-transport-monge}; ROOT must apply contextually because main is mutable.'},'cross_references':{'owning':'ch:onehot-transport-monge','current_measured':labels[0]},'ready_for_code':False,'actual_report_integration_reviewed':False,'original_OFF_DATA_and_judgment':'UNCHANGED'}
write('report/data/im02-compact-threshold-followup/proposal-context.json',(json.dumps(context,indent=2)+'\n').encode())
application=[]
for p in sorted(P.rglob('*')):
 if p.is_file():
  rel=str(p.relative_to(P));assert not (R/rel).exists(),rel
  b=p.read_bytes();application.append({'path':rel,'source':'proposed/'+rel,'bytes':len(b),'sha256':sha(b),'preimage':None,'action':'ADD'})
dump(O/'application-manifest.json',{'schema':1,'target_root':str(R),'files':application,'existing_paths_modified':0,'proposed_new_files':len(application),'main_contextual_insertion_only':context['main_context'],'owner_unchanged':context['owning_chapter'],'self_exclusions':['application-manifest.json','manifest.json','ready.json'],'root_application_pending':True})
preview=O/'preview'; preview.mkdir();(preview/'standalone.tex').write_text(r'''\documentclass[11pt,a4paper]{report}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.5cm]{geometry}
\usepackage{booktabs,array,amsmath,amssymb,seqsplit,longtable}
\usepackage[obeyspaces,spaces]{xurl}
\usepackage[hidelinks]{hyperref}
\begin{document}
\makeatletter
\newlabel{ch:onehot-transport-monge}{{IM02}{0}}
\newlabel{'''+labels[0]+r'''}{{IM02 measured}{0}}
\makeatother
\input{chapters/im02-compact-threshold-followup}
\end{document}
''')
dump(O/'creation.json',{'source_file_count':len(transport),'source_bytes':sum(x['source_bytes'] for x in transport),'compressed_files':sum(x['encoding']=='gzip' for x in transport),'app_files':len(application),'source_report_sha256':sha((S/'report.tex').read_bytes()),'whole_source_closure':'PASS','final_review_bindings':'PASS','no_shared_edits':True})
print(json.dumps(json.loads((O/'creation.json').read_text())))
