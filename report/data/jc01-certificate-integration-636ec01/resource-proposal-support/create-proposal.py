"""Create a private exact-prefix JC01 source-certificate append proposal."""
from pathlib import Path
import json,hashlib,gzip,shutil,datetime
P=Path(__file__).resolve().parent;B=P.parent;S=B/'diagnostics/jc01-exact-resource-control';R=Path('/home/sgusev/worktrees/minlp-campaign-report');T=P/'proposed/report';T.mkdir(parents=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hd(b):return hashlib.sha256(b).hexdigest()
def dump(p,j):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2)+'\n')
assert sha(S/'SEAL.json')=='d58ab923dd2bc5db60de625c80523072d5993fb44c450c6ba21075e3d8652cfc';seal=json.loads((S/'SEAL.json').read_text());content=json.loads((S/'CONTENT.json').read_text());assert sha(S/'CONTENT.json')==seal['scientific_manifest']['sha256']=='7ffcc01ca5a6bf797f2a09124f8fd72c4e722f0509a313dd7d896cf08a87d7ad';assert len(content['files'])==139
files=sorted(f for f in S.rglob('*') if f.is_file());assert len(files)==164;assert {str(f.relative_to(S)) for f in files}-{e['path'] for e in seal['files']}=={'SEAL.json'};assert len(seal['files'])==163
for manifest in [content,seal]:
 for e in manifest['files']:assert sha(S/e['path'])==e['sha256'] and (S/e['path']).stat().st_size==e['bytes'],e['path']
ident=json.loads((S/'input-identities.json').read_text());assert sha(S/'inputs/antecedent/SEAL.json')==ident['antecedent_packet']['original_SEAL_sha256']==seal['indirect_antecedent_control']['file']['sha256'];assert 'inputs/antecedent/SEAL.json' not in {e['path'] for e in content['files']}
for e in seal['fresh_independent_whole_final_reviews']:
 assert e['verdict']=='PASS' and e['full_scope'] is True and e['target_sha256']==sha(S/'CONTENT.json')
 for k in ['receipt','review','output_manifest']:assert sha(S/e[k]['path'])==e[k]['sha256']
for f in sorted((S/'inputs/antecedent').rglob('*')):
 if f.is_file():assert f.read_bytes()==(B/'theory/common-scalar-cardinality-anchors'/f.relative_to(S/'inputs/antecedent')).read_bytes()
assert sha(Path(ident['source']['original_path']))==ident['source']['sha256']
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert all(sha(R/p)==v for p,v in protected.items());capture=P/'captured-context';capture.mkdir();context=[]
for n in ['report/chapters/jc01-cardinality-anchors.tex','report/chapters/evidence/jc01-cardinality-anchors.tex','report/main.tex','report/preamble/ot05-calibration.tex']:
 dst=capture/n;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/n,dst);context.append({'path':n,'capture':str(dst.relative_to(P)),'sha256':sha(dst),'bytes':dst.stat().st_size,'role':'Exact owner preimage or read-only preview context, never a main/preamble overwrite.'})
transport=[]
for f in files:
 rel=f.relative_to(S);data=f.read_bytes();compressed=len(data)>=65536 and f.suffix.lower() not in ['.png','.pdf','.gz'];dst=T/'data/jc01-exact-resource-certificate/packet'/rel
 if compressed:dst=dst.with_name(dst.name+'.gz')
 dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(gzip.compress(data,mtime=0) if compressed else data);assert (gzip.decompress(dst.read_bytes()) if compressed else dst.read_bytes())==data
 transport.append({'original_path':str(rel),'original_sha256':hd(data),'original_bytes':len(data),'published_path':str(dst.relative_to(P/'proposed')),'stored_sha256':sha(dst),'stored_bytes':dst.stat().st_size,'transport':'gzip' if compressed else 'exact'})
