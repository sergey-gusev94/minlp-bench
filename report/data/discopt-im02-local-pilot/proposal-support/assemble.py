"""Prepare exact IM02 report transport. Never run scientific or native code."""
from pathlib import Path
import collections,datetime,gzip,hashlib,json,subprocess

HERE=Path(__file__).resolve().parent
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
S=Path('/home/sgusev/repo/discopt-dev')
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
HEAD='90d0dd45e64262ca1977cc7a8eaf3004b34b5200'
BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
PARENT='a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548'
DATA='report/data/discopt-im02-local-pilot'
LEAF='report/chapters/evidence/discopt-im02-integer-floor.tex'
sha=lambda b:hashlib.sha256(b).hexdigest()
def dump(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
def git(repo,commit,path):return subprocess.check_output(['git','show',commit+':'+path],cwd=repo)
originals={str(p.relative_to(P)):sha(p.read_bytes()) for p in sorted(P.rglob('*')) if p.is_file() and 'root-independent-preflight' not in p.parts}
assert len(originals)==268
ready=json.loads((P/'ready.json').read_text());manifest=json.loads((P/'manifest.json').read_text())
assert ready['head']==HEAD and ready['base']==BASE and manifest['head']==HEAD
assert sha((P/'manifest.json').read_bytes())==ready['frozen_payload_manifest']['sha256']
for e in manifest['files']:
    b=(P/e['path']).read_bytes();assert len(b)==e['bytes'] and sha(b)==e['sha256'],e['path']
for review in ready['reviews']:
    assert review['verdict']=='PASS'
    for k in ['receipt','report']:
        e=review[k];assert sha((P/e['path']).read_bytes())==e['sha256']
    for e in review['all_review_artifacts']:assert sha((P/e['path']).read_bytes())==e['sha256']
freeze=json.loads((P/'freeze.json').read_text());build=json.loads((P/'build.json').read_text())
assert ready['options']['exact_cand_opts']=='DISCOPT_ONEHOT_TRANSPORT_FLOOR=1' and ready['options']['default']=='OFF'
assert len(manifest['files'])==207 and ready['cohort']['expected_count']==103
assert sha((P/'affected.txt').read_bytes())==ready['cohort']['names']['sha256']
assert len((P/'affected.txt').read_text().splitlines())==103

# Match exact bytes against immutable parent Git objects, not the dirty worktree.
parent_blobs={}
for line in subprocess.check_output(['git','ls-tree','-r','-z',PARENT],cwd=R).split(b'\0'):
    if not line:continue
    fields,path=line.split(b'\t',1);mode,kind,oid=fields.decode().split()
    if kind=='blob':parent_blobs.setdefault(oid,[]).append(path.decode())
def blob_id(data):return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()

inventory=[];applications={}
def publish(data,destination):
    path=HERE/'proposed'/destination;path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():assert path.read_bytes()==data,destination
    else:path.write_bytes(data)
    applications[destination]={'source':str(path.relative_to(HERE)),'destination':destination,'preimage_sha256':None,'sha256':sha(data),'bytes':len(data)}
def retain(data,description,destination,force=False,omit=None):
    entry=dict(description,source_sha256=sha(data),source_bytes=len(data))
    if omit:
        entry.update(action='omit',reason=omit)
    elif not force and blob_id(data) in parent_blobs:
        choices=parent_blobs[blob_id(data)];path=min(choices,key=lambda p:(not p.startswith('report/'),len(p),p))
        assert git(R,PARENT,path)==data
        entry.update(action='reference',reference_repository=str(R),reference_commit=PARENT,reference_path=path,reference_git_blob=blob_id(data))
    elif len(data)>65536 and not destination.endswith('.py'):
        payload=gzip.compress(data,compresslevel=9,mtime=0);destination+='.gz';publish(payload,destination)
        entry.update(action='gzip',destination=destination,payload_sha256=sha(payload),payload_bytes=len(payload),encoding='deterministic-gzip')
    else:
        publish(data,destination);entry.update(action='copy',destination=destination,payload_sha256=sha(data),payload_bytes=len(data),encoding='identity')
    inventory.append(entry)

omitted=[]
for rel,h in originals.items():
    data=(P/rel).read_bytes();assert sha(data)==h
    compiled=Path(rel).name in ['standalone.pdf','standalone.aux','standalone.out']
    dest=LEAF if rel=='implementation.tex' else DATA+'/packet/'+rel
    retain(data,{'source_kind':'packet_file','source':str(P/rel),'source_relative':rel},dest,force=rel=='implementation.tex',omit='Compiled author TeX artifact; exact source, logs and text readback retained. Not needed for native/source evidence.' if compiled else None)
    if compiled:omitted.append(rel)

# Publish current production/test/document bytes independently of the live checkout.
for e in freeze['feature_files']:
    data=git(S,HEAD,e['path']);assert sha(data)==e['sha256'] and blob_id(data)==e['git_blob']
    retain(data,{'source_kind':'feature_Git_object','source_repository':str(S),'source_commit':HEAD,'source_relative':e['path'],'source_git_blob':e['git_blob']},DATA+'/source/current/'+e['path'],force=True)
# Unchanged Rust/build files are complete immutable references, not another checkout.
for e in build['unchanged_rust_and_build_blobs']:
    data=git(S,BASE,e['path']);assert data==git(S,HEAD,e['path']) and blob_id(data)==e['git_blob']
    inventory.append({'source_kind':'unchanged_Rust_build_Git_object','source_repository':str(S),'source_commit':BASE,'source_relative':e['path'],'source_git_blob':e['git_blob'],'source_sha256':sha(data),'source_bytes':len(data),'action':'reference','reference_repository':str(S),'reference_commit':BASE,'reference_path':e['path'],'reference_git_blob':e['git_blob']})
assert len(build['unchanged_rust_and_build_blobs'])==140
native=Path(build['native_extension']['resolved']);data=native.read_bytes();assert sha(data)==build['native_extension']['sha256']
inventory.append({'source_kind':'external_native_binary','source':str(native),'source_sha256':sha(data),'source_bytes':len(data),'action':'omit','reason':'Authenticated frozen baseline native facility; executable bytes are not republished. Facility reuse is not independent wheel/toolchain reproduction.'})
nl=B/'theory/onehot-transport-monge/inputs/corpus/crossdock_15x7/crossdock_15x7.nl';data=nl.read_bytes();assert sha(data)==ready['loaded_source']['NL_sha256']
retain(data,{'source_kind':'exact_NL_input','source':str(nl),'source_relative':'crossdock_15x7.nl'},DATA+'/input/crossdock_15x7.nl')

counts=dict(collections.Counter(e['action'] for e in inventory))
inventory_doc={'schema':1,'scope':'All268 original pilot files, five exact feature source/test/document objects,140 unchanged Rust/build objects, baseline extension and exact target NL. Immutable references bind bytes, not a filename or mutable checkout. No source/test/native/checker/capture was rerun.','files':inventory,'actions':counts,'packet_before_sha256':originals,'compiled_omissions':omitted,'limits':['No promise of relocatable native replay or independent wheel/toolchain reproduction.','Source qualification, actual report publication, baseline protocol disposition, server activation, DATA acceptance and speed judgment remain distinct.','The known baseline clock defect and retracted600controls remain evidence; only ROOT decides their baseline-protocol implications.']}
publish((json.dumps(inventory_doc,indent=2)+'\n').encode(),DATA+'/copy-omission-manifest.json')

context=r'''\section{Later Discopt integer-floor pilot: local qualification}
\label{sec:im02-discopt-local-pilot}
The earlier author theorem and source/cost checkpoint above remain unchanged.
ROOT later passed the actual theory/report gate and separately authorized a
bounded Discopt integer-floor implementation. The complete implementation
component below is preserved byte for byte from that pilot's sealed packet.
Its two whole-final source reviews support local qualification and PR
publication; they do not supply actual report approval, official DATA,
server activation, an accepted recommendation or a speed result.

The pilot is \href{https://github.com/sergey-gusev94/discopt-dev/pull/27}{Discopt PR 27},
source \path{90d0dd45e64262ca1977cc7a8eaf3004b34b5200}, against frozen
\path{8740242d1688072bd9b444cc106a5b2370ccad86}, with exact option
\texttt{DISCOPT\_ONEHOT\_TRANSPORT\_FLOOR=1} and default OFF.
The original fractional floor 12992 and integer floor 13092 have separate
authority; neither is asserted to be the original optimum.

The final native OFF qualification is the eight later observations using
the documented $10^9$ local budget and actual seed/NLP horizon readback.
The earlier 600-second native controls' nonbinding claim was retracted.
The unchanged baseline duration/absolute-deadline defect is not fixed by
this feature. ROOT's independent pre-dispatch review must decide its
baseline-protocol implications; matching OFF outcomes do not waive that
decision. Standard server workers also have no persistent activation
marker for this patch. Local delivery and numerical bound evidence do
not establish future server activation or a causal speed benefit.

\begingroup
\sloppy
\input{chapters/evidence/discopt-im02-integer-floor}
\endgroup

\paragraph{Publication and remaining authority.}
The complete source, native row, control, build, test, cohort, failure,
review and PR-publication identities are in
\path{data/discopt-im02-local-pilot/copy-omission-manifest.json}.
Original author reviews and failure records remain unchanged. Current
production/test source bytes come from the exact frozen Git head, while
unchanged Rust/build inputs and existing report payloads use immutable Git
references. The native extension is hash-bound rather than republished;
no independent native build is claimed.
ROOT alone integrates and reviews this actual chapter, resolves the
pre-dispatch gates and releases any standard comparison. Main measured
counts, the 45-family inventory, matrix, ledger and source-history advice
remain unchanged here. SCIP receives no new implementation qualification.
'''
(HERE/'append-context.tex').write_text(context)
wrapper='report/chapters/onehot-transport-monge.tex';pre=git(R,PARENT,wrapper);assert (R/wrapper).read_bytes()==pre
(HERE/'wrapper-preimage.tex').write_bytes(pre)
append_instruction={'required_parent_commit':PARENT,'wrapper':wrapper,'preimage_sha256':sha(pre),'preimage_still_matches_at_preparation':True,'operation':'Append append-context.tex inside the existing IM02 chapter after its full theory and dated prior source/cost exposition. Do not replace unrelated later ROOT changes.','snippet_sha256':sha(context.encode()),'no_main_include_or_new_topic_required':True,'metadata':'ROOT may change pending Discopt IM02 status only after its independent source/baseline/dispatch review. No accepted measurement or successor is created.'}
dump(HERE/'append-instructions.json',append_instruction)

protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert len(protected)==476
assert all(sha((R/p).read_bytes())==h for p,h in protected.items())
assert originals=={str(p.relative_to(P)):sha(p.read_bytes()) for p in sorted(P.rglob('*')) if p.is_file() and 'root-independent-preflight' not in p.parts}
dump(HERE/'verification.json',{'status':'PASS','source_head':HEAD,'base':BASE,'parent':PARENT,'packet_files':len(originals),'frozen_payload_files':len(manifest['files']),'final_reviews':2,'feature_Git_objects':5,'unchanged_Rust_build_objects':140,'inventory_entries':len(inventory),'actions':counts,'author_leaf_byte_identical':True,'protected_files_unchanged':476,'original_packet_unchanged':True,'native_scientific_or_test_runs':0,'shared_or_original_writes':0,'source_snapshot':originals})
dump(HERE/'application-manifest.json',{'schema':1,'required_parent_commit':PARENT,'scope':'Only new application files. ROOT appends append-context.tex to the existing IM02 wrapper separately; no source/measurement metadata changes are authorized here.','files':list(applications.values())})
main=git(R,PARENT,'report/main.tex').decode();preamble=main.split('\\begin{document}',1)[0]
builddir=HERE/'build-r1';(builddir/'chapters/evidence').mkdir(parents=True,exist_ok=True)
(builddir/'chapters/evidence/discopt-im02-integer-floor.tex').write_bytes((P/'implementation.tex').read_bytes())
(builddir/'chapters/im02-later-pilot.tex').write_text(context)
(builddir/'standalone.tex').write_text(preamble+'\\begin{document}\n\\chapter{IM02: later Discopt pilot}\n\\input{chapters/im02-later-pilot}\n\\end{document}\n')
dump(HERE/'assembly.json',{'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'application_files':len(applications),'inventory_entries':len(inventory),'actions':counts,'source_files_verified':207,'prior_whole_source_reviews':2,'preamble_from':PARENT+':report/main.tex','preamble_sha256':sha(preamble.encode()),'wrapper_preimage_sha256':sha(pre),'originals_unchanged':True,'protected_files_unchanged':476})
print(json.dumps({'status':'ASSEMBLED','application_files':len(applications),'inventory_entries':len(inventory),'actions':counts,'author_leaf_byte_identical':True,'protected':476}))
