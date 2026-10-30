"""Read-only verification of the completed private report proposal."""
from common import *
import gzip,tarfile
ready=read(P/'ready.json');m=read(P/'packet-manifest.json');app=read(P/'application-manifest.json')
assert ready['ready_for_root_inspection'] and not ready['actual_report_integration_reviewed'] and not ready['DATAaccepted'] and ready['rootjudgmentpending']
expected={v['path'] for v in m['files']};actual={str(f.relative_to(P)) for f in P.rglob('*') if f.is_file()}-set(m['excluded_to_avoid_self_reference']);assert actual==expected,(actual-expected,expected-actual)
for e in m['files']:
 f=P/e['path'];assert f.stat().st_size==e['bytes'] and sha(f.read_bytes())==e['sha256'],str(f)
for key in ['packet_manifest','application_manifest','PDF','readback','new_results_leaf']:
 e=ready[key];assert sha(Path(e['path']).read_bytes())==e['sha256']
for e in app['files']:
 f=P/e['source'];assert sha(f.read_bytes())==e['sha256'] and f.stat().st_size==e['bytes']
assert (P/'proposed'/OWNER).read_bytes()==git(PUB,OWNER)+(P/'owner-append.tex').read_bytes()
for e in app['unchanged_context_preimages']:assert sha((R/e['path']).read_bytes())==sha(git(PUB,e['path']))==e['sha256']
# Every protected preexisting path must still have identical content and status.
protected=read(P/'custody/protected-worktree-before.json');assert protected['count']==476
for e in protected['files']:assert sha((R/e['path']).read_bytes())==e['sha256'],e['path']
status=subprocess.check_output(['git','-C',str(R),'status','--porcelain=v1','-uall','-z']);assert status==(P/'custody/worktree-status.before').read_bytes()
# The sealed benchmark permits no new or altered file, including controls/reviews.
before=read(P/'custody/sealed-benchmark-before.json')['files'];now=[{'path':str(f.relative_to(B)),'bytes':f.stat().st_size,'sha256':sha(f.read_bytes())} for f in sorted(B.rglob('*')) if f.is_file()];assert before==now and len(now)==372
for e in app['canonical_originals']:assert (P/'proposed'/e['destination']).read_bytes()==Path(e['source']).read_bytes()
coverage=read(P/'proposed'/D/'provenance/evidence-coverage.json')['files'];assert len(coverage)==372
for e in coverage:
 if 'destination' in e:assert sha((P/'proposed'/e['destination']).read_bytes())==e['original']['sha256']
trans=read(P/'proposed'/D/'provenance/transitive-original-bindings.json');assert len(trans['sets']['ROOT_preflight3902'])==3902 and len(trans['sets']['original_upstream316'])==316
for group in trans['sets'].values():
 for e in group:
  assert 'omission' not in e['disposition']
  if 'destination' in e:assert sha((P/'proposed'/e['destination']).read_bytes())==e['sha256']
  if 'immutable-published-Gitref' in e['disposition']:
   data=git(e['commit'],e['path']);data=gzip.decompress(data) if 'gzip' in e['disposition'] else data;assert sha(data)==e['sha256']
for rel in ['provenance/published-antecedents.json.gz','provenance/baseline-context.json.gz']:
 refs=json.loads(gzip.decompress((P/'proposed'/D/rel).read_bytes()))['refs']
 for e in refs:
  assert subprocess.check_output(['git','-C',str(R),'rev-parse',e['commit']+':'+e['path']],text=True).strip()==e['git_blob']
bi=read(P/'build-inputs.json');assert not bi['warnings'] and not bi['overfull'] and not bi['undefined_or_multiply_defined']
for f,e in bi['inputs'].items():assert sha(Path(f).read_bytes())==e['sha256'],f
rb=read(P/'readback.json');assert rb['physical_pages']==119 and not rb['independent_review'] and rb['author_viewed_final_physical_pages']==rb['rendered_final_physical_pages']
audit=read(P/'audit/independent-audit.json');assert audit['adverse_count']==331 and audit['new_wrong_names']==audit['new_error_names']==[] and audit['no_solver_execution']
assert not any(ready['authority'].values()) and not any(ready['prohibited_actions_performed'].values())
print(json.dumps({'status':'PASS_PRIVATE_REPORT_HANDOFF_ONLY','packet_files':len(expected),'application_paths':len(app['files']),'canonical_originals_unchanged':5,'sealed_benchmark_members_unchanged':372,'protected_worktree_paths_unchanged':476,'ROOT_preflight_inputs_resolved':3902,'upstream_preservation_entries_resolved':316,'PDF_pages':119,'zero_overfull_undefined_multiply_defined':True,'actual_report_integration_reviewed':False,'DATAaccepted':False,'rootjudgmentpending':True,'ready_sha256':sha((P/'ready.json').read_bytes())},indent=2))