leaf=T/'chapters/evidence/jc01-exact-resource-certificate.tex';leaf.parent.mkdir(parents=True,exist_ok=True);leaf.write_bytes((S/'report-ready.tex').read_bytes())
append=r'''

% Later supported source-certificate result; all preceding owner bytes are exact.
\section{Later source certificate and current recommendation}
\label{sec:jc01-resource-current-disposition}
The earlier row-first recommendation and unrun-control statements above
record the initial JC01 checkpoint. The later exact source calculation
below supplies a simpler supported route: propose price 455, check all
432 reduced-cost inequalities and a complete feasible original point, and
use their equality as a global source certificate. The sweep and dynamic
program are independent controls; neither adds strength on this source.
This current recommendation supersedes adding a finite-choice row as the
first implementation hypothesis. It preserves the initial sealed body,
its source/cost deferral and all failed and final reviews unchanged.

The old full-LP query requirement concerned demonstrating that a proposed
row improves an existing relaxation. A separately qualified direct global
certificate can instead use complete original-source recognition and a
validated attaining point. A full LP is not intrinsically needed solely
to establish row absence for that route. This does not qualify native
reader constants, original/transformed objective units, primal feasibility,
gap/return/cutoff/pool semantics, lifetimes, total cost or speed. Both
native readiness flags remain false, independently for Discopt and SCIP.

The literal-decimal and conditional binary64-coefficient source models
have different exact optima. Neither is an authenticated native model.
Price 455 is an untrusted proposal, not admission by instance name or a
hardcoded optimum; the full source, arithmetic, dual and original-point
checks supply authority. The 432 comparisons count the dual inequalities,
not every acquisition, scale, producer or point-checking operation.
Adjacent-choice checks may be assessed as a later implementation
optimization under authenticated ordered-convex premises; they supply no
new native qualification and are not needed for the complete check here.

This is a follow-up within existing JC01, not another inventory family,
measured port, experiment, recommendation event or speed result. ROOT's
complete actual-report build/readback, two fresh whole-actual reviews,
publication gate and any separate native release remain required.

\begingroup
\footnotesize
\sloppy
\setlength{\emergencystretch}{4em}
\input{chapters/evidence/jc01-exact-resource-certificate}
\endgroup

\section{Complete resource-certificate evidence and remaining gates}
All 164 physical files of the new packet are preserved under
\path{data/jc01-exact-resource-certificate/packet/}, including source data,
full primal/dual/sweep/Bellman artifacts, failures, both fresh whole-final
reviews, generated non-authority bytecode and every control. The transport
map \path{data/jc01-exact-resource-certificate/transport.json} identifies
exact original and stored hashes; larger files use lossless gzip.

The scientific manifest has 139 direct entries. The copied antecedent
\path{inputs/antecedent/SEAL.json} is additionally bound through the
included \path{input-identities.json}. The outer seal separately inventories
all 163 other physical files and excludes only itself. These counts are
kept distinct; 139 is not the complete physical-file count. The complete
97-file ancestor and its earlier row-first history remain byte-identical.
No saved scientific or native program was executed to prepare this report
proposal. The local component and private source reviews do not replace
ROOT's actual integrated-report gate or authorize code or dispatch.
'''
owner=T/'chapters/jc01-cardinality-anchors.tex';old=(R/'report/chapters/jc01-cardinality-anchors.tex').read_bytes();owner.write_bytes(old+append.encode());(P/'append.tex').write_text(append);assert owner.read_bytes().startswith(old)
readme='''# JC01 exact source-certificate evidence\n\nThe transport map preserves all 164 physical packet files, including the complete 97-file ancestor, two fresh whole-final reviews, failures and outer controls. Resolve original relative paths through `transport.json`, decompressing gzip entries before checking original hashes. No file is omitted.\n\n`CONTENT.json` has 139 direct bindings. The copied ancestor `SEAL.json` is additionally bound by the included input identities; the outer `SEAL.json` separately lists all 163 other physical files and excludes only itself. Generated bytecode is retained solely as a non-authority artifact.\n\nThe preferred fixed-price source certificate is mathematical research. Literal and conditional stored-coefficient interpretations remain separate. Native source, objective, primal, gap, return/cutoff/pool, copy/reset/lifetime and cost/speed gates remain independently deferred. No code, measurement, new family, advice event or default change follows.\n'''
(T/'data/jc01-exact-resource-certificate/README.md').write_text(readme)
dump(T/'data/jc01-exact-resource-certificate/transport.json',{'schema':1,'original_root':str(S),'complete_physical_file_count':164,'original_bytes':sum(f.stat().st_size for f in files),'scientific_direct_count':139,'scientific_manifest_sha256':sha(S/'CONTENT.json'),'indirect_antecedent_seal_sha256':sha(S/'inputs/antecedent/SEAL.json'),'indirect_binding':'input-identities.json.antecedent_packet.original_SEAL_sha256','outer_seal_sha256':sha(S/'SEAL.json'),'outer_physical_bindings':163,'outer_self_exclusion':'SEAL.json only','generated_bytecode_not_authority':seal['non_authority_generated_bytecode'],'files':transport,'transport_controls_not_originals':['README.md','transport.json']})
# Closed private preview uses exact proposed owner plus its captured unchanged old leaf.
preview=P/'preview';preview.mkdir();pr=preview/'report';(pr/'chapters/evidence').mkdir(parents=True);shutil.copyfile(owner,pr/'chapters/jc01-cardinality-anchors.tex');shutil.copyfile(leaf,pr/'chapters/evidence/jc01-exact-resource-certificate.tex');shutil.copyfile(capture/'report/chapters/evidence/jc01-cardinality-anchors.tex',pr/'chapters/evidence/jc01-cardinality-anchors.tex')
main=(R/'report/main.tex').read_text().split('\\begin{document}',1)[0];main=main.replace('\\input{preamble/ot05-calibration}',(R/'report/preamble/ot05-calibration.tex').read_text());(preview/'standalone.tex').write_text(main+'\n\\begin{document}\n\\setcounter{chapter}{58}\n\\input{chapters/jc01-cardinality-anchors}\n\\end{document}\n')
dump(P/'proposal-context.json',{'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_packet':str(S),'source_outer_seal_sha256':sha(S/'SEAL.json'),'capture':context,'owner_preimage_sha256':hd(old),'owner_preimage_bytes':len(old),'append_sha256':hd(append.encode()),'proposed_owner_sha256':sha(owner),'scientific_leaf_sha256':sha(leaf),'protected_inventory_sha256':sha(B/'preserved-worktree.json'),'protected_count':len(protected),'no_shared_writes':True,'counts':'No inventory/advice/measurement changes proposed; this extends existing JC01 already in ROOT draft26.'})
print(json.dumps({'status':'CREATED','source_files':len(files),'source_bytes':sum(f.stat().st_size for f in files),'new_application_files':167,'existing_owner_append':1,'gzip_transports':sum(e['transport']=='gzip' for e in transport),'owner_preimage_sha256':hd(old),'author_leaf_sha256':sha(leaf)}))
