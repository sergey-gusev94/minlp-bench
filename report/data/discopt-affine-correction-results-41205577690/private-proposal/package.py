"""Fresh inert stdlib packaging. Reads archive members only, never executes them."""
from pathlib import Path
import json,hashlib,tarfile,gzip,io,shutil
O=Path(__file__).resolve().parent;Q=O/'proposal/postimages';D=Q/'report/data/discopt-affine-correction-results-41205577690';D.mkdir(parents=True,exist_ok=True)
h=lambda b:hashlib.sha256(b).hexdigest()
def meta(p):b=p.read_bytes();return {'bytes':len(b),'sha256':h(b)}
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
# Publication custody covers all original intake, calculators, calculations, full tables,
# complete substantive histories and all component/PDF inspection evidence present now.
roots=['inputs','history','build']
files=[]
for n in roots:files+=sorted((O/n).rglob('*'))
files += sorted(p for p in O.iterdir() if p.is_file() and p.name not in ['package.stdout','package.stderr'])
files += sorted((O/'proposal/preimages').rglob('*'))+[O/'proposal/report.diff',O/'proposal/later-inserts.json']
files=sorted(set(p for p in files if p.is_file()),key=lambda p:str(p.relative_to(O)))
assert not any(p.is_symlink() for p in files)
members={str(p.relative_to(O)):meta(p) for p in files}
local=O/'packaging';local.mkdir(exist_ok=True);arc=local/'evidence.tar.gz'
with arc.open('wb') as f:
 with gzip.GzipFile(filename='',mode='wb',fileobj=f,mtime=0) as gz:
  with tarfile.open(fileobj=gz,mode='w|',format=tarfile.PAX_FORMAT) as t:
   for p in files:
    b=p.read_bytes();n='payload/'+str(p.relative_to(O));ti=tarfile.TarInfo(n);ti.size=len(b);ti.mode=0o644;ti.mtime=0;t.addfile(ti,io.BytesIO(b))
# Complete fresh data-only recovery readback checks every byte-bound member, no extraction execution.
seen={}
with tarfile.open(arc,mode='r:gz') as t:
 for ti in t:
  assert ti.isfile() and ti.name.startswith('payload/') and '..' not in Path(ti.name).parts
  n=ti.name[len('payload/'):];assert n not in seen
  b=t.extractfile(ti).read();seen[n]={'bytes':len(b),'sha256':h(b)}
assert seen==members
bound=32*1024**2;data=arc.read_bytes();stored=[]
if len(data)<=bound:
 p=D/'evidence.tar.gz';p.write_bytes(data);stored=[p]
 alias=None
else:
 for i,off in enumerate(range(0,len(data),bound)):
  p=D/f'evidence.tar.gz.part-{i:03d}';p.write_bytes(data[off:off+bound]);stored.append(p)
 assert b''.join(p.read_bytes() for p in stored)==data
 alias={'logical_path':'evidence.tar.gz','operation':'concatenate_in_order','stored':[{'path':p.name,**meta(p)} for p in stored],'restored':meta(arc),'local_original':str(arc)}
 dump(D/'RECOVERY-ALIASES.json',alias)
dump(D/'EVIDENCE-MEMBERS.json',{'scope':'Data-only selected complete results-owner custody before terminal seal; original inputs/logs, calculators/results, full paired evidence, substantive histories and PDF work. Postimage chapter/tables and terminal application/seal controls are bound separately by the private handoff.','archive':meta(arc),'stored_files':[{'path':p.name,**meta(p)} for p in stored],'logical_archive_recovery_alias':alias,'all_members':members,'every_member_readback_exact':True,'originals_preserved_locally':True,'executable_members_never_run':True})
for n in ['paired-normalized.csv','paired-normalized.jsonl','raw-arm-bindings.json','summary-recomputed.json','metrics.json','calculation-checks.json','second-data-check.json','supplemental-checks.json','existing-source-portable-references.json','preliminary-results.md','COMPACT-SUMMARY.md','INCIDENTS.md','build-readback.json']:
 shutil.copyfile(O/n,D/n)
