"""Create only private new JC01 report files; no source/native execution."""
from pathlib import Path
import json,hashlib,gzip,shutil,datetime,re
P=Path(__file__).resolve().parent;B=P.parent;S=B/'theory/common-scalar-cardinality-anchors';R=Path('/home/sgusev/worktrees/minlp-campaign-report');T=P/'proposed/report';T.mkdir(parents=True,exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hd(b):return hashlib.sha256(b).hexdigest()
def dump(p,j):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2)+'\n')
assert sha(S/'SEAL.json')=='3c2a7a7121314f948cf2ea8da02a3f93469a7796977c60f535fbe3a9c71cfc7f';seal=json.loads((S/'SEAL.json').read_text());assert sha(S/'FINAL-CONTENT.json')==seal['scientific_content_sha256']=='ba6396e77c071169417293990709c1e257c0c48a33c6e1202ac09559bccabc19'
files=sorted(f for f in S.rglob('*') if f.is_file());assert len(files)==97;assert {str(f.relative_to(S)) for f in files}-{e['path'] for e in seal['files']}=={'SEAL.json','SHA256SUMS'}
for e in seal['files']:assert sha(S/e['path'])==e['sha256'] and (S/e['path']).stat().st_size==e['bytes']
content=json.loads((S/'FINAL-CONTENT.json').read_text());assert len(content['files'])==52
for e in content['files']:assert sha(S/e['path'])==e['sha256'] and (S/e['path']).stat().st_size==e['bytes']
for e in seal['fresh_whole_final_reviews']:
 assert e['result']=='pass' and e['target_sha256']==seal['scientific_content_sha256'];assert sha(S/e['receipt'])==e['sha256']
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert all(sha(R/p)==v for p,v in protected.items());capture=P/'captured-report-context';capture.mkdir();context=[]
for n in ['report/main.tex','report/preamble/ot05-calibration.tex','report/data/measurement-followup-3db-integration/r2/publication-inputs.json']:
 f=R/n;dst=capture/n;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(f,dst);context.append({'path':n,'captured_path':str(dst.relative_to(P)),'sha256':sha(f),'bytes':f.stat().st_size,'scope':'Read-only context, not overwrite instruction or application file.'})
existing_sources=json.loads((R/'report/data/measurement-followup-3db-integration/r2/publication-inputs.json').read_text())['actual_main_graph'];assert all('sec:jc01-theory-source' not in (R/n).read_text() for n in existing_sources)
transport=[]
for f in files:
 rel=f.relative_to(S);data=f.read_bytes();compressed=len(data)>=65536 and f.suffix.lower() not in ['.png','.pdf','.gz'];dst=T/'data/jc01-cardinality-anchors/packet'/rel
 if compressed:dst=dst.with_name(dst.name+'.gz')
 dst.parent.mkdir(parents=True,exist_ok=True);stored=gzip.compress(data,mtime=0) if compressed else data;assert not dst.exists();dst.write_bytes(stored);assert (gzip.decompress(dst.read_bytes()) if compressed else dst.read_bytes())==data
 transport.append({'original_path':str(rel),'source_sha256':hd(data),'source_bytes':len(data),'published_path':str(dst.relative_to(P/'proposed')),'stored_sha256':sha(dst),'stored_bytes':len(stored),'transport':'gzip' if compressed else 'exact'})
