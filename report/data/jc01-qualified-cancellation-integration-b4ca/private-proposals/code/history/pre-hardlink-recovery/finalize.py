"""Finalize metadata/readback/application controls, then noncircular private seal."""
from pathlib import Path
import datetime, hashlib, json, os, re, subprocess, sys
O=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');V=O/'validation';D=O/'proposed/report/data/discopt-jc01-qualified-41125218340'
def sha(b):return hashlib.sha256(b).hexdigest()
def info(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':sha(b)}
def load(p):return json.loads(p.read_bytes())
def write(p,j):p.write_text(json.dumps(j,indent=2,sort_keys=True)+'\n')
def record(p):return {'path':p.relative_to(O).as_posix(),**info(p)}
def git(p,*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(p),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
T=(V/'full-text.txt').read_text();pages=[p for p in T.split('\f') if p.strip()];assert len(pages)==23
log=(V/'standalone.log').read_text();assert not re.search(r'Overfull|Undefined|undefined|Missing character',log)
flat=''.join(T.split())
for text in ['101287662765296205629','844424930131968','119948.68833333332','119948.68833333334','41125218340','UNMEASURED','34,666','4,051','135,792','2,599','4000','5000','PENDING','5+2+47+36','DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE=1']:
 assert text in flat,text
for text in ['candidate3-adversarial-command.json','candidate3-focused-command.json','candidate3-smoke-command.json','candidate3-targeted-command.json','candidate3-worker.time','candidate3-controls/control-summary.json']:
 assert text in flat,text
project=set();cw=O/'proposed/report'
for l in (V/'standalone.fls').read_text().splitlines():
 if l.startswith('INPUT '):
  p=Path(l[6:]);p=(cw/p).resolve() if not p.is_absolute() else p.resolve()
  assert not p.is_relative_to(R),str(p)
  if p.is_relative_to(O) and p.suffix in ('.tex','.txt'):project.add(p)
 if l.startswith('OUTPUT '):
  p=Path(l[7:]);p=(cw/p).resolve() if not p.is_absolute() else p.resolve();assert p.is_relative_to(V),str(p)
owner=cw/'chapters/jc01-cardinality-anchors.tex';assert owner in project
assert cw/'chapters/evidence/discopt-jc01-qualified-source.tex' in project
assert cw/'chapters/evidence/discopt-jc01-root-queue-context.tex' in project
write(V/'document-receipt.json',{'scope':'Private full proposed JC01 owner and all included scientific/context/command components. No actual integration vote.','pages':23,'overfull':0,'undefined_or_missing_glyph':0,'exact_full_owner_used':True,'PDF':record(V/'standalone.pdf'),'full_text':record(V/'full-text.txt'),'project_inputs':[record(p) for p in sorted(project)],'page_text':[{'page':i+1,'characters':len(p),'sha256':sha(p.encode())} for i,p in enumerate(pages)],'rejected_first_build':'rejected-build-1; historical owner selected by recursive TEXINPUTS; no acceptance','science_native_execution':0,'actual_report_gate':False})
renders=sorted(V.glob('page-*.png'));assert len(renders)==23
write(V/'visual-readback.json',{'scope':'Every final standalone page individually opened and read through view_image. Text, equation/table placement, glyphs, line wraps, margins, source/current status boundaries and complete command appendix checked.','all_pages_viewed':list(range(1,24)),'retained_original_science_pages':list(range(1,13)),'new_append_pages':list(range(12,24)),'actual_report_gate':False,'required_corrections':[],'files':[record(p) for p in renders]+[record(V/'standalone.pdf'),record(V/'full-text.txt')]})
before=load(O/'support/git-before.json');states={};alladded={}
for repo,x in before.items():
 assert git(repo,'rev-parse','HEAD').decode().strip()==x['head'];assert info(Path(x['index_path']))==x['index']
 old=dict(line.split(' ',1)[::-1] for line in x['refs'].splitlines());new=dict(line.split(' ',1)[::-1] for line in git(repo,'show-ref').decode().splitlines())
 assert all(new.get(k)==v for k,v in old.items())
 added={k:v for k,v in new.items() if k not in old};assert all(k.startswith('refs/t3/orchestration-v2/checkpoints/') for k in added)
 states[repo]={'preexisting_refs_unchanged':True,'head_unchanged':True,'index_unchanged':True,'added_administrative_refs':added};alladded.update(added)
shared=load(O/'support/shared-before.json')
for p,x in shared.items():assert info(R/p)==x,p
protected=load(O/'support/protected-before.json');assert len(protected['files'])==476
assert not set(git(R,'diff','--cached','--name-only','-z').decode().split('\0')).intersection(protected['files'])
write(V/'preservation.json',{'shared_bindings_unchanged':len(shared),'protected476_unchanged_unstaged':True,'repositories':states,'unique_added_administrative_refs':alladded,'agent_ref_mutation_commands':0,'explanation':'T3 administrative checkpoint refs appeared during preparation; every preexisting ref, head and index is exact. No agent ref mutation was performed.'})
files=[]
for p in sorted((O/'proposed').rglob('*')):
 if not p.is_file():continue
 rel=p.relative_to(O/'proposed').as_posix();x={'path':rel,**info(p)}
 if rel=='report/chapters/jc01-cardinality-anchors.tex':
  pre=O/'support/owner-preimage.tex';suffix=O/'owner-append.tex';assert p.read_bytes()==pre.read_bytes()+suffix.read_bytes()
  x.update(action='append_existing_owner_at_eof',preimage_path='support/owner-preimage.tex',preimage=info(pre),append_path='owner-append.tex',append=info(suffix),prefix=info(pre))
 else:assert not (R/rel).exists();x.update(action='new_file',preimage='ABSENT')
 files.append(x)
required={}
for x in load(D/'objects.json').values():
 if x['storage']=='report_file':required[x['path']]={'path':x['path'],'bytes':x['bytes'],'sha256':x['sha256']}
 elif x['storage']=='report_gzip_parts':
  for part in x['parts']:required[part['path']]=part
write(O/'application-manifest.json',{'schema':1,'status':'PRIVATE_APPEND_ONLY_PROPOSAL','report_root':str(R),'source_head':'bd5948afd2051bf44833dd07fbbbf405dbbea83c','existing_family':'JC01','new_family_or_accepted_port':False,'actual_report_integration_reviewed':False,'DATA_speed_admission_code_release':False,'files':files,'required_existing_files':list(required.values()),'scientific_leaf':{'path':'report/chapters/evidence/discopt-jc01-qualified-source.tex',**info(cw/'chapters/evidence/discopt-jc01-qualified-source.tex')},'unchanged_scientific_leaves':{p:shared[p] for p in ['report/chapters/evidence/jc01-cardinality-anchors.tex','report/chapters/evidence/jc01-exact-resource-certificate.tex']},'metadata_changes':'None; contextual delta only, ROOT must reconcile intervening admissions.','source_dispatch_and_frozen_anchors':load(O/'support/anchors.json')})
# Every receipt precedes the seal. Run our own verifier only, retaining its output.
r=subprocess.run([sys.executable,'-B',str(O/'verify-proposal.py')],capture_output=True);(V/'preseal-verification.stdout').write_bytes(r.stdout);(V/'preseal-verification.stderr').write_bytes(r.stderr);assert r.returncode==0,r.stderr.decode()
write(O/'ready.json',{'ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'DATA_speed_admission_code_release':False,'shared_application':False,'component_pages':23,'complete_lossless_recovery':True,'closure_missing':[],'known_adverse_baseline_failure_retained':True,'all_failed_builds_retained':True,'performance':'UNMEASURED','run_status':'in_progress at sealed dispatch observation only; not polled','automatic_checkpoint_refs':alladded,'scientific_native_execution':0,'children':0,'application_manifest':info(O/'application-manifest.json'),'verification':'validation/preseal-verification.stdout'})
members=[record(p) for p in sorted(O.rglob('*')) if p.is_file() and p.relative_to(O).as_posix() not in ('seal.json','SEAL.sha256')]
write(O/'seal.json',{'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'DATA_speed_admission_code_release':False,'excluded_self_controls':['seal.json','SEAL.sha256'],'files':members})
(O/'SEAL.sha256').write_text(info(O/'seal.json')['sha256']+'  seal.json\n')
print(json.dumps({'status':'SEALED_PRIVATE_HANDOFF','files':len(members),'seal':info(O/'seal.json'),'ready_for_root_inspection':True,'actual_report_integration_reviewed':False},indent=2))