shutil.copyfile(O/'build/component.pdf',D/'private-component.pdf')
port='''Portable custody, PRELIMINARY_UNACCEPTED

EVIDENCE-MEMBERS.json binds the selected results-owner custody and its stored archive bytes. Read archive members as DATA ONLY. Restoring inert payload/ members reproduces the listed bytes; it does not authorize executing any saved program. Every member has been fully data-read and compared by SHA256 and byte length. Full original benchmark/workflow ZIPs, their extracted members, run/artifact API metadata, request/dispatch/source-acceptance records, source reviews/preflights, complete paired tables, new calculator sources/checks, own failure/intermediate history, component PDF and page-inspection evidence are included in that selected scope. Postimage chapter/tables and handoff controls have separate guarded hashes.

The five already-published source evidence parts are referenced unchanged by existing-source-portable-references.json. Do not duplicate the 14,265,098,991-byte source archive or historical executable environments. They remain local with their supplied indexes/readbacks; they were not physically recertified here. No complete remote runtime or per-instance NL/build/package recovery is claimed. The prior qualified-source RECOVERY-ALIASES.json remains authoritative for its two historical transport aliases; this results package copies no oversized raw historical index or redundant archive.

Each proposed publication file is at most 32 MiB. If a new RECOVERY-ALIASES.json is present here, concatenate its named parts in order to recover the exact logical compressed archive, checking both compressed SHA256 and the complete member readback. Any oversized original logical archive stays local in packaging/ and is not itself a publication postimage.

The private component uses the current report preamble, pages 1-5 for the existing source chapter plus dated pointer, pages 6-79 for the new results chapter/full tables and page 80 for insert readback. All 80 pages were personally inspected. It is not the actual integrated report PDF or its affected-parts review.

The archive intentionally predates terminal custody controls to keep the seal graph acyclic. The local MANIFEST/SEAL, readiness and exact application controls bind those subsequent products and all local originals. No acceptance vote, baseline/default/tag/epoch/advice/registry/ledger or publication action is supplied.
'''
(D/'PORTABILITY.md').write_text(port)
ready={'status':'PRELIMINARY_UNACCEPTED','cases':1609,'raw_arms':3218,'base_classes':{k:v[0] for k,v in json.loads((O/'summary-recomputed.json').read_text())['classes'].items()},'candidate_classes':{k:v[1] for k,v in json.loads((O/'summary-recomputed.json').read_text())['classes'].items()},'lost_finished':609,'gained_finished':0,'both_finished':0,'borderline_losses':6,'material_slowdowns':36,'unknown_candidate_error_causes':1550,'known_unsupported_reason_count':0,'known_unsupported_count_interpretation':'No artifact-confirmed causes; actual safe-refusal count is unknown, not zero.','finite_incumbents':[1166,59],'finite_bounds':[1340,0],'full_quality_all_pairs':json.loads((O/'metrics.json').read_text())['quality_all_pairs'],'two_official_NEW_run_DATA_reviews_received':0,'ROOT_DATA_acceptance':False,'new_vote':False,'actual_report_integration':False,'actual_affected_parts_report_review':False,'publication':False,'speed_or_baseline_adoption':False,'both_feature_comparison_holds_remain':True,'SCIP_exact_transition_authorization_absent':True,'inventory_and_existing_decisions_unchanged':True,'component_pages_personally_inspected':80,'archive_readback_members':len(members),'new_scientific_execution':False}
dump(D/'DATA-READINESS.json',ready)
a=O/'proposal/application.json';x=json.loads(a.read_text());existing={g['path'] for g in x['guards']}
for p in sorted(D.rglob('*')):
 if p.is_file() and str(p.relative_to(Q)) not in existing:x['guards'].append({'path':str(p.relative_to(Q)),'operation':'create_absent','preimage_sha256':None,'postimage_sha256':h(p.read_bytes())})
x['every_create_requires_absence']=True;x['preflight_all_guards_before_any_application']=True;x['shared_report_PDF_rebuild_by_ROOT']=True;dump(a,x)
dump(local/'readback.json',{'archive':meta(arc),'members':len(members),'all_exact':True,'archive_members_executed':False,'publication_stored_files':[{'path':str(p.relative_to(Q)),**meta(p)} for p in stored],'all_postimages_within_32MiB':all(p.stat().st_size<=bound for p in Q.rglob('*') if p.is_file())})
assert all(p.stat().st_size<=bound for p in Q.rglob('*') if p.is_file())
print(json.dumps({'archive':meta(arc),'members':len(members),'postimages':len(x['guards']),'stored_parts':len(stored),'readback':'all exact'}))