leaf=T/'chapters/evidence/jc01-cardinality-anchors.tex';leaf.parent.mkdir(parents=True,exist_ok=True);leaf.write_bytes((S/'report-ready.tex').read_bytes());assert sha(leaf)=='98532a097d80a93ad1fb776f6af32d037e5ec43fde170d9656b1d54449550033'
wrapper=r'''\chapter{Finite-choice reciprocal costs and cardinality anchors}
\label{ch:jc01-cardinality-anchors}
This chapter gives the complete reviewed theory and source/cost assessment
for the existing JC01 inventory family. Its first candidate is the stronger
elementary finite-choice cost row for stockcycle; generic common-scalar
anchors are assessed against that simpler baseline. The full derivation,
exact source audit, export rules, resource sweep, bounded-resource dynamic
program, pricing proofs and separate solver dispositions follow unchanged.

\paragraph{Readiness and dated author checkpoint.}
Both native ports remain deferred. The author packet's
\texttt{ready\_for\_code=false} and
\texttt{report\_integration\_pending=true} describe the sealed theory-only
checkpoint. This proposed chapter adds no measured port, experiment,
recommendation or speed result. The family counts may change only when
ROOT adopts the chapter in a later complete report update. ROOT must build
and read back that actual report, obtain two fresh whole-actual-report
reviews and complete its publication gate. Any native implementation needs
a separate release. The report currently under review is not changed by
this private component proposal.

\begingroup
\small
\sloppy
\setlength{\emergencystretch}{4em}
\let\jcOneOriginalTexttt\texttt
\renewcommand{\texttt}[1]{\ifmmode\jcOneOriginalTexttt{#1}\else
  \jcOneOriginalTexttt{\seqsplit{#1}}\fi}
\input{chapters/evidence/jc01-cardinality-anchors}
\endgroup

\section{Evidence and remaining decision}
The whole original packet, including all 52 scientific content bindings,
its two fresh whole-final passes, the failed first round, preserved check
failures and all seal controls, is retained under
\path{data/jc01-cardinality-anchors/packet/}. The transport inventory
\path{data/jc01-cardinality-anchors/transport.json} maps every original
path to exact published bytes, with lossless gzip for larger source files.
No scientific input or review output is omitted.

The archived GMS include/solve-token limitation, fully checked saved NL,
unavailable guessed reader path and unqualified live maps remain explicit.
The ordinary native query may already imply the proposed row; no surviving
native strength witness or total payoff has been established. The recommended
next step is a separately authorized single-source Discopt diagnostic.
SCIP's source, consumer and payoff gates remain independently deferred.
The local component and the two source-packet reviews do not supply ROOT's
actual report gate or release solver code.
'''
(T/'chapters/jc01-cardinality-anchors.tex').write_text(wrapper)
readme='''# JC01 published evidence proposal\n\nAll 97 original packet files are preserved. `transport.json` maps their exact original bytes to either an exact copy or a deterministic gzip transport; decompress before resolving unchanged source-manifest or seal paths. The full `report-ready.tex` is also the byte-identical actual chapter leaf. The entire original `SEAL.json`, `SHA256SUMS`, final content manifest, failed round and both fresh reviews are unchanged.\n\nThese are theory/source-cost records. No native implementation, new measurement, ON recommendation or code release is supplied. The original GMS conditional include and configurable solve token are not authenticated expansions; the saved NL owns the closed source model. Unavailable guessed source paths stay unavailable. ROOT must complete actual report integration/build/readback, two fresh whole-actual reviews and publication, then separately release any native work.\n'''
(T/'data/jc01-cardinality-anchors/README.md').write_text(readme)
dump(T/'data/jc01-cardinality-anchors/transport.json',{'schema':1,'original_root':str(S),'complete_original_file_count':97,'original_bytes':sum(f.stat().st_size for f in files),'scientific_manifest_sha256':sha(S/'FINAL-CONTENT.json'),'scientific_file_count':52,'outer_seal_sha256':sha(S/'SEAL.json'),'original_seal_exclusions':['SEAL.json','SHA256SUMS'],'files':transport,'transport_controls_self_excluded':['README.md','transport.json'],'scope':'All original packet files preserved; resolve original relative paths through this map. No claim of native/source runtime reproduction.'})
preview=P/'preview';preview.mkdir();main=(R/'report/main.tex').read_text().split('\\begin{document}',1)[0];main=main.replace('\\input{preamble/ot05-calibration}',(R/'report/preamble/ot05-calibration.tex').read_text());standalone=main+'\n\\begin{document}\n\\setcounter{chapter}{58}\n\\input{chapters/jc01-cardinality-anchors}\n\\end{document}\n';(preview/'standalone.tex').write_text(standalone)
dump(P/'proposal-context.json',{'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_packet':str(S),'source_seal_sha256':sha(S/'SEAL.json'),'captured_report':context,'protected_inventory_sha256':sha(B/'preserved-worktree.json'),'protected_file_count':len(protected),'protected_all_unchanged':True,'main_insertion':'ROOT inserts include{chapters/jc01-cardinality-anchors} once after include{chapters/im08-bt02-bt10-bt10}, before appendix, contextually. No main overwrite.','counts':'This proposal changes no metadata. ROOT later completes26families/19remaining only after a new full actual-report gate; measured/advice/ledger counts unchanged.','initial_inspection_failure':'A private terminal inventory inspection incorrectly assumed input-manifest.json was an object; corrected to its list schema. No scientific program/input/shared file was changed.'})
print(json.dumps({'status':'CREATED','original_files':97,'original_bytes':sum(f.stat().st_size for f in files),'gzip_transports':sum(e['transport']=='gzip' for e in transport),'author_leaf_sha256':sha(leaf)}))
